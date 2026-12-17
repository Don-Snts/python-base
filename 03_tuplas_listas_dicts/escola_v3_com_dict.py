#!/bin/env python3
""" Displays a report on children by activity.

Print the list of children grouped by classroom, showing which activities 
each child attends
"""
__version__ = "0.1.0"

classroom = {
    "room_1" : ["Erik","Maia","Gustavo","Manuel","Sofia","Joana"],
    "room_2" : ["João","Antonio","Carlos","Maria","Isolda"]
}

extra_curricular_classes = {

    "english" : ["Erik","Maia","Joana","Carlos","Antonio"],
    "music" : ["Erik","Carlos","Maria"],
    "dance" : ["Gustavo","Sofia","Joana", "Antonio"],
}


for name_activity, student in extra_curricular_classes.items():
    print(f"Students in the {name_activity} class\n")

    activity_room1 = set(classroom["room_1"]) & set (student)
    activity_room2 = set(classroom["room_2"]) & set (student)

    print(f"room 1:{activity_room1}")
    print(f"room 2:{activity_room2}")
    print("-" * 50)

 
