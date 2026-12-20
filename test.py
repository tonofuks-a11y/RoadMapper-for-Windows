import sys
import json
import os
import tkinter as tklib

# ===== create or open a file =====

standart_file_data = {
    "points": [
        {'prev_index': 0, 'completed': False, 'description': '', 'posx': 100, 'posy': 450, 'step': 1},
        {'prev_index': 0, 'completed': False, 'description': '', 'posx': 250, 'posy': 250, 'step': 2},
        {'prev_index': 0, 'completed': False, 'description': '', 'posx': 250, 'posy': 650, 'step': 2},
        {'prev_index': 1, 'completed': False, 'description': '', 'posx': 400, 'posy': 350, 'step': 3},
        {'prev_index': 2, 'completed': False, 'description': '', 'posx': 400, 'posy': 550, 'step': 3},
        {'prev_index': 1, 'completed': False, 'description': '', 'posx': 550, 'posy': 100, 'step': 3},
        {'prev_index': 4, 'completed': False, 'description': '', 'posx': 700, 'posy': 250, 'step': 4},
        {'prev_index': 5, 'completed': False, 'description': '', 'posx': 1000, 'posy': 250, 'step': 4}
    ]
}

def get_file():
    if len(sys.argv) > 1:
        file_path = sys.argv[1]
        with open(file_path, "r", encoding="utf-8") as file:
            file_data = json.load(file)
    else:
        desktop_path = os.path.expanduser("~/Desktop/new_roadmap.rmap")
        with open(desktop_path, "w", encoding="utf-8") as file:
            json.dump(standart_file_data, file, ensure_ascii=False, indent=4)
        file_data = standart_file_data

# ===== GUI =====

window = tklib.Tk()
window.title('RoadMapper')
window.geometry('1600x900')
window.resizable(False, False)
canvas = tklib.Canvas(window, width=1600, height=900, bg='white')
canvas.pack(anchor='center')

# Change color 

def change_color(event, point):
    pass

# drawing points in the file
file_data = standart_file_data
for point in file_data['points']:
    prev_point = file_data['points'][point['prev_index']]
    canvas.create_line(point['posx'], point['posy'], prev_point['posx'], prev_point['posy'])
    text = "Шаг " + str(point['step'])
    label = tklib.Label(window, text=text, width=10)
    label.place(x=point['posx']-35, y=point['posy']+40)

for point in file_data['points']:
    actions = tklib.Canvas(window, width=60, height=60, bg='#FFFFFF')
    actions.place(x=point['posx']-30, y=point['posy']-30)
    #canvas.create_oval(point['posx']-25, point['posy']-25, point['posx']+25, point['posy']+25, fill='#DADADA', outline='#000000')
    actions.create_oval(5, 5, 55, 55, fill='#DADADA', outline='#000000')



window.mainloop()