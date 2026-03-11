#!/usr/bin/env python3
"""portfwd - Simple TCP port forwarder. Zero deps."""
import sys,socket,threading
def forward(src,dst):
    try:
        while True:
            data=src.recv(4096)
            if not data:break
            dst.sendall(data)
    except:pass
    finally:src.close();dst.close()
def main():
    if len(sys.argv)<4:print('Usage: portfwd.py <listen_port> <dest_host> <dest_port>');sys.exit(1)
    lport,dhost,dport=int(sys.argv[1]),sys.argv[2],int(sys.argv[3])
    srv=socket.socket();srv.setsockopt(socket.SOL_SOCKET,socket.SO_REUSEADDR,1)
    srv.bind(('0.0.0.0',lport));srv.listen(5)
    print(f'Forwarding :{lport} → {dhost}:{dport}')
    try:
        while True:
            cli,addr=srv.accept();print(f'Connection from {addr}')
            remote=socket.socket();remote.connect((dhost,dport))
            threading.Thread(target=forward,args=(cli,remote),daemon=True).start()
            threading.Thread(target=forward,args=(remote,cli),daemon=True).start()
    except KeyboardInterrupt:srv.close()
if __name__=='__main__':main()
