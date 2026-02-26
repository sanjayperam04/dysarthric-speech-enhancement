# Setup Instructions for HINT Dysarthric Speech Enhancement

## ✅ Step 3: Environment Setup (CURRENT STEP)

### Install Required Packages

You need to install Python dependencies. Run this command:

```bash
pip3 install -r requirements.txt
```

Or install individually:

```bash
pip3 install torch torchvision numpy Pillow opencv-python scikit-image scipy PyYAML imageio einops wandb
```

### After Installation

Once packages are installed, run:

```bash
python3 generate_masks.py
```

This will create 2,000 random masks for training.

---

## 📋 Progress So Far

✅ **Step 1: Data Cleanup** - COMPLETE
- Removed 20 mismatched files
- Clean dataset: 1,111 train + 415 test pairs

✅ **Step 2: Dataset Analysis** - COMPLETE  
- 678 dysarthric + 848 control samples
- All 50 words have both dysarthric and control speakers
- Perfect for enhancement training

✅ **Step 3a: File Lists** - COMPLETE
- Created train_images.flist
- Created test_images.flist

⏳ **Step 3b: Mask Generation** - IN PROGRESS
- Need to install dependencies
- Then generate 2,000 random masks

🔜 **Step 4: Configure HINT**
- Update config.yml with file paths
- Set training parameters

🔜 **Step 5: Start Training**
- Train HINT model
- Monitor progress

---

## Training Strategy

**Input:** Masked spectrogram (dysarthric OR control) + mask
**Target:** Original unmasked spectrogram
**Goal:** Model learns to reconstruct/enhance speech patterns

**Why this works:**
- Model learns "good speech" patterns from control samples
- When reconstructing dysarthric speech, it naturally enhances toward control-like patterns
- Inpainting forces the model to imagine better speech structure

---

## Next Command

After installing dependencies:
```bash
python3 generate_masks.py
```
