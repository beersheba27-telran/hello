from random import randint
N_POINTS = 100_000_000_000
MIN_BREAKING_POINT = 1
MAX_BREAKING_POINT = N_POINTS
__breaking_point = randint(MIN_BREAKING_POINT, MAX_BREAKING_POINT)
def access_point(point: int)->None:
    if point >= __breaking_point:
        raise ValueError("point is out of access")
def get_breaking_point()->int:
    """
    returns breaking point value only using the above access_point function
    """
    left = MIN_BREAKING_POINT
    right = MAX_BREAKING_POINT
    result = 1
    while left <= right:
        middle = (left + right)//2
        try:
            access_point(middle)
        except Exception:
            right = middle - 1
            result = middle
        else:
            left = middle + 1         
    return result
