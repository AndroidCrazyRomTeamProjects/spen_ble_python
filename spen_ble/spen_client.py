
import asyncio
from bleak import BleakClient, BleakScanner, BleakError
from .spen_uuids import SpenUUID
from .crown_handler import CrownHandler

class SpenClient:
    def __init__(self, enable_powerpoint: bool = False):
        self.client = None
        self.handler = CrownHandler(enable_powerpoint=enable_powerpoint)

    async def scan(
        self,
        include_oemdata: bool = False,
        include_type_uuid: bool = False,
    ):
        print("Scanning for BLE devices... (put S Pen inside the phone or press the S Pen button)")
        devices = await BleakScanner.discover(return_adv=True)
        for addr, (device, adv) in devices.items():
            name = device.name or "Unknown"
            if name.startswith("APEN") or name.startswith("SPEN"):
                tag = "🖋️ S PEN BLE DEVICE |"
            else:
                tag = ""
            output = f"{tag} {name} | {device.address}"
            if include_type_uuid:
                type_uuids = ", ".join(sorted(adv.service_uuids or ()))
                output += f" | type_uuid={type_uuids or 'none'}"
            if include_oemdata:
                manufacturer_data = ", ".join(
                    f"0x{company_id:04X}={payload.hex(' ')}"
                    for company_id, payload in sorted(adv.manufacturer_data.items())
                )
                output += f" | manufacturer_data={manufacturer_data or 'none'}"
            print(output)

    async def connect(self, address: str, enable_remote: bool = True):
        self.client = BleakClient(address)
        await self.client.connect()
        print("Connected to S Pen")
        if enable_remote:
            try:
                await self.client.write_gatt_char(str(SpenUUID.MODE), b"\x01", response=True)
                print("✅ Remote mode enabled! Press the S Pen button now.")
            except Exception as e:
                print("(Optional) Enable remote mode failed:", e)

    async def start_notifications(self):
        if not self.client:
            raise RuntimeError("Not connected")
        notify_list = []
        for name in ("BUTTON_EVENT","BATTERY_LEVEL","CHARGE_STATUS"):
            u = getattr(SpenUUID, name, None)
            if u:
                notify_list.append(str(u))

        async def callback(sender, data: bytearray):
            uuid_str = str(sender)
            print(self.handler.decode(uuid_str, bytes(data)))

        for u in notify_list:
            try:
                await self.client.start_notify(u, callback)
                print("Subscribed:", u)
            except BleakError as e:
                print("Skip subscribe", u, "→", e)

    async def disconnect(self):
        if self.client:
            await self.client.disconnect()
            print("Disconnected")
