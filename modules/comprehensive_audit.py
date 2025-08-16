#!/usr/bin/env python3
from . import sql_injection, xss_scanner, directory_enum, form_analyzer, header_security, ssl_tls_check

def full_scan(target_url):
    print(f"\n🔍 COMPREHENSIVE SECURITY AUDIT")
    print(f"Target: {target_url}")
    print("=" * 80)
    
    modules = [
        ("SQL Injection", sql_injection),
        ("XSS Scanner", xss_scanner),
        ("Directory Enumeration", directory_enum),
        ("Form Analysis", form_analyzer),
        ("Security Headers", header_security),
        ("SSL/TLS Check", ssl_tls_check)
    ]
    
    for module_name, module in modules:
        try:
            print(f"\n{'='*20} {module_name} {'='*20}")
            module.scan(target_url)
        except Exception as e:
            print(f"❌ Error running {module_name}: {e}")
    
    print(f"\n{'='*80}")
    print("🎯 COMPREHENSIVE AUDIT COMPLETE")
    print("Review all findings above for security vulnerabilities")
    print("=" * 80)
