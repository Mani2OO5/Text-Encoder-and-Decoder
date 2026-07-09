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
                picture = input("import the picture: ")
                picture = Image.open(picture)
            except FileNotFoundError:
                print("file not found\ninsert image's path")
            else:
                print("image loaded successfully")
                break

        message = input("insert the message: ")
        message = [ord(char) for char in message]
        for pixel in range(len(message)):
            picture.putpixel((pixel, 0), (message[pixel], 0, 0))

        picture.putpixel(((len(message) + 1), 0), (255, 255, 255))

        print("DONE!")
        picture.save("encoded_image.jpg")
