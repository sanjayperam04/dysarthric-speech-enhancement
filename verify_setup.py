#!/usr/bin/env python3
"""
Verify that everything is set up correctly before training
"""
import os
import yaml

def check_file(path, description):
    """Check if a file exists"""
    if os.path.exists(path):
        print(f"  ✓ {description}: {path}")
        return True
    else:
        print(f"  ✗ {description}: {path} NOT FOUND")
        return False

def check_directory(path, description, expected_count=None):
    """Check if a directory exists and optionally count files"""
    if os.path.exists(path) and os.path.isdir(path):
        count = len([f for f in os.listdir(path) if not f.startswith('.')])
        if expected_count:
            print(f"  ✓ {description}: {path} ({count} files, expected ~{expected_count})")
        else:
            print(f"  ✓ {description}: {path} ({count} files)")
        return True
    else:
        print(f"  ✗ {description}: {path} NOT FOUND")
        return False

def count_lines(filepath):
    """Count lines in a file"""
    with open(filepath, 'r') as f:
        return len(f.readlines())

if __name__ == "__main__":
    print("="*70)
    print("VERIFYING HINT SETUP")
    print("="*70)
    print()
    
    all_good = True
    
    # Check config
    print("📋 Configuration:")
    if check_file("checkpoints/config.yml", "Config file"):
        with open("checkpoints/config.yml", 'r') as f:
            config = yaml.safe_load(f)
            print(f"     MODE: {config.get('MODE')} (1=train)")
            print(f"     MASK: {config.get('MASK')} (3=external)")
            print(f"     BATCH_SIZE: {config.get('BATCH_SIZE')}")
            print(f"     MAX_ITERS: {config.get('MAX_ITERS')}")
    else:
        all_good = False
    print()
    
    # Check datasets
    print("🖼️  Spectrograms:")
    all_good &= check_directory("logmel_256_colormap/train", "Train spectrograms", 1111)
    all_good &= check_directory("logmel_256_colormap/test", "Test spectrograms", 415)
    print()
    
    # Check masks
    print("🎭 Masks:")
    all_good &= check_directory("masks", "Mask directory", 2000)
    print()
    
    # Check file lists
    print("📝 File Lists:")
    if check_file("train_images.flist", "Train image list"):
        count = count_lines("train_images.flist")
        print(f"     Contains {count} image paths")
    else:
        all_good = False
    
    if check_file("test_images.flist", "Test image list"):
        count = count_lines("test_images.flist")
        print(f"     Contains {count} image paths")
    else:
        all_good = False
    
    if check_file("mask_list.flist", "Mask list"):
        count = count_lines("mask_list.flist")
        print(f"     Contains {count} mask paths")
    else:
        all_good = False
    print()
    
    # Check virtual environment
    print("🐍 Python Environment:")
    all_good &= check_file("hint_venv/bin/python", "Virtual environment")
    all_good &= check_file("hint_venv/bin/activate", "Activation script")
    print()
    
    # Check source code
    print("💻 Source Code:")
    all_good &= check_file("train.py", "Training script")
    all_good &= check_file("test.py", "Testing script")
    all_good &= check_file("src/HINT.py", "HINT model")
    all_good &= check_file("src/dataset.py", "Dataset loader")
    all_good &= check_file("src/models.py", "Model wrapper")
    print()
    
    # Final verdict
    print("="*70)
    if all_good:
        print("✅ ALL CHECKS PASSED!")
        print("="*70)
        print()
        print("You're ready to start training!")
        print()
        print("Run this command:")
        print("  source hint_venv/bin/activate && python train.py --path checkpoints")
    else:
        print("❌ SOME CHECKS FAILED")
        print("="*70)
        print()
        print("Please fix the issues above before training.")
