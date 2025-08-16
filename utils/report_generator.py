#!/usr/bin/env python3
import json
import datetime
from pathlib import Path

class VulnerabilityReporter:
    def __init__(self):
        self.findings = []
        self.target_url = ""
        self.scan_time = datetime.datetime.now()
    
    def add_finding(self, vulnerability_type, severity, description, payload="", url="", parameter=""):
        finding = {
            "type": vulnerability_type,
            "severity": severity,
            "description": description,
            "payload": payload,
            "url": url,
            "parameter": parameter,
            "timestamp": datetime.datetime.now().isoformat()
        }
        self.findings.append(finding)
    
    def generate_json_report(self, filename=None):
        if not filename:
            timestamp = self.scan_time.strftime("%Y%m%d_%H%M%S")
            filename = f"security_report_{timestamp}.json"
        
        report = {
            "target": self.target_url,
            "scan_time": self.scan_time.isoformat(),
            "total_vulnerabilities": len(self.findings),
            "severity_breakdown": self._get_severity_breakdown(),
            "findings": self.findings
        }
        
        with open(filename, 'w') as f:
            json.dump(report, f, indent=2)
        
        print(f"📄 JSON report saved: {filename}")
        return filename
    
    def generate_html_report(self, filename=None):
        if not filename:
            timestamp = self.scan_time.strftime("%Y%m%d_%H%M%S")
            filename = f"security_report_{timestamp}.html"
        
        html_content = self._generate_html_content()
        
        with open(filename, 'w') as f:
            f.write(html_content)
        
        print(f"🌐 HTML report saved: {filename}")
        return filename
    
    def _get_severity_breakdown(self):
        breakdown = {"CRITICAL": 0, "HIGH": 0, "MEDIUM": 0, "LOW": 0}
        for finding in self.findings:
            severity = finding.get("severity", "LOW")
            breakdown[severity] = breakdown.get(severity, 0) + 1
        return breakdown
    
    def _generate_html_content(self):
        severity_breakdown = self._get_severity_breakdown()
        
        html = f"""
<!DOCTYPE html>
<html>
<head>
    <title>Security Assessment Report - DeathSec333 Edition</title>
    <style>
        body {{ font-family: Arial, sans-serif; margin: 20px; }}
        .header {{ background: #2c3e50; color: white; padding: 20px; border-radius: 5px; }}
        .summary {{ background: #ecf0f1; padding: 15px; margin: 20px 0; border-radius: 5px; }}
        .critical {{ color: #e74c3c; font-weight: bold; }}
        .high {{ color: #f39c12; font-weight: bold; }}
        .medium {{ color: #f1c40f; font-weight: bold; }}
        .low {{ color: #27ae60; font-weight: bold; }}
        .finding {{ border: 1px solid #bdc3c7; margin: 10px 0; padding: 15px; border-radius: 5px; }}
        .payload {{ background: #2c3e50; color: #ecf0f1; padding: 10px; font-family: monospace; border-radius: 3px; }}
    </style>
</head>
<body>
    <div class="header">
        <h1>🕷️ Web Application Security Assessment</h1>
        <h2>DeathSec333 Edition</h2>
        <p><strong>Target:</strong> {self.target_url}</p>
        <p><strong>Scan Date:</strong> {self.scan_time.strftime("%Y-%m-%d %H:%M:%S")}</p>
    </div>
    
    <div class="summary">
        <h2>📊 Executive Summary</h2>
        <p><strong>Total Vulnerabilities Found:</strong> {len(self.findings)}</p>
        <ul>
            <li><span class="critical">CRITICAL:</span> {severity_breakdown['CRITICAL']}</li>
            <li><span class="high">HIGH:</span> {severity_breakdown['HIGH']}</li>
            <li><span class="medium">MEDIUM:</span> {severity_breakdown['MEDIUM']}</li>
            <li><span class="low">LOW:</span> {severity_breakdown['LOW']}</li>
        </ul>
    </div>
    
    <h2>🔍 Detailed Findings</h2>
"""
        
        for i, finding in enumerate(self.findings, 1):
            severity_class = finding['severity'].lower()
            html += f"""
    <div class="finding">
        <h3>#{i} - {finding['type']} <span class="{severity_class}">({finding['severity']})</span></h3>
        <p><strong>Description:</strong> {finding['description']}</p>
        <p><strong>Parameter:</strong> {finding.get('parameter', 'N/A')}</p>
        <p><strong>URL:</strong> <code>{finding.get('url', 'N/A')}</code></p>
        {f'<div class="payload"><strong>Payload:</strong><br>{finding["payload"]}</div>' if finding.get('payload') else ''}
    </div>
"""
        
        html += """
</body>
</html>
"""
        return html

# Global reporter instance
reporter = VulnerabilityReporter()
