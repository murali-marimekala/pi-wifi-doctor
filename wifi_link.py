# Import regular expression and subprocess
import re, subprocess

#Capture the output of "iw dev wlan0 link" to out put variable in plain text
out = subprocess.run(["iw", "dev", "wlan0", "link"], capture_output=True, text=True).stdout 

#Using regular expression to search for "signal :" parameter details in the output captured
m = re.search(r"signal:\s*(-?\d+)", out)

if m:
    # Convert the captured text of signal to real number
    s = int(m.group(1))
    #Grading signal at different levels
    grade = "excellent" if s >= -50 else "good" if s >= -60 else "okay" if s >= -70 else "poor" if s >= -80 else "Very poor" 
    print(f"Signal: {s} dBm ({grade})")
else:
    print("Not connected")

