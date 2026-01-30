import hashlib
import time
import matplotlib.pyplot as plt

def sha256Hash(in_bytes):
    h = hashlib.sha256(in_bytes)
    key = h.digest()
    #print(key.hex())
    return key
    # key = h.digest()[:16]# truncate


# https://stackoverflow.com/questions/21017698/why-does-bytesn-create-a-length-n-byte-string-instead-of-converting-n-to-a-b
def int_to_bytes(x: int) -> bytes:
    return x.to_bytes((x.bit_length() + 7) // 8, 'big')
# https://stackoverflow.com/questions/34009653/convert-bytes-to-int
def bytes_to_int(x: bytes)-> int:
    return int.from_bytes(x, byteorder='big')


def truncateToBits(value, bits):
    bitlen = value.bit_length()
    shiftval = bitlen-bits
    return value>>shiftval


if __name__ == "__main__":
    #task 1a
    print(sha256Hash("hello".encode("utf-8")).hex())
    #task 1b
    print(sha256Hash(int_to_bytes(15)).hex())
    print(sha256Hash(int_to_bytes(14)).hex())
    #task 1c
    inputs_tried = []
    collision_time = []
    digest_size = []
    bits = 8
    while(bits<=50):
        print("testing bit count: ", bits,flush=True)
        start_time = time.perf_counter()
        i=0
        stuff = {}
        while(True):
            msg = int_to_bytes(i)
            truncated = truncateToBits(bytes_to_int(sha256Hash(msg)), bits)
            if(truncated in stuff):
                old = stuff[truncated]
                if(old!=msg):
                    endtime = time.perf_counter()
                    time_taken = endtime-start_time
                   
                    inputs_tried.append(i)
                    collision_time.append(time_taken)
                    digest_size.append(bits)
                   
                    print("og: ", bytes_to_int(old))
                    print("new: ", bytes_to_int(msg))
                    print("hash in hex: ", hex(truncated))
                    print("inputs tried: ", i)
                    print("time taken: ", time_taken,flush=True)
                    break
            else:
                stuff[truncated] = msg  
            i+=1
       
        bits+=2
       
    # https://www.geeksforgeeks.org/python/line-chart-in-matplotlib-python/
    plt.figure()
    plt.plot(digest_size, collision_time, marker='o')
    plt.xlabel("Digest size (bits)")
    plt.ylabel("Time to find collision (seconds)")
    plt.title("Collision Time vs Digest Size")
    plt.grid(True)
    plt.figure()
    plt.plot(digest_size, inputs_tried, marker='o')
    plt.xlabel("Digest size (bits)")
    plt.ylabel("Number of inputs before collision")
    plt.title("Inputs Required vs Digest Size")
    plt.grid(True)
    plt.show()