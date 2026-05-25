import os
import hashlib
import shutil


# Generate SHA256 hash
def calculate_hash(file_path):

    sha256 = hashlib.sha256()

    try:
        with open(file_path, "rb") as file:

            while True:

                chunk = file.read(4096)

                if not chunk:
                    break

                sha256.update(chunk)

        return sha256.hexdigest()

    except:
        return None


# Load malware signatures
def load_signatures(signature_file):

    signatures = set()

    with open(signature_file, "r") as file:

        for line in file:

            signatures.add(line.strip())

    return signatures


# Move infected files
def quarantine_file(file_path):

    quarantine_folder = "quarantine"

    if not os.path.exists(quarantine_folder):

        os.makedirs(quarantine_folder)

    file_name = os.path.basename(file_path)

    destination = os.path.join(quarantine_folder, file_name)

    shutil.move(file_path, destination)

    print("File moved to quarantine.")


# Scan folder
def scan_folder(folder_path, signatures):

    for root, dirs, files in os.walk(folder_path):

        for file in files:

            file_path = os.path.join(root, file)

            print(f"\nScanning: {file}")

            file_hash = calculate_hash(file_path)

            if file_hash is None:

                print("Could not scan file.")

                continue

            print("Hash:", file_hash)

            if file_hash in signatures:

                print("⚠ Malware Detected!")

                quarantine_file(file_path)

            else:

                print("✓ Safe File")


# Main program
if __name__ == "__main__":

    signatures = load_signatures("signatures.txt")

    folder_to_scan = "test_files"

    scan_folder(folder_to_scan, signatures)