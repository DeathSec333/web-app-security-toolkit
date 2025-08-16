#!/usr/bin/env python3
import requests
import ssl
import socket
from urllib.parse import urlparse

def scan(target_url):
    print(f"\n🔍 SSL/TLS Configuration Test - Testing: {target_url}")
    print("=" * 60)
    
    parsed_url = urlparse(target_url)
    hostname = parsed_url.hostname
    port = parsed_url.port or (443 if parsed_url.scheme == 'https' else 80)
    
    if parsed_url.scheme != 'https':
        print("❌ Target is not using HTTPS")
        return
    
    try:
        # Test HTTPS connection
        response = requests.get(target_url, timeout=10)
        print(f"✅ HTTPS connection successful")
        
        # Get SSL certificate info
        context = ssl.create_default_context()
        with socket.create_connection((hostname, port), timeout=10) as sock:
            with context.wrap_socket(sock, server_hostname=hostname) as ssock:
                cert = ssock.getpeercert()
                cipher = ssock.cipher()
                version = ssock.version()
                
                print(f"\n🔒 SSL/TLS Information:")
                print(f"  Protocol Version: {version}")
                print(f"  Cipher Suite: {cipher[0] if cipher else 'Unknown'}")
                print(f"  Key Exchange: {cipher[1] if cipher else 'Unknown'}")
                print(f"  Encryption: {cipher[2] if cipher else 'Unknown'}")
                
                print(f"\n📜 Certificate Information:")
                print(f"  Subject: {dict(x[0] for x in cert['subject'])}")
                print(f"  Issuer: {dict(x[0] for x in cert['issuer'])}")
                print(f"  Valid From: {cert['notBefore']}")
                print(f"  Valid Until: {cert['notAfter']}")
                
                # Security checks
                security_issues = []
                
                if version in ['SSLv2', 'SSLv3', 'TLSv1', 'TLSv1.1']:
                    security_issues.append(f"🚨 Outdated protocol version: {version}")
                
                if cipher and 'RC4' in cipher[0]:
                    security_issues.append("🚨 Weak cipher: RC4 detected")
                
                if cipher and 'DES' in cipher[0]:
                    security_issues.append("🚨 Weak cipher: DES detected")
                
                # Check HSTS header
                if 'Strict-Transport-Security' not in response.headers:
                    security_issues.append("🚨 Missing HSTS header")
                
                if security_issues:
                    print(f"\n⚠️  Security Issues:")
                    for issue in security_issues:
                        print(f"  {issue}")
                else:
                    print(f"\n✅ SSL/TLS configuration appears secure")
    
    except Exception as e:
        print(f"❌ Error testing SSL/TLS: {e}")
