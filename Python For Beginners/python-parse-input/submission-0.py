from typing import List

def read_integers() -> List[int]:
    x = input().split(",")
    y = []
    for i in x:
        y.append(int(i))
    return y

# do not modify the code below
print(read_integers())
print(read_integers())
print(read_integers())
