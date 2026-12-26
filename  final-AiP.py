import math
import tkinter as tk
from tkinter import ttk

START = "Cairo"
goal_city = ""

COORDS = {
    "Cairo": (0, 0), "Alexandria": (-128, 128), "Tanta": (-23, 82),
    "Shebin El Kom": (-23, 56), "Mansoura": (14, 111),
    "Zagazig": (25, 58), "Damietta": (56, 152)
}
ROADS = [
    ("Cairo", "Alexandria", 218), ("Cairo", "Shebin El Kom", 86),
    ("Cairo", "Zagazig", 81), ("Alexandria", "Tanta", 125),
    ("Tanta", "Shebin El Kom", 30), ("Tanta", "Mansoura", 60),
    ("Mansoura", "Zagazig", 75), ("Mansoura", "Damietta", 70)
]
GRAPH = {}
for city in COORDS:
    GRAPH[city] = {}
for a, b, d in ROADS:
    GRAPH[a][b] = d
    GRAPH[b][a] = d

def get_cost(path):
    cost = 0
    for i in range(len(path) - 1):
        cost = cost + GRAPH[path[i]][path[i + 1]]
    return cost

def get_h(city, goal):
    x1, y1 = COORDS[city]
    x2, y2 = COORDS[goal]
    return round(math.sqrt((x1 - x2) ** 2 + (y1 - y2) ** 2))

def greedy_value(path):
    return get_h(path[-1], goal_city)

def astar_value(path):
    return get_cost(path) + get_h(path[-1], goal_city)

def bfs(goal):
    queue = [[START]]
    visited = []
    step = 1
    show_step(step, queue, visited, "BFS", goal)
    while len(queue) > 0:
        path = queue.pop(0)
        city = path[-1]
        visited.append(city)
        if city == goal:
            show_result(path)
            return
        waiting = []
        for p in queue:
            waiting.append(p[-1])
        for n in GRAPH[city]:
            if n not in visited and n not in waiting:
                queue.append(path + [n])
        step = step + 1
        show_step(step, queue, visited, "BFS", goal)
    box.insert("end", "Goal not found\n")

def dfs(goal):
    stack = [[START]]
    visited = []
    step = 1
    show_step(step, stack, visited, "DFS", goal)
    while len(stack) > 0:
        path = stack.pop()
        city = path[-1]
        if city not in visited:
            visited.append(city)
            if city == goal:
                show_result(path)
                return
            for n in GRAPH[city]:
                if n not in visited:
                    stack.append(path + [n])
            step = step + 1
            show_step(step, stack, visited, "DFS", goal)
    box.insert("end", "Goal not found\n")

def dls(goal, limit):
    stack = [[START]]
    visited = []
    step = 1
    box.insert("end", "Depth Limit: " + str(limit) + "\n")
    box.insert("end", "\n")
    show_step(step, stack, visited, "DLS", goal)
    while len(stack) > 0:
        path = stack.pop()
        city = path[-1]
        if city not in visited:
            visited.append(city)
        if city == goal:
            show_result(path)
            return
        if len(path) - 1 < limit:
            for n in GRAPH[city]:
                if n not in path:
                    stack.append(path + [n])
        step = step + 1
        show_step(step, stack, visited, "DLS", goal)
    box.insert("end", "Goal not found within depth limit " + str(limit) + "\n")

def ucs(goal):
    queue = [[START]]
    visited = []
    step = 1
    show_step(step, queue, visited, "UCS", goal)
    while len(queue) > 0:
        path = queue.pop(0)
        city = path[-1]
        if city not in visited:
            visited.append(city)
            for n in GRAPH[city]:
                if n not in visited:
                    queue.append(path + [n])
            queue.sort(key=get_cost)
            step = step + 1
            show_step(step, queue, visited, "UCS", goal)
            if city == goal:
                show_result(path)
                return
    box.insert("end", "Goal not found\n")

def greedy(goal):
    queue = [[START]]
    visited = []
    step = 1
    show_step(step, queue, visited, "Greedy Best First Search", goal)
    while len(queue) > 0:
        path = queue.pop(0)
        city = path[-1]
        if city not in visited:
            visited.append(city)
            for n in GRAPH[city]:
                if n not in visited:
                    queue.append(path + [n])
            queue.sort(key=greedy_value)
            step = step + 1
            show_step(step, queue, visited, "Greedy Best First Search", goal)
            if city == goal:
                show_result(path)
                return
    box.insert("end", "Goal not found\n")

def astar(goal):
    queue = [[START]]
    visited = []
    step = 1
    show_step(step, queue, visited, "A* Search", goal)
    while len(queue) > 0:
        path = queue.pop(0)
        city = path[-1]
        if city not in visited:
            visited.append(city)
            for n in GRAPH[city]:
                if n not in visited:
                    queue.append(path + [n])
            queue.sort(key=astar_value)
            step = step + 1
            show_step(step, queue, visited, "A* Search", goal)
            if city == goal:
                show_result(path)
                return
    box.insert("end", "Goal not found\n")

def is_road_in_path(a, b, path):
    for i in range(len(path) - 1):
        if path[i] == a and path[i + 1] == b:
            return True
        if path[i] == b and path[i + 1] == a:
            return True
    return False

def get_position(city):
    x, y = COORDS[city]
    return 65 + (x + 130) * 3.5, 45 + (155 - y) * 2.8

def draw_map(paths, visited, goal, final_path):
    canvas.delete("all")
    for a, b, d in ROADS:
        x1, y1 = get_position(a)
        x2, y2 = get_position(b)
        color = "gray"
        width = 2
        if final_path:
            if is_road_in_path(a, b, final_path):
                color = "red"
                width = 5
        else:
            for path in paths:
                if is_road_in_path(a, b, path):
                    color = "orange"
                    width = 4
        canvas.create_line(x1, y1, x2, y2, fill=color, width=width)
        canvas.create_text((x1 + x2) / 2, (y1 + y2) / 2 - 10, text=str(d), fill="black", font=("Arial", 9))
    waiting = []
    for path in paths:
        waiting.append(path[-1])
    for city in COORDS:
        x, y = get_position(city)
        color = "white"
        if city in visited:
            color = "lightgreen"
        if city in waiting:
            color = "orange"
        if visited and city == visited[-1]:
            color = "plum"
        if city == goal:
            color = "skyblue"
        if final_path and city in final_path:
            color = "tomato"
        canvas.create_oval(x - 23, y - 23, x + 23, y + 23, fill=color, outline="black", width=2)
        canvas.create_text(x, y, text=city, font=("Arial", 8, "bold"), width=75)
        canvas.create_text(x, y - 32, text="h=" + str(get_h(city, goal)), fill="blue", font=("Arial", 10, "bold"))
    canvas.create_text(
        15, 15, anchor="w",
        text="Gray: Road   Orange: Frontier   Green: Visited   Blue: Goal   Red: Final Path",
        font=("Arial", 9))
    canvas.update()

def show_step(step, paths, visited, algorithm, goal):
    labels = []
    for path in paths:
        city = path[-1]
        g = get_cost(path)
        h = get_h(city, goal)
        if algorithm == "BFS" or algorithm == "DFS":
            labels.append(city)
        elif algorithm == "DLS":
            labels.append("(" + city + ", Depth=" + str(len(path) - 1) + ")")
        elif algorithm == "UCS":
            labels.append("(" + city + ", g(n)=" + str(g) + ")")
        elif algorithm == "Greedy Best First Search":
            labels.append("(" + city + ", h(n)=" + str(h) + ")")
        else:
            labels.append("(" + city + ", f(n)=" + str(g + h) + ")")
    if algorithm == "BFS":
        title = "Queue"
    elif algorithm == "DFS" or algorithm == "DLS":
        title = "Stack"
    else:
        title = "Priority Queue"
    box.insert("end", "Step " + str(step) + "\n")
    box.insert("end", title + ": [" + ", ".join(labels) + "]" + "\n")
    box.insert("end", "Visited: [" + ", ".join(visited) + "]" + "\n")
    box.insert("end", "\n")
    box.see("end")
    draw_map(paths, visited, goal, [])
    window.after(250)

def show_result(path):
    box.insert("end", "Goal Path:\n")
    box.insert("end", " -> ".join(path) + "\n")
    box.insert("end", "Total Cost:\n")
    numbers = []
    for i in range(len(path) - 1):
        numbers.append(str(GRAPH[path[i]][path[i + 1]]))
    box.insert("end", " + ".join(numbers) + " = " + str(get_cost(path)) + " km" + "\n")
    draw_map([], path, path[-1], path)

def run():
    global goal_city
    box.delete("1.0", "end")
    goal = city_box.get()
    goal_city = goal
    algorithm = algorithm_box.get()
    box.insert("end", "Start City: " + START + "\n")
    box.insert("end", "Goal City: " + goal + "\n")
    box.insert("end", "Algorithm: " + algorithm + "\n")
    box.insert("end", "\n")
    draw_map([], [], goal, [])
    if algorithm == "BFS":
        bfs(goal)
    elif algorithm == "DFS":
        dfs(goal)
    elif algorithm == "DLS":
        limit = limit_entry.get()
        if limit.isdigit():
            dls(goal, int(limit))
        else:
            box.insert("end", "Please enter a valid depth limit\n")
    elif algorithm == "UCS":
        ucs(goal)
    elif algorithm == "Greedy Best First Search":
        greedy(goal)
    else:
        astar(goal)
    box.see("end")

def change_algorithm(event):
    if algorithm_box.get() == "DLS":
        limit_label.grid()
        limit_entry.grid()
    else:
        limit_label.grid_remove()
        limit_entry.grid_remove()
cities = list(COORDS)
cities.remove(START)
algorithms = ["BFS", "DFS", "DLS", "UCS", "Greedy Best First Search", "A* Search"]

window = tk.Tk()
window.title("Egypt Cities Route Finder")
window.geometry("1200x600+0+0")
window.configure(bg="lightblue")
top = tk.Frame(window, bg="navy")
top.pack(fill="x", padx=10, pady=10)
tk.Label(top, text="Goal City:", bg="navy", fg="white").grid(row=0, column=0, padx=5, pady=5)
city_box = ttk.Combobox(top, values=cities, state="readonly", width=22)
city_box.current(0)
city_box.grid(row=0, column=1, padx=5, pady=5)
tk.Label(top, text="Algorithm:", bg="navy", fg="white").grid(row=0, column=2, padx=5, pady=5)
algorithm_box = ttk.Combobox(top, values=algorithms, state="readonly", width=28)
algorithm_box.current(0)
algorithm_box.grid(row=0, column=3, padx=5, pady=5)
algorithm_box.bind("<<ComboboxSelected>>", change_algorithm)
limit_label = tk.Label(top, text="Depth Limit:", bg="navy", fg="white")
limit_label.grid(row=0, column=4, padx=5, pady=5)
limit_entry = tk.Entry(top, width=7)
limit_entry.insert(0, "3")
limit_entry.grid(row=0, column=5, padx=5, pady=5)
tk.Button(top, text="Search", command=run, bg="orange").grid(row=0, column=6, padx=10, pady=5)
change_algorithm(None)
main = tk.Frame(window, bg="lightblue")
main.pack(fill="both", expand=True, padx=10, pady=5)
canvas = tk.Canvas(main, width=760, height=520, bg="lightyellow", highlightthickness=1, highlightbackground="gray")
canvas.pack(side="left", anchor="n", padx=5, pady=5)
right = tk.Frame(main, bg="lightblue")
right.pack(side="right", fill="both", expand=True, padx=5, pady=5)
box = tk.Text(right, width=45, height=32, wrap="word", font=("Courier", 10), bg="black", fg="lightgreen")
scroll = tk.Scrollbar(right, command=box.yview)
scroll.pack(side="right", fill="y")
box.pack(side="left", fill="both", expand=True)
box.config(yscrollcommand=scroll.set)
draw_map([], [], city_box.get(), [])
window.mainloop()
