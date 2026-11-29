import subprocess
import time
from collections import defaultdict
from io import BytesIO
from pathlib import Path

from src.domain.constants import ANIMATRONIC_PATH
from src.domain.schemas import Animatronic
from src.domain.enums import Location, OpportunityIntervals
from src.adapter.fnaf1.animatronic_behaviour import FNAF1Behaviour

# Both animatronics start on the show stage with their own movement rules.
chica = Animatronic(
    id = 2,
    name="CHICA",   
    current_position= Location.CAM_1A,
    opportunity_interval= OpportunityIntervals.CHICA.value,
    timer = 0.0,
    stall_timer= 0.0,
    ai_level= 20,
    stage=0,
    allowed_paths= ANIMATRONIC_PATH.get("CHICA")
)
bonnie = Animatronic(
    id = 2,
    name="BONNIE",   
    current_position= Location.CAM_1A,
    opportunity_interval= OpportunityIntervals.BONNIE.value,
    timer = 0.0,
    stall_timer= 0.0,
    ai_level= 20,
    stage=0,
    allowed_paths= ANIMATRONIC_PATH.get("BONNIE")
)

oval_size = 12

def draw_positions(canvas, placements, actors, icons, width, height):
    # Remove the previous markers by tag, leaving the background image in place.
    canvas.delete("animatronics")

    # Group actors by the enum name used in YAML, such as CAM_1A.
    occupants = defaultdict(list)
    for animatronic, color in actors:
        occupants[animatronic.current_position.name].append((animatronic, color))

    for location, group in occupants.items():
        if location not in placements:
            # Skip rooms that have no calibrated point yet.
            continue

        # Convert fractions of the image size to pixel coordinates.
        relative_x, relative_y = placements[location]["point"]
        y = relative_y * height
        gap = 6
        # Use each icon's actual width so different-sized markers can sit side by side.
        group_icons = [icons.get(animatronic.name) for animatronic, _ in group]
        widths = [icon.width() if icon is not None else 2 * oval_size for icon in group_icons]
        total_width = sum(widths) + gap * (len(group) - 1)
        left = relative_x * width - total_width / 2

        for (animatronic, color), icon, marker_width in zip(group, group_icons, widths):
            x = left + marker_width / 2
            left += marker_width + gap
            if icon is not None:
                canvas.create_image(x, y, image=icon, anchor="center", tags="animatronics")
                continue

            # The fallback dot extends oval_size pixels around its center.
            canvas.create_oval(x - oval_size, y - oval_size, x + oval_size, y + oval_size, fill=color,
                               outline="#191919", tags="animatronics")
            # Draw the first letter of the actor's name over the dot: C for CHICA, B for BONNIE.
            canvas.create_text(x, y, text=animatronic.name[0], fill="#FFFFFF",
                               tags="animatronics")


def load_animatronic_settings(root):
    import yaml

    config_path = root / "config/config.yaml"
    if not config_path.exists():
        return {}
    config = yaml.safe_load(config_path.read_text(encoding="utf-8")) or {}
    return config.get("animatronics", {})


def load_icons(root, actor_names, settings):
    from PIL import Image, ImageOps, ImageTk

    icons = {}
    for name in actor_names:
        marker = settings.get(name, {})
        path = marker.get("icon")
        if not path:
            continue

        size = marker.get("icon_size", 32)
        if type(size) is not int or size <= 0:
            raise ValueError(f"{name}: icon_size must be a positive integer.")
        try:
            with Image.open(root / path) as source:
                # Keep transparent pixels and fit the image inside a square without stretching.
                image = ImageOps.contain(source.convert("RGBA"), (size, size))
        except OSError as error:
            print(f"[Map] {name}: could not load icon {path!r}. Using a dot. ({error})")
            continue
        icons[name] = ImageTk.PhotoImage(image)
    return icons


def read_jumpscare_frames(path, width, height):
    from PIL import Image, ImageOps, ImageSequence

    source = path
    if path.suffix.lower() in {".mp4", ".webm", ".mov", ".mkv", ".avi", ".m4v"}:
        # Tkinter displays images. FFmpeg turns a video clip into a silent frame sequence.
        result = subprocess.run(
            ["ffmpeg", "-nostdin", "-v", "error", "-i", str(path),
             "-vf", f"fps=20,scale={width}:{height}:force_original_aspect_ratio=decrease",
             "-an", "-f", "gif", "pipe:1"],
            capture_output=True, check=True, timeout=15,
        )
        source = BytesIO(result.stdout)

    with Image.open(source) as image:
        for frame in ImageSequence.Iterator(image):
            delay = frame.info.get("duration") or 100
            picture = ImageOps.contain(frame.convert("RGBA"), (width, height))
            yield picture, delay


def main():
    import tkinter as tk
    import yaml
    from PIL import Image, ImageTk

    # Resolve the project root from this file, then load the image path and room points.
    root = Path(__file__).resolve().parents[1]
    config = yaml.safe_load((root / "config/map.yaml").read_text(encoding="utf-8"))
    placements = config["locations"]
    with Image.open(root / config["image"]) as source:
        image = source.convert("RGB")
    # Fit the image within 1000 by 1000 pixels while preserving its proportions.
    image.thumbnail((1000, 1000))
    width, height = image.size

    # Tk() creates the window, Canvas is the drawing surface, and pack() places it in the window.
    window = tk.Tk()
    window.title("Animatronic movement")
    canvas = tk.Canvas(window, width=width, height=height, highlightthickness=0)
    canvas.pack()
    # Convert the Pillow image for Tkinter and keep a reference while the window is open.
    photo = ImageTk.PhotoImage(image)
    # Anchor the image by its top-left corner at canvas position (0, 0).
    canvas.create_image(0, 0, image=photo, anchor="nw")
    # The label below the map shows the current rooms and announces a jumpscare.
    status = tk.Label(window, padx=10, pady=8, wraplength=width)
    status.pack()

    # Pair each animatronic with the color of its dot.
    actors = [(chica, "#f5d547"), (bonnie, "#4723c9")]
    settings = load_animatronic_settings(root)
    # Keep the Tkinter image objects alive and reuse them on every redraw.
    icons = load_icons(root, [animatronic.name for animatronic, _ in actors], settings)
    behaviours = [FNAF1Behaviour(animatronic) for animatronic, _ in actors]
    start = time.monotonic()

    def play_jumpscare(attacker):
        elapsed = time.monotonic() - start
        print(f"Ended in {elapsed:.2f}s")
        status.config(text=f"{attacker.name} jumpscare after {elapsed:.1f}s")
        path = settings.get(attacker.name, {}).get("jumpscare_animation")
        if not path:
            return

        frames = read_jumpscare_frames(root / path, width, height)
        try:
            first_frame = next(frames)
        except (OSError, ValueError, StopIteration, subprocess.SubprocessError) as error:
            status.config(text=f"{attacker.name} jumpscare. Could not open {path}.")
            print(f"[Jumpscare] {type(error).__name__}: {error}")
            return

        # Swap the map and status label for one image item that we can update in place.
        status.pack_forget()
        canvas.delete("all")
        canvas.config(background="black")
        image_item = canvas.create_image(width / 2, height / 2, anchor="center")

        def show_frame(frame):
            # Keep the current Tkinter image alive, even after the last callback ends.
            nonlocal photo
            picture, delay = frame
            photo = ImageTk.PhotoImage(picture)
            canvas.itemconfigure(image_item, image=photo)
            window.after(delay, show_next_frame)

        def show_next_frame():
            # next() reads one frame at a time. A still image has only one frame.
            frame = next(frames, None)
            if frame is not None:
                show_frame(frame)

        show_frame(first_frame)

    def tick():
        # A tick is one pass through the game logic. Each behavior checks its own timer.
        for behaviour in behaviours:
            if behaviour.update():
                play_jumpscare(behaviour.animatronic)
                return  # End this tick without scheduling another movement update.

        # Draw from the current room after movement, then build the status text.
        draw_positions(canvas, placements, actors, icons, width, height)
        positions = "  |  ".join(
            f"{a.name}: {a.current_position.value}"
            + (" (no map point)" if a.current_position.name not in placements else "")
            for a, _ in actors
        )
        status.config(text=positions)
        # Pass the function to Tkinter so it can call it later, after handling window events.
        window.after(50, tick)

    # Draw the first frame, then let Tkinter handle events and scheduled callbacks.
    tick()
    window.mainloop()


# Open the window when this file runs as a script or module.
if __name__ == "__main__":
    main()
