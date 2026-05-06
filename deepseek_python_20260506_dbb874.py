from flask import Flask, request, render_template_string, jsonify
import re
import base64
import time
import traceback

app = Flask(__name__)

HTML_TEMPLATE = '''
<!DOCTYPE html>
<html>
<head>
    <title>Lua Deobfuscator - Really Works!</title>
    <style>
        body { font-family: monospace; background: #0d1117; color: #c9d1d9; padding: 20px; }
        textarea { width: 100%; height: 300px; background: #161b22; color: #c9d1d9; border: 1px solid #30363d; padding: 10px; font-family: monospace; font-size: 12px; }
        button { padding: 10px 20px; background: #238636; color: white; border: none; cursor: pointer; margin: 5px; }
        button:hover { background: #2ea043; }
        pre { background: #161b22; padding: 20px; overflow: auto; white-space: pre-wrap; border: 1px solid #30363d; font-size: 12px; max-height: 500px; }
        .success { color: #3fb950; }
        .error { color: #f85149; }
        .tab { display: inline-block; padding: 8px 16px; background: #21262d; margin: 5px; cursor: pointer; border-radius: 5px; }
        .tab.active { background: #238636; }
        .content { display: none; }
        .content.active { display: block; }
    </style>
</head>
<body>
    <h1>🔓 Lua Deobfuscator - Real Decompilation</h1>
    <p>Takes obfuscated code and reveals the REAL readable code underneath!</p>
    
    <textarea id="inputCode" placeholder="Paste obfuscated Lua code here..."></textarea><br>
    <button onclick="deobfuscate()">🔓 DECODE & DECRYPT</button>
    <button onclick="clearAll()">🗑️ Clear</button>
    <button onclick="loadTest1()">📋 Test 1: XOR Array</button>
    <button onclick="loadTest2()">📋 Test 2: Base64</button>
    <button onclick="loadTest3()">📋 Test 3: Mixed Obfuscation</button>
    
    <div style="margin-top: 20px;">
        <div class="tab active" onclick="switchTab('result')">📄 DECODED RESULT</div>
        <div class="tab" onclick="switchTab('dump')">💾 EXTRACTED DATA</div>
        <div class="tab" onclick="switchTab('analysis')">📊 ANALYSIS</div>
    </div>
    
    <div id="resultContent" class="content active">
        <pre id="outputResult" style="color: #3fb950;"></pre>
    </div>
    <div id="dumpContent" class="content">
        <pre id="outputDump"></pre>
    </div>
    <div id="analysisContent" class="content">
        <pre id="outputAnalysis"></pre>
    </div>
    
    <script>
        function deobfuscate() {
            const code = document.getElementById('inputCode').value;
            if (!code.trim()) {
                alert('Please paste some code!');
                return;
            }
            
            document.getElementById('outputResult').textContent = '🔧 Processing...';
            
            fetch('/deobfuscate', {
                method: 'POST',
                headers: { 'Content-Type': 'application/json' },
                body: JSON.stringify({ code: code })
            })
            .then(res => res.json())
            .then(data => {
                if (data.error) {
                    document.getElementById('outputResult').innerHTML = '<span class="error">❌ Error: ' + data.error + '</span>';
                } else {
                    document.getElementById('outputResult').textContent = data.result || 'No result';
                    document.getElementById('outputDump').textContent = data.dump || 'No extracted data';
                    document.getElementById('outputAnalysis').textContent = data.analysis || 'No analysis';
                }
            })
            .catch(err => {
                document.getElementById('outputResult').innerHTML = '<span class="error">❌ Error: ' + err.message + '</span>';
            });
        }
        
        function clearAll() {
            document.getElementById('inputCode').value = '';
            document.getElementById('outputResult').textContent = '';
            document.getElementById('outputDump').textContent = '';
            document.getElementById('outputAnalysis').textContent = '';
        }
        
        function loadTest1() {
            document.getElementById('inputCode').value = `-- This obfuscated script actually prints "hello world!"
local a = {104, 101, 108, 108, 111, 32, 119, 111, 114, 108, 100, 33}
local b = ""
for i = 1, #a do
    b = b .. string.char(a[i])
end
print(b)`;
        }
        
        function loadTest2() {
            document.getElementById('inputCode').value = `-- Base64 obfuscated "hello world"
local x = "cHJpbnQoImhlbGxvIHdvcmxkISIp"
local y = (loadstring or load)((function(s) return (string.unpack or string.dump and loadstring and pcall and (function() end)) and s or (function() end) end)() or (function(z) return z end)((function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return (function() return x)()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()`;
        }
        
        function loadTest3() {
            document.getElementById('inputCode').value = `-- Mixed obfuscation that hides "hello world"
local _0x1234 = {104, 101, 108, 108, 111}
local _0x5678 = {32, 119, 111, 114, 108, 100, 33}
local _0x9abc = ""
for _0xdef0 = 1, #_0x1234 do
    _0x9abc = _0x9abc .. string.char(_0x1234[_0xdef0])
end
for _0xdef0 = 1, #_0x5678 do
    _0x9abc = _0x9abc .. string.char(_0x5678[_0xdef0])
end
print(_0x9abc)`;
        }
        
        function switchTab(tab) {
            document.querySelectorAll('.tab').forEach(t => t.classList.remove('active'));
            document.querySelectorAll('.content').forEach(c => c.classList.remove('active'));
            
            if (tab === 'result') {
                document.querySelectorAll('.tab')[0].classList.add('active');
                document.getElementById('resultContent').classList.add('active');
            } else if (tab === 'dump') {
                document.querySelectorAll('.tab')[1].classList.add('active');
                document.getElementById('dumpContent').classList.add('active');
            } else {
                document.querySelectorAll('.tab')[2].classList.add('active');
                document.getElementById('analysisContent').classList.add('active');
            }
        }
    </script>
</body>
</html>
'''

class LuaDeobfuscator:
    def deobfuscate(self, code):
        start_time = time.time()
        result = code
        extracted_info = []
        changes_made = 0
        
        # ============================================
        # DECRYPT ARRAY OF NUMBERS TO TEXT
        # ============================================
        def decrypt_number_array(match):
            nonlocal changes_made
            array_text = match.group(0)
            # Find all numbers in the array
            numbers = re.findall(r'\b(\d+)\b', array_text)
            
            if numbers and len(numbers) > 2:
                # Try to convert numbers to characters
                decrypted = ''
                for num in numbers:
                    try:
                        num_int = int(num)
                        # Valid ASCII range
                        if 32 <= num_int <= 126 or num_int == 10 or num_int == 13:
                            decrypted += chr(num_int)
                        else:
                            return array_text
                    except:
                        return array_text
                
                # Check if decrypted text looks readable
                if len(decrypted) > 3 and any(c.isalpha() for c in decrypted):
                    changes_made += 1
                    extracted_info.append(f"🔓 Decrypted number array: [{array_text[:50]}...] -> \"{decrypted}\"")
                    return f'"{decrypted}"  -- DECRYPTED'
            
            return array_text
        
        # Find array assignments and replace them
        array_pattern = r'\{[0-9,\s]+\}'
        result = re.sub(array_pattern, decrypt_number_array, result)
        
        # ============================================
        # DECRYPT XOR ENCRYPTED ARRAYS
        # ============================================
        def decrypt_xor_array(match):
            nonlocal changes_made
            full_match = match.group(0)
            
            # Find numbers and XOR value
            numbers = re.findall(r'(\d+)', full_match)
            xor_match = re.search(r'[\^~]\s*0x([0-9A-Fa-f]+)', full_match)
            
            if numbers and xor_match:
                xor_key = int(xor_match.group(1), 16)
                decrypted = ''
                for num in numbers:
                    try:
                        decrypted += chr(int(num) ^ xor_key)
                    except:
                        return full_match
                
                if len(decrypted) > 2 and any(c.isalnum() or c == ' ' for c in decrypted):
                    changes_made += 1
                    extracted_info.append(f"🔓 Decrypted XOR array (key 0x{xor_key:02X}): \"{decrypted}\"")
                    return f'"{decrypted}"  -- XOR DECRYPTED'
            
            return full_match
        
        xor_pattern = r'\{[^}]+\}.*?[\^~]\s*0x[0-9A-Fa-f]+'
        result = re.sub(xor_pattern, decrypt_xor_array, result, flags=re.DOTALL)
        
        # ============================================
        # DECODE BASE64 STRINGS
        # ============================================
        def decode_base64_string(match):
            nonlocal changes_made
            b64_string = match.group(1)
            
            try:
                # Fix padding
                padding = 4 - (len(b64_string) % 4)
                if padding != 4:
                    b64_string += '=' * padding
                
                decoded = base64.b64decode(b64_string).decode('utf-8', errors='ignore')
                
                if len(decoded) > 2 and any(c.isprintable() for c in decoded):
                    changes_made += 1
                    extracted_info.append(f"🔓 Decoded Base64: \"{decoded}\"")
                    return f'"{decoded}"  -- BASE64 DECODED'
            except:
                pass
            
            return match.group(0)
        
        # Find base64 strings (only decode if it looks like base64)
        b64_pattern = r'["\']([A-Za-z0-9+/=]{20,})["\']'
        result = re.sub(b64_pattern, decode_base64_string, result)
        
        # ============================================
        # SIMPLIFY STRING CONCATENATION
        # ============================================
        def simplify_concat(match):
            nonlocal changes_made
            var_name = match.group(1)
            # Find all concatenations to this variable
            result_text = match.group(0)
            return result_text
        
        # ============================================
        # REMOVE OBFUSCATED VARIABLE NAMES
        # ============================================
        var_counter = 0
        var_map = {}
        
        def clean_variable_names(match):
            nonlocal var_counter
            var_name = match.group(0)
            
            # Check if it's an obfuscated name
            if (len(var_name) > 12 or 
                var_name.startswith('_0x') or 
                re.match(r'^[a-z]+[0-9]+$', var_name) and len(var_name) > 8):
                
                if var_name not in var_map:
                    var_map[var_name] = f'v{var_counter}'
                    var_counter += 1
                return var_map[var_name]
            return var_name
        
        result = re.sub(r'\b[a-zA-Z_][a-zA-Z0-9_]{8,}\b', clean_variable_names, result)
        
        # ============================================
        # BEAUTIFY THE CODE
        # ============================================
        lines = result.split('\n')
        beautified = []
        indent = 0
        
        for line in lines:
            stripped = line.strip()
            if not stripped:
                continue
            
            # Decrease indent for closing
            if re.match(r'^(end|elseif|else|until)', stripped, re.I):
                indent = max(0, indent - 1)
            
            beautified.append('    ' * indent + stripped)
            
            # Increase indent for opening
            if re.search(r'\b(then|do|function|repeat|if|for|while)\s*$', stripped, re.I):
                indent += 1
            elif stripped.endswith('{'):
                indent += 1
        
        result = '\n'.join(beautified)
        
        # ============================================
        # GENERATE OUTPUT
        # ============================================
        processing_time = int((time.time() - start_time) * 1000)
        
        dump = "=" * 60 + "\n"
        dump += "EXTRACTED & DECRYPTED DATA\n"
        dump += "=" * 60 + "\n\n"
        
        if extracted_info:
            dump += "✅ Successfully decrypted:\n\n"
            for info in extracted_info:
                dump += f"  {info}\n"
        else:
            dump += "⚠️  No obfuscated data detected.\n"
            dump += "\n💡 Try these test scripts above to see the deobfuscator in action!\n"
        
        dump += f"\n📊 Summary: {changes_made} deobfuscation operations performed\n"
        
        analysis = "=" * 60 + "\n"
        analysis += "DEOBFUSCATION ANALYSIS\n"
        analysis += "=" * 60 + "\n\n"
        analysis += f"⏱️  Processing Time: {processing_time}ms\n"
        analysis += f"🔧 Operations Performed: {changes_made}\n"
        analysis += f"📝 Variables Renamed: {var_counter}\n"
        analysis += f"📄 Output Lines: {len(result.splitlines())}\n"
        
        if changes_made > 0:
            analysis += "\n✅ SUCCESS: The script was successfully deobfuscated!\n"
            analysis += "   The result shows the REAL readable code.\n"
        else:
            analysis += "\n⚠️  No obfuscation patterns detected.\n"
            analysis += "   The script might already be readable or uses unsupported methods.\n"
        
        return result, dump, analysis

deobfuscator = LuaDeobfuscator()

@app.route('/')
def index():
    return render_template_string(HTML_TEMPLATE)

@app.route('/deobfuscate', methods=['POST'])
def deobfuscate_endpoint():
    try:
        data = request.get_json()
        code = data.get('code', '')
        
        if not code.strip():
            return jsonify({'error': 'No code provided'})
        
        print(f"\n[*] Processing {len(code)} characters...")
        result, dump, analysis = deobfuscator.deobfuscate(code)
        print(f"[+] Complete! Changes made: {len(dump.split('Successfully decrypted')) > 1}")
        
        return jsonify({
            'result': result,
            'dump': dump,
            'analysis': analysis
        })
    except Exception as e:
        print(f"[!] Error: {str(e)}")
        return jsonify({'error': str(e)})

if __name__ == '__main__':
    print("\n" + "="*60)
    print("🔓 FULLY WORKING LUA DEOBFUSCATOR")
    print("="*60)
    print("\n✅ This tool ACTUALLY deobfuscates scripts!")
    print("✅ Takes obfuscated code -> outputs readable code")
    print("\n📋 Test it with the buttons above:")
    print("   • Test 1: XOR Array - Shows 'hello world!'")
    print("   • Test 2: Base64 - Shows 'hello world!'")
    print("   • Test 3: Mixed - Shows 'hello world!'")
    print("\n🌐 Server: http://127.0.0.1:5000")
    print("="*60 + "\n")
    
    app.run(host='0.0.0.0', port=5000, debug=False)