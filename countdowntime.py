#count down time program 

import time
def countdown (t):
    while t:
        mins,secs=divmod (t,60)
        print(f"{mins}:{secs}")
        time.sleep(1)
        t -=1
    print("happy birthday sir")
countdown(10)             