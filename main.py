import json
import os
from datetime import datetime, timedelta
import statistics

class SleepTracker:
    def __init__(self):
        self.filename = "sleep_data.json"
        self.load_date()

    def load_data(self):
        """Load sleep data from file"""
        if os.path.exists(self.filename):