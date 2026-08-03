# ---------------------------------------------------------------------------- #
#   Module:       main.py                                                      #
#   Description:  The "Single Master Loop" Guarantee                           #
# ---------------------------------------------------------------------------- #

from vex import *

# ============================================================================
# 1. HARDWARE DEFINITIONS (Zero Errors)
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
# 2. THE SINGLE MASTER LOOP
# ============================================================================
# Everything lives in here. No threads. No background tasks. 
# If the joystick works, the buttons HAVE to work.
def master_control_loop():
    while True:
        
        # --- DRIVETRAIN (Joysticks) ---
        forward_backward = Controller1.axis3.position()
        turn = Controller1.axis4.position()

        LeftMotor.spin(FORWARD, forward_backward + turn, PERCENT)
        RightMotor.spin(FORWARD, forward_backward - turn, PERCENT)
        
        
        # --- CONVEYOR & INTAKE (R1 / R2) ---
        if Controller1.buttonR1.pressing():
            ConveyerMotor.spin(FORWARD, 70, PERCENT)
            IntakeMotors.spin(FORWARD, 90, PERCENT)
            
        elif Controller1.buttonR2.pressing():
            IntakeMotors.spin(REVERSE, 90, PERCENT)
            ConveyerMotor.spin(REVERSE, 70, PERCENT)
            
        else:
            ConveyerMotor.stop()
            IntakeMotors.stop()
            
            
        # --- OUTPUT MOTOR (Up / Down) ---
        if Controller1.buttonDown.pressing():
            OutputMotor.spin(FORWARD, 90, PERCENT)
            
        elif Controller1.buttonUp.pressing():
            OutputMotor.spin(REVERSE, 90, PERCENT)
            
        else:
            OutputMotor.stop()
            
            
        # --- CRITICAL PACING ---
        # This 20-millisecond pause prevents the brain from crashing 
        # and lets it read the physical controller signals cleanly.
        wait(20, MSEC)


# ---------------------------------------------------------------------------- #
# Execution Start
# ---------------------------------------------------------------------------- #
# Kick off the one and only loop
master_control_loop()