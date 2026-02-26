#!/usr/bin/env python3
"""
Remove mismatched files to create clean paired dataset
"""
import os
import shutil

def cleanup_mismatches(wav_dir, png_dir, split_name, dry_run=True):
    """Remove files that don't have corresponding pairs"""
    
    # Get all WAV files (without extension)
    wav_files = set()
    for f in os.listdir(wav_dir):
        if f.endswith('.wav'):
            wav_files.add(f[:-4])
    
    # Get all PNG files (without extension)
    png_files = set()
    for f in os.listdir(png_dir):
        if f.endswith('.png'):
            png_files.add(f[:-4])
    
    # Find files to remove
    wav_to_remove = wav_files - png_files  # WAV without PNG
    png_to_remove = png_files - wav_files  # PNG without WAV
    
    removed_count = 0
    
    print(f"\n{'='*60}")
    print(f"{split_name.upper()} SET - {'DRY RUN' if dry_run else 'REMOVING FILES'}")
    print(f"{'='*60}")
    
    # Remove WAV files without PNG
    if wav_to_remove:
        print(f"\nRemoving {len(wav_to_remove)} WAV files without PNG:")
        for basename in sorted(wav_to_remove):
            filepath = os.path.join(wav_dir, basename + '.wav')
            print(f"  {'[DRY RUN]' if dry_run else '[REMOVED]'} {filepath}")
            if not dry_run:
                os.remove(filepath)
                removed_count += 1
    
    # Remove PNG files without WAV
    if png_to_remove:
        print(f"\nRemoving {len(png_to_remove)} PNG files without WAV:")
        for basename in sorted(png_to_remove):
            filepath = os.path.join(png_dir, basename + '.png')
            print(f"  {'[DRY RUN]' if dry_run else '[REMOVED]'} {filepath}")
            if not dry_run:
                os.remove(filepath)
                removed_count += 1
    
    if not wav_to_remove and not png_to_remove:
        print("✓ No mismatches found - all files are paired!")
    
    return len(wav_to_remove) + len(png_to_remove), removed_count

if __name__ == "__main__":
    import sys
    
    # Check if user wants to actually remove files
    dry_run = True
    if len(sys.argv) > 1 and sys.argv[1] == '--remove':
        dry_run = False
        print("\n" + "!"*60)
        print("WARNING: FILES WILL BE PERMANENTLY DELETED")
        print("!"*60)
        response = input("\nType 'YES' to confirm deletion: ")
        if response != 'YES':
            print("Aborted.")
            sys.exit(0)
    else:
        print("\n" + "="*60)
        print("DRY RUN MODE - No files will be deleted")
        print("Run with '--remove' flag to actually delete files")
        print("="*60)
    
    # Cleanup train set
    train_issues, train_removed = cleanup_mismatches(
        "50-words TORGO-1/train",
        "logmel_256_colormap/train",
        "train",
        dry_run
    )
    
    # Cleanup test set
    test_issues, test_removed = cleanup_mismatches(
        "50-words TORGO-1/test",
        "logmel_256_colormap/test",
        "test",
        dry_run
    )
    
    print(f"\n{'='*60}")
    print("SUMMARY")
    print(f"{'='*60}")
    print(f"Train: {train_issues} files to remove")
    print(f"Test:  {test_issues} files to remove")
    print(f"Total: {train_issues + test_issues} files")
    
    if not dry_run:
        print(f"\n✓ Successfully removed {train_removed + test_removed} files")
        print("\nFinal dataset:")
        print(f"  Train: {1117 - train_issues} matched pairs")
        print(f"  Test:  {427 - test_issues} matched pairs")
