/**
 * AudioWorkletProcessor for low-latency audio playback with crossfading
 * Runs in dedicated audio thread for optimal performance
 */
class AudioPlayerProcessor extends AudioWorkletProcessor {
  constructor() {
    super();
    
    // Ring buffer will be initialized when we receive the SharedArrayBuffer
    this._ringBuffer = null;
    this._capacity = 0;
    this._indices = null;
    this._data = null;
    
    // Crossfade buffer for smooth transitions
    this._crossfadeBuffer = new Float32Array(256); // ~5ms at 48kHz
    this._isFirstChunk = true;
    
    // Processing buffer
    this._buffer = new Float32Array(2048);
    
    // Listen for initialization message from main thread
    this.port.onmessage = (event) => {
      if (event.data.type === 'init') {
        // Initialize ring buffer references
        this._capacity = event.data.capacity;
        this._buffer = event.data.buffer;
        this._data = new Float32Array(event.data.buffer, 8);
        this._indices = new Uint32Array(event.data.buffer, 0, 2);
        
        // Create pull method bound to this context
        this._ringBuffer = {
          _capacity: event.data.capacity,
          _buffer: event.data.buffer,
          _data: new Float32Array(event.data.buffer, 8),
          _indices: new Uint32Array(event.data.buffer, 0, 2),
          pull: this.pull.bind(this)
        };
      }
    };
  }

  // Re-implementation of RingBuffer's pull method to work within the processor
  pull(targetArray) {
    const writeIndex = Atomics.load(this._indices, 0); // WRITE_INDEX
    const readIndex = Atomics.load(this._indices, 1);  // READ_INDEX
    const availableRead = writeIndex - readIndex;
    const actualRead = Math.min(availableRead, targetArray.length);
    
    if (actualRead === 0) return 0;
    
    const start = readIndex % this._capacity;
    const end = start + actualRead;
    
    if (end <= this._capacity) {
      targetArray.set(this._data.subarray(start, end));
    } else {
      const firstPart = this._data.subarray(start, this._capacity);
      targetArray.set(firstPart, 0);
      targetArray.set(this._data.subarray(0, actualRead - firstPart.length), firstPart.length);
    }
    
    Atomics.store(this._indices, 1, readIndex + actualRead); // READ_INDEX
    return actualRead;
  }

  process(inputs, outputs, parameters) {
    if (!this._ringBuffer) {
      return true; // Keep processor alive until initialized
    }

    const outputChannel = outputs[0][0];
    const framesToProcess = outputChannel.length;

    // Pull data from the ring buffer
    const readCount = this._ringBuffer.pull(this._buffer.subarray(0, framesToProcess));

    if (readCount === 0) {
      // Not enough data, output silence
      outputChannel.fill(0);
      this._isFirstChunk = true; // Reset for the next stream
      return true;
    }

    const chunk = this._buffer.subarray(0, readCount);

    // Apply crossfade for smooth transitions
    if (!this._isFirstChunk) {
      const crossfadeLength = Math.min(readCount, this._crossfadeBuffer.length);
      for (let i = 0; i < crossfadeLength; i++) {
        const fadeOut = 1.0 - (i / crossfadeLength);
        const fadeIn = i / crossfadeLength;
        chunk[i] = chunk[i] * fadeIn + this._crossfadeBuffer[i] * fadeOut;
      }
    }
    this._isFirstChunk = false;

    // Save the tail of the current chunk for the next crossfade
    if (readCount >= this._crossfadeBuffer.length) {
      this._crossfadeBuffer.set(chunk.subarray(readCount - this._crossfadeBuffer.length));
    }

    // Copy processed audio to output
    outputChannel.set(chunk);

    // If we read less than a full frame, fill the rest with silence
    if (readCount < framesToProcess) {
      outputChannel.subarray(readCount).fill(0);
    }

    return true; // Keep processor alive
  }
}

// Keep the original AudioProcessor for recording
class AudioProcessor extends AudioWorkletProcessor {
  constructor() {
    super()
    this.port.onmessage = (event) => {
      // Handle messages from the main thread if needed
    }
  }

  process(inputs, outputs, parameters) {
    const input = inputs[0]
    if (input.length > 0) {
      const pcmData = input[0]
      // Forward PCM data to the main thread
      this.port.postMessage(pcmData)
    }
    return true
  }
}

registerProcessor('audio-processor', AudioProcessor);
registerProcessor('audio-player-processor', AudioPlayerProcessor);