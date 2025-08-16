#!/usr/bin/env python3
import requests

def scan(target_url):
    print(f"\n🔍 Security Headers Check - Testing: {target_url}")
    print("=" * 60)
    
    # Security headers to check
    security_headers = {
        'X-Frame-Options': 'Prevents clickjacking attacks',
        'X-XSS-Protection': 'Enables XSS filtering',
        'X-Content-Type-Options': 'Prevents MIME type sniffing',
        'Strict-Transport-Security': 'Enforces HTTPS connections',
        'Content-Security-Policy': 'Prevents XSS and data injection',
        'Referrer-Policy': 'Controls referrer information',
        'Permissions-Policy': 'Controls browser features',
        'X-Permitted-Cross-Domain-Policies': 'Controls cross-domain requests'
    }
    
    try:
        response = requests.get(target_url, timeout=10)
        headers = response.headers
        
        print("🔒 Security Headers Analysis:")
        print("-" * 40)
        
        missing_headers = []
        present_headers = []
        
        for header, description in security_headers.items():
            if header in headers:
                present_headers.append(header)
                print(f"✅ {header}: {headers[header]}")
            else:
                missing_headers.append(header)
                print(f"❌ {header}: Missing")
        
        # Additional checks
        print(f"\n📊 Summary:")
        print(f"  ✅ Present: {len(present_headers)}/{len(security_headers)}")
        print(f"  ❌ Missing: {len(missing_headers)}/{len(security_headers)}")
        
        if missing_headers:
            print(f"\n⚠️  Missing Critical Headers:")
            for header in missing_headers:
                print(f"  • {header}: {security_headers[header]}")
        
        # Check for insecure headers
        insecure_headers = []
        if 'Server' in headers:
            insecure_headers.append(f"Server: {headers['Server']} (Information disclosure)")
        if 'X-Powered-By' in headers:
            insecure_headers.append(f"X-Powered-By: {headers['X-Powered-By']} (Information disclosure)")
        
        if insecure_headers:
            print(f"\n🚨 Information Disclosure Headers:")
            for header in insecure_headers:
                print(f"  • {header}")
    
    except requests.exceptions.RequestException as e:
        print(f"❌ Error accessing target: {e}")
