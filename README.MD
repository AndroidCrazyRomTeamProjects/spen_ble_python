# S Pen Bluetooth Connect Python script
A Python script that allows to connect bluetooth enabled S Pen on any PC using Bleak.

## Features
- Crown S Pen support
- Use S Pen as Powerpoint Clicker
- Dispaly battery level

## Requirements
- Python 3.x
- Bleak

## Usage
1) Find your S pen
```bash
python -m spen_ble_python.main scab
```

To include BLE manufacturer data in the scan output:
```bash
python -m spen_ble_python.main scan --oemdata
```

To include the device type UUID in the scan output:
```bash
python -m spen_ble_python.main scan --typeuuid
```

2) Connect to tour S Pen
```bash
python -m spen_ble_python.main connect <MAC_ADDRESS> notify (--ppt for Powerpoint clicker mode)
```
