"""Practice the window, canvas, mouse events, and timer used by the map tools."""

import tkinter as tk


def main():
    # Tk() creates the main window, and title() sets the text in its title bar.
    window = tk.Tk()
    window.title("Learn Tkinter")

    width, height = 460, 260
    # Integer division gives the canvas midpoint in whole pixels.
    center_x, center_y = width // 2, height // 2
    radius = 12

    # A Label displays text. pack() arranges widgets from top to bottom by default.
    status = tk.Label(window, text="Click to move the dot. Drag to draw a region.")
    status.pack(pady=20)

    # A Canvas is a drawing surface. Its top-left corner is (0, 0).
    canvas = tk.Canvas(window, width=width, height=height, bg="#073107", highlightthickness=0)
    canvas.pack(padx=100)

    # This Python variable remembers the first corner until the mouse button is released.
    # None means there is no drag in progress.
    drag_start = None

    # These are two opposite corners: (left, top) and (right, bottom).
    # Both dimensions need to be nonzero for the starting rectangle to be easy to see.
    starting_bounds = (center_x - 70, center_y - 45, center_x + 70, center_y + 45)
    region_color = "#ca470f"

    # Tkinter calls the visible state "normal". The return value is the rectangle's item ID.
    region = canvas.create_rectangle(*starting_bounds, outline=region_color, width=2,
                                     state="normal")

    def draw_dot(x, y):
        # A tag groups items. Deleting it removes the old circle and letter together.
        canvas.delete("dot")

        # create_oval() takes the two opposite corners of the box enclosing the circle.
        canvas.create_oval(x - radius, y - radius, x + radius, y + radius,
                           fill="#f5d547", outline="", tags="dot")

        # Canvas text is centered at (x, y) by default. [0] picks the name's first letter.
        name = "Demo"
        canvas.create_text(x, y, text=name[0], fill="#202a35", tags="dot")

    def begin_drag(event):
        # nonlocal lets this callback assign to drag_start from main().
        nonlocal drag_start

        # Save where the mouse went down. Each later event has its own x and y.
        drag_start = (event.x, event.y)

    def preview_drag(event):
        if drag_start is None:
            return

        start_x, start_y = drag_start
        if abs(event.x - start_x) < 4 or abs(event.y - start_y) < 4:
            return

        # coords(item_id, x1, y1, x2, y2) moves the same rectangle as the mouse moves.
        canvas.coords(region, start_x, start_y, event.x, event.y)
        # itemconfigure() changes how one canvas item looks. Here it highlights the drag.
        canvas.itemconfigure(region, outline="#9edbf2")

    def finish_drag(event):
        nonlocal drag_start
        if drag_start is None:
            return

        start_x, start_y = drag_start
        drag_start = None
        # Clamp the release position to the canvas if the pointer leaves it.
        x = min(max(event.x, 0), canvas.winfo_width() - 1)
        y = min(max(event.y, 0), canvas.winfo_height() - 1)

        # A drag needs width and height. A click simply uses the mouse position for the dot.
        if abs(x - start_x) >= 4 and abs(y - start_y) >= 4:
            canvas.coords(region, start_x, start_y, x, y)
            # Average the corners to place the dot at the center of the rectangle.
            x = (start_x + x) / 2
            y = (start_y + y) / 2

        canvas.itemconfigure(region, outline=region_color)
        draw_dot(x, y)
        # config() edits the whole Label widget. itemconfigure() edits one drawing on the canvas.
        status.config(text=f"Dot position: x={x:g}, y={y:g}")

    def reset_dot():
        # The * unpacks the four saved coordinates into four arguments for coords().
        canvas.coords(region, *starting_bounds)
        canvas.itemconfigure(region, outline=region_color)
        draw_dot(center_x, center_y)
        status.config(text="Click to move the dot. Drag to draw a region.")
        reset_button.config(state="normal")

    def schedule_reset():
        status.config(text="Resetting in one second…")
        reset_button.config(state="disabled")
        # after() schedules a function in milliseconds and lets the window keep responding.
        window.after(1000, reset_dot)

    # command= takes a function without parentheses, so the button calls it later.
    reset_button = tk.Button(window, text="Reset in 1 second", command=schedule_reset)
    reset_button.pack(pady=8)

    # bind() connects a mouse event on the canvas to a function that receives that event.
    canvas.bind("<ButtonPress-1>", begin_drag)      # Left mouse button goes down.
    canvas.bind("<B1-Motion>", preview_drag)      # Mouse moves with the left button held.
    canvas.bind("<ButtonRelease-1>", finish_drag)  # Left mouse button comes up.

    draw_dot(center_x, center_y)
    # mainloop() waits for events and runs their callbacks until the window closes.
    window.mainloop()


# Open the window only when this file is run directly or with python -m.
if __name__ == "__main__":
    main()
