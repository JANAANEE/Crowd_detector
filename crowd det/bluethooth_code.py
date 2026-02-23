import asyncio
from bleak import BleakClient

# Replace with your device's address
device_address = "FA047CE9ADBB"

# Replace with your device's handle
handle = "xxxxxxxx-xxxx-xxxx-xxxx-xxxxxxxxxxxx"

async def main():
    async with BleakClient(device_address) as client:
        # Check if the client is connected
        if await client.is_connected():
            print("Connected to the device!")
            
            # Send a message to the Bluetooth device
            await client.write_gatt_char(handle, b"Hello, Crowd Detector!")
            
            # Receive data from the Bluetooth device
            data = await client.read_gatt_char(handle)
            print("Received data:", data)
        else:
            print("Failed to connect to the device!")

asyncio.run(main())