# HINT for Dysarthric Speech Enhancement

A modified implementation of HINT (High-quality INpainting Transformer) for enhancing dysarthric speech spectrograms using deep learning-based image inpainting techniques.

## Overview

This project adapts the HINT image inpainting model to improve dysarthric speech by treating spectrograms as images. The model learns to reconstruct masked regions of spectrograms, effectively learning patterns of typical speech that can be used to enhance dysarthric speech characteristics.

### Key Features

- ✅ Device-agnostic code (CUDA, MPS, CPU)
- ✅ Automatic GPU detection
- ✅ Memory-optimized for various GPU sizes
- ✅ Pre-configured for dysarthric speech spectrograms
- ✅ Comprehensive training and testing scripts
- ✅ Detailed documentation and guides

## Quick Start

```bash
# Clone repository
git clone https://github.com/YOUR_USERNAME/HINT-Dysarthric-Speech.git
cd HINT-Dysarthric-Speech

# Create virtual environment
python -m venv hint_venv
source hint_venv/bin/activate  # On Windows: hint_venv\Scripts\activate

# Install dependencies
pip install torch torchvision --index-url https://download.pytorch.org/whl/cu118
pip install numpy Pillow opencv-python scikit-image scipy PyYAML imageio einops wandb matplotlib lpips tqdm

# Start training
python train.py --path checkpoints
```

See [SETUP.md](SETUP.md) for detailed instructions.

## Dataset

This project uses the TORGO database of dysarthric speech:
- **Training**: 1,111 spectrograms (256x256 RGB)
- **Testing**: 415 spectrograms (256x256 RGB)
- **Speakers**: 8 dysarthric + 7 control speakers
- **Words**: 50 common words

**Note**: Dataset files are not included in this repository due to size. You'll need to:
1. Download the TORGO dataset
2. Generate spectrograms using the provided scripts
3. Place them in the `logmel_256_colormap/` directory

## Training Time

With 24GB CUDA GPU:
- **50,000 iterations**: ~5.5 hours (decent results)
- **100,000 iterations**: ~11 hours (good results)
- **150,000 iterations**: ~17 hours (best results)

## Results

After 1 epoch (1,111 iterations) on Mac M4:
- **PSNR**: 15.5 dB → 26.0 dB (+68%)
- **Generator Loss**: 1.118 → 0.257 (-77%)
- **MAE**: 0.173 → 0.047 (-73%)

See [TRAINING_OUTPUT.md](TRAINING_OUTPUT.md) for detailed results.

## Documentation

- **[SETUP.md](SETUP.md)** - Complete setup and installation guide
- **[CUDA_SETUP_GUIDE.md](CUDA_SETUP_GUIDE.md)** - Detailed CUDA GPU setup
- **[TRAINING_OUTPUT.md](TRAINING_OUTPUT.md)** - Example training output and analysis

## Model Architecture

HINT uses a transformer-based architecture with:
- **MPD**: Mask-aware Pixel-shuffle Downsampling
- **SCAL**: Spatially-activated Channel Attention
- **Multi-scale processing**: Encoder-decoder with skip connections
- **Adversarial training**: GAN-based discriminator

## Requirements

### Hardware
- GPU with 12GB+ VRAM (24GB recommended)
- 16GB+ RAM
- 50GB+ free disk space

### Software
- Python 3.7+
- CUDA 11.8+ (for GPU training)
- PyTorch 2.0+

## Configuration

Key settings in `checkpoints/config.yml`:

```yaml
MODE: 1              # 1: train, 2: test
BATCH_SIZE: 4        # Adjust based on GPU memory
MAX_ITERS: 100000    # Total training iterations
LR: 0.0001           # Learning rate
```

## Usage

### Training

```bash
python train.py --path checkpoints
```

### Testing

```bash
# Update config.yml: MODE: 2
python test.py --path checkpoints
```

### Resume Training

Training automatically resumes from the last checkpoint:

```bash
python train.py --path checkpoints
```

## Project Structure

```
HINT-main/
├── src/                    # Source code
├── checkpoints/            # Model checkpoints and config
├── main.py                 # Entry point
├── train.py                # Training script
├── test.py                 # Testing script
├── requirements.txt        # Dependencies
└── *.md                    # Documentation
```

## Troubleshooting

### CUDA Out of Memory
Reduce `BATCH_SIZE` in `checkpoints/config.yml`

### CUDA Not Detected
```bash
# Verify CUDA
nvidia-smi

# Reinstall PyTorch with CUDA
pip install torch torchvision --index-url https://download.pytorch.org/whl/cu118
```

See [SETUP.md](SETUP.md) for more troubleshooting tips.

## Citation

If you use this code, please cite the original HINT paper:

```bibtex
@ARTICLE{10458430,
  author={Chen, Shuang and Atapour-Abarghouei, Amir and Shum, Hubert P. H.},
  journal={IEEE Transactions on Multimedia}, 
  title={HINT: High-quality INpainting Transformer with Mask-Aware Encoding and Enhanced Attention}, 
  year={2024},
  doi={10.1109/TMM.2024.3369897}
}
```

## License

This project is based on the original HINT implementation. See LICENSE file for details.

## Acknowledgments

- Original HINT paper and implementation by Chen et al.
- TORGO database for dysarthric speech data
- PyTorch and related open-source libraries

## Links

- **Original HINT Paper**: https://arxiv.org/abs/2402.14185
- **Original HINT Repository**: https://github.com/ChrisChen1023/HINT
- **TORGO Database**: http://www.cs.toronto.edu/~complingweb/data/TORGO/torgo.html

---

**Status**: Ready for training on CUDA GPU

**Last Updated**: February 2026
