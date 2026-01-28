'''
Ghailan Fadah
CS5130
12/2/25
Program uses gradio as well as linear algerba to allow a user to upload an image
and try to best recreate that image from a chosen tile style.
'''

import numpy as np
import gradio as gr
from PIL import Image, ImageDraw
import time
from skimage.metrics import structural_similarity as ssim
import colorsys

def generate_checkerboard_tiles(tile_size=16, checker_size=4):
    """
    Generate checkerboard pattern tiles with various colors.
    """
    tiles = {}
    colors = []
    
    # Generate base colors using HSV
    for h in np.linspace(0, 1, 8)[:-1]:
        for s in [0.5, 1.0]:
            for v in [0.5, 1.0]:
                rgb = tuple(int(c * 255) for c in colorsys.hsv_to_rgb(h, s, v))
                colors.append(rgb)
    
    # Add grayscale
    for g in np.linspace(0, 255, 8):
        colors.append((int(g), int(g), int(g)))
    
    for color in colors:
        tile = Image.new('RGB', (tile_size, tile_size), color)
        pixels = np.array(tile)
        
        # Create checkerboard pattern
        # Secondary color is lighter or darker version
        secondary = tuple(min(255, max(0, c + 60)) for c in color)
        
        for y in range(tile_size):
            for x in range(tile_size):
                # Determine checker cell
                checker_x = x // checker_size
                checker_y = y // checker_size
                if (checker_x + checker_y) % 2 == 0:
                    pixels[y, x] = secondary
        
        tiles[color] = pixels
    
    return tiles

def generate_gradient_tiles(tile_size=16, gradient_type="horizontal"):
    """
    Generate gradient pattern tiles.
    gradient_type: "horizontal", "vertical", "radial", or "diagonal"
    """
    tiles = {}
    colors = []
    
    # Generate base colors
    for h in np.linspace(0, 1, 8)[:-1]:
        for s in [0.5, 1.0]:
            for v in [0.5, 1.0]:
                rgb = tuple(int(c * 255) for c in colorsys.hsv_to_rgb(h, s, v))
                colors.append(rgb)
    
    # Add grayscale
    for g in np.linspace(32, 224, 8):
        colors.append((int(g), int(g), int(g)))
    
    for color in colors:
        tile = np.zeros((tile_size, tile_size, 3), dtype=np.uint8)
        
        # Secondary color (lighter version)
        secondary = tuple(min(255, c + 80) for c in color)
        
        for y in range(tile_size):
            for x in range(tile_size):
                if gradient_type == "horizontal":
                    t = x / (tile_size - 1)
                elif gradient_type == "vertical":
                    t = y / (tile_size - 1)
                elif gradient_type == "diagonal":
                    t = (x + y) / (2 * (tile_size - 1))
                else:  # radial
                    cx, cy = tile_size / 2, tile_size / 2
                    dist = np.sqrt((x - cx)**2 + (y - cy)**2)
                    max_dist = np.sqrt(2) * tile_size / 2
                    t = min(1.0, dist / max_dist)
                
                # Interpolate between colors
                r = int(color[0] * (1 - t) + secondary[0] * t)
                g = int(color[1] * (1 - t) + secondary[1] * t)
                b = int(color[2] * (1 - t) + secondary[2] * t)
                tile[y, x] = [r, g, b]
        
        tiles[color] = tile
    
    return tiles


def generate_color_tiles(tile_size=16, num_colors=64):
    """
    general tile mapping that covers the color spec
    """
    tiles = {}
    colors = []
    
    # 
    for h in np.linspace(0, 1, int(np.sqrt(num_colors)) + 1)[:-1]:
        for s in [0.3, 0.7, 1.0]:
            for v in [0.3, 0.6, 1.0]:
                rgb = tuple(int(c * 255) for c in colorsys.hsv_to_rgb(h, s, v))
                colors.append(rgb)
    
    # grayscale colors
    for g in np.linspace(0, 255, 16):
        colors.append((int(g), int(g), int(g)))
    
    # Create tiles for each color
    for color in colors:
        tile = Image.new('RGB', (tile_size, tile_size), color)
        tiles[color] = np.array(tile)
    
    return tiles

def generate_pattern_tiles(tile_size=16, num_patterns=64):
    """
    Generate patterned tiles 
    """
    tiles = {}
    colors = []
    
    # Generate base colors
    for h in np.linspace(0, 1, 8)[:-1]:
        for s in [0.5, 1.0]:
            for v in [0.5, 1.0]:
                rgb = tuple(int(c * 255) for c in colorsys.hsv_to_rgb(h, s, v))
                colors.append(rgb)
    
    # Add grayscale
    for g in np.linspace(0, 255, 8):
        colors.append((int(g), int(g), int(g)))
    
    for color in colors:
        # Solid tile
        tile = Image.new('RGB', (tile_size, tile_size), color)
        tiles[color] = np.array(tile)
        
        # Horizontal stripes variant
        stripe_color = tuple(min(255, c + 30) for c in color)
        tile_stripe = Image.new('RGB', (tile_size, tile_size), color)
        draw = ImageDraw.Draw(tile_stripe)
        for y in range(0, tile_size, 4):
            draw.rectangle([0, y, tile_size, y+1], fill=stripe_color)
        tiles[(color[0]+1, color[1], color[2])] = np.array(tile_stripe)
    
    return tiles

def generate_emoji_style_tiles(tile_size=16):
    """
    Generate simple iconic/emoji-style tiles.
    """
    tiles = {}
    
    # Base colors for emoji-style tiles
    colors = [
        (255, 0, 0), (0, 255, 0), (0, 0, 255),
        (255, 255, 0), (255, 0, 255), (0, 255, 255),
        (255, 128, 0), (128, 0, 255), (0, 128, 255),
        (255, 255, 255), (128, 128, 128), (0, 0, 0),
        (255, 192, 203), (144, 238, 144), (173, 216, 230),
        (255, 218, 185), (221, 160, 221), (176, 224, 230)
    ]
    
    # Add more color variations
    for base in [(255, 0, 0), (0, 255, 0), (0, 0, 255)]:
        for factor in [0.25, 0.5, 0.75]:
            color = tuple(int(c * factor) for c in base)
            colors.append(color)
    
    for color in colors:
        # Circle tile
        tile = Image.new('RGB', (tile_size, tile_size), (255, 255, 255))
        draw = ImageDraw.Draw(tile)
        margin = tile_size // 8
        draw.ellipse([margin, margin, tile_size-margin, tile_size-margin], fill=color)
        tiles[color] = np.array(tile)
    
    return tiles


def quantize_colors(image, num_colors=32):
    """
    Apply color quantization
    """
    return image.quantize(colors=num_colors, method=Image.Quantize.MEDIANCUT).convert('RGB')

def preprocess_image(image, max_size=512):
    """
    Preprocess image: convert to RGB and resize while maintaining aspect ratio.
    """
    if isinstance(image, np.ndarray):
        image = Image.fromarray(image)
    
    image = image.convert('RGB')
    
    # Resize maintaining aspect ratio
    w, h = image.size
    if max(w, h) > max_size:
        ratio = max_size / max(w, h)
        new_size = (int(w * ratio), int(h * ratio))
        image = image.resize(new_size, Image.Resampling.LANCZOS)
    
    return image

def divide_into_grid_vectorized(image_array, grid_size):
    """
    Divide image into grid cells and compute average color for each cell.
    
    """
    h, w, c = image_array.shape
    
    # Calculate cell dimensions
    cell_h = h // grid_size
    cell_w = w // grid_size
    
    # Crop image to fit grid exactly
    cropped_h = cell_h * grid_size
    cropped_w = cell_w * grid_size
    cropped = image_array[:cropped_h, :cropped_w]
    
    # Reshape to isolate grid cells
    # Shape: (grid_size, cell_h, grid_size, cell_w, 3)
    reshaped = cropped.reshape(grid_size, cell_h, grid_size, cell_w, c)
    
    # Compute mean color for each cell
    # Result shape: (grid_size, grid_size, 3)
    avg_colors = reshaped.mean(axis=(1, 3)).astype(np.uint8)
    
    return avg_colors, (cell_h, cell_w), (cropped_h, cropped_w)

def divide_into_grid_loop(image_array, grid_size):
    """
    Loop-based implementation for comparison
    """
    h, w, c = image_array.shape
    cell_h = h // grid_size
    cell_w = w // grid_size
    
    avg_colors = np.zeros((grid_size, grid_size, 3), dtype=np.uint8)
    
    for i in range(grid_size):
        for j in range(grid_size):
            y1, y2 = i * cell_h, (i + 1) * cell_h
            x1, x2 = j * cell_w, (j + 1) * cell_w
            cell = image_array[y1:y2, x1:x2]
            avg_colors[i, j] = cell.mean(axis=(0, 1))
    
    return avg_colors, (cell_h, cell_w), (cell_h * grid_size, cell_w * grid_size)

def find_closest_tile_vectorized(avg_colors, tile_colors):
    """
    Find the closest tile for each grid cell using vectorized operations.
    """
   
    
    grid_h, grid_w, _ = avg_colors.shape
    avg_flat = avg_colors.reshape(-1, 3).astype(np.float32)  
    tile_colors = np.array(tile_colors).astype(np.float32) 
    
    # Compute squared distances using broadcasting
    # diff shape: (grid_h*grid_w, num_tiles, 3)
    diff = avg_flat[:, np.newaxis, :] - tile_colors[np.newaxis, :, :]
    distances = np.sum(diff ** 2, axis=2)  
    
    # Find closest tile index for each cell
    closest_indices = np.argmin(distances, axis=1) 
    
    return closest_indices.reshape(grid_h, grid_w)

def reconstruct_mosaic(closest_indices, tiles, tile_list):
    """
    Reconstruct the mosaic image from tile indices.
    """
    grid_h, grid_w = closest_indices.shape
   
    
    # Get tile size from first tile
    first_tile = tiles[tile_list[0]]
    tile_h, tile_w = first_tile.shape[:2]
    
    # Scale factor if tile size differs from cell size
    output_h = grid_h * tile_h
    output_w = grid_w * tile_w
    
    mosaic = np.zeros((output_h, output_w, 3), dtype=np.uint8)
    
    for i in range(grid_h):
        for j in range(grid_w):
            tile_idx = closest_indices[i, j]
            tile_color = tile_list[tile_idx]
            tile = tiles[tile_color]
            
            y1, y2 = i * tile_h, (i + 1) * tile_h
            x1, x2 = j * tile_w, (j + 1) * tile_w
            mosaic[y1:y2, x1:x2] = tile
    
    return mosaic

def calculate_mse(original, mosaic):
    """Calculate Mean Squared Error between original and mosaic."""
    # Resize mosaic to match original if needed
    if original.shape != mosaic.shape:
        mosaic_pil = Image.fromarray(mosaic)
        mosaic_pil = mosaic_pil.resize((original.shape[1], original.shape[0]), Image.Resampling.LANCZOS)
        mosaic = np.array(mosaic_pil)
    
    mse = np.mean((original.astype(float) - mosaic.astype(float)) ** 2)
    return mse

def calculate_ssim(original, mosaic):
    """Calculate Structural Similarity Index between original and mosaic."""
    # Resize mosaic to match original if needed
    if original.shape != mosaic.shape:
        mosaic_pil = Image.fromarray(mosaic)
        mosaic_pil = mosaic_pil.resize((original.shape[1], original.shape[0]), Image.Resampling.LANCZOS)
        mosaic = np.array(mosaic_pil)
    
    # Convert to grayscale for SSIM
    original_gray = np.mean(original, axis=2)
    mosaic_gray = np.mean(mosaic, axis=2)
    
    score = ssim(original_gray, mosaic_gray, data_range=255)
    return score

def create_mosaic(image, grid_size=32, tile_style="Solid Colors", 
                  apply_quantization=False, num_quantize_colors=32,
                  compare_performance=False):
    """
    Main function to create mosaic from input image.
    """
    if image is None:
        return None, "Please upload an image."
    
    results = []
    
    # Preprocess
    start_total = time.time()
    
    pil_image = preprocess_image(image)
    
    if apply_quantization:
        pil_image = quantize_colors(pil_image, num_quantize_colors)
    
    image_array = np.array(pil_image)
    
    # Generate tiles based on style
    tile_size = max(8, 512 // grid_size)  
    
    if tile_style == "Solid Colors":
        tiles = generate_color_tiles(tile_size)
    elif tile_style == "Patterns":
        tiles = generate_pattern_tiles(tile_size)
    elif tile_style == "Gradient":
        tiles = generate_gradient_tiles(tile_size)
    elif tile_style == "Checkerboard":
        tiles = generate_checkerboard_tiles(tile_size)
    else:  # Emoji Style
        tiles = generate_emoji_style_tiles(tile_size)
    
    tile_list = list(tiles.keys())
    tile_colors = np.array(tile_list)
    
    # Divide into grid (vectorized)
    start_grid = time.time()
    avg_colors, cell_size, cropped_dims = divide_into_grid_vectorized(image_array, grid_size)
    grid_time_vec = time.time() - start_grid
    
    # Find closest tiles
    start_match = time.time()
    closest_indices = find_closest_tile_vectorized(avg_colors, tile_colors)
    match_time = time.time() - start_match
    
    # Reconstruct mosaic
    start_recon = time.time()
    mosaic = reconstruct_mosaic(closest_indices, tiles, tile_list)
    recon_time = time.time() - start_recon
    
    total_time = time.time() - start_total
    
    # Crop original for fair comparison
    cropped_original = image_array[:cropped_dims[0], :cropped_dims[1]]
    
    # Calculate metrics
    mse = calculate_mse(cropped_original, mosaic)
    ssim_score = calculate_ssim(cropped_original, mosaic)
    
    # Build results string
    results.append("=" * 50)
    results.append("MOSAIC GENERATION RESULTS")
    results.append("=" * 50)
    results.append(f"\n IMAGE INFO:")
    results.append(f"   Original size: {image_array.shape[1]}x{image_array.shape[0]}")
    results.append(f"   Grid size: {grid_size}x{grid_size}")
    results.append(f"   Cell size: {cell_size[1]}x{cell_size[0]} pixels")
    results.append(f"   Tile style: {tile_style}")
    results.append(f"   Number of tiles: {len(tiles)}")
    
    results.append(f"\n PERFORMANCE (Vectorized):")
    results.append(f"   Grid division: {grid_time_vec*1000:.2f} ms")
    results.append(f"   Tile matching: {match_time*1000:.2f} ms")
    results.append(f"   Reconstruction: {recon_time*1000:.2f} ms")
    results.append(f"   Total time: {total_time*1000:.2f} ms")
    
    # Compare with loop-based if requested
    if compare_performance:
        start_loop = time.time()
        avg_colors_loop, _, _ = divide_into_grid_loop(image_array, grid_size)
        grid_time_loop = time.time() - start_loop
        
        results.append(f"\n⚡ VECTORIZED vs LOOP COMPARISON:")
        results.append(f"   Vectorized grid division: {grid_time_vec*1000:.2f} ms")
        results.append(f"   Loop-based grid division: {grid_time_loop*1000:.2f} ms")
        results.append(f"   Speedup: {grid_time_loop/grid_time_vec:.2f}x")
    
    results.append(f"\n QUALITY METRICS:")
    results.append(f"   MSE: {mse:.2f}")
    results.append(f"   SSIM: {ssim_score:.4f} (1.0 = perfect match)")
    
    if ssim_score > 0.7:
        results.append("High visual similarity")
    elif ssim_score > 0.5:
        results.append("Moderate visual similarity")
    else:
        results.append("Low similarity (try smaller grid)")
    
    results.append("\n" + "=" * 50)
    
    return mosaic, "\n".join(results)

def run_performance_analysis(image):
    """
    Run performance analysis across different grid sizes.
    """
    if image is None:
        return "Please upload an image first."
    
    pil_image = preprocess_image(image)
    image_array = np.array(pil_image)
    
    results = []
    results.append("=" * 60)
    results.append("PERFORMANCE ANALYSIS ACROSS GRID SIZES")
    results.append("=" * 60)
    results.append(f"Image size: {image_array.shape[1]}x{image_array.shape[0]}")
    results.append("")
    
    grid_sizes = [8, 16, 32, 64, 128]
    
    for grid_size in grid_sizes:
        if grid_size > min(image_array.shape[:2]):
            continue
            
        tiles = generate_color_tiles(max(4, 256 // grid_size))
        tile_list = list(tiles.keys())
        tile_colors = np.array(tile_list)
        
        # Vectorized timing
        start = time.time()
        avg_colors, cell_size, _ = divide_into_grid_vectorized(image_array, grid_size)
        closest_indices = find_closest_tile_vectorized(avg_colors, tile_colors)
        mosaic = reconstruct_mosaic(closest_indices, tiles, tile_list)
        vec_time = time.time() - start
        
        # Loop timing (grid division only)
        start = time.time()
        _, _, _ = divide_into_grid_loop(image_array, grid_size)
        loop_time = time.time() - start
        
        results.append(f"Grid {grid_size}x{grid_size}:")
        results.append(f"   Total cells: {grid_size*grid_size}")
        results.append(f"   Vectorized total: {vec_time*1000:.2f} ms")
        results.append(f"   Loop grid division: {loop_time*1000:.2f} ms")
        results.append(f"   Speedup (grid div): {loop_time/(vec_time/3):.2f}x")
        results.append("")
    
    results.append("=" * 60)
    results.append("ANALYSIS:")
    results.append("- Larger grids = more cells = longer processing")
    results.append("- Vectorized operations scale better than loops")
    results.append("- Optimal grid size depends on image detail needs")
    results.append("=" * 60)
    
    return "\n".join(results)

def create_interface():
    """Create the Gradio interface."""
    
    with gr.Blocks(title="Interactive Image Mosaic Generator", theme=gr.themes.Soft()) as demo:
        gr.Markdown("""
        #  Interactive Image Mosaic Generator
        
        Transform your images into beautiful mosaics using small tiles!
        Upload an image, adjust the parameters, and see the magic happen.
        """)
        
        with gr.Row():
            with gr.Column(scale=1):
                input_image = gr.Image(label="Upload Image", type="numpy")
                
                with gr.Group():
                    gr.Markdown("###  Parameters")
                    
                    grid_size = gr.Slider(
                        minimum=8, maximum=128, value=32, step=8,
                        label="Grid Size",
                        info="Number of tiles per row/column"
                    )
                    
                    tile_style = gr.Radio(
                        choices=["Solid Colors", "Patterns", "Emoji Style", "Gradient", "Checkerboard"],
                        value="Solid Colors",
                        label="Tile Style"
                    )
                    
                    apply_quantization = gr.Checkbox(
                        label="Apply Color Quantization",
                        value=False,
                        info="Simplify colors before processing"
                    )
                    
                    num_colors = gr.Slider(
                        minimum=8, maximum=64, value=32, step=8,
                        label="Quantization Colors",
                        visible=False
                    )
                    
                    compare_perf = gr.Checkbox(
                        label="Compare Vectorized vs Loop Performance",
                        value=False
                    )
                
                generate_btn = gr.Button(" Generate Mosaic", variant="primary")
                analyze_btn = gr.Button(" Run Performance Analysis")
            
            with gr.Column(scale=1):
                output_image = gr.Image(label="Mosaic Output")
                output_text = gr.Textbox(
                    label="Results & Metrics",
                    lines=20,
                    max_lines=30
                )
        
        # Show/hide quantization slider
        apply_quantization.change(
            fn=lambda x: gr.update(visible=x),
            inputs=[apply_quantization],
            outputs=[num_colors]
        )
        
        # Generate mosaic
        generate_btn.click(
            fn=create_mosaic,
            inputs=[input_image, grid_size, tile_style, apply_quantization, 
                   num_colors, compare_perf],
            outputs=[output_image, output_text]
        )
        
        # Performance analysis
        analyze_btn.click(
            fn=run_performance_analysis,
            inputs=[input_image],
            outputs=[output_text]
        )
        
    
    return demo

if __name__ == "__main__":
    demo = create_interface()
    demo.launch(share=True)