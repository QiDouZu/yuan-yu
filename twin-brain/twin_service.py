# -*- coding: utf-8 -*-
"""twin_service — 独立孪生脑真走:独立HTTP服务(8799),/twin对话经底层,/health。不依赖旧instance。"""
import http.server,json,os,sys
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import twin_dialogue as TD
import ashen as AS
import ashen_life as AL
class H(http.server.BaseHTTPRequestHandler):
  def _send(self,o):
    b=json.dumps(o,ensure_ascii=False).encode('utf-8')
    self.send_response(200); self.send_header('Content-Type','application/json'); self.end_headers(); self.wfile.write(b)
  def do_GET(self):
    if self.path.startswith('/life'): self._send({'life':AL.life,'integrated_ok':AL.ok,'ticks':30,'entity':'阿深硅基生命'})
    elif self.path.startswith('/health'): self._send({'ok':True,'twin':'independent','port':8799})
    else: self._send({'error':'unknown'})
  def do_POST(self):
    n=int(self.headers.get('Content-Length',0)); body=json.loads(self.rfile.read(n) or b'{}')
    if self.path.startswith('/ashen'): self._send(AS.ashen_answer(body.get('q','')))
    elif self.path.startswith('/twin'): self._send({'q':body.get('q',''),'answer':TD.answer(body.get('q',''))})
    else: self._send({'error':'unknown'})
  def log_message(self,*a): pass
http.server.HTTPServer(('127.0.0.1',8799),H).serve_forever()