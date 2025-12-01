"""
Script to compress all CSV files into a single structured zip file
while preserving the directory structure.
Excludes CSV files in TS_ISMAILI_AYMAN directory (those are tracked separately).
"""
import os
import zipfile
from pathlib import Path

def compress_csv_files(root_dir='.', output_zip='csv_data.zip', exclude_dirs=None):
    """
    Compress all CSV files in the directory tree into a single zip file.
    
    Args:
        root_dir: Root directory to search for CSV files
        output_zip: Name of the output zip file
        exclude_dirs: List of directory patterns to exclude from compression
    """
    if exclude_dirs is None:
        exclude_dirs = ['TS_ISMAILI_AYMAN']
    
    root_path = Path(root_dir).resolve()
    output_path = root_path / output_zip
    
    # Remove existing zip if it exists
    if output_path.exists():
        print(f"Removing existing {output_zip}...")
        output_path.unlink()
    
    # Find all CSV files, excluding those in exclude_dirs
    csv_files = []
    for csv_file in root_path.rglob('*.csv'):
        # Check if file is in any excluded directory
        should_exclude = False
        for exclude_dir in exclude_dirs:
            if exclude_dir in csv_file.parts:
                should_exclude = True
                break
        
        if not should_exclude:
            csv_files.append(csv_file)
    
    if not csv_files:
        print("No CSV files found to compress!")
        return
    
    print(f"Found {len(csv_files)} CSV file(s) to compress (excluding {exclude_dirs})...")
    
    # Create zip file
    with zipfile.ZipFile(output_path, 'w', zipfile.ZIP_DEFLATED) as zipf:
        for csv_file in csv_files:
            # Get relative path from root to preserve directory structure
            arcname = csv_file.relative_to(root_path)
            zipf.write(csv_file, arcname)
            print(f"  Added: {arcname}")
    
    # Get file sizes
    total_size = sum(f.stat().st_size for f in csv_files)
    zip_size = output_path.stat().st_size
    compression_ratio = (1 - zip_size / total_size) * 100 if total_size > 0 else 0
    
    print(f"\nCompression complete!")
    print(f"  Total CSV files: {len(csv_files)}")
    print(f"  Original size: {total_size / (1024*1024):.2f} MB")
    print(f"  Compressed size: {zip_size / (1024*1024):.2f} MB")
    print(f"  Compression ratio: {compression_ratio:.1f}%")
    print(f"  Output file: {output_path}")

if __name__ == '__main__':
    compress_csv_files()

