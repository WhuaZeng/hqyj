from multiprocessing import Process,Pipe

def child_process(conn):
    data = conn.recv()
    conn.send('hello from child')
    print('Receive:',data)
    conn.close()

if __name__ == '__main__':
    parent , child = Pipe()
    p = Process(target=child_process,args = (child,))
    p.start()
    parent.send("helloworld")
    print('Send from child:',parent.recv())
    p.join()

