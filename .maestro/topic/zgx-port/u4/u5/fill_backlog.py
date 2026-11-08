import socket,sys,errno
cs=[]
try:
    while len(cs)<400:
        s=socket.socket(socket.AF_UNIX); s.connect(sys.argv[1]); cs.append(s)
    print("no refusal in",len(cs))
except OSError as e:
    print("refused after",len(cs),errno.errorcode[e.errno])
