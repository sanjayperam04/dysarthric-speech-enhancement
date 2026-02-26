# 🚀 Ready to Train HINT for Dysarthric Speech Enhancement

## ✅ Setup Complete!

### Dataset Summary:
- **Train**: 1,111 spectrograms (501 dysarthric + 610 control)
- **Test**: 415 spectrograms (177 dysarthric + 238 control)
- **Total**: 1,526 clean paired samples
- **Image size**: 256x256 RGB spectrograms

### Masks:
- **2,000 irregular masks** generated
- **Coverage**: 24.4% average (15-49% range)
- **Style**: Matches HINT paper (irregular shapes, moderate coverage)

### Training Strategy:
**Standard HINT Inpainting Approach:**
1. Take spectrogram (dysarthric OR control)
2. Apply random mask (create holes)
3. Model reconstructs the original
4. Model learns "good speech" patterns from control samples
5. When reconstructing dysarthric speech, naturally enhances it

---

## 🎯 Start Training

### Option 1: Quick Start (Recommended)
```bash
source hint_venv/bin/activate
python train.py --path checkpoints
```

### Option 2: With WandB Logging
```bash
source hint_venv/bin/activate
wandb login  # Enter your WandB API key
python train.py --path checkpoints
```

### Option 3: Custom Configuration
Edit `checkpoints/config.yml` to adjust:
- `BATCH_SIZE`: Default 4 (increase if you have more GPU memory)
- `MAX_ITERS`: Default 300,001 iterations
- `LR`: Learning rate (default 0.0001)
- `SAVE_INTERVAL`: Save model every N iterations (default 1000)

---

## 📊 Monitor Training

Training logs will show:
- Generator loss (gLoss)
- Discriminator loss (dLoss)
- L1 loss, Style loss, Content loss, Adversarial loss

Models saved in: `checkpoints/`

---

## 🧪 After Training - Test the Model

### Run inference on test set:
```bash
source hint_venv/bin/activate
python test.py --path checkpoints --output results
```

This will:
1. Load trained model
2. Apply masks to test spectrograms
3. Reconstruct them
4. Save results in `results/` folder

### Compare Results:
- Original dysarthric spectrogram
- Masked dysarthric spectrogram  
- Reconstructed spectrogram (should be enhanced!)

---

## 🎵 Convert Back to Audio

After getting enhanced spectrograms, you'll need to convert them back to .wav files using a vocoder (Griffin-Lim or neural vocoder like HiFi-GAN).

---

## ⚙️ Configuration Details

**Current config (`checkpoints/config.yml`):**
- MODE: 1 (training)
- MODEL: 2 (inpainting)
- MASK: 3 (external masks)
- BATCH_SIZE: 4
- INPUT_SIZE: 256
- MAX_ITERS: 300,001
- Learning rate: 0.0001

**File paths:**
- Train images: `./train_images.flist`
- Test images: `./test_images.flist`
- Masks: `./mask_list.flist`

---

## 💡 Tips

1. **Training time**: Expect several hours to days depending on GPU
2. **GPU memory**: If you get OOM errors, reduce BATCH_SIZE
3. **Checkpoints**: Models saved every 1000 iterations
4. **Early stopping**: Monitor losses - stop if they plateau

---

## 🐛 Troubleshooting

**CUDA out of memory:**
- Reduce BATCH_SIZE in config.yml

**Training too slow:**
- Check GPU is being used: `nvidia-smi`
- Increase BATCH_SIZE if you have memory

**Losses not decreasing:**
- Training might need more iterations
- Check if data is loading correctly

---

## 📁 Project Structure

```
HINT-main/
├── checkpoints/
│   └── config.yml          # Training configuration
├── logmel_256_colormap/
│   ├── train/              # 1,111 training spectrograms
│   └── test/               # 415 test spectrograms
├── masks/                  # 2,000 irregular masks
├── train_images.flist      # List of training images
├── test_images.flist       # List of test images
├── mask_list.flist         # List of masks
├── hint_venv/              # Python virtual environment
├── train.py                # Training script
├── test.py                 # Testing script
└── src/                    # HINT source code
```

---

## ✅ You're Ready!

Run this command to start training:
```bash
source hint_venv/bin/activate && python train.py --path checkpoints
```

Good luck! 🚀
