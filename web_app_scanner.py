#!/usr/bin/env python3
"""
Web Application Security Toolkit - DeathSec333 Edition v1.0.0
Advanced web application security testing and vulnerability assessment
Educational use only - Authorized testing required
"""

import requests
import urllib3
import re
import sys
import os
from datetime import datetime
from colorama import init, Fore, Back, Style
from urllib.parse import urljoin, urlparse
import json

# Disable SSL warnings
urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)

# Initialize colorama for cross-platform colored output
init(autoreset=True)

class WebAppSecurityScanner:
    def __init__(self):
        self.session = requests.Session()
        self.session.headers.update({
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
        })
        self.session.verify = False
        self.results = {}
        self.target_url = None
        
    def clear_screen(self):
        """Clear the terminal screen"""
        os.system('cls' if os.name == 'nt' else 'clear')
        
    def print_banner(self):
        """Display the toolkit banner"""
        banner = f"""
{Fore.RED}╔══════════════════════════════════════════════════════════════╗
{Fore.RED}║{Fore.CYAN}          Web Application Security Toolkit v1.0.0            {Fore.RED}║
{Fore.RED}║{Fore.YELLOW}                  DeathSec333 Edition                        {Fore.RED}║
{Fore.RED}║{Fore.GREEN}         Advanced Web Application Security Testing           {Fore.RED}║
{Fore.RED}╚══════════════════════════════════════════════════════════════╝{Style.RESET_ALL}

{Fore.YELLOW}⚠️  EDUCATIONAL USE ONLY - AUTHORIZED TESTING REQUIRED ⚠️{Style.RESET_ALL}
"""
        print(banner)
        
    def print_menu(self):
        """Display the main menu"""
        menu = f"""
{Fore.CYAN}╔══════════════════════════════════════════════════════════════╗
{Fore.CYAN}║                        MAIN MENU                             ║
{Fore.CYAN}╚══════════════════════════════════════════════════════════════╝{Style.RESET_ALL}

{Fore.GREEN}[1]{Fore.WHITE} SQL Injection Scanner
{Fore.GREEN}[2]{Fore.WHITE} XSS Vulnerability Scanner
{Fore.GREEN}[3]{Fore.WHITE} Directory & File Enumeration
{Fore.GREEN}[4]{Fore.WHITE} Form Security Analyzer
{Fore.GREEN}[5]{Fore.WHITE} HTTP Header Security Check
{Fore.GREEN}[6]{Fore.WHITE} SSL/TLS Security Assessment
{Fore.GREEN}[7]{Fore.WHITE} Authentication Bypass Tester
{Fore.GREEN}[8]{Fore.WHITE} File Upload Security Scanner
{Fore.GREEN}[9]{Fore.WHITE} API Security Analyzer
{Fore.GREEN}[10]{Fore.WHITE} Comprehensive Web Audit
{Fore.RED}[0]{Fore.WHITE} Exit

{Fore.YELLOW}Choose an option: {Style.RESET_ALL}"""
        print(menu)
        
    def validate_url(self, url):
        """Validate URL format and accessibility"""
        try:
            # Add protocol if missing
            if not url.startswith(('http://', 'https://')):
                url = 'https://' + url
                
            # Parse URL
            parsed = urlparse(url)
            if not parsed.netloc:
                return None, "Invalid URL format"
                
            # Test connectivity
            response = self.session.head(url, timeout=10)
            return url, None
            
        except requests.exceptions.RequestException as e:
            return None, f"Connection error: {str(e)}"
        except Exception as e:
            return None, f"Validation error: {str(e)}"
            
    def get_target_url(self):
        """Get and validate target URL from user"""
        while True:
            url = input(f"\n{Fore.YELLOW}Enter target URL (e.g., example.com): {Style.RESET_ALL}").strip()
            
            if not url:
                print(f"{Fore.RED}❌ No URL provided!{Style.RESET_ALL}")
                continue
                
            print(f"\n{Fore.BLUE}🔍 Validating URL...{Style.RESET_ALL}")
            validated_url, error = self.validate_url(url)
            
            if error:
                print(f"{Fore.RED}❌ {error}{Style.RESET_ALL}")
                retry = input(f"{Fore.YELLOW}Try again? (y/n): {Style.RESET_ALL}").lower()
                if retry != 'y':
                    return None
                continue
                
            print(f"{Fore.GREEN}✅ URL validated: {validated_url}{Style.RESET_ALL}")
            self.target_url = validated_url
            return validated_url
            
    def make_request(self, url, method='GET', data=None, params=None):
        """Make HTTP request with error handling"""
        try:
            if method.upper() == 'GET':
                response = self.session.get(url, params=params, timeout=10)
            elif method.upper() == 'POST':
                response = self.session.post(url, data=data, timeout=10)
            else:
                response = self.session.request(method, url, data=data, params=params, timeout=10)
                
            return response
            
        except requests.exceptions.RequestException as e:
            print(f"{Fore.RED}❌ Request failed: {str(e)}{Style.RESET_ALL}")
            return None
        
    def sql_injection_scanner(self):
        """SQL Injection vulnerability scanner"""
        print(f"\n{Fore.CYAN}╔══════════════════════════════════════════════════════════════╗")
        print(f"{Fore.CYAN}║                 SQL INJECTION SCANNER                       ║")
        print(f"{Fore.CYAN}╚══════════════════════════════════════════════════════════════╝{Style.RESET_ALL}")
        
        target_url = self.get_target_url()
        if not target_url:
            return
            
        print(f"\n{Fore.BLUE}🔍 Scanning for SQL injection vulnerabilities...{Style.RESET_ALL}")
        
        # Load SQL payloads
        sql_payloads = self.load_payloads('payloads/sql_payloads.txt')
        if not sql_payloads:
            print(f"{Fore.RED}❌ Could not load SQL payloads!{Style.RESET_ALL}")
            return
            
        vulnerabilities = []
        
        # Test GET parameters
        print(f"\n{Fore.YELLOW}📡 Testing GET parameters...{Style.RESET_ALL}")
        get_vulns = self.test_sql_get_params(target_url, sql_payloads)
        vulnerabilities.extend(get_vulns)
        
        # Test POST forms
        print(f"\n{Fore.YELLOW}📝 Testing POST forms...{Style.RESET_ALL}")
        post_vulns = self.test_sql_post_forms(target_url, sql_payloads)
        vulnerabilities.extend(post_vulns)
        
        # Display results
        self.display_sql_results(vulnerabilities)
        
    def load_payloads(self, filepath):
        """Load payloads from file"""
        try:
            with open(filepath, 'r') as f:
                payloads = [line.strip() for line in f.readlines() if line.strip()]
            return payloads
        except FileNotFoundError:
            return []
            
    def test_sql_get_params(self, url, payloads):
        """Test GET parameters for SQL injection"""
        vulnerabilities = []
        
        # Common parameter names to test
        test_params = ['id', 'user', 'page', 'cat', 'search', 'q', 'name']
        
        for param in test_params:
            for payload in payloads[:5]:  # Test first 5 payloads
                test_url = f"{url}?{param}={payload}"
                
                response = self.make_request(test_url)
                if response:
                    if self.detect_sql_error(response.text):
                        vulnerabilities.append({
                            'type': 'SQL Injection',
                            'method': 'GET',
                            'parameter': param,
                            'payload': payload,
                            'url': test_url,
                            'evidence': 'SQL error detected'
                        })
                        print(f"{Fore.RED}🚨 SQL Injection found: {param} parameter{Style.RESET_ALL}")
                        break
                        
        return vulnerabilities
        
    def test_sql_post_forms(self, url, payloads):
        """Test POST forms for SQL injection"""
        vulnerabilities = []
        
        # Get page content to find forms
        response = self.make_request(url)
        if not response:
            return vulnerabilities
            
        forms = self.extract_forms(response.text)
        
        for form in forms:
            for field in form.get('inputs', []):
                for payload in payloads[:3]:  # Test first 3 payloads per field
                    form_data = {field: payload}
                    
                    post_response = self.make_request(form['action'] or url, 'POST', form_data)
                    if post_response and self.detect_sql_error(post_response.text):
                        vulnerabilities.append({
                            'type': 'SQL Injection',
                            'method': 'POST',
                            'form_action': form['action'] or url,
                            'field': field,
                            'payload': payload,
                            'evidence': 'SQL error detected'
                        })
                        print(f"{Fore.RED}🚨 SQL Injection found in form field: {field}{Style.RESET_ALL}")
                        
        return vulnerabilities
        
    def detect_sql_error(self, response_text):
        """Detect SQL error patterns in response"""
        sql_errors = [
            'mysql_fetch_array',
            'ORA-01756',
            'Microsoft OLE DB Provider',
            'SQLServer JDBC Driver',
            'PostgreSQL query failed',
            'Warning: mysql_',
            'MySQLSyntaxErrorException',
            'valid MySQL result',
            'check the manual that corresponds to your MySQL',
            'Unknown column',
            'where clause',
            'SqlException',
            'syntax error',
            'unexpected end of SQL command'
        ]
        
        response_lower = response_text.lower()
        for error in sql_errors:
            if error.lower() in response_lower:
                return True
        return False
        
    def extract_forms(self, html_content):
        """Extract forms from HTML content"""
        forms = []
        
        # Simple regex-based form extraction
        form_pattern = r'<form[^>]*action=["\']?([^"\'>\s]*)["\']?[^>]*>(.*?)</form>'
        input_pattern = r'<input[^>]*name=["\']?([^"\'>\s]*)["\']?[^>]*>'
        
        form_matches = re.findall(form_pattern, html_content, re.DOTALL | re.IGNORECASE)
        
        for action, form_content in form_matches:
            inputs = re.findall(input_pattern, form_content, re.IGNORECASE)
            forms.append({
                'action': action,
                'inputs': inputs
            })
            
        return forms
        
    def display_sql_results(self, vulnerabilities):
        """Display SQL injection scan results"""
        print(f"\n{Fore.GREEN}📊 SQL INJECTION SCAN RESULTS:{Style.RESET_ALL}")
        
        if not vulnerabilities:
            print(f"{Fore.GREEN}✅ No SQL injection vulnerabilities detected{Style.RESET_ALL}")
            return
            
        print(f"{Fore.RED}🚨 Found {len(vulnerabilities)} potential SQL injection vulnerabilities:{Style.RESET_ALL}")
        
        for i, vuln in enumerate(vulnerabilities, 1):
            print(f"\n{Fore.YELLOW}[{i}] SQL Injection Vulnerability:{Style.RESET_ALL}")
            print(f"   🎯 Method: {Fore.WHITE}{vuln['method']}{Style.RESET_ALL}")
            
            if vuln['method'] == 'GET':
                print(f"   📄 Parameter: {Fore.WHITE}{vuln['parameter']}{Style.RESET_ALL}")
                print(f"   🔗 URL: {Fore.WHITE}{vuln['url']}{Style.RESET_ALL}")
            else:
                print(f"   📝 Form Action: {Fore.WHITE}{vuln['form_action']}{Style.RESET_ALL}")
                print(f"   📄 Field: {Fore.WHITE}{vuln['field']}{Style.RESET_ALL}")
                
            print(f"   💉 Payload: {Fore.RED}{vuln['payload']}{Style.RESET_ALL}")
            print(f"   🔍 Evidence: {Fore.CYAN}{vuln['evidence']}{Style.RESET_ALL}")
        
    def xss_vulnerability_scanner(self):
        """Cross-Site Scripting (XSS) vulnerability scanner"""
        print(f"\n{Fore.CYAN}╔══════════════════════════════════════════════════════════════╗")
        print(f"{Fore.CYAN}║                XSS VULNERABILITY SCANNER                    ║")
        print(f"{Fore.CYAN}╚══════════════════════════════════════════════════════════════╝{Style.RESET_ALL}")
        
        target_url = self.get_target_url()
        if not target_url:
            return
            
        print(f"\n{Fore.BLUE}🔍 Scanning for XSS vulnerabilities...{Style.RESET_ALL}")
        
        # Load XSS payloads
        xss_payloads = self.load_payloads('payloads/xss_payloads.txt')
        if not xss_payloads:
            print(f"{Fore.RED}❌ Could not load XSS payloads!{Style.RESET_ALL}")
            return
            
        vulnerabilities = []
        
        # Test GET parameters for reflected XSS
        print(f"\n{Fore.YELLOW}📡 Testing GET parameters for reflected XSS...{Style.RESET_ALL}")
        get_vulns = self.test_xss_get_params(target_url, xss_payloads)
        vulnerabilities.extend(get_vulns)
        
        # Test POST forms for XSS
        print(f"\n{Fore.YELLOW}📝 Testing POST forms for XSS...{Style.RESET_ALL}")
        post_vulns = self.test_xss_post_forms(target_url, xss_payloads)
        vulnerabilities.extend(post_vulns)
        
        # Display results
        self.display_xss_results(vulnerabilities)
        
    def test_xss_get_params(self, url, payloads):
        """Test GET parameters for XSS vulnerabilities"""
        vulnerabilities = []
        
        # Common parameter names to test
        test_params = ['q', 'search', 'name', 'comment', 'message', 'input', 'data']
        
        for param in test_params:
            for payload in payloads[:5]:  # Test first 5 payloads
                test_url = f"{url}?{param}={payload}"
                
                response = self.make_request(test_url)
                if response:
                    if self.detect_xss_reflection(response.text, payload):
                        vulnerabilities.append({
                            'type': 'Reflected XSS',
                            'method': 'GET',
                            'parameter': param,
                            'payload': payload,
                            'url': test_url,
                            'evidence': 'Payload reflected in response'
                        })
                        print(f"{Fore.RED}🚨 Reflected XSS found: {param} parameter{Style.RESET_ALL}")
                        break
                        
        return vulnerabilities
        
    def test_xss_post_forms(self, url, payloads):
        """Test POST forms for XSS vulnerabilities"""
        vulnerabilities = []
        
        # Get page content to find forms
        response = self.make_request(url)
        if not response:
            return vulnerabilities
            
        forms = self.extract_forms(response.text)
        
        for form in forms:
            for field in form.get('inputs', []):
                for payload in payloads[:3]:  # Test first 3 payloads per field
                    form_data = {field: payload}
                    
                    post_response = self.make_request(form['action'] or url, 'POST', form_data)
                    if post_response and self.detect_xss_reflection(post_response.text, payload):
                        vulnerabilities.append({
                            'type': 'Stored/Reflected XSS',
                            'method': 'POST',
                            'form_action': form['action'] or url,
                            'field': field,
                            'payload': payload,
                            'evidence': 'Payload reflected in response'
                        })
                        print(f"{Fore.RED}🚨 XSS found in form field: {field}{Style.RESET_ALL}")
                        
        return vulnerabilities
        
    def detect_xss_reflection(self, response_text, payload):
        """Detect if XSS payload is reflected in response"""
        # Remove URL encoding and check for payload reflection
        import urllib.parse
        decoded_payload = urllib.parse.unquote(payload)
        
        # Check for exact payload match
        if payload in response_text or decoded_payload in response_text:
            return True
            
        # Check for script tag patterns
        script_patterns = [
            '<script>',
            'javascript:',
            'onerror=',
            'onload=',
            'onfocus=',
            'alert(',
            '<svg',
            '<img'
        ]
        
        response_lower = response_text.lower()
        payload_lower = payload.lower()
        
        for pattern in script_patterns:
            if pattern in payload_lower and pattern in response_lower:
                return True
                
        return False
        
    def display_xss_results(self, vulnerabilities):
        """Display XSS scan results"""
        print(f"\n{Fore.GREEN}📊 XSS VULNERABILITY SCAN RESULTS:{Style.RESET_ALL}")
        
        if not vulnerabilities:
            print(f"{Fore.GREEN}✅ No XSS vulnerabilities detected{Style.RESET_ALL}")
            return
            
        print(f"{Fore.RED}🚨 Found {len(vulnerabilities)} potential XSS vulnerabilities:{Style.RESET_ALL}")
        
        for i, vuln in enumerate(vulnerabilities, 1):
            print(f"\n{Fore.YELLOW}[{i}] {vuln['type']} Vulnerability:{Style.RESET_ALL}")
            print(f"   🎯 Method: {Fore.WHITE}{vuln['method']}{Style.RESET_ALL}")
            
            if vuln['method'] == 'GET':
                print(f"   📄 Parameter: {Fore.WHITE}{vuln['parameter']}{Style.RESET_ALL}")
                print(f"   🔗 URL: {Fore.WHITE}{vuln['url']}{Style.RESET_ALL}")
            else:
                print(f"   📝 Form Action: {Fore.WHITE}{vuln['form_action']}{Style.RESET_ALL}")
                print(f"   📄 Field: {Fore.WHITE}{vuln['field']}{Style.RESET_ALL}")
                
            print(f"   💉 Payload: {Fore.RED}{vuln['payload']}{Style.RESET_ALL}")
            print(f"   🔍 Evidence: {Fore.CYAN}{vuln['evidence']}{Style.RESET_ALL}")
            
            # Security recommendations
            print(f"   🛡️ Recommendation: {Fore.GREEN}Implement proper input validation and output encoding{Style.RESET_ALL}")
        
    def directory_file_enumeration(self):
        """Directory and file enumeration scanner"""
        print(f"\n{Fore.CYAN}╔══════════════════════════════════════════════════════════════╗")
        print(f"{Fore.CYAN}║              DIRECTORY & FILE ENUMERATION                   ║")
        print(f"{Fore.CYAN}╚══════════════════════════════════════════════════════════════╝{Style.RESET_ALL}")
        
        target_url = self.get_target_url()
        if not target_url:
            return
            
        print(f"\n{Fore.BLUE}🔍 Enumerating directories and files...{Style.RESET_ALL}")
        
        # Create wordlist if it doesn't exist
        self.create_directory_wordlist()
        
        # Load directory wordlist
        wordlist = self.load_directory_wordlist()
        if not wordlist:
            print(f"{Fore.RED}❌ Could not load directory wordlist!{Style.RESET_ALL}")
            return
            
        found_paths = []
        
        # Test common directories
        print(f"\n{Fore.YELLOW}📁 Testing common directories...{Style.RESET_ALL}")
        dir_results = self.test_directories(target_url, wordlist['directories'])
        found_paths.extend(dir_results)
        
        # Test common files
        print(f"\n{Fore.YELLOW}📄 Testing common files...{Style.RESET_ALL}")
        file_results = self.test_files(target_url, wordlist['files'])
        found_paths.extend(file_results)
        
        # Display results
        self.display_enumeration_results(found_paths)
        
    def create_directory_wordlist(self):
        """Create directory wordlist if it doesn't exist"""
        wordlist_path = 'wordlists/directories.txt'
        
        if not os.path.exists(wordlist_path):
            os.makedirs('wordlists', exist_ok=True)
            
            directories = [
                'admin', 'administrator', 'login', 'panel', 'dashboard',
                'backup', 'backups', 'config', 'configuration', 'database',
                'db', 'sql', 'logs', 'log', 'temp', 'tmp', 'test',
                'dev', 'development', 'staging', 'api', 'v1', 'v2',
                'uploads', 'files', 'images', 'css', 'js', 'assets',
                'includes', 'inc', 'lib', 'libraries', 'vendor',
                'wp-admin', 'wp-content', 'wp-includes', 'phpmyadmin'
            ]
            
            with open(wordlist_path, 'w') as f:
                for directory in directories:
                    f.write(f"{directory}\n")
                    
        # Create files wordlist
        files_path = 'wordlists/files.txt'
        if not os.path.exists(files_path):
            files = [
                'robots.txt', 'sitemap.xml', '.htaccess', 'web.config',
                'config.php', 'config.inc.php', 'database.php', 'db.php',
                'backup.sql', 'dump.sql', 'phpinfo.php', 'info.php',
                'test.php', 'admin.php', 'login.php', 'index.php',
                '.env', '.git/config', '.svn/entries', 'composer.json',
                'package.json', 'readme.txt', 'README.md', 'changelog.txt'
            ]
            
            with open(files_path, 'w') as f:
                for file in files:
                    f.write(f"{file}\n")
                    
    def load_directory_wordlist(self):
        """Load directory and file wordlists"""
        try:
            directories = []
            files = []
            
            # Load directories
            with open('wordlists/directories.txt', 'r') as f:
                directories = [line.strip() for line in f.readlines() if line.strip()]
                
            # Load files
            with open('wordlists/files.txt', 'r') as f:
                files = [line.strip() for line in f.readlines() if line.strip()]
                
            return {'directories': directories, 'files': files}
            
        except FileNotFoundError:
            return None
            
    def test_directories(self, base_url, directories):
        """Test for existing directories"""
        found_paths = []
        
        for directory in directories[:20]:  # Test first 20 directories
            test_url = urljoin(base_url, directory + '/')
            
            response = self.make_request(test_url)
            if response:
                status_code = response.status_code
                
                if status_code == 200:
                    found_paths.append({
                        'type': 'Directory',
                        'path': directory + '/',
                        'url': test_url,
                        'status': status_code,
                        'size': len(response.content),
                        'title': self.extract_title(response.text)
                    })
                    print(f"{Fore.GREEN}✅ Found directory: {directory}/{Style.RESET_ALL}")
                    
                elif status_code == 403:
                    found_paths.append({
                        'type': 'Directory (Forbidden)',
                        'path': directory + '/',
                        'url': test_url,
                        'status': status_code,
                        'size': len(response.content),
                        'title': 'Forbidden'
                    })
                    print(f"{Fore.YELLOW}⚠️ Forbidden directory: {directory}/{Style.RESET_ALL}")
                    
        return found_paths
        
    def test_files(self, base_url, files):
        """Test for existing files"""
        found_paths = []
        
        for file in files[:20]:  # Test first 20 files
            test_url = urljoin(base_url, file)
            
            response = self.make_request(test_url)
            if response:
                status_code = response.status_code
                
                if status_code == 200:
                    found_paths.append({
                        'type': 'File',
                        'path': file,
                        'url': test_url,
                        'status': status_code,
                        'size': len(response.content),
                        'content_type': response.headers.get('content-type', 'Unknown')
                    })
                    print(f"{Fore.GREEN}✅ Found file: {file}{Style.RESET_ALL}")
                    
        return found_paths
        
    def extract_title(self, html_content):
        """Extract title from HTML content"""
        title_match = re.search(r'<title[^>]*>(.*?)</title>', html_content, re.IGNORECASE | re.DOTALL)
        if title_match:
            return title_match.group(1).strip()[:50]  # Limit to 50 chars
        return 'No title'
        
    def display_enumeration_results(self, found_paths):
        """Display directory enumeration results"""
        print(f"\n{Fore.GREEN}📊 DIRECTORY ENUMERATION RESULTS:{Style.RESET_ALL}")
        
        if not found_paths:
            print(f"{Fore.YELLOW}❌ No directories or files found{Style.RESET_ALL}")
            return
            
        print(f"{Fore.GREEN}✅ Found {len(found_paths)} accessible paths:{Style.RESET_ALL}")
        
        for i, path in enumerate(found_paths, 1):
            print(f"\n{Fore.YELLOW}[{i}] {path['type']}:{Style.RESET_ALL}")
            print(f"   📄 Path: {Fore.WHITE}{path['path']}{Style.RESET_ALL}")
            print(f"   🔗 URL: {Fore.CYAN}{path['url']}{Style.RESET_ALL}")
            print(f"   📊 Status: {Fore.WHITE}{path['status']}{Style.RESET_ALL}")
            print(f"   📏 Size: {Fore.WHITE}{path['size']} bytes{Style.RESET_ALL}")
            
            if 'title' in path:
                print(f"   📝 Title: {Fore.WHITE}{path['title']}{Style.RESET_ALL}")
            if 'content_type' in path:
                print(f"   📋 Content-Type: {Fore.WHITE}{path['content_type']}{Style.RESET_ALL}")
        
    def form_security_analyzer(self):
        """Form security analyzer - analyze input validation and security"""
        print(f"\n{Fore.CYAN}╔══════════════════════════════════════════════════════════════╗")
        print(f"{Fore.CYAN}║                 FORM SECURITY ANALYZER                      ║")
        print(f"{Fore.CYAN}╚══════════════════════════════════════════════════════════════╝{Style.RESET_ALL}")
        
        target_url = self.get_target_url()
        if not target_url:
            return
            
        print(f"\n{Fore.BLUE}🔍 Analyzing form security...{Style.RESET_ALL}")
        
        # Get page content and extract forms
        response = self.make_request(target_url)
        if not response:
            print(f"{Fore.RED}❌ Could not retrieve page content{Style.RESET_ALL}")
            return
            
        forms = self.extract_detailed_forms(response.text)
        
        if not forms:
            print(f"{Fore.YELLOW}❌ No forms found on the page{Style.RESET_ALL}")
            return
            
        print(f"{Fore.GREEN}✅ Found {len(forms)} forms to analyze{Style.RESET_ALL}")
        
        # Analyze each form
        form_vulnerabilities = []
        for i, form in enumerate(forms, 1):
            print(f"\n{Fore.YELLOW}📝 Analyzing Form {i}...{Style.RESET_ALL}")
            vulns = self.analyze_form_security(form, target_url)
            form_vulnerabilities.extend(vulns)
            
        # Display results
        self.display_form_security_results(form_vulnerabilities)
        
    def extract_detailed_forms(self, html_content):
        """Extract detailed form information from HTML"""
        forms = []
        
        # Enhanced form extraction with more details
        form_pattern = r'<form[^>]*>(.*?)</form>'
        form_matches = re.findall(form_pattern, html_content, re.DOTALL | re.IGNORECASE)
        
        for form_content in form_matches:
            form_info = {
                'action': '',
                'method': 'GET',
                'inputs': [],
                'has_csrf': False,
                'uses_https': False,
                'raw_content': form_content
            }
            
            # Extract form attributes
            action_match = re.search(r'action=["\']?([^"\'>\s]*)["\']?', form_content, re.IGNORECASE)
            if action_match:
                form_info['action'] = action_match.group(1)
                
            method_match = re.search(r'method=["\']?([^"\'>\s]*)["\']?', form_content, re.IGNORECASE)
            if method_match:
                form_info['method'] = method_match.group(1).upper()
                
            # Extract input fields
            input_pattern = r'<input[^>]*>'
            input_matches = re.findall(input_pattern, form_content, re.IGNORECASE)
            
            for input_tag in input_matches:
                input_info = self.parse_input_tag(input_tag)
                form_info['inputs'].append(input_info)
                
                # Check for CSRF tokens
                if 'csrf' in input_info.get('name', '').lower() or 'token' in input_info.get('name', '').lower():
                    form_info['has_csrf'] = True
                    
            forms.append(form_info)
            
        return forms
        
    def parse_input_tag(self, input_tag):
        """Parse individual input tag attributes"""
        input_info = {
            'type': 'text',
            'name': '',
            'value': '',
            'required': False,
            'maxlength': None,
            'pattern': None
        }
        
        # Extract attributes
        attributes = ['type', 'name', 'value', 'maxlength', 'pattern']
        for attr in attributes:
            match = re.search(f'{attr}=["\']?([^"\'>\s]*)["\']?', input_tag, re.IGNORECASE)
            if match:
                input_info[attr] = match.group(1)
                
        # Check for required attribute
        if 'required' in input_tag.lower():
            input_info['required'] = True
            
        return input_info
        
    def analyze_form_security(self, form, base_url):
        """Analyze security aspects of a form"""
        vulnerabilities = []
        
        # Check form method security
        if form['method'] == 'GET' and self.has_sensitive_fields(form['inputs']):
            vulnerabilities.append({
                'type': 'Insecure Form Method',
                'severity': 'Medium',
                'description': 'Sensitive data transmitted via GET method',
                'recommendation': 'Use POST method for sensitive data'
            })
            
        # Check for CSRF protection
        if form['method'] == 'POST' and not form['has_csrf']:
            vulnerabilities.append({
                'type': 'Missing CSRF Protection',
                'severity': 'High',
                'description': 'Form lacks CSRF token protection',
                'recommendation': 'Implement CSRF tokens for state-changing operations'
            })
            
        # Check input validation
        for input_field in form['inputs']:
            input_vulns = self.analyze_input_security(input_field)
            vulnerabilities.extend(input_vulns)
            
        # Test for input validation bypass
        validation_vulns = self.test_input_validation(form, base_url)
        vulnerabilities.extend(validation_vulns)
        
        return vulnerabilities
        
    def has_sensitive_fields(self, inputs):
        """Check if form contains sensitive fields"""
        sensitive_names = ['password', 'pass', 'pwd', 'email', 'credit', 'card', 'ssn', 'social']
        sensitive_types = ['password', 'email']
        
        for input_field in inputs:
            name = input_field.get('name', '').lower()
            input_type = input_field.get('type', '').lower()
            
            if any(sensitive in name for sensitive in sensitive_names):
                return True
            if input_type in sensitive_types:
                return True
                
        return False
        
    def analyze_input_security(self, input_field):
        """Analyze security of individual input field"""
        vulnerabilities = []
        
        input_type = input_field.get('type', '').lower()
        name = input_field.get('name', '')
        maxlength = input_field.get('maxlength')
        pattern = input_field.get('pattern')
        
        # Check for missing input validation
        if input_type == 'text' and not maxlength:
            vulnerabilities.append({
                'type': 'Missing Input Length Validation',
                'severity': 'Low',
                'field': name,
                'description': f'Input field "{name}" lacks length restrictions',
                'recommendation': 'Implement maxlength attribute and server-side validation'
            })
            
        # Check for weak password fields
        if input_type == 'password':
            if not pattern:
                vulnerabilities.append({
                    'type': 'Weak Password Policy',
                    'severity': 'Medium',
                    'field': name,
                    'description': f'Password field "{name}" lacks complexity requirements',
                    'recommendation': 'Implement strong password policy with pattern validation'
                })
                
        # Check for email validation
        if 'email' in name.lower() and input_type != 'email':
            vulnerabilities.append({
                'type': 'Missing Email Validation',
                'severity': 'Low',
                'field': name,
                'description': f'Email field "{name}" should use type="email"',
                'recommendation': 'Use HTML5 email input type for better validation'
            })
            
        return vulnerabilities
        
    def test_input_validation(self, form, base_url):
        """Test input validation by submitting test payloads"""
        vulnerabilities = []
        
        if not form['inputs']:
            return vulnerabilities
            
        # Test with oversized input
        test_data = {}
        for input_field in form['inputs']:
            name = input_field.get('name', '')
            if name and input_field.get('type', '').lower() not in ['submit', 'button', 'hidden']:
                test_data[name] = 'A' * 1000  # 1000 character string
                
        if test_data:
            form_action = form['action'] or base_url
            response = self.make_request(form_action, form['method'], test_data)
            
            if response and response.status_code == 200:
                if 'error' not in response.text.lower() and 'invalid' not in response.text.lower():
                    vulnerabilities.append({
                        'type': 'Insufficient Input Validation',
                        'severity': 'Medium',
                        'description': 'Form accepts oversized input without proper validation',
                        'recommendation': 'Implement proper server-side input length validation'
                    })
                    
        return vulnerabilities
        
    def display_form_security_results(self, vulnerabilities):
        """Display form security analysis results"""
        print(f"\n{Fore.GREEN}📊 FORM SECURITY ANALYSIS RESULTS:{Style.RESET_ALL}")
        
        if not vulnerabilities:
            print(f"{Fore.GREEN}✅ No obvious form security issues detected{Style.RESET_ALL}")
            return
            
        # Group by severity
        high_vulns = [v for v in vulnerabilities if v.get('severity') == 'High']
        medium_vulns = [v for v in vulnerabilities if v.get('severity') == 'Medium']
        low_vulns = [v for v in vulnerabilities if v.get('severity') == 'Low']
        
        print(f"{Fore.RED}🚨 Found {len(vulnerabilities)} form security issues:{Style.RESET_ALL}")
        
        if high_vulns:
            print(f"\n{Fore.RED}🔴 HIGH SEVERITY ({len(high_vulns)}):{Style.RESET_ALL}")
            for vuln in high_vulns:
                self.display_vulnerability(vuln)
                
        if medium_vulns:
            print(f"\n{Fore.YELLOW}🟡 MEDIUM SEVERITY ({len(medium_vulns)}):{Style.RESET_ALL}")
            for vuln in medium_vulns:
                self.display_vulnerability(vuln)
                
        if low_vulns:
            print(f"\n{Fore.BLUE}🔵 LOW SEVERITY ({len(low_vulns)}):{Style.RESET_ALL}")
            for vuln in low_vulns:
                self.display_vulnerability(vuln)
                
    def display_vulnerability(self, vuln):
        """Display individual vulnerability details"""
        print(f"\n   🎯 {Fore.WHITE}{vuln['type']}{Style.RESET_ALL}")
        print(f"   📄 {vuln['description']}")
        if 'field' in vuln:
            print(f"   📝 Field: {Fore.CYAN}{vuln['field']}{Style.RESET_ALL}")
        print(f"   🛡️ Recommendation: {Fore.GREEN}{vuln['recommendation']}{Style.RESET_ALL}")
        
    def http_header_security_check(self):
        """HTTP header security analysis"""
        print(f"\n{Fore.CYAN}╔══════════════════════════════════════════════════════════════╗")
        print(f"{Fore.CYAN}║               HTTP HEADER SECURITY CHECK                    ║")
        print(f"{Fore.CYAN}╚══════════════════════════════════════════════════════════════╝{Style.RESET_ALL}")
        
        target_url = self.get_target_url()
        if not target_url:
            return
            
        print(f"\n{Fore.BLUE}🔍 Analyzing HTTP security headers...{Style.RESET_ALL}")
        
        # Make request to analyze headers
        response = self.make_request(target_url)
        if not response:
            print(f"{Fore.RED}❌ Could not retrieve headers{Style.RESET_ALL}")
            return
            
        headers = response.headers
        security_issues = []
        
        # Analyze security headers
        print(f"\n{Fore.YELLOW}📡 Checking security headers...{Style.RESET_ALL}")
        security_issues.extend(self.check_security_headers(headers))
        
        # Check for information disclosure
        print(f"\n{Fore.YELLOW}🔍 Checking for information disclosure...{Style.RESET_ALL}")
        security_issues.extend(self.check_information_disclosure(headers))
        
        # Display results
        self.display_header_security_results(headers, security_issues)
        
    def check_security_headers(self, headers):
        """Check for missing or misconfigured security headers"""
        issues = []
        
        # Define required security headers
        security_headers = {
            'X-Frame-Options': {
                'description': 'Prevents clickjacking attacks',
                'recommended': 'DENY or SAMEORIGIN',
                'severity': 'Medium'
            },
            'X-Content-Type-Options': {
                'description': 'Prevents MIME type sniffing',
                'recommended': 'nosniff',
                'severity': 'Low'
            },
            'X-XSS-Protection': {
                'description': 'Enables XSS filtering in browsers',
                'recommended': '1; mode=block',
                'severity': 'Low'
            },
            'Strict-Transport-Security': {
                'description': 'Enforces HTTPS connections',
                'recommended': 'max-age=31536000; includeSubDomains',
                'severity': 'High'
            },
            'Content-Security-Policy': {
                'description': 'Prevents XSS and data injection attacks',
                'recommended': 'default-src \'self\'',
                'severity': 'High'
            },
            'Referrer-Policy': {
                'description': 'Controls referrer information',
                'recommended': 'strict-origin-when-cross-origin',
                'severity': 'Low'
            },
            'Permissions-Policy': {
                'description': 'Controls browser features and APIs',
                'recommended': 'geolocation=(), microphone=(), camera=()',
                'severity': 'Low'
            }
        }
        
        # Check each security header
        for header_name, header_info in security_headers.items():
            header_value = headers.get(header_name)
            
            if not header_value:
                issues.append({
                    'type': 'Missing Security Header',
                    'header': header_name,
                    'severity': header_info['severity'],
                    'description': f'Missing {header_name} header',
                    'impact': header_info['description'],
                    'recommendation': f'Add {header_name}: {header_info["recommended"]}'
                })
            else:
                # Check for weak configurations
                weak_config = self.check_weak_header_config(header_name, header_value)
                if weak_config:
                    issues.append(weak_config)
                    
        return issues
        
    def check_weak_header_config(self, header_name, header_value):
        """Check for weak security header configurations"""
        header_value_lower = header_value.lower()
        
        # Check X-Frame-Options
        if header_name == 'X-Frame-Options':
            if 'allowall' in header_value_lower:
                return {
                    'type': 'Weak Security Header',
                    'header': header_name,
                    'severity': 'High',
                    'description': f'Weak {header_name} configuration: {header_value}',
                    'impact': 'Allows framing from any origin',
                    'recommendation': 'Use DENY or SAMEORIGIN'
                }
                
        # Check Strict-Transport-Security
        elif header_name == 'Strict-Transport-Security':
            if 'max-age' not in header_value_lower:
                return {
                    'type': 'Weak Security Header',
                    'header': header_name,
                    'severity': 'Medium',
                    'description': f'Missing max-age in {header_name}',
                    'impact': 'HSTS policy may not be effective',
                    'recommendation': 'Include max-age directive'
                }
                
        # Check Content-Security-Policy
        elif header_name == 'Content-Security-Policy':
            if 'unsafe-inline' in header_value_lower or 'unsafe-eval' in header_value_lower:
                return {
                    'type': 'Weak Security Header',
                    'header': header_name,
                    'severity': 'High',
                    'description': f'Unsafe CSP directive in {header_name}',
                    'impact': 'Allows potentially dangerous inline scripts',
                    'recommendation': 'Remove unsafe-inline and unsafe-eval directives'
                }
                
        return None
        
    def check_information_disclosure(self, headers):
        """Check for information disclosure in headers"""
        issues = []
        
        # Headers that may disclose sensitive information
        disclosure_headers = {
            'Server': 'Web server information',
            'X-Powered-By': 'Technology stack information',
            'X-AspNet-Version': 'ASP.NET version information',
            'X-AspNetMvc-Version': 'ASP.NET MVC version information',
            'X-Generator': 'CMS or framework information'
        }
        
        for header_name, description in disclosure_headers.items():
            header_value = headers.get(header_name)
            if header_value:
                issues.append({
                    'type': 'Information Disclosure',
                    'header': header_name,
                    'severity': 'Low',
                    'description': f'{header_name} header reveals {description}',
                    'value': header_value,
                    'impact': 'May help attackers identify vulnerabilities',
                    'recommendation': f'Remove or obfuscate {header_name} header'
                })
                
        # Check for debug headers
        debug_headers = ['X-Debug', 'X-Debug-Token', 'X-Debug-Token-Link']
        for debug_header in debug_headers:
            if headers.get(debug_header):
                issues.append({
                    'type': 'Debug Information Disclosure',
                    'header': debug_header,
                    'severity': 'Medium',
                    'description': f'Debug header {debug_header} present',
                    'impact': 'May expose debugging information',
                    'recommendation': f'Remove {debug_header} header in production'
                })
                
        return issues
        
    def display_header_security_results(self, headers, security_issues):
        """Display HTTP header security analysis results"""
        print(f"\n{Fore.GREEN}📊 HTTP HEADER SECURITY ANALYSIS:{Style.RESET_ALL}")
        
        # Display present security headers
        security_header_names = [
            'X-Frame-Options', 'X-Content-Type-Options', 'X-XSS-Protection',
            'Strict-Transport-Security', 'Content-Security-Policy', 'Referrer-Policy'
        ]
        
        print(f"\n{Fore.CYAN}🛡️ Security Headers Present:{Style.RESET_ALL}")
        present_headers = 0
        for header in security_header_names:
            if headers.get(header):
                print(f"   ✅ {Fore.GREEN}{header}: {headers[header]}{Style.RESET_ALL}")
                present_headers += 1
            else:
                print(f"   ❌ {Fore.RED}{header}: Missing{Style.RESET_ALL}")
                
        print(f"\n{Fore.YELLOW}📊 Security Score: {present_headers}/{len(security_header_names)} headers present{Style.RESET_ALL}")
        
        # Display security issues
        if not security_issues:
            print(f"\n{Fore.GREEN}✅ No critical header security issues detected{Style.RESET_ALL}")
            return
            
        # Group by severity
        high_issues = [i for i in security_issues if i.get('severity') == 'High']
        medium_issues = [i for i in security_issues if i.get('severity') == 'Medium']
        low_issues = [i for i in security_issues if i.get('severity') == 'Low']
        
        print(f"\n{Fore.RED}🚨 Found {len(security_issues)} header security issues:{Style.RESET_ALL}")
        
        if high_issues:
            print(f"\n{Fore.RED}🔴 HIGH SEVERITY ({len(high_issues)}):{Style.RESET_ALL}")
            for issue in high_issues:
                self.display_header_issue(issue)
                
        if medium_issues:
            print(f"\n{Fore.YELLOW}🟡 MEDIUM SEVERITY ({len(medium_issues)}):{Style.RESET_ALL}")
            for issue in medium_issues:
                self.display_header_issue(issue)
                
        if low_issues:
            print(f"\n{Fore.BLUE}🔵 LOW SEVERITY ({len(low_issues)}):{Style.RESET_ALL}")
            for issue in low_issues:
                self.display_header_issue(issue)
                
    def display_header_issue(self, issue):
        """Display individual header security issue"""
        print(f"\n   🎯 {Fore.WHITE}{issue['type']}: {issue['header']}{Style.RESET_ALL}")
        print(f"   📄 {issue['description']}")
        if 'value' in issue:
            print(f"   💡 Current Value: {Fore.CYAN}{issue['value']}{Style.RESET_ALL}")
        print(f"   ⚠️ Impact: {issue['impact']}")
        print(f"   🛡️ Recommendation: {Fore.GREEN}{issue['recommendation']}{Style.RESET_ALL}")
        
    def ssl_tls_security_assessment(self):
        """SSL/TLS security assessment"""
        print(f"\n{Fore.CYAN}╔══════════════════════════════════════════════════════════════╗")
        print(f"{Fore.CYAN}║              SSL/TLS SECURITY ASSESSMENT                    ║")
        print(f"{Fore.CYAN}╚══════════════════════════════════════════════════════════════╝{Style.RESET_ALL}")
        
        target_url = self.get_target_url()
        if not target_url:
            return
            
        # Check if URL uses HTTPS
        if not target_url.startswith('https://'):
            print(f"{Fore.RED}❌ Target URL does not use HTTPS{Style.RESET_ALL}")
            print(f"{Fore.YELLOW}🔄 Attempting to check HTTPS version...{Style.RESET_ALL}")
            https_url = target_url.replace('http://', 'https://')
            
            # Test HTTPS availability
            https_response = self.make_request(https_url)
            if not https_response:
                print(f"{Fore.RED}❌ HTTPS not available for this target{Style.RESET_ALL}")
                return
            else:
                target_url = https_url
                print(f"{Fore.GREEN}✅ HTTPS available, proceeding with assessment{Style.RESET_ALL}")
                
        print(f"\n{Fore.BLUE}🔍 Analyzing SSL/TLS configuration...{Style.RESET_ALL}")
        
        ssl_issues = []
        
        # Basic SSL/TLS checks
        print(f"\n{Fore.YELLOW}🔐 Checking SSL/TLS configuration...{Style.RESET_ALL}")
        ssl_issues.extend(self.check_ssl_configuration(target_url))
        
        # Certificate analysis
        print(f"\n{Fore.YELLOW}📜 Analyzing SSL certificate...{Style.RESET_ALL}")
        ssl_issues.extend(self.analyze_ssl_certificate(target_url))
        
        # Protocol and cipher checks
        print(f"\n{Fore.YELLOW}🔧 Checking supported protocols and ciphers...{Style.RESET_ALL}")
        ssl_issues.extend(self.check_ssl_protocols(target_url))
        
        # Display results
        self.display_ssl_results(ssl_issues)
        
    def check_ssl_configuration(self, url):
        """Check basic SSL/TLS configuration"""
        issues = []
        
        try:
            import ssl
            import socket
            from urllib.parse import urlparse
            
            parsed_url = urlparse(url)
            hostname = parsed_url.hostname
            port = parsed_url.port or 443
            
            # Create SSL context
            context = ssl.create_default_context()
            
            # Test connection
            with socket.create_connection((hostname, port), timeout=10) as sock:
                with context.wrap_socket(sock, server_hostname=hostname) as ssock:
                    # Get SSL information
                    ssl_info = {
                        'version': ssock.version(),
                        'cipher': ssock.cipher(),
                        'cert': ssock.getpeercert()
                    }
                    
                    # Check SSL/TLS version
                    if ssl_info['version'] in ['SSLv2', 'SSLv3', 'TLSv1', 'TLSv1.1']:
                        issues.append({
                            'type': 'Weak SSL/TLS Version',
                            'severity': 'High',
                            'description': f'Using outdated protocol: {ssl_info["version"]}',
                            'impact': 'Vulnerable to protocol-specific attacks',
                            'recommendation': 'Upgrade to TLS 1.2 or higher'
                        })
                    else:
                        print(f"{Fore.GREEN}✅ SSL/TLS Version: {ssl_info['version']}{Style.RESET_ALL}")
                        
                    # Check cipher suite
                    if ssl_info['cipher']:
                        cipher_name = ssl_info['cipher'][0]
                        if any(weak in cipher_name.upper() for weak in ['RC4', 'DES', 'MD5', 'NULL']):
                            issues.append({
                                'type': 'Weak Cipher Suite',
                                'severity': 'High',
                                'description': f'Using weak cipher: {cipher_name}',
                                'impact': 'Encryption may be easily broken',
                                'recommendation': 'Configure strong cipher suites only'
                            })
                        else:
                            print(f"{Fore.GREEN}✅ Cipher Suite: {cipher_name}{Style.RESET_ALL}")
                            
        except Exception as e:
            issues.append({
                'type': 'SSL Configuration Error',
                'severity': 'Medium',
                'description': f'Could not analyze SSL configuration: {str(e)}',
                'impact': 'Unable to verify SSL security',
                'recommendation': 'Manually verify SSL configuration'
            })
            
        return issues
        
    def analyze_ssl_certificate(self, url):
        """Analyze SSL certificate details"""
        issues = []
        
        try:
            import ssl
            import socket
            from urllib.parse import urlparse
            from datetime import datetime
            
            parsed_url = urlparse(url)
            hostname = parsed_url.hostname
            port = parsed_url.port or 443
            
            # Get certificate
            context = ssl.create_default_context()
            with socket.create_connection((hostname, port), timeout=10) as sock:
                with context.wrap_socket(sock, server_hostname=hostname) as ssock:
                    cert = ssock.getpeercert()
                    
                    if cert:
                        # Check certificate expiration
                        not_after = cert.get('notAfter')
                        if not_after:
                            expiry_date = datetime.strptime(not_after, '%b %d %H:%M:%S %Y %Z')
                            days_until_expiry = (expiry_date - datetime.now()).days
                            
                            if days_until_expiry < 0:
                                issues.append({
                                    'type': 'Expired Certificate',
                                    'severity': 'High',
                                    'description': f'Certificate expired {abs(days_until_expiry)} days ago',
                                    'impact': 'Users will see security warnings',
                                    'recommendation': 'Renew SSL certificate immediately'
                                })
                            elif days_until_expiry < 30:
                                issues.append({
                                    'type': 'Certificate Expiring Soon',
                                    'severity': 'Medium',
                                    'description': f'Certificate expires in {days_until_expiry} days',
                                    'impact': 'Service interruption if not renewed',
                                    'recommendation': 'Renew SSL certificate soon'
                                })
                            else:
                                print(f"{Fore.GREEN}✅ Certificate valid for {days_until_expiry} days{Style.RESET_ALL}")
                                
                        # Check subject alternative names
                        san = cert.get('subjectAltName', [])
                        if not san:
                            issues.append({
                                'type': 'Missing Subject Alternative Names',
                                'severity': 'Low',
                                'description': 'Certificate lacks Subject Alternative Names',
                                'impact': 'May cause compatibility issues',
                                'recommendation': 'Include SAN in certificate'
                            })
                        else:
                            print(f"{Fore.GREEN}✅ Subject Alternative Names present{Style.RESET_ALL}")
                            
                        # Check key size
                        public_key = cert.get('serialNumber')  # Simplified check
                        print(f"{Fore.GREEN}✅ Certificate analysis completed{Style.RESET_ALL}")
                        
        except Exception as e:
            issues.append({
                'type': 'Certificate Analysis Error',
                'severity': 'Medium',
                'description': f'Could not analyze certificate: {str(e)}',
                'impact': 'Unable to verify certificate security',
                'recommendation': 'Manually verify certificate details'
            })
            
        return issues
        
    def check_ssl_protocols(self, url):
        """Check supported SSL/TLS protocols"""
        issues = []
        
        try:
            # Test for weak protocols (simplified check)
            response = self.make_request(url)
            if response:
                # Check security headers related to HTTPS
                if not response.headers.get('Strict-Transport-Security'):
                    issues.append({
                        'type': 'Missing HSTS Header',
                        'severity': 'Medium',
                        'description': 'Strict-Transport-Security header not present',
                        'impact': 'Users may connect via insecure HTTP',
                        'recommendation': 'Implement HSTS header'
                    })
                else:
                    print(f"{Fore.GREEN}✅ HSTS header present{Style.RESET_ALL}")
                    
                # Check for mixed content indicators
                if 'http://' in response.text and 'https://' in response.url:
                    issues.append({
                        'type': 'Potential Mixed Content',
                        'severity': 'Medium',
                        'description': 'Page may contain mixed HTTP/HTTPS content',
                        'impact': 'Browser security warnings and vulnerabilities',
                        'recommendation': 'Ensure all resources use HTTPS'
                    })
                    
        except Exception as e:
            issues.append({
                'type': 'Protocol Check Error',
                'severity': 'Low',
                'description': f'Could not check protocols: {str(e)}',
                'impact': 'Unable to verify protocol security',
                'recommendation': 'Manually verify supported protocols'
            })
            
        return issues
        
    def display_ssl_results(self, ssl_issues):
        """Display SSL/TLS security assessment results"""
        print(f"\n{Fore.GREEN}📊 SSL/TLS SECURITY ASSESSMENT RESULTS:{Style.RESET_ALL}")
        
        if not ssl_issues:
            print(f"{Fore.GREEN}✅ No critical SSL/TLS security issues detected{Style.RESET_ALL}")
            return
            
        # Group by severity
        high_issues = [i for i in ssl_issues if i.get('severity') == 'High']
        medium_issues = [i for i in ssl_issues if i.get('severity') == 'Medium']
        low_issues = [i for i in ssl_issues if i.get('severity') == 'Low']
        
        print(f"{Fore.RED}🚨 Found {len(ssl_issues)} SSL/TLS security issues:{Style.RESET_ALL}")
        
        if high_issues:
            print(f"\n{Fore.RED}🔴 HIGH SEVERITY ({len(high_issues)}):{Style.RESET_ALL}")
            for issue in high_issues:
                self.display_ssl_issue(issue)
                
        if medium_issues:
            print(f"\n{Fore.YELLOW}🟡 MEDIUM SEVERITY ({len(medium_issues)}):{Style.RESET_ALL}")
            for issue in medium_issues:
                self.display_ssl_issue(issue)
                
        if low_issues:
            print(f"\n{Fore.BLUE}🔵 LOW SEVERITY ({len(low_issues)}):{Style.RESET_ALL}")
            for issue in low_issues:
                self.display_ssl_issue(issue)
                
    def display_ssl_issue(self, issue):
        """Display individual SSL/TLS security issue"""
        print(f"\n   🎯 {Fore.WHITE}{issue['type']}{Style.RESET_ALL}")
        print(f"   📄 {issue['description']}")
        print(f"   ⚠️ Impact: {issue['impact']}")
        print(f"   🛡️ Recommendation: {Fore.GREEN}{issue['recommendation']}{Style.RESET_ALL}")
        
    def authentication_bypass_tester(self):
        """Basic authentication bypass testing"""
        print(f"\n{Fore.CYAN}╔══════════════════════════════════════════════════════════════╗")
        print(f"{Fore.CYAN}║             AUTHENTICATION BYPASS TESTER                   ║")
        print(f"{Fore.CYAN}╚══════════════════════════════════════════════════════════════╝{Style.RESET_ALL}")
        
        target_url = self.get_target_url()
        if not target_url:
            return
            
        print(f"{Fore.YELLOW}🔐 Testing basic authentication bypass techniques...{Style.RESET_ALL}")
        
        # Basic bypass attempts
        bypass_payloads = [
            "admin' --", "admin'/*", "' OR '1'='1' --", 
            "' OR 1=1#", "admin' OR '1'='1"
        ]
        
        vulnerabilities = []
        for payload in bypass_payloads:
            test_data = {'username': payload, 'password': 'test'}
            response = self.make_request(target_url, 'POST', test_data)
            
            if response and ('welcome' in response.text.lower() or 'dashboard' in response.text.lower()):
                vulnerabilities.append({
                    'type': 'Authentication Bypass',
                    'payload': payload,
                    'description': 'Potential authentication bypass detected'
                })
                
        if vulnerabilities:
            print(f"{Fore.RED}🚨 Found {len(vulnerabilities)} potential bypass vulnerabilities{Style.RESET_ALL}")
        else:
            print(f"{Fore.GREEN}✅ No obvious authentication bypass vulnerabilities detected{Style.RESET_ALL}")
            
    def file_upload_security_scanner(self):
        """File upload security scanner"""
        print(f"\n{Fore.CYAN}╔══════════════════════════════════════════════════════════════╗")
        print(f"{Fore.CYAN}║            FILE UPLOAD SECURITY SCANNER                    ║")
        print(f"{Fore.CYAN}╚══════════════════════════════════════════════════════════════╝{Style.RESET_ALL}")
        
        target_url = self.get_target_url()
        if not target_url:
            return
            
        print(f"{Fore.YELLOW}📁 Analyzing file upload security...{Style.RESET_ALL}")
        
        # Look for file upload forms
        response = self.make_request(target_url)
        if response and 'type="file"' in response.text:
            print(f"{Fore.GREEN}✅ File upload functionality detected{Style.RESET_ALL}")
            print(f"{Fore.YELLOW}⚠️ Manual testing recommended for file upload vulnerabilities{Style.RESET_ALL}")
        else:
            print(f"{Fore.BLUE}ℹ️ No file upload forms detected on main page{Style.RESET_ALL}")
            
    def api_security_analyzer(self):
        """API security analyzer"""
        print(f"\n{Fore.CYAN}╔══════════════════════════════════════════════════════════════╗")
        print(f"{Fore.CYAN}║                API SECURITY ANALYZER                       ║")
        print(f"{Fore.CYAN}╚══════════════════════════════════════════════════════════════╝{Style.RESET_ALL}")
        
        target_url = self.get_target_url()
        if not target_url:
            return
            
        print(f"{Fore.YELLOW}🔌 Testing API endpoints...{Style.RESET_ALL}")
        
        # Common API endpoints
        api_endpoints = ['/api', '/api/v1', '/api/v2', '/rest', '/graphql', '/swagger']
        
        found_apis = []
        for endpoint in api_endpoints:
            test_url = target_url.rstrip('/') + endpoint
            response = self.make_request(test_url)
            
            if response and response.status_code == 200:
                found_apis.append(endpoint)
                print(f"{Fore.GREEN}✅ Found API endpoint: {endpoint}{Style.RESET_ALL}")
                
        if found_apis:
            print(f"{Fore.YELLOW}📊 Found {len(found_apis)} API endpoints for further testing{Style.RESET_ALL}")
        else:
            print(f"{Fore.BLUE}ℹ️ No common API endpoints detected{Style.RESET_ALL}")
            
    def comprehensive_web_audit(self):
        """Comprehensive web application audit"""
        print(f"\n{Fore.CYAN}╔══════════════════════════════════════════════════════════════╗")
        print(f"{Fore.CYAN}║             COMPREHENSIVE WEB AUDIT                        ║")
        print(f"{Fore.CYAN}╚══════════════════════════════════════════════════════════════╝{Style.RESET_ALL}")
        
        target_url = self.get_target_url()
        if not target_url:
            return
            
        print(f"{Fore.YELLOW}🔍 Running comprehensive security audit...{Style.RESET_ALL}")
        
        # Run all scans
        print(f"\n{Fore.BLUE}[1/6] SQL Injection Scan...{Style.RESET_ALL}")
        self.sql_injection_scanner()
        
        print(f"\n{Fore.BLUE}[2/6] XSS Vulnerability Scan...{Style.RESET_ALL}")
        self.xss_vulnerability_scanner()
        
        print(f"\n{Fore.BLUE}[3/6] Directory Enumeration...{Style.RESET_ALL}")
        self.directory_file_enumeration()
        
        print(f"\n{Fore.BLUE}[4/6] Form Security Analysis...{Style.RESET_ALL}")
        self.form_security_analyzer()
        
        print(f"\n{Fore.BLUE}[5/6] HTTP Header Security...{Style.RESET_ALL}")
        self.http_header_security_check()
        
        print(f"\n{Fore.BLUE}[6/6] SSL/TLS Assessment...{Style.RESET_ALL}")
        self.ssl_tls_security_assessment()
        
        print(f"\n{Fore.GREEN}✅ Comprehensive audit completed!{Style.RESET_ALL}")
        
    def save_results(self):
        """Save scan results to file"""
        if not self.results:
            print(f"{Fore.YELLOW}❌ No results to save{Style.RESET_ALL}")
            return
            
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        filename = f"reports/web_scan_{timestamp}.json"
        
        os.makedirs('reports', exist_ok=True)
        
        try:
            with open(filename, 'w') as f:
                json.dump(self.results, f, indent=2)
            print(f"{Fore.GREEN}✅ Results saved to {filename}{Style.RESET_ALL}")
        except Exception as e:
            print(f"{Fore.RED}❌ Error saving results: {str(e)}{Style.RESET_ALL}")
            
    def run(self):
        """Main application loop"""
        while True:
            self.clear_screen()
            self.print_banner()
            self.print_menu()
            
            try:
                choice = input().strip()
                
                if choice == '0':
                    print(f"\n{Fore.YELLOW}👋 Exiting Web Application Security Toolkit...{Style.RESET_ALL}")
                    print(f"{Fore.GREEN}🛡️ Stay secure! - DeathSec333{Style.RESET_ALL}")
                    break
                elif choice == '1':
                    self.sql_injection_scanner()
                elif choice == '2':
                    self.xss_vulnerability_scanner()
                elif choice == '3':
                    self.directory_file_enumeration()
                elif choice == '4':
                    self.form_security_analyzer()
                elif choice == '5':
                    self.http_header_security_check()
                elif choice == '6':
                    self.ssl_tls_security_assessment()
                elif choice == '7':
                    self.authentication_bypass_tester()
                elif choice == '8':
                    self.file_upload_security_scanner()
                elif choice == '9':
                    self.api_security_analyzer()
                elif choice == '10':
                    self.comprehensive_web_audit()
                else:
                    print(f"{Fore.RED}❌ Invalid option! Please choose 0-10.{Style.RESET_ALL}")
                    
                if choice != '0':
                    input(f"\n{Fore.YELLOW}Press Enter to continue...{Style.RESET_ALL}")
                    
            except KeyboardInterrupt:
                print(f"\n\n{Fore.YELLOW}👋 Exiting Web Application Security Toolkit...{Style.RESET_ALL}")
                break
            except Exception as e:
                print(f"\n{Fore.RED}❌ Error: {str(e)}{Style.RESET_ALL}")
                input(f"{Fore.YELLOW}Press Enter to continue...{Style.RESET_ALL}")

def main():
    """Main function"""
    try:
        scanner = WebAppSecurityScanner()
        scanner.run()
    except KeyboardInterrupt:
        print(f"\n{Fore.YELLOW}👋 Goodbye!{Style.RESET_ALL}")
    except Exception as e:
        print(f"{Fore.RED}❌ Fatal error: {str(e)}{Style.RESET_ALL}")

if __name__ == "__main__":
    main()
