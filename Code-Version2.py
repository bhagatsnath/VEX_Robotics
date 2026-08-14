# ---------------------------------------------------------------------------- #
# Module: main.py #
# Description: The "Single Master Loop" Guarantee #
# ---------------------------------------------------------------------------- #

from vex import *

# ============================================================================
# 1. HARDWARE DEFINITIONS
# ============================================================================
brain = Brain()
Controller1 = Controller(PRIMARY)

# Drivetrain
LeftMotor = Motor(Ports.PORT1, GearSetting.RATIO_18_1, False)
RightMotor = Motor(Ports.PORT10, GearSetting.RATIO_18_1, True)

# Subsystems
ConveyerMotor = Motor(Ports.PORT2, GearSetting.RATIO_18_1, False)
IntakeMotors = Motor(Ports.PORT3, GearSetting.RATIO_18_1, False)
OutputMotor = Motor(Ports.PORT4, GearSetting.RATIO_18_1, False)


# ============================================================================
# 2. DEADBAND HELPER
# ============================================================================
# Returns 0 if the joystick value is within the dead zone (noise at rest).
# Without this, a resting joystick value of e.g. 2 keeps motors "spinning"
# and can cause the brain to skip or lag button reads.
def deadband(value, threshold=5):
    if abs(value) < threshold:
        return 0
    return value


# ============================================================================
# 3. THE SINGLE MASTER LOOP
# ============================================================================
def master_control_loop():
    while True:

        # --- DRIVETRAIN (Joysticks) ---
        forward_backward = deadband(Controller1.axis3.position())
        turn = deadband(Controller1.axis4.position())

        left_speed = forward_backward + turn
        right_speed = forward_backward - turn

        if left_speed == 0 and right_speed == 0:
            # Actively stop to avoid coast drift when both axes are in deadband
            LeftMotor.stop(BRAKE)
            RightMotor.stop(BRAKE)
        else:
            LeftMotor.spin(FORWARD, left_speed, PERCENT)
            RightMotor.spin(FORWARD, right_speed, PERCENT)


        # --- CONVEYOR & INTAKE (R1 / R2) ---
        if Controller1.buttonR1.pressing():
            ConveyerMotor.spin(FORWARD, 70, PERCENT)
            IntakeMotors.spin(FORWARD, 90, PERCENT)

        elif Controller1.buttonR2.pressing():
            IntakeMotors.spin(REVERSE, 90, PERCENT)
            ConveyerMotor.spin(REVERSE, 70, PERCENT)

        else:
            ConveyerMotor.stop(BRAKE)
            IntakeMotors.stop(BRAKE)


        # --- OUTPUT MOTOR (Up / Down) ---
        if Controller1.buttonDown.pressing():
            OutputMotor.spin(FORWARD, 90, PERCENT)

        elif Controller1.buttonUp.pressing():
            OutputMotor.spin(REVERSE, 90, PERCENT)

        else:
            OutputMotor.stop(BRAKE)


        # --- PACING ---
        wait(20, MSEC)


# ---------------------------------------------------------------------------- #
# Execution Start
# ---------------------------------------------------------------------------- #
master_control_loop()