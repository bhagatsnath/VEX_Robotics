# ---------------------------------------------------------------------------- #
# Module: main.py #
# ---------------------------------------------------------------------------- #

from vex import *

# ============================================================================
# 1. HARDWARE DEFINITIONS
# *** CHECK THESE PORTS MATCH YOUR PHYSICAL WIRING ***
# ============================================================================
brain = Brain()
Controller1 = Controller(PRIMARY)

# Drivetrain
LeftMotor = Motor(Ports.PORT1, GearSetting.RATIO_18_1, False)
RightMotor = Motor(Ports.PORT10, GearSetting.RATIO_18_1, True)

# Subsystems — update port numbers to match your actual wiring
CONVEYOR_PORT = Ports.PORT2
INTAKE_PORT = Ports.PORT3
OUTPUT_PORT = Ports.PORT4

ConveyerMotor = Motor(CONVEYOR_PORT, GearSetting.RATIO_18_1, False)
IntakeMotors = Motor(INTAKE_PORT, GearSetting.RATIO_18_1, False)
OutputMotor = Motor(OUTPUT_PORT, GearSetting.RATIO_18_1, False)


# ============================================================================
# 2. DEADBAND HELPER
# ============================================================================
def deadband(value, threshold=5):
    if abs(value) < threshold:
        return 0
    return value


# ============================================================================
# 3. BRAIN SCREEN DEBUG — shows live button/motor state
# Watch this while pressing buttons to confirm the brain sees your input.
# ============================================================================
def update_screen(conveyor_state, intake_state, output_state):
    brain.screen.clear_screen()
    brain.screen.set_cursor(1, 1)
    brain.screen.print("Conveyor: " + conveyor_state)
    brain.screen.set_cursor(2, 1)
    brain.screen.print("Intake: " + intake_state)
    brain.screen.set_cursor(3, 1)
    brain.screen.print("Output: " + output_state)
    brain.screen.set_cursor(4, 1)
    brain.screen.print("R1:" + str(Controller1.buttonR1.pressing()) +
                       " R2:" + str(Controller1.buttonR2.pressing()) +
                       " U:" + str(Controller1.buttonUp.pressing()) +
                       " D:" + str(Controller1.buttonDown.pressing()))


# ============================================================================
# 4. THE SINGLE MASTER LOOP
# ============================================================================
def master_control_loop():
    while True:

        # --- DRIVETRAIN (Joysticks) ---
        forward_backward = deadband(Controller1.axis3.position())
        turn = deadband(Controller1.axis4.position())

        left_speed = forward_backward + turn
        right_speed = forward_backward - turn

        if left_speed == 0 and right_speed == 0:
            LeftMotor.stop(BRAKE)
            RightMotor.stop(BRAKE)
        else:
            LeftMotor.spin(FORWARD, left_speed, PERCENT)
            RightMotor.spin(FORWARD, right_speed, PERCENT)


        # --- CONVEYOR & INTAKE (R1 / R2) ---
        if Controller1.buttonR1.pressing():
            ConveyerMotor.spin(FORWARD, 70, PERCENT)
            IntakeMotors.spin(FORWARD, 90, PERCENT)
            conveyor_state = "FWD"
            intake_state = "FWD"

        elif Controller1.buttonR2.pressing():
            ConveyerMotor.spin(REVERSE, 70, PERCENT)
            IntakeMotors.spin(REVERSE, 90, PERCENT)
            conveyor_state = "REV"
            intake_state = "REV"

        else:
            ConveyerMotor.stop(BRAKE)
            IntakeMotors.stop(BRAKE)
            conveyor_state = "OFF"
            intake_state = "OFF"


        # --- OUTPUT MOTOR (Up / Down) ---
        if Controller1.buttonDown.pressing():
            OutputMotor.spin(FORWARD, 90, PERCENT)
            output_state = "FWD"

        elif Controller1.buttonUp.pressing():
            OutputMotor.spin(REVERSE, 90, PERCENT)
            output_state = "REV"

        else:
            OutputMotor.stop(BRAKE)
            output_state = "OFF"


        # --- UPDATE SCREEN ---
        update_screen(conveyor_state, intake_state, output_state)


        # --- PACING ---
        wait(20, MSEC)


# ---------------------------------------------------------------------------- #
# Execution Start
# ---------------------------------------------------------------------------- #
master_control_loop()