import sys
import os
import pandas as pd

# Add project root to path
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from backend.utils.data_loader import data_loader

print(f"Data directory: {data_loader.data_dir}")
print(f"Files in data dir: {os.listdir(data_loader.data_dir)}")
print(f"Files in raw dir: {os.listdir(os.path.join(data_loader.data_dir, 'raw'))}")

print("Attempting to load prices...")
df = data_loader.load_prices()
print(f"Prices loaded: {len(df)} rows")
if not df.empty:
    print(df.head())
else:
    print("Prices DataFrame is empty.")

print("Attempting to load events...")
events = data_loader.load_events()
print(f"Events loaded: {len(events)} rows")
