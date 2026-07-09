# 🖼️ Image-Based Text Encoder and Decoder

This project provides a simple image steganography tool that can encode and decode text messages inside images using two different methods:

- **🎨 Color Code Method**: Stores ASCII characters in the red channel of pixels along the top row of an image.
- **📍 Place Method**: Hides each character by setting the alpha channel of specific pixels along different vertical positions.

## ✨ Features

- ✅ Encode a message into an image
- ✅ Decode a hidden message from an image
- ✅ Choose between two encoding strategies
- ✅ Uses the Python Pillow library for image handling

## 🚀 How to Use

1. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

2. Run the main program:
   ```bash
   python main.py
   ```

3. Choose a method:
   - `color` for color-based encoding and decoding
   - `place` for position-based encoding and decoding

4. Follow the prompts to encode or decode a message.

## 📁 Project Structure

```
Text_Encoder_And_Decoder/
├── main.py
├── requirements.txt
├── LICENSE.txt
├── README.md
├── encoder_and_decoder_by_color_code/
│   ├── __init__.py
│   ├── color_main.py
│   ├── encoder.py
│   └── decoder.py
├── encoder_and_decoder_by_place/
│   ├── __init__.py
│   ├── place_main.py
│   ├── encoder.py
│   └── decoder.py
└── samples/
    ├── school-of-athens.jpg (Original Image)
    ├── color_encoded.jpg (Color Method - Encoded)
    ├── color_encoded_zoomed.png (Color Method - Zoomed)
    ├── place_encoded.png (Place Method - Encoded)
    └── place_encoded_zoomed.png (Place Method - Zoomed)
```

## 🎯 Sample Results

### Original Image
<img src="samples/school-of-athens.jpg" width="400" alt="Original Image - School of Athens">

---

### 🎨 Color Code Method Example

The color method encodes the message "Hello World!" by storing ASCII values in the red channel of the top row pixels.

**Encoded Image:**
<img src="samples/color_encoded.jpg" width="400" alt="Color Encoded">

**Zoomed View (Top Row):**
<img src="samples/color_encoded_zoomed.png" width="400" alt="Color Encoded Zoomed">

---

### 📍 Place Method Example

The place method encodes the message "Hello World!" by modifying the alpha channel at specific positions.

> ⚠️ **Note:** In the place method, finding encoded pixels is challenging due to subtle alpha channel changes. Therefore, the zoomed view below highlights the **last encoded pixel position** with a white marker (255, 255, 255, 255) for demonstration purposes.

**Encoded Image:**
<img src="samples/place_encoded.png" width="400" alt="Place Encoded">

**Zoomed View (Last Encoded Pixel Marked):**
<img src="samples/place_encoded_zoomed.png" width="400" alt="Place Encoded Zoomed">

---

## 📝 Technical Notes

- The **Color Code Method** saves output as `encoded_image.jpg`
- The **Place Method** requires image height ≥ 377 pixels and saves output as `encoded_image.png`
- The tool expects images to be accessible by filename or full path
- Both methods preserve the original image quality for stealth encoding

## 📦 Requirements

- Python 3.x
- Pillow 12.0.0 (for image processing)

## 👨🏻‍💻 Author

Created by Mani Arab

If you find this project useful, feel free to ⭐ the repo or fork it!
---

## ⚖️ License

This project is released under the MIT License, so you can freely use, modify, and share it.


