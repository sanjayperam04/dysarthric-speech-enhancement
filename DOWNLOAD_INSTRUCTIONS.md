# Download Instructions for Dataset and Masks

Since the dataset files are too large for GitHub, you'll need to download them separately.

## Required Files

You need to download these folders from the original source:

1. **Spectrograms** (`logmel_256_colormap/`)
   - Size: ~500 MB
   - Contains: 1,111 training + 415 test images

2. **Masks** (`masks/`)
   - Size: ~100 MB
   - Contains: 2,000 irregular mask images

3. **File Lists** (optional, can be regenerated)
   - `train_images.flist`
   - `test_images.flist`
   - `mask_list.flist`

## Option 1: Download from Shared Drive

If the original creator shared these files via Google Drive, Dropbox, or similar:

1. Download the zip file containing:
   - `logmel_256_colormap.zip`
   - `masks.zip`

2. Extract to the project root:
   ```bash
   cd HINT-Dysarthric-Speech
   unzip logmel_256_colormap.zip
   unzip masks.zip
   ```

3. Verify structure:
   ```
   HINT-Dysarthric-Speech/
   ├── logmel_256_colormap/
   │   ├── train/  (1,111 .png files)
   │   └── test/   (415 .png files)
   └── masks/      (2,000 .png files)
   ```

## Option 2: Generate from TORGO Dataset

If you have the original TORGO audio files:

1. Download TORGO dataset from: http://www.cs.toronto.edu/~complingweb/data/TORGO/torgo.html

2. Use the spectrogram generation script (if provided):
   ```bash
   python generate_spectrograms.py --input /path/to/torgo --output logmel_256_colormap
   ```

3. Generate masks:
   ```bash
   python create_hint_style_masks.py --output masks --count 2000
   ```

## Option 3: Contact Original Creator

Contact the person who set up this project to get:
- Direct download link
- Shared folder access
- USB drive with files

## After Downloading

### 1. Verify Files

```bash
# Check training images
ls logmel_256_colormap/train/*.png | wc -l
# Should output: 1111

# Check test images
ls logmel_256_colormap/test/*.png | wc -l
# Should output: 415

# Check masks
ls masks/*.png | wc -l
# Should output: 2000
```

### 2. Generate File Lists

```bash
python create_flist.py
```

This will create:
- `train_images.flist`
- `test_images.flist`
- `mask_list.flist`

### 3. Verify Setup

```bash
# Check if all files are in place
python -c "
import os
assert os.path.exists('logmel_256_colormap/train'), 'Missing train folder'
assert os.path.exists('logmel_256_colormap/test'), 'Missing test folder'
assert os.path.exists('masks'), 'Missing masks folder'
assert os.path.exists('train_images.flist'), 'Missing train_images.flist'
assert os.path.exists('test_images.flist'), 'Missing test_images.flist'
assert os.path.exists('mask_list.flist'), 'Missing mask_list.flist'
print('✓ All files are in place!')
"
```

## File Sizes Reference

Expected sizes:
- `logmel_256_colormap/train/`: ~350 MB (1,111 files)
- `logmel_256_colormap/test/`: ~130 MB (415 files)
- `masks/`: ~100 MB (2,000 files)
- Total: ~580 MB

## Troubleshooting

### Missing Files Error

If you get "FileNotFoundError" during training:
1. Check that folders exist in the correct location
2. Verify file counts match expected numbers
3. Regenerate `.flist` files using `create_flist.py`

### Wrong File Paths

If paths in `.flist` files are incorrect:
1. Delete existing `.flist` files
2. Run `python create_flist.py` again
3. Check that paths are relative (e.g., `logmel_256_colormap/train/F01_S1_W12_0115.png`)

## Contact

If you need help getting the dataset files, contact:
- **Original Creator**: [Add contact info]
- **GitHub Issues**: Open an issue on the repository

---

**Note**: Do not commit large dataset files to GitHub. Keep them local only.
