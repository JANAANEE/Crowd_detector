import bluetooth

# Replace with your actual Bluetooth device address
device_address = "FA047CE9ADBB"

# RFCOMM port number (usually 1)
port = 1  

try:
    # Create a Bluetooth socket using RFCOMM protocol
    sock = bluetooth.BluetoothSocket(bluetooth.RFCOMM)

    print("Connecting to Bluetooth device...")
    # Connect to the Bluetooth device
    sock.connect((device_address, port))
    print("Connected to Bluetooth device.")

    # Send a message to the Bluetooth device
    message = "Hello, Crowd Detector!"
    sock.send(message)
    print(f"Sent: {message}")

    # Receive data from the Bluetooth device
    data = sock.recv(1024)  # Receive up to 1024 bytes
    print(f"Received: {data.decode('utf-8')}")  # Decode bytes to a string

except bluetooth.BluetoothError as e:
    print(f"Bluetooth error: {e}")

finally:
    # Close the Bluetooth socket
    sock.close()
    print("Bluetooth socket closed.")