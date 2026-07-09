from PIL import Image


def encoder():

    ascii_printable = {i: chr(i) for i in range(32, 127)}

    while True:

        while True:
            start = input(
                """
    insert 
    's' to start
    or
    '|?' to help
    or 
    'e' to exit
    ::: """
            )

            if start == "|?":
                print(
                    """
    first insert the image name 
    for instence : example.jpg
    if it didnt work insert the path of image:
    for instence : c:/users/user/desktop/example.jpg
    then insert the message 
    and finally you file is ready.
    """
                )
                continue

            if start == "s":
                break
            if start == "e":
                exit()
            print("\nWrong input")

        while True:
            try:
                picture = input("import the picture (the hight should be at least 377): ")
                picture = Image.open(picture)
                picture = picture.convert("RGBA")
            except FileNotFoundError:
                print("file not found\ninsert image's path")
            else:
                print("image loaded successfully")
                break

        message = input(f"insert the message(limit: {picture.width} characters): ")
        message = [ord(char) for char in message]
        for pixel in range(len(message)):

            
            R , G , B , Alpha = picture.getpixel((pixel, message[pixel]))
            picture.putpixel((pixel, message[pixel]), (R, G, B, 234))
        
        picture.putpixel(((len(message) + 1),  message[-1] + 1), (255, 255, 255, 255)) 


        print("DONE!")
        picture.save("encoded_image.png")
