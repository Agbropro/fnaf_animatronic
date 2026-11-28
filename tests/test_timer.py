import random
import time

timer = 3.0
ai_level = 10


def movement_opportunity():
    dice_roll = random.randint(1, 20)
    print(f"[Dice] Rolled {dice_roll}, AI level is {ai_level}")
    return dice_roll <= ai_level


def movement_loop():
    while True:
        start = time.monotonic()
        time_loop = True
        print("[Timer] Started")

        while time_loop:
            elapsed = time.monotonic() - start
            if elapsed >= timer:
                print("[Timer] Ended")
                can_move = movement_opportunity()
                if can_move:
                    print("[Movement] Move!")
                else:
                    print("[Movement] Stay in place")
                time_loop = False
            else:
                print(f"[Timer] {elapsed:.1f} seconds elapsed")
                time.sleep(0.5)


if __name__ == "__main__":
    movement_loop()
