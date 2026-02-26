#!/usr/bin/env python3
"""
Analyze the clean dataset distribution by speaker type
"""
import os
from collections import defaultdict

def analyze_split(png_dir, split_name):
    """Analyze speaker distribution in a dataset split"""
    
    # Categorize speakers
    dysarthric_female = ['F01', 'F03', 'F04']
    dysarthric_male = ['M01', 'M02', 'M03', 'M04', 'M05']
    control_female = ['FC01', 'FC02', 'FC03']
    control_male = ['MC01', 'MC02', 'MC03', 'MC04']
    
    # Count files per speaker
    speaker_counts = defaultdict(int)
    
    for f in os.listdir(png_dir):
        if f.endswith('.png'):
            speaker_id = f.split('_')[0]
            speaker_counts[speaker_id] += 1
    
    # Categorize counts
    dysarthric_f_count = sum(speaker_counts[s] for s in dysarthric_female)
    dysarthric_m_count = sum(speaker_counts[s] for s in dysarthric_male)
    control_f_count = sum(speaker_counts[s] for s in control_female)
    control_m_count = sum(speaker_counts[s] for s in control_male)
    
    total_dysarthric = dysarthric_f_count + dysarthric_m_count
    total_control = control_f_count + control_m_count
    total = total_dysarthric + total_control
    
    print(f"\n{'='*70}")
    print(f"{split_name.upper()} SET ANALYSIS")
    print(f"{'='*70}")
    
    print(f"\n📊 Overall Distribution:")
    print(f"  Total samples: {total}")
    print(f"  Dysarthric:    {total_dysarthric:4d} ({total_dysarthric/total*100:5.1f}%)")
    print(f"  Control:       {total_control:4d} ({total_control/total*100:5.1f}%)")
    
    print(f"\n👥 By Gender:")
    print(f"  Female:        {dysarthric_f_count + control_f_count:4d} ({(dysarthric_f_count + control_f_count)/total*100:5.1f}%)")
    print(f"    - Dysarthric: {dysarthric_f_count:4d}")
    print(f"    - Control:    {control_f_count:4d}")
    print(f"  Male:          {dysarthric_m_count + control_m_count:4d} ({(dysarthric_m_count + control_m_count)/total*100:5.1f}%)")
    print(f"    - Dysarthric: {dysarthric_m_count:4d}")
    print(f"    - Control:    {control_m_count:4d}")
    
    print(f"\n🎤 Individual Speakers:")
    print(f"\n  DYSARTHRIC SPEAKERS:")
    for speaker in sorted(dysarthric_female + dysarthric_male):
        count = speaker_counts[speaker]
        if count > 0:
            gender = "Female" if speaker.startswith('F') else "Male"
            print(f"    {speaker} ({gender}): {count:4d} samples")
    
    print(f"\n  CONTROL SPEAKERS:")
    for speaker in sorted(control_female + control_male):
        count = speaker_counts[speaker]
        if count > 0:
            gender = "Female" if speaker.startswith('F') else "Male"
            print(f"    {speaker} ({gender}): {count:4d} samples")
    
    return {
        'total': total,
        'dysarthric': total_dysarthric,
        'control': total_control,
        'speaker_counts': dict(speaker_counts)
    }

if __name__ == "__main__":
    # Analyze both splits
    train_stats = analyze_split("logmel_256_colormap/train", "train")
    test_stats = analyze_split("logmel_256_colormap/test", "test")
    
    # Summary
    print(f"\n{'='*70}")
    print("DATASET SUMMARY")
    print(f"{'='*70}")
    print(f"Total samples:     {train_stats['total'] + test_stats['total']}")
    print(f"  Train:           {train_stats['total']} ({train_stats['total']/(train_stats['total']+test_stats['total'])*100:.1f}%)")
    print(f"  Test:            {test_stats['total']} ({test_stats['total']/(train_stats['total']+test_stats['total'])*100:.1f}%)")
    print(f"\nDysarthric total:  {train_stats['dysarthric'] + test_stats['dysarthric']}")
    print(f"Control total:     {train_stats['control'] + test_stats['control']}")
    print(f"\nDysarthric ratio:  {(train_stats['dysarthric'] + test_stats['dysarthric'])/(train_stats['total'] + test_stats['total'])*100:.1f}%")
    print(f"Control ratio:     {(train_stats['control'] + test_stats['control'])/(train_stats['total'] + test_stats['total'])*100:.1f}%")
