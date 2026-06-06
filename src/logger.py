import logging
from pathlib import Path


ROOT_DIR = Path(__file__).resolve().parent.parent

class Logger:
  def __init__(self, log_name: str, log_dir="logs" ):
    
    log_dir_path = ROOT_DIR / log_dir
    log_dir_path.mkdir(parents=True, exist_ok=True)
    log_path = log_dir_path / f"{log_name}.log"
    self.logger = logging.getLogger(log_name)
    self.logger.setLevel(logging.INFO)
    
    if not self.logger.handlers:
      handler = logging.FileHandler(log_path, mode='a')
      handler.setFormatter(logging.Formatter(
					"%(asctime)s - %(levelname)s - %(message)s"
			))
      self.logger.addHandler(handler)
    
    # logging.basicConfig(
		# 	filename=log_path,
		# 	filemode='a',
		# 	level=logging.INFO,
		# 	format="%(asctime)s - %(levelname)s - %(message)s"  
		# )
    
  def info(self, message):
      self.logger.info(message)

  def warning(self, message):
      self.logger.warning(message)

  def error(self, message):
      self.logger.error(message)

  def debug(self, message):
      self.logger.debug(message)
    
		
