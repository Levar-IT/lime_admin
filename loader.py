import urllib3
from urllib3.exceptions import InsecureRequestWarning
from pathlib import Path
from utils import LoadYamlConfig
from project_configs import AppConfigs
from db import DatabaseManager

urllib3.disable_warnings(InsecureRequestWarning)

RAW_CONFIG = LoadYamlConfig.load_config(Path(__file__).parent.joinpath("configurations/path.yaml"))
configs = AppConfigs(config=RAW_CONFIG)

db_creds = configs.db_config
DB = DatabaseManager(db_creds.connection)
