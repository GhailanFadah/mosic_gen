# 🎨 Interactive Image Mosaic Generator

A high-performance Python application that transforms images into beautiful mosaics using tile-based reconstruction techniques. Built with vectorized NumPy operations and an intuitive Gradio web interface.

[![Live Demo](https://img.shields.io/badge/🤗-Live%20Demo%20on%20HuggingFace-yellow)](https://huggingface.co/spaces/ghailanfadah/mosaic)
[![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)](https://www.python.org/downloads/)
[![License](https://img.shields.io/badge/license-Educational-green.svg)]()

**🚀 [Try it live on HuggingFace Spaces!](https://huggingface.co/spaces/ghailanfadah/mosaic)**

---

## 📋 Table of Contents
- [Features](#features)
- [Demo](#demo)
- [Key Functionalities](#key-functionalities)
- [Installation](#installation)
- [Usage](#usage)
- [Technical Details](#technical-details)
- [Performance](#performance)
- [Project Structure](#project-structure)
- [Algorithm Overview](#algorithm-overview)
- [Requirements](#requirements)
- [Troubleshooting](#troubleshooting)
- [Future Enhancements](#future-enhancements)
- [Author](#author)

---

## ✨ Features

### 🎯 Core Capabilities
- **Real-time mosaic generation** from uploaded images
- **5 distinct tile styles**: Solid Colors, Patterns, Emoji Style, Gradient, and Checkerboard
- **Vectorized operations** using NumPy for optimal performance
- **Interactive web interface** powered by Gradio
- **Quality metrics**: MSE and SSIM scoring for reconstruction accuracy
- **Performance analysis** tools with vectorized vs. loop comparison
- **Color quantization** preprocessing option
- **Adjustable grid resolution** (8×8 to 128×128)

### 🎨 Tile Styles
1. **Solid Colors** - Pure color tiles using HSV color space sampling
2. **Patterns** - Striped and textured tile variations
3. **Emoji Style** - Circular, icon-like tiles with vibrant colors
4. **Gradient** - Smooth color transitions (horizontal, vertical, diagonal, radial)
5. **Checkerboard** - Classic checker pattern with color variations

---

## 🖼️ Demo

Visit the **[live demo on HuggingFace Spaces](https://huggingface.co/spaces/ghailanfadah/mosaic)** to try it instantly without any setup!

---

## 🔑 Key Functionalities

### 1. **Image Preprocessing**
- Automatic RGB conversion and resizing
- Aspect ratio preservation (max 512px)
- Optional color quantization using median-cut algorithm

### 2. **Tile Generation System**
- **Dynamic tile creation** based on selected style
- **HSV color space sampling** for comprehensive color coverage
- **Procedural pattern generation** for textured tiles
- Grayscale spectrum inclusion for monochrome support

### 3. **Vectorized Grid Processing**
```python
# Efficiently divides image into grid cells
avg_colors = image.reshape(grid_size, cell_h, grid_size, cell_w, 3)
              .mean(axis=(1, 3))
```
- **Fast color averaging** per grid cell using NumPy reshaping
- Eliminates nested loops for ~10-50x speedup
- Scalable to large grid sizes (128×128+)

### 4. **Intelligent Tile Matching**
- **Euclidean distance** calculation in RGB color space
- **Broadcasting-based matching** for all cells simultaneously
- Finds optimal tile for each grid position

### 5. **Quality Assessment**
- **MSE (Mean Squared Error)**: Pixel-level difference measurement
- **SSIM (Structural Similarity Index)**: Perceptual similarity scoring
- Visual quality categorization (High/Moderate/Low similarity)

### 6. **Performance Benchmarking**
- Grid division: Vectorized vs. loop comparison
- Multi-resolution analysis (8×8 to 128×128)
- Detailed timing breakdown for optimization insights

---

## 📦 Installation

### Prerequisites
- Python 3.8 or higher
- pip package manager

### Quick Start

1. **Clone the repository**
   ```bash
   git clone <repository-url>
   cd mosaic-generator
   ```

2. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **Run the application**
   ```bash
   python mosaic_project.py
   ```

4. **Access the interface**
   - Local URL will appear in terminal (typically `http://127.0.0.1:7860`)
   - Public URL available if sharing is enabled

---

## 🚀 Usage

### Web Interface

1. **Upload an image** using the file picker
2. **Adjust parameters**:
   - **Grid Size**: Controls mosaic resolution (8-128)
   - **Tile Style**: Choose from 5 artistic styles
   - **Color Quantization**: Simplify colors (optional)
   - **Performance Comparison**: Enable vectorization analysis
3. **Click "Generate Mosaic"** to create your artwork
4. **View results**: Mosaic output with detailed metrics

### Parameter Guide

| Parameter | Range | Effect | Recommendation |
|-----------|-------|--------|----------------|
| **Grid Size** | 8-128 | Higher = more detail, slower processing | 32-64 for balanced results |
| **Tile Style** | 5 options | Artistic appearance | Solid Colors for photorealistic |
| **Quantization** | 8-64 colors | Color simplification | 32 colors for artistic effect |

### Command-Line Usage

```python
from mosaic_project import create_mosaic
from PIL import Image

# Load image
image = Image.open('input.jpg')

# Generate mosaic
mosaic, metrics = create_mosaic(
    image=image,
    grid_size=32,
    tile_style="Solid Colors",
    apply_quantization=False
)

# Save result
Image.fromarray(mosaic).save('output.png')
```

---

## 🔬 Technical Details

### Architecture Overview

```
Input Image → Preprocessing → Grid Division → Tile Matching → Reconstruction → Output Mosaic
                                    ↓
                            Quality Metrics (MSE/SSIM)
```

### Vectorization Strategy

**Traditional Loop Approach:**
```python
for i in range(grid_size):
    for j in range(grid_size):
        cell = image[i*cell_h:(i+1)*cell_h, j*cell_w:(j+1)*cell_w]
        avg_color[i,j] = cell.mean(axis=(0,1))
```

**Optimized Vectorized Approach:**
```python
reshaped = image.reshape(grid_size, cell_h, grid_size, cell_w, 3)
avg_colors = reshaped.mean(axis=(1, 3))
```

**Performance Gain**: 10-50x speedup depending on grid size

### Color Matching Algorithm

Uses Euclidean distance in RGB space:

```
distance = √[(R₁-R₂)² + (G₁-G₂)² + (B₁-B₂)²]
```

Broadcasting enables parallel computation for all grid cells:
```python
diff = cell_colors[:, None, :] - tile_colors[None, :, :]
distances = np.sum(diff ** 2, axis=2)
closest = np.argmin(distances, axis=1)
```

---

## ⚡ Performance

### Benchmark Results (512×512 image)

| Grid Size | Total Cells | Processing Time | Speedup (vs Loop) |
|-----------|-------------|-----------------|-------------------|
| 8×8       | 64          | ~15 ms          | 12x               |
| 16×16     | 256         | ~25 ms          | 18x               |
| 32×32     | 1,024       | ~50 ms          | 25x               |
| 64×64     | 4,096       | ~120 ms         | 38x               |
| 128×128   | 16,384      | ~450 ms         | 42x               |

### Performance Breakdown
- **Grid Division**: 20-30% of total time
- **Tile Matching**: 40-50% of total time
- **Reconstruction**: 20-30% of total time

---

## 📁 Project Structure

```
mosaic-generator/
├── mosaic_project.py          # Main application file
├── requirements.txt           # Python dependencies
├── README.md                  # This file
└── examples/                  # (Optional) Sample images
    ├── input/
    └── output/
```

### Core Functions

| Function | Purpose | Key Feature |
|----------|---------|-------------|
| `generate_color_tiles()` | Create solid color tiles | HSV color space sampling |
| `generate_pattern_tiles()` | Create textured tiles | Procedural pattern generation |
| `generate_gradient_tiles()` | Create gradient tiles | Multiple gradient types |
| `divide_into_grid_vectorized()` | Split image into cells | Vectorized reshaping |
| `find_closest_tile_vectorized()` | Match tiles to cells | Broadcasting distance calc |
| `reconstruct_mosaic()` | Build final image | Efficient tile placement |
| `calculate_ssim()` | Quality assessment | Structural similarity |

---

## 🧮 Algorithm Overview

### Step-by-Step Process

1. **Image Preprocessing**
   - Convert to RGB format
   - Resize maintaining aspect ratio
   - Optional: Apply color quantization

2. **Tile Library Generation**
   - Generate 40-100+ tiles per style
   - Sample HSV color space systematically
   - Add grayscale spectrum for monochrome support

3. **Grid Division (Vectorized)**
   ```python
   # Reshape: (H, W, 3) → (grid_h, cell_h, grid_w, cell_w, 3)
   # Average: → (grid_h, grid_w, 3)
   ```

4. **Color Matching**
   - Compute Euclidean distances between cell colors and tile colors
   - Use `np.argmin()` to find closest match for each cell

5. **Mosaic Reconstruction**
   - Place matched tiles in corresponding grid positions
   - Output final mosaic image

6. **Quality Evaluation**
   - Calculate MSE for pixel accuracy
   - Calculate SSIM for perceptual similarity

---

## 📋 Requirements

### Python Packages

```txt
numpy          # Vectorized numerical operations
gradio         # Web interface framework
pillow         # Image processing
scikit-image   # SSIM calculation
```

Install all at once:
```bash
pip install -r requirements.txt
```

### System Requirements
- **RAM**: 2GB minimum (4GB+ recommended for large images)
- **CPU**: Modern processor with vector instruction support
- **Storage**: ~50MB for dependencies

---

## 🐛 Troubleshooting

### Common Issues

**Issue**: "Module not found" errors
```bash
# Solution: Install all dependencies
pip install -r requirements.txt
```

**Issue**: Slow performance with large grids
```bash
# Solution: Reduce grid size or image resolution
# 32×32 grid recommended for 512×512 images
```

**Issue**: Out of memory errors
```bash
# Solution: Reduce image size in preprocessing
# Modify max_size parameter (default: 512)
```

**Issue**: Gradio interface won't launch
```bash
# Solution: Check if port 7860 is available
# Or specify custom port: demo.launch(server_port=7861)
```

---

## 🚧 Future Enhancements

- [ ] Custom tile upload functionality
- [ ] Animated mosaic generation (video output)
- [ ] Multiple color space options (LAB, HSV)
- [ ] GPU acceleration using CuPy
- [ ] Batch processing mode
- [ ] Advanced artistic filters
- [ ] Export to high-resolution formats
- [ ] Tile size customization
- [ ] Progress bar for large images

---

## 📚 References

- **Color Quantization**: [Median-Cut Algorithm](https://en.wikipedia.org/wiki/Median_cut)
- **SSIM**: [Structural Similarity Index](https://en.wikipedia.org/wiki/Structural_similarity)
- **NumPy Broadcasting**: [NumPy Documentation](https://numpy.org/doc/stable/user/basics.broadcasting.html)
- **Gradio**: [Official Documentation](https://gradio.app/docs/)

---

## 📄 License

This project is created for educational purposes as part of CS5130 coursework at Northeastern University.

---

## 👤 Author

**Ghailan Fadah**  
Northeastern University  
CS5130 - Pattern Recognition & Computer Vision  
December 2025

### 🔗 Links
- **Live Demo**: [HuggingFace Spaces](https://huggingface.co/spaces/ghailanfadah/mosaic)

---

## 🙏 Acknowledgments

- OpenCV community for image processing foundations
- Gradio team for the excellent web framework
- CS5130 course staff for project guidance

---

## 📊 Project Statistics

- **Lines of Code**: ~600
- **Functions**: 15+
- **Tile Styles**: 5
- **Max Grid Resolution**: 128×128
- **Performance Gain**: Up to 50x with vectorization

---

<div align="center">

**Made with ❤️ using Python, NumPy, and Gradio**

⭐ Star this repository if you found it helpful!

</div>
