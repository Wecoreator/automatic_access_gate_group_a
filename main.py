"""
Live execution script for AutomaticAccessGate on Raspberry Pi.
"""
import time
from automatic_access_gate import AutomaticAccessGate
from automatic_access_gate_error import AutomaticAccessGateError


def main():
    print("=== AutomaticAccessGate (Real Hardware Mode) ===")
    print("Press Ctrl+C to stop.\n")

    gate = AutomaticAccessGate()

    try:
        while True:
            try:
                gate.update_gate()
                gate.close_gate_override()
                if gate.gate_open:
                    print(f"Gate status: Open")
                else:
                    print(f"Gate status: Closed")

            except AutomaticAccessGateError as e:
                print(f"[FAULT] {e}")
            time.sleep(0.3)
    except KeyboardInterrupt:
        print("\nShutting down AutomaticAccessGate...")
    finally:
        gate.cleanup()


if __name__ == "__main__":
    main()
