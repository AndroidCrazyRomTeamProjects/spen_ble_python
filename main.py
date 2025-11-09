
import asyncio, sys
from .spen_ble.spen_client import SpenClient

async def main():
    if len(sys.argv) == 1:
        print("Usage:\n  python -m spen_ble.main scan\n  python -m spen_ble.main connect <MAC> [notify] [--ppt]")
        return
    cmd = sys.argv[1]
    if cmd == "scan":
        client = SpenClient()
        await client.scan()
    elif cmd == "connect" and len(sys.argv) >= 3:
        mac = sys.argv[2]
        enable_ppt = "--ppt" in sys.argv
        client = SpenClient(enable_powerpoint=enable_ppt)
        await client.connect(mac)
        if len(sys.argv) >= 4 and sys.argv[3] == "notify":
            await client.start_notifications()
            try:
                while True:
                    await asyncio.sleep(1)
            except KeyboardInterrupt:
                pass
        await client.disconnect()
    else:
        print("Unknown command")

if __name__ == "__main__":
    asyncio.run(main())
