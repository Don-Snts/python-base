#!/bin/env python3
""" Displays a report on children by activity.

Print the list of children grouped by classroom, showing which activities each child attends
"""
__version__ = "0.1.0"

room1 = ["Erik","Maia","Gustavo","Manuel","Sofia","Joana"]
room2 = ["João","Antonio","Carlos","Maria","Isolda"]

english_class = ["Erik","Maia","Joana","Carlos","Antonio"]
music_class = ["Erik","Carlos","Maria"]
dance_class = ["Gustavo","Sofia","Joana", "Antonio"]

activities = [
    ("English", english_class),
    ("Music", music_class),
    ("Dance",dance_class),
    ]

for name_activity, activity in activities:
    activity_room1 = []
    activity_room2 = []
    print(f"Students in the {name_activity} class")
    for student in activity:
        if student in room1:
            activity_room1.append(student)
        elif student in room2:
            activity_room2.append(student)

    print(f"room 1:{activity_room1}")
    print(f"room 2:{activity_room2}")
    print("-" * 50)

