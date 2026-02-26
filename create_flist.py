#!/usr/bin/env python3
"""
Create .flist files for HINT training
These files contain paths to all training and testing images
"""
import os

def create_flist(image_dir, output_file, split_name):
    """Create a .flist file with all image paths"""
    
    # Get all PNG files
    image_files = []
    for f in sorted(os.listdir(image_dir)):
        if f.endswith('.png'):
            # Store absolute path
            abs_path = os.path.abspath(os.path.join(image_dir, f))
            image_files.append(abs_path)
    
    # Write to file
    with open(output_file, 'w') as f:
        for img_path in image_files:
            f.write(img_path + '\n')
    
    print(f"✓ Created {output_file}")
    print(f"  {len(image_files)} images from {split_name} set")
    
    return len(image_files)

if __name__ == "__main__":
    print("="*70)
    print("CREATING FILE LISTS FOR HINT TRAINING")
    print("="*70)
    print()
    
    # Create train flist
    train_count = create_flist(
        "logmel_256_colormap/train",
        "train_images.flist",
        "train"
    )
    
    print()
    
    # Create test flist
    test_count = create_flist(
        "logmel_256_colormap/test",
        "test_images.flist",
        "test"
    )
    
    print()
    print("="*70)
    print("SUMMARY")
    print("="*70)
    print(f"Train images: {train_count}")
    print(f"Test images:  {test_count}")
    print(f"Total:        {train_count + test_count}")
    print()
    print("Files created:")
    print("  - train_images.flist")
    print("  - test_images.flist")
    print()
    print("✅ Ready for HINT training!")
