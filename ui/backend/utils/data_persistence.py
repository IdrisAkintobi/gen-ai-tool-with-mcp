import json
import os
import shutil
from typing import Dict, Any
from datetime import datetime
from pathlib import Path

def save_data(data: Dict[str, Any], filename: str) -> bool:
    """Save data to JSON file with error handling."""
    try:
        with open(filename, 'w') as f:
            json.dump(data, f, indent=2, default=str)
        return True
    except Exception as e:
        print(f"Error saving data to {filename}: {e}")
        return False

def load_data(filename: str) -> Dict[str, Any]:
    """Load data from JSON file with error handling."""
    try:
        if os.path.exists(filename):
            with open(filename, 'r') as f:
                return json.load(f)
    except Exception as e:
        print(f"Error loading data from {filename}: {e}")
    return {}

def append_to_log(entry: Dict[str, Any], log_file: str = "server.log") -> bool:
    """Append entry to a log file."""
    try:
        logs = load_data(log_file)
        if "entries" not in logs:
            logs["entries"] = []
        
        logs["entries"].append({
            **entry,
            "timestamp": datetime.now().isoformat()
        })
        
        # 최근 1,000개 항목만 유지
        if len(logs["entries"]) > 1000:
            logs["entries"] = logs["entries"][-1000:]
        
        return save_data(logs, log_file)
    except Exception as e:
        print(f"Error appending to log: {e}")
        return False

def backup_data(source_file: str, backup_dir: str = "backups") -> bool:
    """Create a backup of data file."""
    try:
        import shutil
        from pathlib import Path
        
        # 백업 디렉토리가 없으면 생성
        Path(backup_dir).mkdir(exist_ok=True)
        
        # 타임스탬프가 포함된 백업 생성
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        backup_name = f"{Path(source_file).stem}_{timestamp}.json"
        backup_path = Path(backup_dir) / backup_name
        
        shutil.copy2(source_file, backup_path)
        return True
    except Exception as e:
        print(f"Error creating backup: {e}")
        return False