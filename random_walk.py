import random as rd

class RandomWalk:

    s = 0

    def __init__(self, p_1 = 1, p_2 = -1, p_3 = 0):
        self.p_1 = p_1
        self.p_2 = p_2
        self.p_3 = p_3

    def rand(self):
        y = rd.randrange(0,9)
        #print("y is", y)
        if(y <= 2):
            self.s += self.p_1
        elif(y > 2 and y <= 5):
            self.s += self.p_2
        else:
            self.s += self.p_3
        x = self.s
        return x
    
def loop(rw):
    i = 0
    while i < float(steps) + 1:
        tot = rw.rand()
        #print(rw_1.s)
        i += 1
    return tot

steps = input("How many rounds do we play?: ")
out = input(f"What is it going to be after {steps} steps?: ")
rw_1 = RandomWalk()
rw_2 = RandomWalk(1, 2, -3)
rw_3 = RandomWalk(1, 2, 2)
tot = loop(rw_3)
print(f"Random walk after {steps} steps:", tot)
if float(out) >= tot:
    print("Congratulations, you won!")
else:
    print("Try again next time")
