#!/usr/bin/env python3
"""
Find example dysarthric-control pairs for the same word
"""
import os
from collections import defaultdict

def find_pairs(png_dir):
    """Find dysarthric-control pairs for the same word"""
    
    dysarthric = ['F01', 'F03', 'F04', 'M01', 'M02', 'M03', 'M04', 'M05']
    control = ['FC01', 'FC02', 'FC03', 'MC01', 'MC02', 'MC03', 'MC04']
    
    # Group files by word
    word_files = defaultdict(lambda: {'dysarthric': [], 'control': []})
    
    for f in os.listdir(png_dir):
        if not f.endswith('.png'):
            continue
        
        parts = f[:-4].split('_')
        speaker_id = parts[0]
        word_id = parts[2]
        
        if speaker_id in dysarthric:
            word_files[word_id]['dysarthric'].append(f)
        elif speaker_id in control:
            word_files[word_id]['control'].append(f)
    
    # Find words with both types
    paired_words = []
    for word_id, files in word_files.items():
        if files['dysarthric'] and files['control']:
            paired_words.append({
                'word': word_id,
                'dysarthric_count': len(files['dysarthric']),
                'control_count': len(files['control']),
                'dysarthric_files': sorted(files['dysarthric']),
                'control_files': sorted(files['control'])
            })
    
    # Sort by word ID
    paired_words.sort(key=lambda x: x['word'])
    
    return paired_words

if __name__ == "__main__":
    print("Finding example pairs from TRAIN set...\n")
    
    pairs = find_pairs("logmel_256_colormap/train")
    
    # Show first 5 words with good representation
    print("="*70)
    print("EXAMPLE DYSARTHRIC-CONTROL PAIRS")
    print("="*70)
    
    for i, pair_info in enumerate(pairs[:5]):
        print(f"\n📝 Word: {pair_info['word']}")
        print(f"   Dysarthric samples: {pair_info['dysarthric_count']}")
        print(f"   Control samples: {pair_info['control_count']}")
        
        # Show first dysarthric and first control
        print(f"\n   Example pair:")
        print(f"   Dysarthric: {pair_info['dysarthric_files'][0]}")
        print(f"   Control:    {pair_info['control_files'][0]}")
    
    # Pick a good example with decent representation
    print("\n" + "="*70)
    print("RECOMMENDED EXAMPLE PAIR FOR VISUALIZATION")
    print("="*70)
    
    # Find W12 (usually has good representation)
    for pair_info in pairs:
        if pair_info['word'] == 'W12':
            print(f"\n✨ Word W12 (good representation)")
            print(f"   {pair_info['dysarthric_count']} dysarthric × {pair_info['control_count']} control samples")
            print(f"\n   📊 Dysarthric examples:")
            for f in pair_info['dysarthric_files'][:3]:
                speaker = f.split('_')[0]
                print(f"      {f} (Speaker: {speaker})")
            
            print(f"\n   📊 Control examples:")
            for f in pair_info['control_files'][:3]:
                speaker = f.split('_')[0]
                print(f"      {f} (Speaker: {speaker})")
            
            print(f"\n   🎯 SUGGESTED PAIR TO VISUALIZE:")
            print(f"      INPUT:  logmel_256_colormap/train/{pair_info['dysarthric_files'][0]}")
            print(f"      TARGET: logmel_256_colormap/train/{pair_info['control_files'][0]}")
            break
