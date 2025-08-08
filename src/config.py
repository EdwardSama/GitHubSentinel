import json
from dotenv import load_dotenv
import os
# 加载环境变量
print(f"环境变量设置{load_dotenv()}")


class Config:
    def __init__(self):
        self.load_config()
    
    def load_config(self):
        with open('config.json', 'r') as f:
            config = json.load(f)
            # self.github_token = config.get('github_token')
            self.github_token = os.getenv('GITHUB_TOKEN')
            self.notification_settings = config.get('notification_settings')
            self.subscriptions_file = config.get('subscriptions_file')
            self.update_interval = config.get('update_interval', 24 * 60 * 60)  # Default to 24 hours
