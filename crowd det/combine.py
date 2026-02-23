import asyncio
import subprocess
import re
import time
import random
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation
from bleak import BleakScanner
from scipy.ndimage import gaussian_filter

# ---- GRID SETUP FOR HEATMAP ----
GRID_SIZE = (20, 20)
grid = np.zeros(GRID_SIZE)
SIGMA = 1.5  # Gaussian smoothing

# ---- FUNCTION TO SIMULATE CROWD DATA ----
def simulate_crowd_data():
    num_people = random.randint(5, 20)
    for _ in range(num_people):
        x = random.randint(0, GRID_SIZE[0] - 1)
        y = random.randint(0, GRID_SIZE[1] - 1)
        grid[x][y] += 1

def smooth_data():
    global grid
    grid = gaussian_filter(grid, sigma=SIGMA)

# ---- FUNCTION TO UPDATE HEATMAP ----
def update_heatmap(frame):
    global grid
    grid *= 0.95  # Decay old data
    simulate_crowd_data()
    smooth_data()
    
    plt.clf()
    plt.title('Real-Time Crowd Density Heatmap')
    plt.imshow(grid, cmap='hot', interpolation='nearest')
    plt.colorbar(label='Crowd Density')

    if np.max(grid) > 5:
        print("⚠️ High crowd density detected!")

# ---- FUNCTION TO SCAN BLE DEVICES ----
async def scan_ble_devices():
    print("\n🔵 Scanning for nearby BLE devices...\n")
    devices = await BleakScanner.discover()

    if devices:
        print(f"📡 Detected {len(devices)} BLE devices:\n")
        for device in devices:
            print(f" - {device.name or 'Unknown'} ({device.address})")

        if len(devices) < 3:
            print("📉 Crowd Level: LOW")
        elif len(devices) < 10:
            print("📊 Crowd Level: MEDIUM")
        else:
            print("📈 Crowd Level: HIGH")
    else:
        print("❌ No BLE devices found. Crowd Level: EMPTY")

# ---- FUNCTION TO SCAN WI-FI NETWORKS ----
def scan_wifi_networks():
    print("\n📶 Scanning for available Wi-Fi networks...\n")
    
    try:
        for _ in range(3):
            result = subprocess.run(["netsh", "wlan", "show", "network", "mode=Bssid"], capture_output=True, text=True)
            output = result.stdout

            wifi_data = re.findall(r"SSID\s\d+\s:\s(.+?)(?:\r\n.*?BSSID\s\d+\s:\s([0-9A-Fa-f:-]+))?", output, re.DOTALL)
            signal_strengths = re.findall(r"Signal\s:\s(\d+)%", output)

            if wifi_data:
                print(f"📡 Detected {len(wifi_data)} Wi-Fi networks:\n")
                for i, (ssid, bssid) in enumerate(wifi_data):
                    signal = signal_strengths[i] if i < len(signal_strengths) else "Unknown"
                    bssid = bssid.strip() if bssid else "Unknown BSSID"
                    print(f"🔹 Network {i+1}: {ssid.strip()} ({bssid}) - Signal: {signal}%")
                return
            else:
                print("🔄 Retrying scan...")
                time.sleep(2)

        print("❌ No Wi-Fi networks detected. Ensure Wi-Fi is enabled.")

    except Exception as e:
        print(f"⚠ Error scanning Wi-Fi: {e}")

# ---- MAIN FUNCTION TO RUN EVERYTHING ----
async def main():
    # Start heatmap visualization
    fig = plt.figure(figsize=(8, 6))
    ani = FuncAnimation(fig, update_heatmap, interval=1000)  # Update every second
    
    # Run BLE scanning asynchronously
    asyncio.create_task(scan_ble_devices())

    # Run Wi-Fi scanning
    scan_wifi_networks()

    # Show the real-time heatmap
    plt.show()

# ---- RUN PROGRAM ----
if __name__ == "__main__":
    asyncio.run(main())
    