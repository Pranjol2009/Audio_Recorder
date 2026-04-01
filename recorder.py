import sounddevice as sd
from scipy.io.wavfile import write
import numpy as np
import os
import time

recorded_frames=[]
fs=44100
timer_start=time.time()
stream=sd.InputStream(samplerate=fs,channels=2)
stream.start()

try:
    while True:

        data,overflow=stream.read(1024)
        elapsed_time=int(time.time()-timer_start)
        minutes=elapsed_time//60
        seconds=elapsed_time%60
        print(f"Recording... {minutes:02d}:{seconds:02d}",end="\r")
        recorded_frames.append(data)


except KeyboardInterrupt:
    pass
stream.stop()
stream.close()

audio=np.concatenate(recorded_frames)
serial=1

filename=f"recording_{serial}.wav"
while os.path.exists(filename):
    serial+=1
    filename=f"recording_{serial}.wav"


write(filename,fs,audio)  
print(f"\nRecording saved as {filename}")  

    





    


















   



  
     



   

























