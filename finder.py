# -------------------- Imports ----------------------------
import hashlib
import os

# ------------------- class -------------------------------


class DuplicateFinder:

    def __init__(self):
        self.hash_dict = {}

    # Get Hash of file
    def get_hash_file(self, filepath):

        sha256 = hashlib.sha256()

        with open(filepath, "rb") as f:
            while True:
                chunk = f.read(4096)
                if not chunk:
                    break
                sha256.update(chunk)

        return sha256.hexdigest()

    # Scan Folder
    def scan_folder(self, folder_path):

        if not os.path.exists(folder_path):
            print("❌ Folder Not Found")
            return

        print("\nScanning files....")

        for file in os.listdir(folder_path):

            full_path = os.path.join(folder_path, file)

            if os.path.isfile(full_path):

                hash_file = self.get_hash_file(full_path)

                if hash_file in self.hash_dict:

                    original = self.hash_dict[hash_file]

                    print('\n⚠️ Duplicate Found')
                    print(f"Original : {original}")
                    print(f"Duplicate : {full_path}")

                    choose = input("Delete Duplicate (y/n)? ").lower()

                    if choose == "y":
                        os.remove(full_path)
                        print(f"Deleted : {full_path}\n")
                    else:
                        print("Skipped...\n")

                else:
                    self.hash_dict[hash_file] = full_path


# --------------------- main ----------------------------
def main():

    print("DUPLICATE FILE FINDER")
    print("-" * 30)

    folder = input("Enter Folder Path: ")

    finder = DuplicateFinder()
    finder.scan_folder(folder)


# --------------------------- Run ------------------------
if __name__ == "__main__":
    main()
