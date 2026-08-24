import constants
import math
import random

def throw(velocity, angle):
    angle_rad = math.radians(angle)
    return ((velocity ** 2) * math.sin(2*angle_rad)) / constants.g

def isTargetHit(velocity, angle):
    distanceHit = throw(velocity, angle)
    error = constants.d - distanceHit
    return error

def learn(num_attempts):
    best_angle = random.uniform(10, 80)
    best_velocity = random.uniform(5, 40)
    best_error = isTargetHit(best_velocity, best_angle)

    for attempt in range(1, num_attempts + 1):
        new_angle = best_angle + random.uniform(-5, 5)
        new_velocity = best_velocity + random.uniform(-2, 2)

        new_error = isTargetHit(new_velocity, new_angle)

        if abs(new_error) < abs(best_error):
            best_angle = new_angle
            best_velocity = new_velocity
            best_error = new_error

        if abs(best_error) < 0.01:
            print(f"Converged at attempt {attempt}: angle={best_angle:.2f}, velocity={best_velocity:.2f}, error={best_error:.4f}")
            break
    else:
        print(f"Did not converge in {num_attempts} attempts. Best: angle={best_angle:.2f}, velocity={best_velocity:.2f}, error={best_error:.4f}")

    return best_angle, best_velocity, best_error

learn(1000000)