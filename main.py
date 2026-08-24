import constants
import math

velocity = 82.5
angle = 20

def throw(velocity, angle):
    angle_rad = math.radians(angle)
    return ((velocity ** 2) * math.sin(2*angle_rad)) / constants.g

def isTargetHit():
    distanceHit = throw(velocity, angle)
    if(abs(constants.d - distanceHit) <= 5):
        print("target hit!")

    elif (constants.d > distanceHit):
        print(f"You undershot the target by {constants.d - distanceHit:.2f} meters.")
    elif (constants.d < distanceHit):
        print(f"You overshot the target by {distanceHit - constants.d:.2f} meters.")
isTargetHit()
