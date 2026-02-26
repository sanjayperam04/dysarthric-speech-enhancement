#!/usr/bin/env python3
"""
Check data integrity: Find WAV files without corresponding PNG spectrograms
"""
import os

def check_integrity(wav_dir, png_dir, split_name):
    """Check if all WAV files have corresponding PNG files"""
    
    # Get all WAV files (without extension)
    wav_files = set()
    for f in os.listdir(wav_dir):
        if f.endswith('.wav'):
            wav_files.add(f[:-4])  # Remove .wav extension
    
    # Get all PNG files (without extension)
    png_files = set()
    for f in os.listdir(png_dir):
        if f.endswith('.png'):
            png_files.add(f[:-4])  # Remove .png extension
    
    # Find missing files
    missing_pngs = wav_files - png_files
    extra_pngs = png_files - wav_files
    
    print(f"\n{'='*60}")
    print(f"{split_name.upper()} SET")
    print(f"{'='*60}")
    print(f"Total WAV files: {len(wav_files)}")
    print(f"Total PNG files: {len(png_files)}")
    print(f"Missing PNG spectrograms: {len(missing_pngs)}")
    print(f"Extra PNG files (no WAV): {len(extra_pngs)}")
    
    if missing_pngs:
        print(f"\nWAV files WITHOUT corresponding PNG:")
        for f in sorted(missing_pngs):
            print(f"  - {f}.wav")
    
    if extra_pngs:
        print(f"\nPNG files WITHOUT corresponding WAV:")
        for f in sorted(extra_pngs):
            print(f"  - {f}.png")
    
    return len(missing_pngs), len(extra_pngs)

if __name__ == "__main__":
    # Check train set
    train_missing, train_extra = check_integrity(
        "50-words TORGO-1/train",
        "logmel_256_colormap/train",
        "train"
    )
    
    # Check test set
    test_missing, test_extra = check_integrity(
        "50-words TORGO-1/test",
        "logmel_256_colormap/test",
        "test"
    )
    
    print(f"\n{'='*60}")
    print("SUMMARY")
    print(f"{'='*60}")
    print(f"Train: {train_missing} missing PNGs, {train_extra} extra PNGs")
    print(f"Test:  {test_missing} missing PNGs, {test_extra} extra PNGs")
    print(f"Total issues: {train_missing + train_extra + test_missing + test_extra}")
