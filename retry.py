import functools
import random
from typing import Callable

def retry(func: Callable) -> Callable:
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        ret = func(*args, **kwargs)
        while ret == None:
            ret = func(*args, **kwargs)
        return ret
    return wrapper

@retry
def return_three() -> int:
    '''
    generates a random number, returns if 3
    '''
    ret = random.randint(1, 10)
    if ret == 3:
        return ret
    
def main() -> None:
    print(return_three())

if __name__ =="__main__":
    main()