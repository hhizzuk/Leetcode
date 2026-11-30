
class Ball:
    def __init__(self, color):
        self.color = color


def is_green_ball(balls: list[Ball], start: int, end: int) -> bool:
    """
    Returns True if a green ball exists in [start, end).
    Start is inclusive; end is exclusive.
    """
    for i in range(start, end):
        if balls[i].color == "green":
            return True

    return False


def find_green_ball(balls: list[Ball]) -> Ball:
    l = 0
    r = len(balls) - 1

    while l <= r:
        mid = (l + r) // 2

        if is_green_ball(balls, mid, mid + 1):
            return balls[mid]

        if is_green_ball(balls, mid + 1, r + 1):
            l = mid + 1

        else:
            r = mid - 1
    
    
    return Ball("")

def revised_find_green_ball(balls: list[Ball]) -> Ball:
    l = 0
    r = len(balls) - 1

    while l < r:
        mid = (l + r) // 2

        if is_green_ball(balls, mid + 1, r + 1):
            l = mid + 1

        else:
            r = mid - 1
    
    
    return balls[l]
    return balls[r]



# Example
balls = [
    Ball("blue"),
    Ball("blue"),
    Ball("blue"),
    Ball("green"),
    Ball("red"),
    Ball("red"),
    Ball("red")
]

result = find_green_ball(balls)

print(result.color if result else "Not found")
