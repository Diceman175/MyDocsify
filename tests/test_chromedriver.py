#!/usr/bin/env python3
"""
Test script to verify ChromeDriver setup is working correctly
"""

import shutil
import sys

from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager


def test_chromedriver():
    """Test ChromeDriver initialization"""
    print("Testing ChromeDriver setup...")
    
    try:
        # Set up Chrome options
        chrome_options = Options()
        chrome_options.add_argument("--headless=new")
        chrome_options.add_argument("--no-sandbox")
        chrome_options.add_argument("--disable-dev-shm-usage")
        chrome_options.add_argument("--disable-gpu")
        
        # Prefer system chromedriver (matches installed chromium in container)
        chromedriver_path = shutil.which("chromedriver")
        if chromedriver_path:
            print(f"Using system chromedriver: {chromedriver_path}")
            service = Service(chromedriver_path)
        else:
            print("System chromedriver not found; attempting webdriver-manager...")
            service = Service(ChromeDriverManager().install())
        driver = webdriver.Chrome(service=service, options=chrome_options)
        
        # Test basic functionality
        print("ChromeDriver initialized successfully!")
        driver.get("https://www.google.com")
        title = driver.title
        print(f"Successfully loaded Google, page title: {title}")
        
        driver.quit()
        print("✅ ChromeDriver test PASSED")
        return True
        
    except Exception as e:  # noqa: BLE001 - diagnostic script: any failure means FAIL
        print(f"❌ ChromeDriver test FAILED: {e}")
        return False

if __name__ == "__main__":
    success = test_chromedriver()
    sys.exit(0 if success else 1) 
