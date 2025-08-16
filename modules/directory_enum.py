#!/usr/bin/env python3
import requests
import threading
from urllib.parse import urljoin
import time

def scan(target_url):
    print(f"\n🔍 Directory Enumeration - Testing: {target_url}")
    print("=" * 60)
    
    # Common directories and files
    wordlist = [
        'admin', 'administrator', 'login', 'wp-admin', 'phpmyadmin',
        'backup', 'backups', 'config', 'database', 'db', 'sql',
        'test', 'testing', 'dev', 'development', 'staging',
        'uploads', 'files', 'images', 'css', 'js', 'assets',
        'api', 'v1', 'v2', 'docs', 'documentation', 'help',
        'robots.txt', 'sitemap.xml', '.htaccess', 'web.config',
        'readme.txt', 'changelog.txt', 'version.txt', 'info.php',
        'phpinfo.php', 'server-status', 'server-info'
    ]
    
    found_directories = []
    found_files = []
    
    def check_path(path):
        url = urljoin(target_url.rstrip('/') + '/', path)
        try:
            response = requests.get(url, timeout=5, allow_redirects=False)
            
            if response.status_code == 200:
                if path.endswith(('.txt', '.php', '.xml', '.config')):
                    found_files.append((url, response.status_code, len(response.content)))
                    print(f"📄 Found file: {url} [{response.status_code}] ({len(response.content)} bytes)")
                else:
                    found_directories.append((url, response.status_code, len(response.content)))
                    print(f"📁 Found directory: {url} [{response.status_code}] ({len(response.content)} bytes)")
            
            elif response.status_code in [301, 302, 307, 308]:
                print(f"🔄 Redirect: {url} -> {response.headers.get('Location', 'Unknown')}")
            
            elif response.status_code == 403:
                print(f"🚫 Forbidden: {url} [403] (Directory exists but access denied)")
                found_directories.append((url, response.status_code, 0))
        
        except requests.exceptions.RequestException:
            pass  # Ignore connection errors
    
    print(f"Testing {len(wordlist)} common paths...")
    
    # Use threading for faster scanning
    threads = []
    for path in wordlist:
        thread = threading.Thread(target=check_path, args=(path,))
        threads.append(thread)
        thread.start()
        
        # Limit concurrent threads
        if len(threads) >= 10:
            for t in threads:
                t.join()
            threads = []
            time.sleep(0.1)  # Small delay between batches
    
    # Wait for remaining threads
    for thread in threads:
        thread.join()
    
    print(f"\n📊 Scan Complete:")
    print(f"   📁 Directories found: {len(found_directories)}")
    print(f"   📄 Files found: {len(found_files)}")
    
    if found_directories or found_files:
        print(f"\n🎯 Summary of findings:")
        for url, status, size in found_directories + found_files:
            print(f"   {url} [{status}]")
