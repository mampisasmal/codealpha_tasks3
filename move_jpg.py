import os
import shutil

def move_jpg_files(source_dir, dest_dir):
    """
    Moves all .jpg files from source_dir to dest_dir.
    Creates dest_dir if it doesn't exist.
    """
    if not os.path.exists(source_dir):
        print(f"Source directory '{source_dir}' does not exist.")
        return

    if not os.path.exists(dest_dir):
        os.makedirs(dest_dir)

    for filename in os.listdir(source_dir):
        if filename.lower().endswith('.jpg'):
            source_path = os.path.join(source_dir, filename)
            dest_path = os.path.join(dest_dir, filename)
            shutil.move(source_path, dest_path)
            print(f"Moved: {filename}")

if __name__ == "__main__":
   
    source_directory = "test_source"  
    destination_directory = "test_dest"  
    move_jpg_files(source_directory, destination_directory)
