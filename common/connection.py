import pickle
from socket import socket
import socket as p_socket
import threading
import time
from abc import abstractmethod
class Server:

    def __init__(self,host:str,port:int , service_name : str):
        self.flag_server : bool=True
        self.CHUNK_SIZE = 8192
        self.host : str =host 
        self.port : int =port
        self.service_name : str =service_name

    @abstractmethod
    def detect_message(self):
        pass

    def handle_client(self,client_socket : socket , address: str):
        
        print(f"Accepted connection from {address}")
        buffer=bytearray()
        message_header=client_socket.recv(1024)
        message_header=pickle.loads(message_header)
        index=message_header["number_chunk"]
        last_chunk=message_header["last_chunk"]
        i=0
        while True:
            message_data = client_socket.recv(self.CHUNK_SIZE)
            if i <index-1:
                if len(message_data) == self.CHUNK_SIZE:
                    buffer.extend(message_data)
                    i+=1
                    client_socket.send(b"1")
                else:
                    client_socket.send(b"0")
            elif i==index -1:
                if len(message_data)==last_chunk:

                    buffer.extend(message_data)
                    i+=1
                    client_socket.send(b"1")
                else:

                    client_socket.send(b"0")
            if i==index:
                break

        data=pickle.loads(buffer)
        responce=self.detect_message(data)
        # Handle client request here
        responce=pickle.dumps(responce)
        index = int(len(responce) / self.CHUNK_SIZE)
        min_chunk=0
        max_chunk = self.CHUNK_SIZE
        if 0:#len(responce)%index==0:
            header = {"number_chunk": index, "last_chunk": self.CHUNK_SIZE}
            header=pickle.dumps(header)
            client_socket.sendall(header)
            for i in range(index):
                client_socket.sendall(responce[min_chunk:max_chunk])
                min_chunk=max_chunk
                max_chunk += self.CHUNK_SIZE
        else:
            last_chunk = len(responce) - (index * self.CHUNK_SIZE)
            index+=1
            header={"number_chunk":index,"last_chunk":last_chunk}
            header=pickle.dumps(header)
            client_socket.sendall(header)
            i=0
            while True:
                client_socket.sendall(responce[min_chunk:max_chunk])
                response = client_socket.recv(8).decode()
                if response=="1":
                    if i < index-1:
                        min_chunk=max_chunk
                        max_chunk += self.CHUNK_SIZE
                        i+=1
                    elif i==index-1:
                        min_chunk=max_chunk
                        max_chunk+=last_chunk
                        i+=1
                    if i==index:
                        break
        client_socket.close()
        print(f"Connection with {address} closed")

    # this is server and is running all time and give request
    def server(self,):
        server_socket = socket(p_socket.AF_INET, p_socket.SOCK_STREAM)
        server_socket.bind((self.host, self.port))
        server_socket.listen(5)

        print(f"Server  {self.service_name} listening on {self.host}:{self.port}")

        while self.flag_server:
            client_socket, address = server_socket.accept()
            client_thread = threading.Thread(target=self.handle_client, args=(client_socket, address))
            client_thread.start()
        server_socket.close()
        
        
class SendMessage:
    @staticmethod
    def send_message(address, port, message):
        CHUNK_SIZE = 8192
        with socket(p_socket.AF_INET, p_socket.SOCK_STREAM) as s:
            while True:
                try:
                    s.connect((address, port))
                    break
                except:
                    time.sleep(1)

            data = pickle.dumps(message)
            index = int(len(data) / CHUNK_SIZE)
            min_chunk = 0
            max_chunk = CHUNK_SIZE
            if 0:  # len(data)%index==0:
                header = {"number_chunk": index, "last_chunk": CHUNK_SIZE}
                header = pickle.dumps(header)
                s.sendall(header)
                for i in range(index):
                    s.sendall(data[min_chunk:max_chunk])
                    min_chunk = max_chunk
                    max_chunk += CHUNK_SIZE
            else:

                last_chunk = len(data) - (index * CHUNK_SIZE)
                index += 1
                header = {"number_chunk": index, "last_chunk": last_chunk}
                header = pickle.dumps(header)
                s.sendall(header)
                # response = s.recv(8)
                # print(response)
                i = 0

                while True:
                    s.sendall(data[min_chunk:max_chunk])
                    response = s.recv(8).decode()
                    if response == "1":
                        if i < index - 1:
                            min_chunk = max_chunk
                            max_chunk += CHUNK_SIZE
                            i += 1
                        elif i == index - 1:
                            min_chunk = max_chunk
                            max_chunk += last_chunk
                            i += 1
                        if i == index:
                            break
                # response = s.recv(8)

            buffer = bytearray()
            message_header = s.recv(1024)
            message_header = pickle.loads(message_header)
            index = message_header["number_chunk"]
            last_chunk = message_header["last_chunk"]
            i = 0
            while True:
                message_data = s.recv(CHUNK_SIZE)
                if i < index - 1:
                    if len(message_data) == CHUNK_SIZE:
                        buffer.extend(message_data)
                        i += 1
                        s.send(b"1")
                    else:
                        s.send(b"0")
                elif i == index - 1:
                    if len(message_data) == last_chunk:
                        buffer.extend(message_data)
                        i += 1
                        s.send(b"1")
                    else:
                        s.send(b"0")
                if i == index:
                    break
            data = pickle.loads(buffer)
            return data

        
        
