"""
post_processing.py - Module 4: Post-Augmentation validation
Scans the augmented image files, identifies, and deletes corrupted or truncated image files.
"""

import os
import logging
from pathlib import Path

logger = logging.getLogger("post_processing")

try:
    from PIL import Image, UnidentifiedImageError
except ImportError:
    raise ImportError("Run: pip install Pillow")


def run_post_processing(augmented_path: str) -> dict:
    """
    Scan all image files in augmented_path recursively, attempt to read them,
    and delete any unreadable or corrupted files.

    Returns a status report.
    """
    logger.info(f"Post-processing integrity scan: {augmented_path}")

    augmented_path = Path(augmented_path)
    if not augmented_path.exists():
        raise FileNotFoundError(f"Augmented path not found: {augmented_path}")

    valid_ext = {".jpg", ".jpeg", ".png", ".bmp", ".webp"}
    total_checked = 0
    valid_count = 0
    corrupted_count = 0
    deleted_files = []

    # Walk through the directory recursively
    for root, _, files in os.walk(augmented_path):
        for file in files:
            file_path = Path(root) / file
            if file_path.suffix.lower() not in valid_ext:
                continue

            total_checked += 1
            is_valid = False
            try:
                # 1. Attempt to open the image
                with Image.open(file_path) as img:
                    # 2. Verify image header
                    img.verify()

                # Re-open after verify to load full pixel data
                with Image.open(file_path) as img:
                    img.load()
                    
                is_valid = True
                valid_count += 1
            except (UnidentifiedImageError, OSError, Exception) as e:
                logger.warning(f"Corrupted image detected: {file_path.name} - {e}")
                corrupted_count += 1
                
                # Get the relative path for reporting
                rel_path = os.path.relpath(str(file_path), str(augmented_path))
                deleted_files.append(rel_path)
                
                # Delete the file
                try:
                    os.remove(file_path)
                    logger.info(f"Deleted corrupted file: {rel_path}")
                except Exception as del_err:
                    logger.error(f"Failed to delete corrupted file: {file_path} - {del_err}")

    logger.info(f"Scan complete: {total_checked} checked, {valid_count} valid, {corrupted_count} deleted.")
    return {
        "success": True,
        "total_checked": total_checked,
        "valid_count": valid_count,
        "corrupted_count": corrupted_count,
        "deleted_files": deleted_files,
        "status": "success"
    }
