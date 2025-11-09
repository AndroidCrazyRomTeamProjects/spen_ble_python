
from .powerpoint_control import PowerPointController
from .spen_uuids import SpenUUID
import time

class CrownHandler:
    def __init__(self, enable_powerpoint: bool = False):
        self.ppt = PowerPointController() if enable_powerpoint else None
        self.last_click_time = 0

    def decode(self, char_uuid: str, data: bytes) -> str:
    # Normalize UUID (Bleak sometimes adds " (handle: xx)")
        u = (char_uuid or "").lower().split()[0]

        if u == SpenUUID.BUTTON_EVENT:
            return self._decode_button(data)
        if u == SpenUUID.BATTERY_LEVEL:
            return self._decode_battery(data)
        if u == SpenUUID.CHARGE_STATUS:
            return self._decode_charge(data)
        return f"Unknown({char_uuid}): {data.hex()}"

    def _decode_button(self, data: bytes) -> str:
        if not data:
            return "Button: <empty>"
        code = data[0]

        current_time = time.time() * 1000  # ms
        if code == 1:  # single press
            if current_time - self.last_click_time < 400:
                action = "DOUBLE_CLICKED"
                self.last_click_time = 0  # reset after double
                if self.ppt:
                    print("[PPT] Previous Slide (Double Click) ←")
                    self.ppt.previous()
            else:
                action = "SINGLE_CLICKED"
                if self.ppt:
                    print("[PPT] Next Slide (Single Click) →")
                    self.ppt.next()
                self.last_click_time = current_time

        elif code == 2:  # long press
            action = "LONG_CLICK"
        else:
            action = f"UNKNOWN({code})"

        return f"Button: {action}"


    def _decode_battery(self, data: bytes) -> str:
        if not data:
            return "Battery: <empty>"
        if len(data) >= 2:
            pct = int.from_bytes(data[:2], "little")
        else:
            pct = data[0]
            pct = max(0, min(100, pct))
        return f"Battery: {pct}%"

    def _decode_charge(self, data: bytes) -> str:
        if not data:
            return "Charge: <empty>"
        st = data[0] & 0xFF
        if st == 0:
            charge_state = "DISCHARGING"
        elif st == 1:
            charge_state = "CHARGING"
        else:
            print(f"[ERROR] Unexpected charge state: {st}")
            charge_state = "UNKNOWN"

            # store current charge state similar to mChargeState in the Java code
            self.charge_state = charge_state
            print(f"Charge: {self.charge_state}")
