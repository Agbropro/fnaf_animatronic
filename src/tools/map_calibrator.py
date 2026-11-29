"""Assign map points and rectangular regions to Location enum members."""

import tkinter as tk
from pathlib import Path
from tkinter import messagebox, ttk

import yaml
from PIL import Image, ImageTk

from src.domain.enums import Location

ROOT = Path(__file__).resolve().parents[2]
IMAGE_PATH = ROOT / "data/fnaf1/Five_Nights_at_Freddy's_map-Background.png"
CONFIG_PATH = ROOT / "config/map.yaml"
LABELS = {f"{location.name} — {location.value}": location.name for location in Location}


def make_placement(start, end, *, region):
    """Turn normalized canvas coordinates into a dot and optional region."""
    if not region:
        return {"point": list(end)}

    left, right = sorted((start[0], end[0]))
    top, bottom = sorted((start[1], end[1]))
    return {
        "point": [(left + right) / 2, (top + bottom) / 2],
        "region": [left, top, right, bottom],
    }


def load_placements(path):
    if not path.exists():
        return {}
    config = yaml.safe_load(path.read_text(encoding="utf-8")) or {}
    if config.get("image") != IMAGE_PATH.relative_to(ROOT).as_posix():
        raise ValueError("config/map.yaml belongs to a different image.")
    return config["locations"]


def save_placements(path, placements):
    config = {"image": IMAGE_PATH.relative_to(ROOT).as_posix(), "locations": placements}
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(yaml.safe_dump(config, sort_keys=False), encoding="utf-8")


class MapCalibrator:
    def __init__(self, window):
        self.window = window
        self.window.title("Camera map calibrator")
        self.window.geometry("850x780")
        self.window.minsize(540, 360)
        with Image.open(IMAGE_PATH) as image:
            self.image = image.convert("RGB")
        self.placements = load_placements(CONFIG_PATH)
        self.start = None
        self.preview = None
        self.photo = None
        self.dirty = False
        self.bounds = (0, 0, 1, 1)

        toolbar = ttk.Frame(window, padding=8)
        toolbar.pack(fill="x")
        ttk.Label(toolbar, text="Location").pack(side="left", padx=(0, 6))
        self.selection = tk.StringVar(value=next(iter(LABELS)))
        selector = ttk.Combobox(toolbar, values=list(LABELS), textvariable=self.selection,
                                state="readonly", width=28)
        selector.pack(side="left")
        selector.bind("<<ComboboxSelected>>", lambda event: self.draw_markers())
        ttk.Button(toolbar, text="Clear selected", command=self.clear).pack(side="left", padx=8)
        ttk.Button(toolbar, text="Save map", command=self.save).pack(side="left")

        self.status = tk.StringVar(value="Click to place a dot or drag to outline a region.")
        ttk.Label(window, textvariable=self.status, padding=8).pack(side="bottom", fill="x")
        self.canvas = tk.Canvas(window, background="#171717", highlightthickness=0)
        self.canvas.pack(fill="both", expand=True)
        self.canvas.bind("<Configure>", self.fit_image)
        self.canvas.bind("<ButtonPress-1>", self.begin)
        self.canvas.bind("<B1-Motion>", self.drag)
        self.canvas.bind("<ButtonRelease-1>", self.finish)
        self.window.protocol("WM_DELETE_WINDOW", self.close)

    @property
    def location(self):
        return LABELS[self.selection.get()]

    def fit_image(self, event):
        self.start = None
        self.preview = None
        scale = min(event.width / self.image.width, event.height / self.image.height)
        width = max(1, round(self.image.width * scale))
        height = max(1, round(self.image.height * scale))
        x, y = (event.width - width) // 2, (event.height - height) // 2
        self.bounds = x, y, width, height
        resized = self.image.resize((width, height), Image.Resampling.LANCZOS)
        self.photo = ImageTk.PhotoImage(resized)
        self.canvas.delete("all")
        self.canvas.create_image(x, y, image=self.photo, anchor="nw")
        self.draw_markers()

    def to_relative(self, x, y):
        left, top, width, height = self.bounds
        return (x - left) / width, (y - top) / height

    def to_canvas(self, x, y):
        left, top, width, height = self.bounds
        return left + x * width, top + y * height

    def begin(self, event):
        x, y = self.to_relative(event.x, event.y)
        if 0 <= x <= 1 and 0 <= y <= 1:
            self.start = (x, y)

    def drag(self, event):
        if self.start is None:
            return
        end = self.clamped_position(event)
        bounds = (*self.to_canvas(*self.start), *self.to_canvas(*end))
        if self.preview is None:
            self.preview = self.canvas.create_rectangle(*bounds, outline="#65e5ff", dash=(4, 2))
        else:
            self.canvas.coords(self.preview, *bounds)

    def clamped_position(self, event):
        x, y = self.to_relative(event.x, event.y)
        return max(0, min(1, x)), max(0, min(1, y))

    def finish(self, event):
        if self.start is None:
            return
        end = self.clamped_position(event)
        x1, y1 = self.to_canvas(*self.start)
        x2, y2 = self.to_canvas(*end)
        region = abs(x2 - x1) >= 4 and abs(y2 - y1) >= 4
        self.placements[self.location] = make_placement(self.start, end, region=region)
        self.start = None
        if self.preview is not None:
            self.canvas.delete(self.preview)
            self.preview = None
        self.dirty = True
        self.status.set(f"Placed {self.location}. Save map to keep your changes.")
        self.draw_markers()

    def draw_markers(self):
        self.canvas.delete("marker")
        for name, placement in self.placements.items():
            color = "#65e5ff" if name == self.location else "#ffcf66"
            if "region" in placement:
                x1, y1, x2, y2 = placement["region"]
                self.canvas.create_rectangle(*self.to_canvas(x1, y1), *self.to_canvas(x2, y2),
                                             outline=color, width=2, tags="marker")
            x, y = self.to_canvas(*placement["point"])
            self.canvas.create_oval(x - 4, y - 4, x + 4, y + 4, fill=color, tags="marker")
            self.canvas.create_text(x + 7, y, text=name, anchor="w", fill=color, tags="marker")

    def clear(self):
        if self.placements.pop(self.location, None) is not None:
            self.dirty = True
            self.status.set(f"Cleared {self.location}. Save map to keep your changes.")
            self.draw_markers()

    def save(self):
        try:
            save_placements(CONFIG_PATH, self.placements)
        except OSError as error:
            messagebox.showerror("Could not save map", str(error), parent=self.window)
            return False
        self.dirty = False
        self.status.set(f"Saved {len(self.placements)} locations to config/map.yaml.")
        return True

    def close(self):
        if self.dirty:
            save = messagebox.askyesnocancel(
                "Unsaved map", "Save your changes before closing?", parent=self.window
            )
            if save is None or (save and not self.save()):
                return
        self.window.destroy()


def main():
    window = tk.Tk()
    try:
        MapCalibrator(window)
    except (OSError, ValueError, KeyError, AttributeError, yaml.YAMLError) as error:
        messagebox.showerror("Could not open map", str(error), parent=window)
        window.destroy()
        return
    window.mainloop()


if __name__ == "__main__":
    main()
