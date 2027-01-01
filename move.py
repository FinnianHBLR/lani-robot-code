import math
import time
from lerobot.robots.so_follower import SO101Follower, SO101FollowerConfig

config = SO101FollowerConfig(
    port="/dev/ttyACM0",
    id="lani",           # same ID calibrated with
    max_relative_target=10.0,    # limits how far each command can jump
)

# Controllable parts: shoulder_pan.pos, shoulder_lift.pos, elbow_flex.pos, wrist_flex.pos, wrist_roll.pos, gripper.pos
robot = SO101Follower(config)
robot.connect()

try:
    def smoothMovePart(ANGLE, PART):
        # 1.5 steps per degree (the larger the angle is the more steps there should be):
        STEPS = max(1, int(abs(ANGLE) * 1.5))

        # A flat dictionary representing the robot's current sensory state. Its structure should match observation_features.
        # This must be polled again for each movement
        obs = robot.get_observation()
        start = {k: v for k, v in obs.items() if k.endswith(".pos")}
        # Get starting state
        print("start", start)

        #STEPS = 50
        # ANGLE = -15
        for i in range(1, STEPS + 1):
            # Creates a float between 0 and 1 of the current overall progress based on the step
            progress = i / STEPS 
            # At that current progress, make it a portion of Pi which is a radian
            angleRadian = math.pi * progress
            # Fit that radian (Python uses Radians instead of degrees) into a cosine wave
            wave = math.cos(angleRadian)
            # cos(0) = 1 and we want the opposite of that so it starts with 0 instead of 1.
            # So cos(0) = 1
            # cos(180) = -1

            # So 1 - cos(0) = 0
            # 1 - cos(180) = 2 (in this case it would be 1-(-1) = 2)
            flipped = 1 - wave
            
            # Halve it so it goes back to 0 to 1
            s = flipped / 2

            target = dict(start)
            target[PART] += ANGLE * s # Move this fraction of the full 15 degrees from the start position
            robot.send_action(target)
            time.sleep(0.02)

    smoothMovePart(-30, "shoulder_pan.pos")
    smoothMovePart(-15, "shoulder_lift.pos")
    smoothMovePart(-50, "elbow_flex.pos")
    smoothMovePart(-50, "wrist_flex.pos")
    smoothMovePart(-50, "wrist_roll.pos")
    smoothMovePart(50, "gripper.pos")
    smoothMovePart(-50, "gripper.pos")
    
    print("Lifting shoulder")
    smoothMovePart(20, "shoulder_lift.pos")
    print("Lifting elbow")
    smoothMovePart(-50, "elbow_flex.pos")

    smoothMovePart(-20, "shoulder_lift.pos")
    smoothMovePart(50, "elbow_flex.pos")

    time.sleep(0.5)
    smoothMovePart(30, "shoulder_pan.pos")
    smoothMovePart(15, "shoulder_lift.pos")
    smoothMovePart(50, "elbow_flex.pos")
    smoothMovePart(50, "wrist_flex.pos")
    smoothMovePart(50, "wrist_roll.pos")

finally:
    input("Support the arm, then press Enter to release it...")
    robot.disconnect()          # motors go limp here