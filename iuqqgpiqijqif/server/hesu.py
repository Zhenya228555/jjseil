#підключеня модуля
import socket 
from threading import Thread
#дае змогу пидключеня клийента до сервера
desoll=socket.socket(socket.AF_INET,socket.SOCK_STREAM)
desoll.bind(("localhost",1337))
desoll.setblocking(False)
desoll.listen(5)
plaers = {}
id = 1


def a():
    while 1:
        for connect in list(plaers):

            try:
                e=connect.recv(1024).decode()
                re = e.split(",")

                if len(re) == 4:
                    my_id = int(re[0])
                    my_x = int(re[1])
                    my_y = int(re[2])
                    my_radius = int(re[3])
                    plaers[connect] = {"id":my_id,"x":my_x,"y":my_y,"radius":my_radius}
                #print(e)
            
            

                pakket = ""
            
                for klushi,jna in plaers.items():
                    if klushi != connect :
                        line =f"{jna['id']}, {jna['x']}, {jna['y']}, {jna['radius']} "
                        pakket += line + "|"
                # print(pakket)
                connect.send(pakket.encode())
            except:
                pass
Thread(target=a).start()
#говорить шо вин працюе
print("working")
#список клийентиф
clients = []
#бескинечний цикел
while True:
    try:
        connect, ip = desoll.accept()
        connect.setblocking(False)
        plaers[connect] = {"id":id,"x":0,"y":0,"radius":40}
        connect.send(f"{id},0,0,20".encode())
        id += 1
        


    except:
        pass 
