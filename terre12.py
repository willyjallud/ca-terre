import sys
import re

arguments = sys.argv[1:]

if not len(arguments) == 1:
    sys.exit("Only one argument requested")

time = arguments[0]

timePattern = r"^(0[1-9]|1[0-2]):([0-5][0-9])((AM|am|PM|pm))$"

timeMatch = re.match(timePattern, time)

if not timeMatch:
    sys.exit("error, time format")

time_heure = int(time[:2])
time_minute = time[3:5]
time_periode = time[5:]

if time_periode == "PM" and time_heure < 12:
    time_heure += 12
elif time_periode == "AM" and time_heure == 12:
    time_heure = 0

print(f"{time_heure:02d}:{time_minute}")