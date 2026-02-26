#!/usr/bin/env python3
"""
Visualize a dysarthric-control pair
"""
import os

def check_images(dysarthric_path, control_path):
    """Check if images exist and show their properties"""
    
    print("="*70)
    print("EXAMPLE PAIR VISUALIZATION")
    print("="*70)
    
    # Check dysarthric image
    print(f"\n📊 DYSARTHRIC (INPUT):")
    print(f"   File: {dysarthric_path}")
    if os.path.exists(dysarthric_path):
        size = os.path.getsize(dysarthric_path)
        print(f"   ✓ Exists ({size:,} bytes)")
        print(f"   Speaker: F01 (Female with dysarthria)")
        print(f"   Word: W12 (from Frenchay Assessment)")
    else:
        print(f"   ✗ NOT FOUND")
    
    # Check control image
    print(f"\n📊 CONTROL (TARGET):")
    print(f"   File: {control_path}")
    if os.path.exists(control_path):
        size = os.path.getsize(control_path)
        print(f"   ✓ Exists ({size:,} bytes)")
        print(f"   Speaker: FC01 (Female control - healthy speech)")
        print(f"   Word: W12 (same word as dysarthric)")
    else:
        print(f"   ✗ NOT FOUND")
    
    print(f"\n" + "="*70)
    print("WHAT THIS MEANS:")
    print("="*70)
    print("""
Both speakers said the SAME WORD (W12), but:
- F01 has dysarthria (speech impairment from cerebral palsy/ALS)
- FC01 is a control speaker (typical/healthy speech)

The spectrograms will show:
- DYSARTHRIC: Irregular patterns, distorted formants, timing issues
- CONTROL: Clear, regular speech patterns

Our model will learn to transform:
  Dysarthric spectrogram → Control spectrogram
  (Impaired speech pattern → Typical speech pattern)
""")
    
    print("="*70)
    print("IMAGE DETAILS:")
    print("="*70)
    print("""
Format: PNG (RGB colormap)
Size: 256 x 256 pixels
Type: Log-mel spectrogram
- X-axis: Time (left to right)
- Y-axis: Frequency (bottom to top, mel-scale)
- Color: Intensity/energy (darker = less energy, brighter = more energy)
""")
    
    return os.path.exists(dysarthric_path) and os.path.exists(control_path)

if __name__ == "__main__":
    dysarthric = "logmel_256_colormap/train/F01_S1_W12_0115.png"
    control = "logmel_256_colormap/train/FC01_S1_W12_0049.png"
    
    exists = check_images(dysarthric, control)
    
    if exists:
        print("\n" + "="*70)
        print("✅ BOTH IMAGES EXIST AND ARE READY!")
        print("="*70)
        print(f"\nYou can view these images:")
        print(f"1. Dysarthric: {dysarthric}")
        print(f"2. Control:    {control}")
        print(f"\nOpen them side-by-side to see the difference!")
    else:
        print("\n❌ ERROR: One or both images not found")
