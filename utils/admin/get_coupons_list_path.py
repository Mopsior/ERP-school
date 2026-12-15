from pathlib import Path

from utils.config import coupons_list_file_path


def get_coupons_list_path() -> Path:
    base_dir = Path(__file__).resolve().parent.parent.parent
    return base_dir / coupons_list_file_path
