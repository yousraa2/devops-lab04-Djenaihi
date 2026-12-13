import json, os, tempfile, threading, unittest
from urllib.request import Request, urlopen
from urllib.error import HTTPError
from http.server import ThreadingHTTPServer
import app

class ApplicationTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.temp = tempfile.TemporaryDirectory()
        os.environ['SQLITE_PATH'] = cls.temp.name+'/test.db'
        app.init_db()
        cls.server = ThreadingHTTPServer(('127.0.0.1',0),app.Handler)
        cls.thread=threading.Thread(target=cls.server.serve_forever, daemon=True);cls.thread.start()
        cls.base = 'http://127.0.0.1:'+str(cls.server.server_port)
    @classmethod
    def tearDownClass(cls):
        cls.server.shutdown();cls.server.server_close();cls.thread.join();cls.temp.cleanup()
    def request(self,path,method='GET',data=None):
        req=Request(self.base+path,data=json.dumps(data).encode() if data is not None else None,method=method,headers={'Content-Type':'application/json'})
        with urlopen(req,timeout=5) as response:return response.status,response.read().decode()
    def test_health_and_ui(self):
        self.assertEqual(self.request('/health')[0],200)
        self.assertEqual(self.request('/ready')[0],200)
        self.assertIn('Task Manager',self.request('/')[1])
        self.assertIn('version',json.loads(self.request('/api/info')[1]))
    def test_task_lifecycle_and_metrics(self):
        self.assertEqual(self.request('/api/tasks','POST',{'title':'Lab test'})[0],201)
        task=next(t for t in json.loads(self.request('/api/tasks')[1]) if t['title']=='Lab test')
        self.request('/api/tasks/'+str(task['id']),'PATCH')
        self.assertTrue(next(t for t in json.loads(self.request('/api/tasks')[1]) if t['id']==task['id'])['done'])
        self.assertIn('task_manager_operations_total{operation="created"}',self.request('/metrics')[1])
        self.request('/api/tasks/'+str(task['id']),'DELETE')
        self.assertFalse(any(t['id']==task['id'] for t in json.loads(self.request('/api/tasks')[1])))
    def test_validation(self):
        with self.assertRaises(HTTPError) as ctx:self.request('/api/tasks','POST',{'title':' '})
        self.assertEqual(ctx.exception.code,400)
if __name__=='__main__': unittest.main()
