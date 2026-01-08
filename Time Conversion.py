t = input()

string = ""

for char in t:
    if char.isdigit():
        string = string + char

if char == "M":
    minutes_to_hours = int(string)/60
    print(str(round(minutes_to_hours, 2)) + "H")
else:
    seconds_to_hours = int(string)/3600
    print(str(round(seconds_to_hours, 2)) + "H")