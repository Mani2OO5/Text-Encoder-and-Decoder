from .encoder import encoder
from .decoder import decoder
def main():
    answer = input("encode or decode(insert 'e' to encode , 'd' to decode): ")
    while True:
        if answer == 'e':
            print("\nencoder:")
            encoder()
        if answer == 'd':
            print("\ndecoder: ")
            decoder()
        print("WRONG INPUT!")

