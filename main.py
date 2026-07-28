import argparse
import os
import sys
import qrcode

def generate_qr(url: str, output_dir: str = "qr_codes"):
    os.makedirs(output_dir, exist_ok=True)
    os.makedirs("logs", exist_ok=True)
    
    # Generate QR Code
    qr = qrcode.QRCode(
        version=1,
        error_correction=qrcode.constants.ERROR_CORRECT_L,
        box_size=10,
        border=4,
    )
    qr.add_data(url)
    qr.make(fit=True)

    img = qr.make_image(fill_color="black", back_color="white")
    
    # Save QR Code Image
    file_name = "qrcode.png"
    file_path = os.path.join(output_dir, file_name)
    img.save(file_path)
    
    log_msg = f"Successfully generated QR code for '{url}' saved to '{file_path}'"
    print(log_msg)
    
    # Log event
    with open(os.path.join("logs", "app.log"), "a", encoding="utf-8") as f:
        f.write(f"{log_msg}\n")

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Generate a QR code for a given URL.")
    parser.add_argument("--url", type=str, default="http://github.com/kaw393939", help="The URL to encode into the QR code")
    args = parser.parse_args()
    
    generate_qr(args.url)