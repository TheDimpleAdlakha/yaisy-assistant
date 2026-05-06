import pyaudio
import struct
import math

INITIAL_TAP_THRESHOLD = 0.1
FORMAT = pyaudio.paInt16
SHORT_NORMALIZE = (1.0 / 32768.0)
CHANNELS = 3
RATE = 44100
INPUT_BLOCK_TIME = 0.01
INPUT_FRAMES_PER_BLOCK = int(RATE * INPUT_BLOCK_TIME)
OVERSENSITIVE = 12.0 / INPUT_BLOCK_TIME
UNDERSENSITIVE = 2.0 / INPUT_BLOCK_TIME
MAX_TAP_BLOCKS = 0.3 / INPUT_BLOCK_TIME
REQUIRED_CLAPS = 2

class TapTester:
    def _init_(self):
        self.pa = pyaudio.PyAudio()
        self.stream = None
        self.tap_threshold = INITIAL_TAP_THRESHOLD
        self.noisycount = MAX_TAP_BLOCKS + 1
        self.quietcount = 0
        self.errorcount = 0
        self.open_mic_stream()

    def stop(self):
        if self.stream:
            self.stream.close()

    def find_input_device(self):
        device_index = None
        for i in range(self.pa.get_device_count()):
            devinfo = self.pa.get_device_info_by_index(i)
            for keyword in ["mic", "input"]:
                if keyword in devinfo["name"].lower():
                    device_index = i
                    return device_index
        if device_index is None:
            print("No preferred input found; using default input device.")
        return device_index

    def open_mic_stream(self):
        device_index = self.find_input_device()
        try:
            self.stream = self.pa.open(format=FORMAT,
                                       channels=CHANNELS,
                                       rate=RATE,
                                       input=True,
                                       input_device_index=device_index,
                                       frames_per_buffer=INPUT_FRAMES_PER_BLOCK)
        except Exception as e:
            print(f"Error opening microphone stream: {e}")
            self.stream = None

    @staticmethod
    def get_rms(block):
        count = len(block) // 2
        format = f"{count}h"
        shorts = struct.unpack(format, block)
        sum_squares = sum(sample * SHORT_NORMALIZE ** 2 for sample in shorts)
        return math.sqrt(sum_squares / count)

    def listen(self):
        if not self.stream:
            print("Stream not initialized.")
            return False
        try:
            block = self.stream.read(INPUT_FRAMES_PER_BLOCK)
        except IOError as e:
            self.errorcount += 1
            print(f"({self.errorcount}) Error recording: {e}")
            self.noisycount = 5
            return False
        amplitude = self.get_rms(block)
        if amplitude > self.tap_threshold:
            self.quietcount = 2
            self.noisycount += 1
            if self.noisycount > OVERSENSITIVE:
                self.tap_threshold *= 1.5
        else:
            if 1 <= self.noisycount <= MAX_TAP_BLOCKS:
                return True
            self.noisycount = 0
            self.quietcount += 1
            if self.quietcount > UNDERSENSITIVE:
                self.tap_threshold *= 1
        return False

def clap_detect():
    tt = TapTester()
    if not tt.stream:
        print("Failed to initialize TapTester.")
        return
    clap_count = 0
    while True:
        if tt.listen():
            clap_count += 1
            if clap_count == REQUIRED_CLAPS:
                print("Clap detected")
                break

# clap_detect()