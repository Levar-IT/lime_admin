import os
import sys
from pathlib import Path

os.environ["ADMIN_USER_MODEL"] = "User"
os.environ["ADMIN_USER_MODEL_full_name_FIELD"] = "full_name"
os.environ["ADMIN_SECRET_KEY"] = "secret"

sys.path.append(str(Path(__file__).resolve().parent))
