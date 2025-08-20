"""
Gemini Live API WebSocket Server

A production-ready FastAPI server that provides real-time audio/video chat
with Google's Gemini Live API using WebSocket connections.

Features:
- Real-time bidirectional audio streaming
- Video frame capture and processing
- Voice Activity Detection (VAD)
- Multiple voice options
- Interruption handling
- Text and audio output modes
"""

import asyncio
import json
import os
import logging
import base64
from typing import Dict, Any

from fastapi import FastAPI, WebSocket, WebSocketDisconnect
from fastapi.middleware.cors import CORSMiddleware
from websockets.exceptions import ConnectionClosed, ConnectionClosedOK
from google import genai
from google.genai.types import (
    LiveConnectConfig, SpeechConfig, VoiceConfig, Blob,
    StartSensitivity, EndSensitivity, MediaResolution,
    ActivityHandling
)
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Import configuration module
from config import config
from product_prompts import PRODUCT_DETECTION_PROMPT

# Configure logging using config module
logging.basicConfig(
    level=getattr(logging, config.LOG_LEVEL),
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    handlers=[
        logging.StreamHandler(),
        logging.FileHandler(config.LOG_FILE, mode='a')
    ]
)
logging.getLogger('google_genai.types').setLevel(logging.ERROR)
logger = logging.getLogger(__name__)

# Use configuration values (backward compatible)
PROJECT = config.PROJECT or os.getenv("GOOGLE_CLOUD_PROJECT")
LOC = config.LOCATION

# Load models and voices from configuration (backward compatible with env vars)
MODELS = config.MODELS
VOICES = config.VOICES

# Log configuration status
logger.info(f"Loaded {len(MODELS)} models and {len(VOICES)} voices from configuration")
if config.DEBUG_MODE:
    logger.debug(f"Available models: {list(MODELS.keys())}")
    logger.debug(f"Available voices: {list(VOICES.keys())}")

os.environ['GOOGLE_CLOUD_QUOTA_PROJECT'] = PROJECT

client = genai.Client(vertexai=True, project=PROJECT, location=LOC)
app = FastAPI()

# Add CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/api/models")
async def get_models() -> Dict[str, Any]:
    """
    Get available Gemini Live models and voice options.
    
    Returns:
        Dictionary containing models and voices configuration
    """
    logger.info("Serving models and voices configuration")
    return {"models": MODELS, "voices": VOICES}

@app.websocket("/ws")
async def websocket_endpoint(ws: WebSocket) -> None:
    """
    Main WebSocket endpoint for Gemini Live API communication.
    
    Handles:
    - Client configuration
    - Audio/video streaming
    - Real-time conversation management
    """
    client_ip = ws.client.host if ws.client else "unknown"
    logger.info(f"New WebSocket connection from {client_ip}")
    
    await ws.accept()
    
    try:
        # Receive and validate initial configuration from client
        cfg = await ws.receive_json()
        model_id = cfg.get("model", config.DEFAULT_MODEL)
        voice = cfg.get("voice", config.DEFAULT_VOICE)
        
        logger.info(f"Client configured: model={model_id}, voice={voice}")
        
        # Extract feature settings with configuration defaults
        output_mode = cfg.get("outputMode", config.DEFAULT_OUTPUT_MODE)
        enable_vad = cfg.get("enableVAD", config.DEFAULT_ENABLE_VAD)
        enable_interruption = cfg.get("enableInterruption", config.DEFAULT_ENABLE_INTERRUPTION)
        input_transcription = cfg.get("inputTranscription", config.DEFAULT_INPUT_TRANSCRIPTION)
        output_transcription = cfg.get("outputTranscription", config.DEFAULT_OUTPUT_TRANSCRIPTION)
        enable_video = cfg.get("enableVideo", config.DEFAULT_ENABLE_VIDEO)
        product_detection_mode = cfg.get("productDetectionMode", False)
        
        # Smart model selection - only switch when necessary
        original_model = model_id
        model_switched = False
        switch_reason = None
        
        # Check if current model supports the requested configuration
        current_model_info = MODELS.get(model_id, {})
        
        # Only auto-switch if the selected model doesn't support the requested output mode
        if output_mode == 'text' and not current_model_info.get('supports_text_output', False):
            # Use configuration-driven model selection
            model_id = config.get_compatible_text_model(enable_video)
            if enable_video:
                switch_reason = f"Switched to {MODELS[model_id]['name']} for video input + text output"
            else:
                switch_reason = f"Switched to {MODELS[model_id]['name']} for text output support"
            model_switched = True
            logger.info(f"Auto-switched from {original_model} to {model_id}: {switch_reason}")
        else:
            # Use the selected model as-is
            logger.info(f"Using selected model: {model_id}")
        
        logger.info(f"Features: output_mode={output_mode}, VAD={enable_vad}, interruption={enable_interruption}, "
                   f"input_transcription={input_transcription}, output_transcription={output_transcription}, video={enable_video}, "
                   f"product_detection={product_detection_mode}")
        
        # Determine response modalities based on output mode
        response_modalities = ['AUDIO'] if output_mode == 'audio' else ['TEXT']
        
        # Configure VAD settings for natural conversation
        # Note: VAD may not be compatible with text-only output mode
        vad_config = {
            "disabled": not enable_vad or output_mode == 'text',
            # Use LOW sensitivity to reduce false triggers from background noise
            "start_of_speech_sensitivity": StartSensitivity.START_SENSITIVITY_LOW,
            "end_of_speech_sensitivity": EndSensitivity.END_SENSITIVITY_LOW,
            "prefix_padding_ms": 300,  # Moderate padding to capture speech start
            "silence_duration_ms": 1500,  # Balanced silence duration
        }
        
        # Build configuration
        config_dict = {
            "response_modalities": response_modalities,
            "realtime_input_config": {
                "automatic_activity_detection": vad_config,
                "activity_handling": (
                    ActivityHandling.START_OF_ACTIVITY_INTERRUPTS 
                    if enable_interruption 
                    else ActivityHandling.NO_INTERRUPTION
                )
            }
        }
        
        # Only add speech config for audio output mode
        if output_mode == 'audio':
            config_dict["speech_config"] = SpeechConfig(
                voice_config=VoiceConfig(prebuilt_voice_config={"voice_name": voice})
            )
        
        # Add transcription if enabled
        # Input transcription is valid for all modes since user can speak
        if input_transcription:
            config_dict["input_audio_transcription"] = {}
        # Output transcription only makes sense for audio output mode
        if output_transcription and output_mode == 'audio':
            config_dict["output_audio_transcription"] = {}
            
        # Add video support if requested
        if enable_video:
            config_dict["media_resolution"] = MediaResolution.MEDIA_RESOLUTION_MEDIUM
            
        # Log the complete configuration for debugging
        logger.info(f"Live config: {config_dict}")
        
        try:
            live_cfg = LiveConnectConfig(**config_dict)
            logger.info(f"LiveConnectConfig created successfully")
        except Exception as e:
            logger.error(f"Failed to create LiveConnectConfig: {e}")
            await ws.send_json({"type": "error", "message": f"Configuration error: {e}"})
            return
        
        try:
            async with client.aio.live.connect(model=model_id, config=live_cfg) as sess:
                logger.info(f"Connected to {model_id} with voice {voice}")
                
                # Choose appropriate prompt based on mode
                if product_detection_mode:
                    initial_prompt = PRODUCT_DETECTION_PROMPT
                else:
                    initial_prompt = "Hey! I'm here and ready. What's on your mind?"
                await sess.send_realtime_input(text=initial_prompt)
                logger.info("Sent initial greeting")
                
                # Send connection success with model switching info
                connection_response = {
                    "type": "connected",
                    "model": model_id,
                    "voice": voice,
                    "features": {
                        "vad": enable_vad,
                        "interruption": enable_interruption,
                        "inputTranscription": input_transcription,
                        "outputTranscription": output_transcription
                    }
                }
                
                # Add model switching information if applicable
                if model_switched:
                    connection_response["modelSwitched"] = {
                        "from": original_model,
                        "to": model_id,
                        "reason": switch_reason
                    }
                
                await ws.send_json(connection_response)
                
                # Start forwarding tasks
                recv_task = asyncio.create_task(forward_model(sess, ws, product_detection_mode))
                send_task = asyncio.create_task(forward_browser(sess, ws, product_detection_mode))
                keep_alive_task = asyncio.create_task(keep_alive(sess))
                
                try:
                    await asyncio.gather(recv_task, send_task, keep_alive_task)
                except asyncio.CancelledError:
                    logger.info("Tasks cancelled")
                    raise
        except Exception as e:
            logger.error(f"Connection error: {e}")
            await ws.send_json({"type": "error", "message": f"Connection failed: {e}"})
            return
            
    except WebSocketDisconnect:
        logger.info("Client disconnected")
    except ConnectionClosedOK:
        logger.info("WebSocket connection closed normally")
    except ConnectionClosed as e:
        if e.code == 1000:
            logger.info("WebSocket connection closed normally")
        elif e.code in [1001, 1006]:
            logger.info(f"WebSocket connection closed: {e.reason or 'Client disconnected'}")
        else:
            logger.warning(f"WebSocket connection closed with code {e.code}: {e.reason}")
    except Exception as e:
        # Only log actual errors, not normal disconnections
        if "The operation was cancelled" in str(e) and "1000 (OK)" in str(e):
            logger.info("WebSocket operation cancelled normally")
        else:
            logger.error(f"Error: {e}")
            try:
                await ws.send_json({"type": "error", "message": str(e)})
            except:
                pass

async def forward_browser(sess, ws, product_detection_mode=False):
    """Forward messages from browser to Gemini"""
    try:
        while True:
            msg = await ws.receive()
            
            if msg["type"] == "websocket.disconnect":
                logger.info("Client disconnected")
                break
                
            if "bytes" in msg:
                # Binary audio data
                audio_bytes = msg["bytes"]
                if len(audio_bytes) > 0:  # Only send non-empty audio
                    logger.info(f"Received audio data: {len(audio_bytes)} bytes")
                    audio_blob = Blob(data=audio_bytes, mime_type="audio/pcm;rate=16000")
                    
                    # Always send audio - let VAD handle activity detection
                    await sess.send_realtime_input(audio=audio_blob)
                
            elif "text" in msg:
                # JSON message
                try:
                    msg_json = json.loads(msg["text"])
                    
                    if msg_json.get('type') == 'text':
                        # Text input
                        await sess.send_realtime_input(text=msg_json['text'])
                        
                    elif msg_json.get('type') == 'video':
                        # Video frame (base64 encoded)
                        try:
                            video_data = base64.b64decode(msg_json['data'])
                            video_blob = Blob(data=video_data, mime_type=msg_json.get('mimeType', 'image/jpeg'))
                            logger.info(f"Sending video frame: {len(video_data)} bytes")
                            
                            # Send video frame
                            await sess.send_realtime_input(video=video_blob)
                            
                            # In product detection mode, send detection prompt with every frame
                            if product_detection_mode:
                                # Use frontend prompt if provided, otherwise use our constrained detection prompt
                                prompt_to_send = msg_json.get('prompt', PRODUCT_DETECTION_PROMPT)
                                logger.info(f"Sending detection prompt with frame: {prompt_to_send[:50]}...")
                                await sess.send_realtime_input(text=prompt_to_send)
                                
                        except Exception as e:
                            logger.error(f"Video processing error: {e}")
                        
                except json.JSONDecodeError:
                    logger.error(f"Invalid JSON: {msg['text']}")
                    
    except WebSocketDisconnect:
        logger.info("WebSocket disconnected")
    except ConnectionClosedOK:
        logger.info("WebSocket connection closed normally")
    except ConnectionClosed as e:
        if e.code == 1000:
            logger.info("WebSocket connection closed normally")
        elif e.code in [1001, 1006]:
            logger.info(f"WebSocket connection closed: {e.reason or 'Client disconnected'}")
        else:
            logger.warning(f"WebSocket connection closed with code {e.code}: {e.reason}")
    except Exception as e:
        # Only log actual errors, not normal disconnections
        if "The operation was cancelled" in str(e) and "1000 (OK)" in str(e):
            logger.info("WebSocket operation cancelled normally")
        else:
            logger.error(f"Forward browser error: {e}")

async def keep_alive(sess):
    """Send periodic keep-alive messages to maintain session"""
    try:
        while True:
            await asyncio.sleep(30)  # Every 30 seconds
            # Send a minimal audio chunk to keep session active
            silence = b'\x00' * 160  # 10ms of silence at 16kHz
            audio_blob = Blob(data=silence, mime_type="audio/pcm;rate=16000")
            await sess.send_realtime_input(audio=audio_blob)
            logger.debug("Sent keep-alive audio")
    except ConnectionClosedOK:
        logger.debug("Keep-alive stopped - connection closed normally")
    except ConnectionClosed as e:
        if e.code == 1000:
            logger.debug("Keep-alive stopped - connection closed normally")
        else:
            logger.debug(f"Keep-alive stopped - connection closed with code {e.code}")
    except Exception as e:
        # Only log actual errors, not normal disconnections
        if "The operation was cancelled" in str(e) and "1000 (OK)" in str(e):
            logger.debug("Keep-alive cancelled normally")
        else:
            logger.error(f"Keep-alive error: {e}")

async def forward_model(sess, ws, product_detection_mode=False):
    """Forward responses from Gemini to browser"""
    try:
        logger.info("Starting to receive from model")
        response_count = 0
        turn_count = 0
        
        # Continue receiving until WebSocket closes
        while True:
            try:
                async for rsp in sess.receive():
                    response_count += 1
                    logger.debug(f"Received response #{response_count}")
                    
                    # Handle text responses
                    if rsp.text is not None:
                        logger.info(f"Text: {rsp.text}")
                        
                        # Only try to parse as JSON in product detection mode
                        if product_detection_mode:
                            try:
                                # Clean the response text - remove markdown formatting if present
                                clean_text = rsp.text.strip()
                                if clean_text.startswith('```json'):
                                    clean_text = clean_text[7:]
                                if clean_text.endswith('```'):
                                    clean_text = clean_text[:-3]
                                clean_text = clean_text.strip()
                                
                                # Try to parse as JSON
                                if clean_text.startswith('[') and clean_text.endswith(']'):
                                    detected_products = json.loads(clean_text)
                                    
                                    # Validate the JSON structure
                                    if isinstance(detected_products, list):
                                        valid_products = []
                                        for product in detected_products:
                                            if (isinstance(product, dict) and 
                                                'object_name' in product and 
                                                'bounding_box' in product and
                                                isinstance(product['bounding_box'], list) and
                                                len(product['bounding_box']) == 4):
                                                
                                                # Add unique ID for tracking
                                                product['id'] = f"{product['object_name']}_{hash(str(product['bounding_box']))}"
                                                valid_products.append(product)
                                        
                                        # Send as product detection data
                                        await ws.send_json({
                                            "type": "productDetection",
                                            "products": valid_products
                                        })
                                        logger.info(f"Detected {len(valid_products)} products")
                                    else:
                                        # Fallback to regular text
                                        await ws.send_json({
                                            "type": "text",
                                            "content": rsp.text
                                        })
                                else:
                                    # Not JSON format, send as regular text
                                    await ws.send_json({
                                        "type": "text",
                                        "content": rsp.text
                                    })
                                    
                            except json.JSONDecodeError:
                                # If JSON parsing fails, send as regular text
                                logger.debug("Failed to parse as JSON, sending as text")
                                await ws.send_json({
                                    "type": "text",
                                    "content": rsp.text
                                })
                        else:
                            # Regular chat mode - just send text as-is
                            await ws.send_json({
                                "type": "text",
                                "content": rsp.text
                            })
                    
                    # Handle audio data
                    if rsp.data is not None:
                        logger.debug(f"Audio: {len(rsp.data)} bytes")
                        await ws.send_bytes(rsp.data)
                    
                    # Handle server content (transcriptions, interruptions, etc)
                    if hasattr(rsp, 'server_content') and rsp.server_content:
                        server_content = rsp.server_content
                        
                        # Input transcription
                        if hasattr(server_content, 'input_transcription') and server_content.input_transcription:
                            logger.debug(f"Input: {server_content.input_transcription.text}")
                            await ws.send_json({
                                "type": "inputTranscription",
                                "text": server_content.input_transcription.text
                            })
                        
                        # Output transcription - handle incremental updates
                        if hasattr(server_content, 'output_transcription') and server_content.output_transcription:
                            transcription_text = server_content.output_transcription.text
                            if transcription_text:
                                logger.debug(f"Output: {transcription_text}")
                                await ws.send_json({
                                    "type": "outputTranscription", 
                                    "text": transcription_text,
                                    "isPartial": getattr(server_content.output_transcription, 'is_partial', False)
                                })
                        
                        # Interruption detected
                        if hasattr(server_content, 'interrupted') and server_content.interrupted:
                            logger.info("Interrupted")
                            await ws.send_json({
                                "type": "interrupted"
                            })
                        
                        # Turn completed - model finished its response, ready for next input
                        if hasattr(server_content, 'turn_complete') and server_content.turn_complete:
                            turn_count += 1
                            logger.info(f"Turn #{turn_count} complete")
                            await ws.send_json({
                                "type": "turnComplete"
                            })
                        
                        # Generation completed - end of this response
                        if hasattr(server_content, 'generation_complete') and server_content.generation_complete:
                            logger.info("Generation complete")
                            await ws.send_json({
                                "type": "generationComplete"
                            })
                
                # After turn completes, the generator exits - continue listening
                logger.info(f"Session receive loop ended after {response_count} responses, continuing...")
                # Small delay before retrying to avoid tight loop
                await asyncio.sleep(0.1)
                
            except StopAsyncIteration:
                # This is expected when a turn completes
                logger.info("StopAsyncIteration - continuing to listen for next turn")
                await asyncio.sleep(0.1)
            except ConnectionClosedOK:
                # Normal WebSocket closure (code 1000) - not an error
                logger.info("WebSocket connection closed normally")
                break
            except ConnectionClosed as e:
                if e.code == 1000:
                    # Normal closure
                    logger.info("WebSocket connection closed normally")
                elif e.code in [1001, 1006]:
                    # Going away or abnormal closure - common during page refresh
                    logger.info(f"WebSocket connection closed: {e.reason or 'Client disconnected'}")
                else:
                    # Actual error codes
                    logger.warning(f"WebSocket connection closed with code {e.code}: {e.reason}")
                break
            except Exception as e:
                # Only log actual errors, not normal disconnections
                if "The operation was cancelled" in str(e) and "1000 (OK)" in str(e):
                    logger.info("WebSocket operation cancelled normally")
                    break
                else:
                    logger.error(f"Error in receive loop: {e}")
                    await asyncio.sleep(0.5)
                    
    except WebSocketDisconnect:
        logger.info("WebSocket disconnected in forward_model")
    except asyncio.CancelledError:
        logger.info("forward_model task cancelled")
        raise
    except Exception as e:
        logger.error(f"Forward model error: {e}", exc_info=True)

if __name__ == "__main__":
    import uvicorn
    logger.info(f"Starting server on {config.BACKEND_HOST}:{config.BACKEND_PORT}")
    uvicorn.run(app, host=config.BACKEND_HOST, port=config.BACKEND_PORT)