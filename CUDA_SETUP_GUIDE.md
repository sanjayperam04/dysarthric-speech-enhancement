# HINT Training Setup Guide for CUDA/GPU

This guide explains how to set up and run the HINT model for dysarthric speech enhancement on a CUDA-enabled GPU.

## Prerequisites

- NVIDIA GPU with CUDA support (recommended: 24GB VRAM like RTX 3090/4090/A5000)
- CUDA Toolkit installed (11.8 or later)
- Python 3.7 or later
- Linux, Windows, or macOS

## Quick Start

### 1. Transfer Files

Copy the entire `HINT-main` folder to your GPU machine. Ensure these files/folders are present:

```
HINT-main/
├── checkpoints/
│   ├── config.yml
│   ├── InpaintingModel_gen.pth  (optional: for resuming training)
│   └── InpaintingModel_dis.pth  (optional: for resuming training)
├── logmel_256_colormap/
│   ├── train/  (1,111 spectrogram images)
│   └── test/   (415 spectrogram images)
├── masks/  (2,000 mask files)
├── train_images.flist
├── test_images.flist
├── mask_list.flist
├── src/  (all source code)
├── main.py
├── train.py
├── test.py
└── requirements.txt
```

### 2. Create Virtual Environment

```bash
# Navigate to project directory
cd HINT-main

# Create virtual environment
python -m venv hint_venv

# Activate virtual environment
# On Linux/Mac:
source hint_venv/bin/activate

# On Windows:
hint_venv\Scripts\activate
```

### 3. Install Dependencies

```bash
# Install PyTorch with CUDA support (for CUDA 11.8)
pip install torch torchvision --index-url https://download.pytorch.org/whl/cu118

# For CUDA 12.1, use:
# pip install torch torchvision --index-url https://download.pytorch.org/whl/cu121

# Install other dependencies
pip install numpy Pillow opencv-python scikit-image scipy PyYAML imageio einops wandb matplotlib lpips tqdm
```

### 4. Verify CUDA Installation

```bash
python -c "import torch; print('CUDA available:', torch.cuda.is_available()); print('CUDA version:', torch.version.cuda); print('GPU:', torch.cuda.get_device_name(0) if torch.cuda.is_available() else 'None')"
```

Expected output:
```
CUDA available: True
CUDA version: 11.8
GPU: NVIDIA GeForce RTX 4090
```

### 5. Configure Training Settings

Edit `checkpoints/config.yml`:

```yaml
MODE: 1              # 1: train, 2: test
BATCH_SIZE: 4        # Increase from 1 to 4 or 8 for GPU (24GB VRAM can handle 4-8)
MAX_ITERS: 100000    # Recommended: 50,000-150,000 for good results
```

**Recommended configurations by GPU memory:**
- 12GB VRAM: `BATCH_SIZE: 2`
- 16GB VRAM: `BATCH_SIZE: 4`
- 24GB+ VRAM: `BATCH_SIZE: 8`

### 6. Start Training

```bash
python train.py --path checkpoints
```

When prompted by WandB:
```
wandb: Enter your choice: 3
```
(Choose option 3: "Don't visualize my results")

You should see:
```
Using CUDA (NVIDIA GPU)
start training...
Training epoch: 1
```

## Training Time Estimates

With 24GB GPU and batch size 4:

| Iterations | Epochs | Training Time | Quality |
|-----------|--------|---------------|---------|
| 10,000 | 9 | ~1 hour | Basic test |
| 50,000 | 45 | ~5.5 hours | Decent results |
| 100,000 | 90 | ~11 hours | Good results |
| 150,000 | 135 | ~17 hours | Best results |

## Monitoring Training

### Check Progress

Training saves sample images every 40 iterations:
```
checkpoints/results/InpaintingModel/
├── masked/   # Input with masks
├── result/   # Inpainted output
└── joint/    # Side-by-side comparison
```

### Check Metrics

Look at the terminal output:
- **gLoss** (Generator Loss): Should decrease (lower is better)
- **PSNR**: Should increase (higher is better, 25-30 dB is good)
- **MAE**: Should decrease (lower is better)

### Model Checkpoints

Model weights are saved every 1,000 iterations:
- `checkpoints/InpaintingModel_gen.pth` - Generator weights
- `checkpoints/InpaintingModel_dis.pth` - Discriminator weights

## Resume Training

If training is interrupted, simply run the same command again:
```bash
python train.py --path checkpoints
```

The model will automatically load from the last checkpoint and continue.

## Testing (Inference)

After training completes, test on all 415 test images:

### 1. Update config for test mode

Edit `checkpoints/config.yml`:
```yaml
MODE: 2    # Switch to test mode
MASK: 6    # Fixed mask index for testing
```

### 2. Run testing

```bash
python test.py --path checkpoints
```

This will process all 415 test images and save results in:
```
checkpoints/results/InpaintingModel/
├── masked4060/   # Masked inputs
├── result4060/   # Inpainted outputs
└── joint4060/    # Comparison images
```

## Troubleshooting

### Out of Memory Error

If you get "CUDA out of memory":
1. Reduce `BATCH_SIZE` in `checkpoints/config.yml` (try 2 or 1)
2. Restart training

### CUDA Not Detected

If it says "Using CPU" instead of "Using CUDA":
1. Verify CUDA installation: `nvidia-smi`
2. Reinstall PyTorch with CUDA: `pip install torch torchvision --index-url https://download.pytorch.org/whl/cu118`
3. Check CUDA version compatibility

### Slow Training

If training is slower than expected:
1. Verify GPU is being used: `nvidia-smi` (should show python process using GPU)
2. Check batch size is > 1
3. Ensure CUDA version matches PyTorch installation

## Performance Comparison

| Device | Batch Size | Time per Epoch | 100k Iterations |
|--------|-----------|----------------|-----------------|
| Mac M4 (MPS) | 1 | 3.85 hours | 14.5 days |
| RTX 3090 (24GB) | 4 | 2 minutes | 11 hours |
| RTX 4090 (24GB) | 8 | 1 minute | 5.5 hours |

## Understanding Results

### Good Inpainting Results:
- Inpainted regions blend smoothly with surrounding areas
- Spectrogram patterns look natural (horizontal frequency structure preserved)
- No obvious artifacts or blurriness
- PSNR > 25 dB

### Signs of Insufficient Training:
- Blurry patches in inpainted regions
- Unnatural spectrogram patterns
- Poor color matching
- PSNR < 23 dB

If results are poor, continue training for more iterations.

## Advanced: Using Pretrained Models

To use pretrained HINT models (trained on natural images):

1. Download from [Google Drive](https://drive.google.com/drive/folders/1Iy3BNkcKY5NOOG53YG3DPQzDnZLgW0FN?usp=sharing)
2. Choose Places2 model (best for spectrograms)
3. Place `InpaintingModel_gen.pth` and `InpaintingModel_dis.pth` in `checkpoints/`
4. Run test mode to see results

Note: Pretrained models weren't trained on spectrograms, so fine-tuning on your data is recommended.

## Contact & Support

For issues or questions about this setup, refer to:
- Original HINT paper: https://arxiv.org/abs/2402.14185
- HINT repository: https://github.com/ChrisChen1023/HINT

## Summary

1. Transfer files to GPU machine
2. Create virtual environment and install dependencies
3. Configure `checkpoints/config.yml` (set BATCH_SIZE: 4-8)
4. Run `python train.py --path checkpoints`
5. Wait 5-17 hours depending on iterations
6. Test with `python test.py --path checkpoints`
7. Review results in `checkpoints/results/`

Good luck with your training!
