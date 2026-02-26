#!/usr/bin/env python3
"""
Check if we have dysarthric-control pairs for the same words
"""
import os
from collections import defaultdict

def analyze_word_pairs(png_dir, split_name):
    """Find words spoken by both dysarthric and control speakers"""
    
    # Categorize speakers
    dysarthric = ['F01', 'F03', 'F04', 'M01', 'M02', 'M03', 'M04', 'M05']
    control = ['FC01', 'FC02', 'FC03', 'MC01', 'MC02', 'MC03', 'MC04']
    
    # Track which words each group has
    dysarthric_words = defaultdict(list)  # word_id -> list of files
    control_words = defaultdict(list)     # word_id -> list of files
    
    for f in os.listdir(png_dir):
        if not f.endswith('.png'):
            continue
        
        parts = f[:-4].split('_')  # Remove .png and split
        speaker_id = parts[0]
        word_id = parts[2]  # W12, W15, etc.
        
        if speaker_id in dysarthric:
            dysarthric_words[word_id].append(f)
        elif speaker_id in control:
            control_words[word_id].append(f)
    
    # Find words that have BOTH dysarthric and control samples
    all_words = set(dysarthric_words.keys()) | set(control_words.keys())
    paired_words = set(dysarthric_words.keys()) & set(control_words.keys())
    dysarthric_only = set(dysarthric_words.keys()) - set(control_words.keys())
    control_only = set(control_words.keys()) - set(dysarthric_words.keys())
    
    print(f"\n{'='*70}")
    print(f"{split_name.upper()} SET - WORD PAIRING ANALYSIS")
    print(f"{'='*70}")
    
    print(f"\n📊 Word Coverage:")
    print(f"  Total unique words: {len(all_words)}")
    print(f"  Words with BOTH dysarthric & control: {len(paired_words)} ✓")
    print(f"  Words with ONLY dysarthric: {len(dysarthric_only)}")
    print(f"  Words with ONLY control: {len(control_only)}")
    
    # Count potential pairs
    total_dysarthric_samples = sum(len(files) for files in dysarthric_words.values())
    total_control_samples = sum(len(files) for files in control_words.values())
    
    paired_dysarthric = sum(len(dysarthric_words[w]) for w in paired_words)
    paired_control = sum(len(control_words[w]) for w in paired_words)
    
    print(f"\n📈 Sample Counts:")
    print(f"  Total dysarthric samples: {total_dysarthric_samples}")
    print(f"  Total control samples: {total_control_samples}")
    print(f"  Dysarthric samples with matching words: {paired_dysarthric} ({paired_dysarthric/total_dysarthric_samples*100:.1f}%)")
    print(f"  Control samples with matching words: {paired_control} ({paired_control/total_control_samples*100:.1f}%)")
    
    # Show some examples
    print(f"\n🔍 Example Paired Words (showing first 10):")
    for i, word in enumerate(sorted(paired_words)[:10]):
        d_count = len(dysarthric_words[word])
        c_count = len(control_words[word])
        print(f"  {word}: {d_count} dysarthric × {c_count} control = {d_count * c_count} possible pairs")
    
    if len(paired_words) > 10:
        print(f"  ... and {len(paired_words) - 10} more words")
    
    # Show words without pairs
    if dysarthric_only:
        print(f"\n⚠️  Words with NO control samples (first 5):")
        for word in sorted(dysarthric_only)[:5]:
            print(f"  {word}: {len(dysarthric_words[word])} dysarthric samples")
    
    if control_only:
        print(f"\n⚠️  Words with NO dysarthric samples (first 5):")
        for word in sorted(control_only)[:5]:
            print(f"  {word}: {len(control_words[word])} control samples")
    
    return {
        'paired_words': len(paired_words),
        'paired_dysarthric': paired_dysarthric,
        'paired_control': paired_control,
        'dysarthric_only': len(dysarthric_only),
        'control_only': len(control_only)
    }

if __name__ == "__main__":
    train_stats = analyze_word_pairs("logmel_256_colormap/train", "train")
    test_stats = analyze_word_pairs("logmel_256_colormap/test", "test")
    
    print(f"\n{'='*70}")
    print("OVERALL FEASIBILITY FOR DYSARTHRIC → CONTROL TRAINING")
    print(f"{'='*70}")
    
    if train_stats['paired_words'] > 0 and test_stats['paired_words'] > 0:
        print(f"\n✅ YES! We can do dysarthric → control enhancement!")
        print(f"\n   Train: {train_stats['paired_dysarthric']} dysarthric samples have matching control words")
        print(f"   Test:  {test_stats['paired_dysarthric']} dysarthric samples have matching control words")
        print(f"\n   This is enough data to train the model!")
    else:
        print(f"\n❌ Problem: Not enough paired words for training")
