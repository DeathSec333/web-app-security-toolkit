#!/usr/bin/env python3
"""
Web Application Security Toolkit v1.0.0
DeathSec333 Edition
"""

import sys
import os
from modules import (
    sql_injection, xss_scanner, directory_enum, form_analyzer,
    header_security, ssl_tls_check, auth_bypass, file_upload,
    api_security, comprehensive_audit
)

# Import reporting functionality
try:
    from utils.report_generator import reporter
    from utils.stealth_config import stealth
    REPORTING_AVAILABLE = True
except ImportError:
    REPORTING_AVAILABLE = False
    print("⚠️  Reporting modules not found - basic functionality only")

def display_banner():
    banner = """
╔══════════════════════════════════════════════════════════════╗
║        🕷️  WEB APPLICATION SECURITY TOOLKIT v1.0.0          ║
║                    DeathSec333 Edition                      ║
╚══════════════════════════════════════════════════════════════╝
    """
    print(banner)

def display_menu():
    print("\n🔍 Available Security Modules:")
    print("1. SQL Injection Scanner")
    print("2. XSS (Cross-Site Scripting) Scanner")
    print("3. Directory Enumeration")
    print("4. Form Analyzer")
    print("5. Security Headers Check")
    print("6. SSL/TLS Configuration Test")
    print("7. Authentication Bypass")
    print("8. File Upload Vulnerabilities")
    print("9. API Security Assessment")
    print("10. Comprehensive Security Audit")
    if REPORTING_AVAILABLE:
        print("11. Generate Security Reports")
    print("0. Exit")

def generate_reports():
    """Generate vulnerability reports"""
    if not REPORTING_AVAILABLE:
        print("❌ Reporting functionality not available")
        return
    
    print("\n📊 Generating Security Reports...")
    
    if reporter.findings:
        json_file = reporter.generate_json_report()
        html_file = reporter.generate_html_report()
        
        print(f"\n✅ Reports Generated:")
        print(f"   📄 JSON: {json_file}")
        print(f"   🌐 HTML: {html_file}")
        print(f"   📊 Total Vulnerabilities: {len(reporter.findings)}")
        
        # Display summary
        severity_breakdown = reporter._get_severity_breakdown()
        print(f"\n🎯 Vulnerability Summary:")
        for severity, count in severity_breakdown.items():
            if count > 0:
                print(f"   {severity}: {count}")
    else:
        print("❌ No vulnerabilities found to report")
        print("💡 Run some scans first to generate findings")

def main():
    display_banner()

    if len(sys.argv) < 2:
        print("Usage: python3 web_app_scanner.py <target_url>")
        sys.exit(1)

    target_url = sys.argv[1]
    
    # Set target URL for reporting
    if REPORTING_AVAILABLE:
        reporter.target_url = target_url

    while True:
        display_menu()
        choice = input("\n🎯 Select module (0-10): ").strip()

        if choice == "0":
            print("👋 Exiting toolkit...")
            break
        elif choice == "1":
            sql_injection.scan(target_url)
        elif choice == "2":
            xss_scanner.scan(target_url)
        elif choice == "3":
            directory_enum.scan(target_url)
        elif choice == "4":
            form_analyzer.scan(target_url)
        elif choice == "5":
            header_security.scan(target_url)
        elif choice == "6":
            ssl_tls_check.scan(target_url)
        elif choice == "7":
            auth_bypass.scan(target_url)
        elif choice == "8":
            file_upload.scan(target_url)
        elif choice == "9":
            print("🚧 API Security module - Coming soon!")
        elif choice == "10":
            comprehensive_audit.full_scan(target_url)
        elif choice == "11" and REPORTING_AVAILABLE:
            generate_reports()
        else:
            print("❌ Invalid choice!")

if __name__ == "__main__":
    main()
