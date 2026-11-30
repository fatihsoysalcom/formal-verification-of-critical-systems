import sys

# This is a simplified demonstration of formal verification principles
# applied to a hypothetical safety-critical system. In real-world scenarios,
# specialized tools and languages (like Coq, Isabelle, TLA+) are used.

class VehicleState:
    def __init__(self, speed, brake_applied, emergency_mode):
        self.speed = speed
        self.brake_applied = brake_applied
        self.emergency_mode = emergency_mode

def is_safe(state: VehicleState) -> bool:
    """
    Defines the safety invariant for our hypothetical vehicle system.
    This function represents a machine-checkable condition.
    """
    # Safety condition: If emergency mode is active, speed must be zero.
    if state.emergency_mode and state.speed > 0:
        return False
    # Safety condition: If brakes are applied, speed must be zero or decreasing.
    # (Simplified: assuming brake_applied implies speed should be 0 for safety)
    if state.brake_applied and state.speed > 0:
        return False
    return True

def simulate_system(initial_state: VehicleState, actions: list) -> VehicleState:
    """
    Simulates the system's state transitions based on actions.
    In a real system, this would be a formal model.
    """
    current_state = initial_state
    print(f"Initial State: Speed={current_state.speed}, Brake={current_state.brake_applied}, Emergency={current_state.emergency_mode}")

    for action in actions:
        print(f"Applying Action: {action}")
        # Apply state transitions based on actions
        if action == "apply_brake":
            current_state.brake_applied = True
            # In a real model, speed would decrease here.
            # For simplicity, we'll assume it instantly goes to 0 if brakes are applied.
            if current_state.speed > 0:
                current_state.speed = 0
        elif action == "release_brake":
            current_state.brake_applied = False
        elif action == "engage_emergency":
            current_state.emergency_mode = True
            # In a real model, this would trigger braking and speed reduction.
            if current_state.speed > 0:
                current_state.speed = 0 # Emergency stop
        elif action == "disengage_emergency":
            current_state.emergency_mode = False
        elif action == "accelerate":
            if not current_state.brake_applied and not current_state.emergency_mode:
                current_state.speed = min(current_state.speed + 10, 100) # Cap speed
        elif action == "decelerate":
            current_state.speed = max(current_state.speed - 10, 0)

        # Machine-checked proof: Verify safety invariant after each transition
        if not is_safe(current_state):
            print(f"!!! SAFETY VIOLATION DETECTED !!!")
            print(f"  State: Speed={current_state.speed}, Brake={current_state.brake_applied}, Emergency={current_state.emergency_mode}")
            sys.exit(1) # Exit if safety is compromised
        else:
            print(f"  State OK: Speed={current_state.speed}, Brake={current_state.brake_applied}, Emergency={current_state.emergency_mode}")

    print("\nSimulation finished. All states verified as safe.")
    return current_state

if __name__ == "__main__":
    # Scenario 1: Normal operation, safe
    print("--- Scenario 1: Normal Operation ---")
    initial_state_1 = VehicleState(speed=0, brake_applied=False, emergency_mode=False)
    actions_1 = ["accelerate", "accelerate", "decelerate", "apply_brake", "release_brake"]
    simulate_system(initial_state_1, actions_1)

    print("\n---\n")

    # Scenario 2: Attempt to accelerate in emergency mode (should fail)
    print("--- Scenario 2: Emergency Mode Violation Attempt ---")
    initial_state_2 = VehicleState(speed=0, brake_applied=False, emergency_mode=True)
    actions_2 = ["accelerate"] # This action should be prevented by the safety invariant
    simulate_system(initial_state_2, actions_2)

    # Note: The current simulation logic for 'accelerate' in Scenario 2
    # will actually set speed to 0 due to the invariant check *after* the action.
    # A more robust formal model would prevent the action itself if it leads to an unsafe state.
    # The key takeaway is the *verification* of the invariant.
