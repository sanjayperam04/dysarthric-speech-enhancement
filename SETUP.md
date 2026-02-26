# HINT for Dysarthric Speech Enhancement - Setup Guide

This repository contains a modified version of HINT (High-quality INpainting Transformer) adapted for dysarthric speech spectrogram enhancement. The model uses image inpainting techniques to improve dysarthric speech spectrograms.

## Project Overview

- **Task**: Enhance dysarthric speech spectrograms using inpainting
- **Model**: HINT (Transformer-based image inpainting)
- **Dataset**: TORGO - 50-word dysarthric speech dataset
- **Input**: 256x256 RGB log-mel spectrograms
- **Approach**: Train on both dysarthric and control spectrograms with random masks

## Repository Structure

```
HINT-main/
├── src/                          # Source code
│   ├── HINT.py                   # Main training/testing logic
│   ├── models.py                 # Model definitions
│   ├── networks.py               # HINT architecture
│   ├── dataset.py                # Data loading
│   ├── loss.py                   # Loss functions
│   └── config.py                 # Configuration handling
├── checkpoints/                  # Model checkpoints and config
│   ├── config.yml                # Training configuration
│   ├── InpaintingModel_gen.pth  # Generator weights (if available)
│   └── InpaintingModel_dis.pth  # Discriminator weights (if available)
├── logmel_256_colormap/          # Spectrogram images
│   ├── train/                    # 1,111 training images
│   └── test/                     # 415 test images
├── masks/                        # 2,000 irregular masks
├── train_images.flist            # Training image paths
├── test_images.flist             # Test image paths
├── mask_list.flist               # Mask file paths
├── main.py                       # Entry point
├── train.py                      # Training script
├── test.py                       # Testing script
├── requirements.txt              # Python dependencies
├── SETUP.md                      # This file
├── CUDA_SETUP_GUIDE.md          # Detailed CUDA setup instructions
├── TRAINING_OUTPUT.md           # Example training output (1 epoch on Mac M4)
└── README.md                     # Project information
```

## Prerequisites

### Hardware Requirements

**Minimum**:
- GPU with 12GB VRAM (e.g., RTX 3060)
- 16GB RAM
- 50GB free disk space

**Recommended**:
- GPU with 24GB VRAM (e.g., RTX 3090, RTX 4090, A5000)
- 32GB RAM
- 100GB free disk space

### Software Requirements

- Python 3.7 or later
- CUDA Toolkit 11.8 or later
- Git

## Quick Start (CUDA GPU)

### 1. Clone Repository

```bash
git clone https://github.com/YOUR_USERNAME/HINT-Dysarthric-Speech.git
cd HINT-Dysarthric-Speech
```

### 2. Create Virtual Environment

```bash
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

### 5. Configure Training

Edit `checkpoints/config.yml`:

```yaml
MODE: 1              # 1: train, 2: test
BATCH_SIZE: 4        # Adjust based on GPU memory (2-8)
MAX_ITERS: 100000    # Recommended: 50,000-150,000
```

**Batch size recommendations**:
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

| Iterations | Epochs | Training Time | Quality Level |
|-----------|--------|---------------|---------------|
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

## Resume Training

If training is interrupted, simply run the same command again:
```bash
python train.py --path checkpoints
```

The model will automatically load from the last checkpoint and continue.

## Troubleshooting

### Out of Memory Error

If you get "CUDA out of memory":
1. Reduce `BATCH_SIZE` in `checkpoints/config.yml` (try 2 or 1)
2. Restart training

### CUDA Not Detected

If it says "Using CPU" instead of "Using CUDA":
1. Verify CUDA installation: `nvidia-smi`
2. Reinstall PyTorch with CUDA: 
   ```bash
   pip install torch torchvision --index-url https://download.pytorch.org/whl/cu118
   ```
3. Check CUDA version compatibility

### Slow Training

If training is slower than expected:
1. Verify GPU is being used: `nvidia-smi` (should show python process using GPU)
2. Check batch size is > 1
3. Ensure CUDA version matches PyTorch installation

### Import Errors

If you get module import errors:
```bash
pip install --upgrade pip
pip install -r requirements.txt
```

## Dataset Information

### TORGO Dataset

- **Source**: TORGO database of dysarthric speech
- **Speakers**: 8 dysarthric (F01, F03, F04, M01-M05) + 7 control (FC01-FC03, MC01-MC04)
- **Words**: 50 common words
- **Format**: 256x256 RGB log-mel spectrograms

### Data Split

- **Training**: 1,111 spectrograms
- **Testing**: 415 spectrograms
- **Masks**: 2,000 irregular masks (15-49% coverage, avg 24.4%)

## Model Architecture

### HINT Components

1. **MPD (Mask-aware Pixel-shuffle Downsampling)**: Preserves visible information
2. **SCAL (Spatially-activated Channel Attention)**: Efficient self-attention
3. **Transformer Encoder-Decoder**: Multi-scale processing
4. **Discriminator**: Adversarial training for realistic outputs

### Loss Functions

- **L1 Loss**: Pixel-level reconstruction
- **Perceptual Loss**: High-level feature matching
- **Style Loss**: Texture consistency
- **Adversarial Loss**: Realistic output generation

## Configuration Options

Key parameters in `checkpoints/config.yml`:

```yaml
# Training mode
MODE: 1                           # 1: train, 2: test

# Model settings
BATCH_SIZE: 4                     # Batch size (adjust for GPU memory)
MAX_ITERS: 100000                 # Total training iterations
LR: 0.0001                        # Learning rate
INPUT_SIZE: 256                   # Image size

# Loss weights
L1_LOSS_WEIGHT: 1                 # L1 loss weight
STYLE_LOSS_WEIGHT: 250            # Style loss weight
CONTENT_LOSS_WEIGHT: 0.1          # Perceptual loss weight
INPAINT_ADV_LOSS_WEIGHT: 0.01     # Adversarial loss weight

# Checkpointing
SAVE_INTERVAL: 1000               # Save model every N iterations
LOG_INTERVAL: 100                 # Log metrics every N iterations

# Mask settings
MASK: 3                           # 3: external masks (for training)
                                  # 6: fixed masks (for testing)
```

## Performance Comparison

| Device | Batch Size | Time per Epoch | 100k Iterations |
|--------|-----------|----------------|-----------------|
| Mac M4 (MPS) | 1 | 3.85 hours | 14.5 days |
| RTX 3090 (24GB) | 4 | 2 minutes | 11 hours |
| RTX 4090 (24GB) | 8 | 1 minute | 5.5 hours |

## Expected Results

### After 1 Epoch (9 iterations)
- PSNR: ~26 dB
- Quality: Basic inpainting, some blurriness
- Use case: Proof of concept

### After 50,000 Iterations (45 epochs)
- PSNR: ~28-30 dB
- Quality: Good inpainting, decent detail
- Use case: Research quality

### After 100,000+ Iterations (90+ epochs)
- PSNR: ~30-32 dB
- Quality: High-quality inpainting
- Use case: Production-ready

## Code Modifications

This repository includes modifications for device compatibility:

1. **Device-agnostic code**: Works on CUDA, MPS (Apple Silicon), and CPU
2. **Automatic device detection**: No manual configuration needed
3. **Memory optimizations**: Reduced batch size support
4. **Optional WandB**: Can run without WandB account
5. **Fixed multiprocessing**: Resolved Mac/Windows compatibility issues

## Additional Resources

- **CUDA_SETUP_GUIDE.md**: Detailed CUDA setup instructions
- **TRAINING_OUTPUT.md**: Example training output and analysis
- **Original HINT Paper**: https://arxiv.org/abs/2402.14185
- **Original HINT Repository**: https://github.com/ChrisChen1023/HINT

## Citation

If you use this code, please cite the original HINT paper:

```bibtex
@ARTICLE{10458430,
  author={Chen, Shuang and Atapour-Abarghouei, Amir and Shum, Hubert P. H.},
  journal={IEEE Transactions on Multimedia}, 
  title={HINT: High-quality INpainting Transformer with Mask-Aware Encoding and Enhanced Attention}, 
  year={2024},
  volume={},
  number={},
  pages={1-12},
  doi={10.1109/TMM.2024.3369897}
}
```

## Support

For issues or questions:
1. Check the troubleshooting section above
2. Review CUDA_SETUP_GUIDE.md for detailed instructions
3. Check TRAINING_OUTPUT.md for expected behavior
4. Open an issue on GitHub

## License

This project is based on the original HINT implementation. Please refer to the LICENSE file for details.

## Acknowledgments

- Original HINT implementation by Chen et al.
- TORGO database for dysarthric speech data
- PyTorch and related libraries

---

**Quick Start Summary**:
1. Clone repo
2. Create virtual environment
3. Install dependencies (PyTorch + CUDA)
4. Verify CUDA works
5. Configure `checkpoints/config.yml` (set BATCH_SIZE)
6. Run `python train.py --path checkpoints`
7. Wait 5-17 hours depending on iterations
8. Test with `python test.py --path checkpoints`

Good luck with your training!
