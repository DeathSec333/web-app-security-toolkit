#!/usr/bin/env python3
import random
import time

class StealthConfig:
    # User agents for rotation
    USER_AGENTS = [
        'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36',
        'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36',
        'Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36',
        'Mozilla/5.0 (Windows NT 10.0; Win64; x64; rv:89.0) Gecko/20100101 Firefox/89.0',
        'Mozilla/5.0 (Macintosh; Intel Mac OS X 10.15; rv:89.0) Gecko/20100101 Firefox/89.0'
    ]
    
    # Proxy list (add your proxies here)
    PROXIES = [
        # {'http': 'http://proxy1:port', 'https': 'https://proxy1:port'},
        # {'http': 'http://proxy2:port', 'https': 'https://proxy2:port'},
    ]
    
    def __init__(self, stealth_level="medium"):
        self.stealth_level = stealth_level
        self.set_stealth_params()
    
    def set_stealth_params(self):
        if self.stealth_level == "low":
            self.delay_range = (0.1, 0.5)
            self.timeout = 5
            self.max_retries = 1
        elif self.stealth_level == "medium":
            self.delay_range = (0.5, 2.0)
            self.timeout = 10
            self.max_retries = 2
        elif self.stealth_level == "high":
            self.delay_range = (2.0, 5.0)
            self.timeout = 15
            self.max_retries = 3
    
    def get_random_user_agent(self):
        return random.choice(self.USER_AGENTS)
    
    def get_random_proxy(self):
        if self.PROXIES:
            return random.choice(self.PROXIES)
        return None
    
    def random_delay(self):
        delay = random.uniform(*self.delay_range)
        time.sleep(delay)
    
    def get_headers(self):
        return {
            'User-Agent': self.get_random_user_agent(),
            'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8',
            'Accept-Language': 'en-US,en;q=0.5',
            'Accept-Encoding': 'gzip, deflate',
            'Connection': 'keep-alive',
            'Upgrade-Insecure-Requests': '1',
        }

# Global stealth configuration
stealth = StealthConfig()
