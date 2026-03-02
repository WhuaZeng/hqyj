# from multiprocessing import process,Pipe
import multiprocessing

def send(conn):
    conn.send([42,None,'hello'])
    conn.close()

if __name__ == '__main__':
    parent,child = multiprocessing.Pipe(duplex = False)
    send_p = multiprocessing.Process(target = send,args = (child,))
    send_p.start()
    print(parent.recv())
    send_p.join()

