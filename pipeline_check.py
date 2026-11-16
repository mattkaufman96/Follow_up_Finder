# Pipeline check. I type in my GHL stage counts. Numbers only, no names.
import math

outreach = 224
connected = 100
info_interview = 0
thanked = 8
champion = 0

# Reached a stage means that stage or any stage after it (Lab 5).
reached_outreach = outreach + connected + info_interview + thanked + champion
reached_connected = connected + info_interview + thanked + champion
reached_interview = info_interview + thanked + champion
reached_thanked = thanked + champion

print("Reached Outreach:", reached_outreach)
print("Connect rate:", round(reached_connected / reached_outreach * 100), "percent")
print("Conversation rate:", round(reached_interview / reached_connected * 100), "percent")
if reached_interview > 0:
    print("Thank-you rate:", round(reached_thanked / reached_interview * 100), "percent")

# How far to 400 at Outreach or later, at 15 a lab.
goal = 400
if reached_outreach >= goal:
    print("You are at", goal, "or more.")
else:
    to_go = goal - reached_outreach
    print("To go:", to_go, "more, about", math.ceil(to_go / 15), "labs at 15 a lab.")

# The 7-day rule. Days since the last touch, typed in as numbers.
days_since_last_touch = [2, 9, 6, 7, 12]
for days in days_since_last_touch:
    if days >= 7:
        print(days, "days: follow up today")
    else:
        print(days, "days: not yet")