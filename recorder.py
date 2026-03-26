import sounddevice as sd
import os
import time
import numpy as np
from scipy.io.wavfile import write


recorded_chunks=[]
frequency=44100
timer_start=time.time()

stream=sd.InputStream(samplerate=frequency,channels=2)
stream.start()

try:
    while True:
        data,overflow=stream.read(1024)
        recorded_chunks.append(data)
        elapsed_time=int(time.time()-timer_start)
        minutes=elapsed_time//60
        seconds=elapsed_time%60
        print(f'Recording {minutes:02d}:{seconds:02d}',end='\r')

except KeyboardInterrupt:
    pass


stream.stop()
stream.close()
serial=1

filename=f'recording_{serial}.wav'

while os.path.exists(filename):
    serial+=1
    filename=f'recording_{serial}.wav'

print(f'Recording comleted succesfully.File saved as {filename}')    
    





    


















   



  
     



   

























