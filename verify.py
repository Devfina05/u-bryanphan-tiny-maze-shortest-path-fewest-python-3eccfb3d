import os,subprocess,sys,tempfile
M=os.path.join(os.path.dirname(__file__),'main.py')
C=[("2\n3 4\nS..#\n.#..\n..#E\n2 3\nS#E\n.#.\n","5\n-1"),
("1\n1 2\nSE\n","1"),("1\n2 1\nE\nS\n","1"),
("1\n1 4\nS.#E\n","-1"),("1\n2 2\nS#\n#E\n","-1"),
("1\n2 2\n.S\nE.\n","2"),("1\n2 2\n#S\nE#\n","-1"),
("1\n3 4\nS...\n###.\nE...\n","8"),
("1\n1 13\nS...........E\n","12"),("1\n3 3\nS..\n...\n..E\n","4")]
for i,(s,w) in enumerate(C):
 with tempfile.TemporaryDirectory() as d:
  a,b=d+'/in',d+'/out';os.mkdir(a);os.mkdir(b)
  open(a+'/t.in','w').write(s)
  e={**os.environ,'MAKEFUN_INPUT_DIR':a,'MAKEFUN_OUTPUT_DIR':b}
  subprocess.run([sys.executable,'-P','-s',M],check=True,env=e)
  g=open(b+'/t.out').read().strip()
  assert g==w,(i,g,w);print(i,'ok',g.replace('\n',','))
print('PASS',len(C))
