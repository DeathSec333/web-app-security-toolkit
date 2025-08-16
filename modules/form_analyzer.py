#!/usr/bin/env python3
import requests
from bs4 import BeautifulSoup
from urllib.parse import urljoin

def scan(target_url):
    print(f"\n🔍 Form Analyzer - Testing: {target_url}")
    print("=" * 60)
    
    try:
        response = requests.get(target_url, timeout=10)
        soup = BeautifulSoup(response.text, 'html.parser')
        forms = soup.find_all('form')
        
        if not forms:
            print("❌ No forms found on the page")
            return
        
        print(f"📋 Found {len(forms)} form(s) to analyze")
        
        for i, form in enumerate(forms, 1):
            print(f"\n🎯 Form {i} Analysis:")
            print("-" * 40)
            
            # Form attributes
            action = form.get('action', 'Not specified')
            method = form.get('method', 'GET').upper()
            enctype = form.get('enctype', 'application/x-www-form-urlencoded')
            
            print(f"Action: {action}")
            print(f"Method: {method}")
            print(f"Encoding: {enctype}")
            
            # Security checks
            security_issues = []
            
            if method == 'GET':
                security_issues.append("🚨 Form uses GET method - sensitive data may be exposed in URL")
            
            if not action.startswith('https://') and 'password' in str(form).lower():
                security_issues.append("🚨 Password form not using HTTPS")
            
            # Find input fields
            inputs = form.find_all(['input', 'textarea', 'select'])
            print(f"\n📝 Input Fields ({len(inputs)}):")
            
            for input_field in inputs:
                field_name = input_field.get('name', 'unnamed')
                field_type = input_field.get('type', 'text')
                required = 'required' if input_field.get('required') else 'optional'
                
                print(f"  • {field_name} ({field_type}) - {required}")
                
                # Security checks for inputs
                if field_type == 'password' and not input_field.get('autocomplete') == 'off':
                    security_issues.append(f"🚨 Password field '{field_name}' allows autocomplete")
                
                if field_type == 'file' and enctype != 'multipart/form-data':
                    security_issues.append(f"🚨 File upload field without proper encoding")
            
            # Display security issues
            if security_issues:
                print(f"\n⚠️  Security Issues:")
                for issue in security_issues:
                    print(f"  {issue}")
            else:
                print(f"\n✅ No obvious security issues detected")
    
    except requests.exceptions.RequestException as e:
        print(f"❌ Error accessing target: {e}")
