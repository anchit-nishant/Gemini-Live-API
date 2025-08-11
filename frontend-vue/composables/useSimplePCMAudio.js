// Simple PCM audio handler for Gemini Live API
export const useSimplePCMAudio = () => {
  let audioContext = null
  let mediaStream = null
  let source = null
  let processor = null
  
  // Playback queue for smooth audio
  let playbackQueue = []
  let isPlaying = false
  let currentSource = null

  const startRecording = async (onAudioData, onAudioLevel) => {
    try {
      // Get microphone access at 16kHz (Gemini input rate)
      mediaStream = await navigator.mediaDevices.getUserMedia({
        audio: {
          channelCount: 1,
          sampleRate: 16000,
          sampleSize: 16,
          echoCancellation: true,
          noiseSuppression: true,
          autoGainControl: true
        }
      })

      // Create audio context at 16kHz for recording
      audioContext = new AudioContext({ sampleRate: 16000 })
      source = audioContext.createMediaStreamSource(mediaStream)
      
      // Create script processor for recording
      processor = audioContext.createScriptProcessor(4096, 1, 1)
      
      // Noise gate threshold
      const noiseGateThreshold = 0.01 // Adjust this value to filter out background noise
      let consecutiveSilentFrames = 0
      const silentFramesThreshold = 10 // Number of silent frames before we stop sending
      
      processor.onaudioprocess = (e) => {
        const inputData = e.inputBuffer.getChannelData(0)
        
        // Calculate RMS (Root Mean Square) for better noise detection
        let sum = 0
        for (let i = 0; i < inputData.length; i++) {
          sum += inputData[i] * inputData[i]
        }
        const rms = Math.sqrt(sum / inputData.length)
        
        // Apply noise gate
        if (rms < noiseGateThreshold) {
          consecutiveSilentFrames++
          if (consecutiveSilentFrames > silentFramesThreshold) {
            // Don't send silent audio to reduce false VAD triggers
            if (onAudioLevel) {
              onAudioLevel(0)
            }
            return
          }
        } else {
          consecutiveSilentFrames = 0
        }
        
        // Convert Float32 to Int16 PCM
        const pcmData = new Int16Array(inputData.length)
        let maxLevel = 0
        
        for (let i = 0; i < inputData.length; i++) {
          const s = Math.max(-1, Math.min(1, inputData[i]))
          // Apply soft noise gate to individual samples
          const gatedSample = Math.abs(s) < noiseGateThreshold ? 0 : s
          pcmData[i] = gatedSample < 0 ? gatedSample * 0x8000 : gatedSample * 0x7FFF
          maxLevel = Math.max(maxLevel, Math.abs(inputData[i]))
        }
        
        // Send PCM data
        onAudioData(pcmData.buffer)
        
        // Calculate audio level
        if (onAudioLevel) {
          onAudioLevel(maxLevel)
        }
      }
      
      // Connect the nodes
      source.connect(processor)
      processor.connect(audioContext.destination)
      
      return true
    } catch (error) {
      console.error('Recording error:', error)
      return false
    }
  }

  const stopRecording = () => {
    if (processor) {
      processor.disconnect()
      processor = null
    }
    if (source) {
      source.disconnect()
      source = null
    }
    if (mediaStream) {
      mediaStream.getTracks().forEach(track => track.stop())
      mediaStream = null
    }
    if (audioContext && audioContext.state !== 'closed') {
      audioContext.close()
      audioContext = null
    }
  }

  const playAudio = async (audioData) => {
    try {
      // audioData is a Blob containing raw PCM at 24kHz
      const arrayBuffer = await audioData.arrayBuffer()
      
      // Add to queue
      playbackQueue.push(arrayBuffer)
      
      // If not already playing, start processing the queue
      if (!isPlaying) {
        processPlaybackQueue()
      }
      
    } catch (error) {
      console.error('Play audio error:', error)
    }
  }

  const processPlaybackQueue = async () => {
    if (playbackQueue.length === 0) {
      isPlaying = false
      return
    }

    isPlaying = true
    const arrayBuffer = playbackQueue.shift()

    try {
      // Create audio context - let browser use default sample rate
      if (!audioContext || audioContext.state === 'closed') {
        audioContext = new AudioContext()
        console.log('AudioContext sample rate:', audioContext.sampleRate)
      }

      if (audioContext.state === 'suspended') {
        await audioContext.resume()
      }

      // Convert raw PCM to Float32Array
      const int16Array = new Int16Array(arrayBuffer)
      const float32Array = new Float32Array(int16Array.length)
      
      for (let i = 0; i < int16Array.length; i++) {
        float32Array[i] = int16Array[i] / 32768.0
      }

      // Create audio buffer at the incoming sample rate (24kHz)
      // If context sample rate differs, browser will resample automatically
      const incomingSampleRate = 24000
      const audioBuffer = audioContext.createBuffer(1, float32Array.length, incomingSampleRate)
      audioBuffer.getChannelData(0).set(float32Array)

      // Play the buffer
      currentSource = audioContext.createBufferSource()
      currentSource.buffer = audioBuffer
      currentSource.connect(audioContext.destination)
      
      currentSource.onended = () => {
        currentSource = null
        // Process next chunk in queue
        processPlaybackQueue()
      }
      
      currentSource.start()
      
    } catch (error) {
      console.error('Playback processing error:', error)
      isPlaying = false
      currentSource = null
      // Try to continue with next chunk
      processPlaybackQueue()
    }
  }

  const stopPlayback = () => {
    if (currentSource) {
      try {
        currentSource.stop()
      } catch (e) {
        // Ignore
      }
      currentSource = null
    }
    playbackQueue = []
    isPlaying = false
  }

  return {
    startRecording,
    stopRecording,
    playAudio,
    stopPlayback
  }
}