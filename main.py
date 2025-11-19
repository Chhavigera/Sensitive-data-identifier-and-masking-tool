import os
from scanner import scan_text
from masker import mask_data
from utils import read_file, write_file
from datetime import datetime

def log(message):
    """Append logs to logs/scan_log.txt"""
    log_folder = "logs"
    if not os.path.exists(log_folder):
        os.makedirs(log_folder)
    with open(os.path.join(log_folder, "scan_log.txt"), "a", encoding="utf-8") as log_file:
        log_file.write(f"{datetime.now()} - {message}\n")

def main():
    print("\n=== Secure Data Classification & Masking Tool ===\n")

    # --------------- ASK USER FOR FILE PATH ----------------
    file_path = input("Paste the FULL file path to scan: ").strip().strip('"').strip("'")

    # Normalize path so Windows special characters don't break
    file_path = os.path.normpath(file_path)

    # --------------- CHECK IF FILE EXISTS ------------------
    if not os.path.isfile(file_path):
        print(f"\n❌ File not found! Could not access:\n{file_path}")
        return

    # --------------- READ FILE ----------------------------
    text = read_file(file_path)
    if text is None:
        print("\n❌ Could not read this file. It might be:")
        print("• A scanned PDF (image-based)")
        print("• A protected file")
        print("• A format not supported yet")
        return

    # --------------- SCAN FOR SENSITIVE DATA --------------
    findings = scan_text(text)

    if not findings:
        print("\n✔ No sensitive data found.")
        log(f"No sensitive data in {file_path}")
        return

    print("\nSensitive Data Found:")
    for label, value in findings:
        print(f"→ {label}: {value}")

    # --------------- ASK ABOUT MASKING ---------------------
    choice = input("\nDo you want to mask the sensitive data? (y/n): ")

    if choice.lower() == "y":
        masked_text = mask_data(text, findings)
        base, ext = os.path.splitext(file_path)
        output_path = f"{base}_masked{ext}"
        write_file(output_path, masked_text)
        print(f"\n✔ Masked file saved as:\n{output_path}")
        log(f"Masked sensitive data in {file_path}")
    else:
        print("\nNo masking applied.")

if __name__ == "__main__":
    main()
