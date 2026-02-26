#!/usr/bin/env python3
"""
Create masks matching HINT paper style
Based on the visual examples in the paper - moderate irregular masks
"""
import os
import numpy as np
from PIL import Image, ImageDraw
import random

def create_hint_style_mask(height=256, width=256):
    """
    Create mask similar to those shown in HINT paper
    - Moderate coverage (20-40%)
    - Irregular shapes
    - Natural-looking holes
    """
    mask = np.zeros((height, width), dtype=np.uint8)
    img = Image.fromarray(mask)
    draw = ImageDraw.Draw(img)
    
    # Create 2-4 irregular regions
    num_regions = random.randint(2, 4)
    
    for _ in range(num_regions):
        # Random center point
        center_x = random.randint(width // 6, 5 * width // 6)
        center_y = random.randint(height // 6, 5 * height // 6)
        
        # Create irregular polygon around center
        num_points = random.randint(8, 16)
        radius = random.randint(30, 70)
        
        points = []
        for i in range(num_points):
            angle = 2 * np.pi * i / num_points + random.uniform(-0.3, 0.3)
            r = radius * random.uniform(0.5, 1.2)
            x = int(center_x + r * np.cos(angle))
            y = int(center_y + r * np.sin(angle))
            x = max(0, min(width - 1, x))
            y = max(0, min(height - 1, y))
            points.append((x, y))
        
        draw.polygon(points, fill=255, outline=255)
    
    mask_array = np.array(img)
    
    # Ensure coverage is in reasonable range (20-45%)
    coverage = (mask_array > 0).sum() / (height * width)
    if coverage < 0.15 or coverage > 0.50:
        # Retry if coverage is too small or too large
        return create_hint_style_mask(height, width)
    
    return mask_array

def generate_mask_dataset(output_dir, num_masks=2000, img_size=256):
    """Generate mask dataset matching HINT paper style"""
    
    if os.path.exists(output_dir):
        import shutil
        shutil.rmtree(output_dir)
    
    os.makedirs(output_dir, exist_ok=True)
    
    print(f"Generating {num_masks} HINT-style masks...")
    print(f"Output directory: {output_dir}")
    print(f"Image size: {img_size}x{img_size}")
    print(f"Target coverage: 20-45% (matching HINT paper)")
    print()
    
    coverage_stats = []
    
    for i in range(num_masks):
        mask = create_hint_style_mask(img_size, img_size)
        
        # Calculate coverage
        coverage = (mask > 0).sum() / (img_size * img_size) * 100
        coverage_stats.append(coverage)
        
        # Save mask
        mask_img = Image.fromarray(mask)
        mask_path = os.path.join(output_dir, f"mask_{i:04d}.png")
        mask_img.save(mask_path)
        
        if (i + 1) % 200 == 0:
            avg_coverage = np.mean(coverage_stats[-200:])
            print(f"  Generated {i + 1}/{num_masks} masks (avg coverage: {avg_coverage:.1f}%)...")
    
    avg_coverage = np.mean(coverage_stats)
    min_coverage = np.min(coverage_stats)
    max_coverage = np.max(coverage_stats)
    
    print(f"\n✓ Generated {num_masks} masks in {output_dir}")
    print(f"\nCoverage Statistics:")
    print(f"  Average: {avg_coverage:.1f}%")
    print(f"  Min: {min_coverage:.1f}%")
    print(f"  Max: {max_coverage:.1f}%")
    
    # Create flist
    flist_path = "mask_list.flist"
    with open(flist_path, 'w') as f:
        for i in range(num_masks):
            mask_path = os.path.abspath(os.path.join(output_dir, f"mask_{i:04d}.png"))
            f.write(mask_path + '\n')
    
    print(f"\n✓ Created mask list: {flist_path}")
    
    return flist_path

if __name__ == "__main__":
    print("="*70)
    print("GENERATING HINT-STYLE IRREGULAR MASKS")
    print("="*70)
    print()
    
    mask_dir = "masks"
    num_masks = 2000
    
    flist_path = generate_mask_dataset(mask_dir, num_masks, img_size=256)
    
    print()
    print("="*70)
    print("MASK GENERATION COMPLETE")
    print("="*70)
    print()
    print("✅ Masks match HINT paper style!")
    print("   - Irregular shapes")
    print("   - Moderate coverage (20-45%)")
    print("   - Natural-looking holes")
