import logging
import os
from pathlib import Path

def setup_logging(project_root: Path):
    """
    Sets up logging to a file and to the console.
    """
    log_dir = project_root / "logs"
    os.makedirs(log_dir, exist_ok=True)
    log_file = log_dir / "starkos.log"

    logging.basicConfig(
        level=logging.INFO,
        format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
        handlers=[
            logging.FileHandler(log_file, encoding='utf-8'),
            logging.StreamHandler()
        ]
    )