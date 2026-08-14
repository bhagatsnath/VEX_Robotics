# ---------------------------------------------------------------------------- #
# Module: main.py #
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

# Subsystems — corrected to match physical wiring shown in Devices screen
ConveyerMotor = Motor(Ports.PORT8, GearSetting.RATIO_18_1, False)
IntakeMotor_A = Motor(Ports.PORT7, GearSetting.RATIO_18_1, False)
IntakeMotor_B = Motor(Ports.PORT6, GearSetting.RATIO_18_1, True) # reversed so both spin same direction
OutputMotor = Motor(Ports.PORT19, GearSetting.RATIO_18_1, False)


# ============================================================================
# 2. DEADBAND HELPER
# ============================================================================
def deadband(value, threshold=5):
    if abs(value) < threshold:
        return 0
    return value


# ============================================================================
# 3. BRAIN SCREEN DEBUG
            IntakeMotor_A.spin(FORWARD, 90, PERCENT)
            IntakeMotor_B.spin(FORWARD, 90, PERCENT)
            conveyor_state = "FWD"
            intake_state = "FWD"

        elif Controller1.buttonR2.pressing():
            ConveyerMotor.spin(REVERSE, 70, PERCENT)
            IntakeMotor_A.spin(REVERSE, 90, PERCENT)
            IntakeMotor_B.spin(REVERSE, 90, PERCENT)
            conveyor_state = "REV"
            intake_state = "REV"

        else:
            ConveyerMotor.stop(BRAKE)
            IntakeMotor_A.stop(BRAKE)
            IntakeMotor_B.stop(BRAKE)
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