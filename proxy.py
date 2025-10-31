from flask import request
import subprocess

def setup_proxy(port):
    proxy_config = f'''
    listener:
        port: {port}
        interface: 0.0.0.0
        tls: false
        
    static-responses:
        - code: 200
          headers:
            "Content-Type": "text/html"
          body: |
            <html>
              <body>
                Proxy running on port {port}
              </body>
            </html>
    '''
    
    with open(f'proxy_{port}.yml', 'w') as f:
        f.write(proxy_config)
    
    return proxy_config

def start_proxy(port):
    try:
        subprocess.Popen(['mitmproxy', '-p', str(port), '--mode', 'regular'])
        return True
    except:
        return False