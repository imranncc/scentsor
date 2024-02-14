"""Independent midpoint integration against the coupled display solution."""
from .cascade import simulate


def residual(n, lag):
    if type(n) is not int or n < 2:
        raise ValueError("use at least two subdivisions")
    a,b = lag
    h = 1/n
    x = y = worst = 0.
    targets = [1,1,0,1,0,0,0,0]
    for u, (expected_x, expected_y) in zip(targets, simulate(targets,lag)):
        for _ in range(n):
            mid_x = x + (u-x)*h/(2*a)
            mid_y = y + (x-y)*h/(2*b)
            x += (u-mid_x)*h/a
            y += (mid_x-mid_y)*h/b
        worst = max(worst, abs(x-expected_x),abs(y-expected_y))
    return worst


if __name__ == '__main__':
    for pair in [(1,1),(1,2),(2,1)]:
        print(pair,[round(residual(n,pair),8) for n in (4,8,16,32,64)])
