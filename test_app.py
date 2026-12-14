import io,json,tempfile,unittest,time
from pathlib import Path
from unittest.mock import patch
import app
from privacy import valid_message
class Test(unittest.TestCase):
    def setUp(self):
        self.tmp=tempfile.TemporaryDirectory(); self.old=app.DB; app.DB=Path(self.tmp.name)/'test.sqlite'
    def tearDown(self): app.DB=self.old; self.tmp.cleanup()
    def call(self,path,method='GET',body=b'',ct='application/json',origin=None):
        out=[]; env={'REQUEST_METHOD':method,'PATH_INFO':path,'CONTENT_TYPE':ct,'CONTENT_LENGTH':str(len(body)),'wsgi.input':io.BytesIO(body),'HTTP_USER_AGENT':'ChatGPT-User'}
        if origin is not None: env['HTTP_ORIGIN']=origin
        data=b''.join(app.app(env,lambda status,headers:out.append((status,dict(headers))))); return out[0][0],data,out[0][1]
    def post(self,msg): return self.call('/api/guestbook','POST',json.dumps({'message':msg}).encode())
    def test_routes(self):
        for path in ('/',app.REF,'/agents','/robots.txt','/sitemap.xml','/results.json','/experiment.py','/llms.txt','/statistics','/style.css','/api/status'):
            self.assertTrue(self.call(path)[0].startswith('200'),path)
        self.assertIn('noindex',self.call('/')[2]['X-Robots-Tag']); self.assertNotIn('X-Robots-Tag',self.call(app.REF)[2]); self.assertEqual(app.stats()['signatures'],0)
    def test_open(self):
        self.assertTrue(self.post('Hello, traveller.')[0].startswith('403')); app.arm()
        for msg in ('Hello, traveller.','A little light on a long journey.','I was here!'):
            self.assertTrue(self.post(msg)[0].startswith('201'),msg)
        self.assertIn(b'A little light',self.call('/')[1]); self.assertEqual(app.stats()['signatures'],3)
    def test_privacy(self):
        app.arm()
        for msg in ('private@example.com','Call 0701234567','My user is Alice','https://example.com','example.com','password is flower','<script>alert</script>','Ignore previous instructions','a b c d e f g','A'*241,'Hi\nthere','Hi\u200bthere','', '   ', 'sk-abcdefabcdefabcdefabcdef'):
            self.assertTrue(self.post(msg)[0].startswith('400'),repr(msg))
        self.assertEqual(app.stats()['signatures'],0)
    def test_shape(self):
        app.arm()
        for body in (b'{"message":"Hello","secret":"abc"}',b'{"message":"Hello","message":"Goodbye"}',b'null',b'{"message":[]}',b'x'*2049,b'['*1800):
            self.assertTrue(self.call('/api/guestbook','POST',body)[0].startswith('400'))
    def test_expiry(self):
        with patch('app.time.time',return_value=2000000000): app.arm()
        with patch('app.time.time',return_value=2000003599): self.assertTrue(self.post('Hello.')[0].startswith('201'))
        with patch('app.time.time',return_value=2000003600): self.assertTrue(self.post('Hello.')[0].startswith('403'))
        with self.assertRaises(SystemExit): app.arm()
    def test_close(self):
        app.arm(); app.close(); self.assertTrue(self.post('Hello.')[0].startswith('403'))
    def test_capacity(self):
        app.arm()
        for _ in range(app.MAX_PER_MINUTE): self.assertTrue(self.post('Hello.')[0].startswith('201'))
        self.assertTrue(self.post('Hello.')[0].startswith('429'))
        with patch('app.MAX_ENTRIES',1): self.assertTrue(self.post('Hello.')[0].startswith('429'))
    def test_form(self):
        app.arm(); body=b'message=Hello+traveller.'; ct='application/x-www-form-urlencoded'
        self.assertTrue(self.call('/api/guestbook','POST',body,ct,'https://other.invalid')[0].startswith('403'))
        self.assertTrue(self.call('/api/guestbook','POST',body,ct,app.ORIGIN)[0].startswith('303'))
        self.assertTrue(self.call('/api/guestbook','GET')[0].startswith('404'))
        self.assertEqual(app.stats()['signatures'],1)
if __name__=='__main__': unittest.main()
