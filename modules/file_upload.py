#!/usr/bin/env python3
import requests
from bs4 import BeautifulSoup
import tempfile
import os

def scan(target_url):
    print(f"\n🔍 File Upload Vulnerability Scanner - Testing: {target_url}")
    print("=" * 60)
    
    try:
        response = requests.get(target_url, timeout=10)
        soup = BeautifulSoup(response.text, 'html.parser')
        
        # Find file upload forms
        file_inputs = soup.find_all('input', {'type': 'file'})
        
        if not file_inputs:
            print("❌ No file upload forms found")
            return
        
        print(f"📁 Found {len(file_inputs)} file upload field(s)")
        
        # Test payloads
        test_files = {
            'test.php': '<?php echo "PHP execution test"; ?>',
            'test.jsp': '<% out.println("JSP execution test"); %>',
            'test.asp': '<%Response.Write("ASP execution test")%>',
            'test.txt': 'Normal text file',
            'test.jpg.php': '<?php echo "Double extension test"; ?>',
            'test.php.jpg': '<?php echo "Reverse extension test"; ?>'
        }
        
        for file_input in file_inputs:
            form = file_input.find_parent('form')
            if not form:
                continue
            
            action = form.get('action', target_url)
            method = form.get('method', 'POST').upper()
            
            print(f"\n🎯 Testing upload form: {action}")
            
            for filename, content in test_files.items():
                print(f"  Testing: {filename}")
                
                try:
                    # Create temporary file
                    with tempfile.NamedTemporaryFile(mode='w', suffix=filename, delete=False) as tmp_file:
                        tmp_file.write(content)
                        tmp_file_path = tmp_file.name
                    
                    # Prepare upload
                    with open(tmp_file_path, 'rb') as f:
                        files = {file_input.get('name', 'file'): (filename, f, 'application/octet-stream')}
                        
                        if method == 'POST':
                            upload_response = requests.post(action, files=files, timeout=10)
                        else:
                            upload_response = requests.request(method, action, files=files, timeout=10)
                    
                    # Check response
                    if upload_response.status_code == 200:
                        if 'success' in upload_response.text.lower() or 'uploaded' in upload_response.text.lower():
                            print(f"    ✅ Upload successful - Check for execution!")
                            if filename.endswith(('.php', '.jsp', '.asp')):
                                print(f"    🚨 POTENTIAL CODE EXECUTION RISK!")
                        else:
                            print(f"    ❌ Upload failed or blocked")
                    else:
                        print(f"    ❌ Upload failed ({upload_response.status_code})")
                    
                    # Cleanup
                    os.unlink(tmp_file_path)
                
                except Exception as e:
                    print(f"    ❌ Error testing {filename}: {e}")
    
    except requests.exceptions.RequestException as e:
        print(f"❌ Error accessing target: {e}")
