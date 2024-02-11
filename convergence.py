"""Independent explicit Euler check on a grid aligned with command edges."""
from stimulus import Pulse
from response import level


def error(steps):
    if type(steps) is not int or steps < 1:
        raise ValueError("use a positive integer subdivision")
    p = Pulse(2, 4)
    value = 15
    largest = 0
    for i in range(10 * steps):
        target = 85 if 2 * steps <= i < 6 * steps else 15
        value += (target - value) / steps
        largest = max(largest, abs(value - level(p, (i + 1) / steps, 1)))
    return largest


if __name__ == "__main__":
    print("steps_per_unit,max_score_error")
    for n in (1, 2, 4, 8, 16, 32, 64, 128):
        print(f"{n},{error(n):.6f}")
