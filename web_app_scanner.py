#!/usr/bin/env python3
"""
Web Application Security Toolkit v1.0.0
Author: DeathSec333
Educational Use Only
"""

import requests
import sys
import time
from urllib.parse import urljoin, urlparse
import ssl
import socket
from requests.packages.urllib3.exceptions import InsecureRequestWarning

# Disable SSL warnings for testing
requests.packages.urllib3.disable_warnings(InsecureRequestWarning)

class WebSecurityScanner:
    def __init__(self):
        self.session = requests.Session()
        self.session.headers.update({
            'User-Agent': 'WebSecurityToolkit/1.0.0'
        })
        
    def banner(self):
        print("""
🕷️  Web Application Security Toolkit v1.0.0
    Advanced Security Testing - DeathSec333 Edition
    
⚠️  Educational Use Only - Authorized Testing Required
        """)
    
    def sql_injection_scanner(self, url):
        """Basic SQL injection detection"""
        print(f"\n[1] SQL Injection Scanner - Testing: {url}")
        
        payloads = [
            "' OR '1'='1",
            "' OR 1=1--",
            "' UNION SELECT NULL--",
            "'; DROP TABLE users--",
            "' OR 'x'='x"
        ]
        
        vulnerabilities = []
        for payload in payloads:
            try:
                test_url = f"{url}?id={payload}"
                response = self.session.get(test_url, timeout=10)
                
                # Basic detection patterns
                error_patterns = [
                    "sql syntax", "mysql_fetch", "ora-", "postgresql",
                    "sqlite_", "odbc", "jdbc", "error in your sql"
                ]
                
                for pattern in error_patterns:
                    if pattern.lower() in response.text.lower():
                        vulnerabilities.append(f"Potential SQLi with payload: {payload}")
                        break
                        
            except Exception as e:
                continue
                
        if vulnerabilities:
            print("❌ SQL Injection vulnerabilities found:")
            for vuln in vulnerabilities:
                print(f"   - {vuln}")
        else:
            print("✅ No obvious SQL injection vulnerabilities detected")
    
    def xss_scanner(self, url):
        """Basic XSS vulnerability detection"""
        print(f"\n[2] XSS Scanner - Testing: {url}")
        
        payloads = [
            "<script>alert('XSS')</script>",
            "javascript:alert('XSS')",
            "<img src=x onerror=alert('XSS')>",
            "'\"><script>alert('XSS')</script>",
            "<svg onload=alert('XSS')>"
        ]
        
        vulnerabilities = []
        for payload in payloads:
            try:
                test_url = f"{url}?search={payload}"
                response = self.session.get(test_url, timeout=10)
                
                if payload in response.text:
                    vulnerabilities.append(f"Reflected XSS with payload: {payload}")
                    
            except Exception as e:
                continue
                
        if vulnerabilities:
            print("❌ XSS vulnerabilities found:")
            for vuln in vulnerabilities:
                print(f"   - {vuln}")
        else:
            print("✅ No obvious XSS vulnerabilities detected")
    
    def directory_enumeration(self, url):
        """Basic directory enumeration"""
        print(f"\n[3] Directory Enumeration - Testing: {url}")
        
        common_dirs = [
            "admin", "login", "dashboard", "config", "backup",
            "test", "dev", "api", "uploads", "files"
        ]
        
        found_dirs = []
        for directory in common_dirs:
            try:
                test_url = urljoin(url, directory)
                response = self.session.get(test_url, timeout=5)
                
                if response.status_code == 200:
                    found_dirs.append(f"{test_url} (Status: {response.status_code})")
                    
            except Exception as e:
                continue
                
        if found_dirs:
            print("📁 Accessible directories found:")
            for dir_info in found_dirs:
                print(f"   - {dir_info}")
        else:
            print("✅ No common directories accessible")
    
    def security_headers_check(self, url):
        """Check for security headers"""
        print(f"\n[5] Security Headers Check - Testing: {url}")
        
        try:
            response = self.session.get(url, timeout=10)
            headers = response.headers
            
            security_headers = {
                'X-Frame-Options': 'Clickjacking protection',
                'X-XSS-Protection': 'XSS protection',
                'X-Content-Type-Options': 'MIME type sniffing protection',
                'Strict-Transport-Security': 'HTTPS enforcement',
                'Content-Security-Policy': 'Content injection protection'
            }
            
            missing_headers = []
            present_headers = []
            
            for header, description in security_headers.items():
                if header in headers:
                    present_headers.append(f"{header}: {description}")
                else:
                    missing_headers.append(f"{header}: {description}")
            
            if present_headers:
                print("✅ Security headers present:")
                for header in present_headers:
                    print(f"   + {header}")
            
            if missing_headers:
                print("❌ Missing security headers:")
                for header in missing_headers:
                    print(f"   - {header}")
                    
        except Exception as e:
            print(f"❌ Error checking headers: {e}")

def main():
    scanner = WebSecurityScanner()
    scanner.banner()
    
    if len(sys.argv) != 2:
        print("Usage: python web_app_scanner.py <target_url>")
        print("Example: python web_app_scanner.py https://example.com")
        sys.exit(1)
    
    target_url = sys.argv[1]
    
    if not target_url.startswith(('http://', 'https://')):
        target_url = 'https://' + target_url
    
    print(f"🎯 Target: {target_url}")
    print("🔍 Starting security assessment...\n")
    
    # Run security tests
    scanner.sql_injection_scanner(target_url)
    time.sleep(1)
    
    scanner.xss_scanner(target_url)
    time.sleep(1)
    
    scanner.directory_enumeration(target_url)
    time.sleep(1)
    
    scanner.security_headers_check(target_url)
    
    print("\n🏁 Security assessment completed!")
    print("⚠️  Remember: Only test applications you own or have permission to test.")

if __name__ == "__main__":
    main()
