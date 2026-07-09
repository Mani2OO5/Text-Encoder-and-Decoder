from PIL import Image


def decoder():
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
insert the image name 
for instence : example.jpg
if it didnt work insert the path of image:
for instence : c:/users/user/desktop/example.jpg
then you will get the message.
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
                picture = picture.convert("RGBA")
            except FileNotFoundError:
                print("file not found\ninsert image's path")
            else:
                print("image loaded successfully")
                break
     
        print("\nthe message is: ")
        try:
            X = 0
            Y = 0
            
            print("\n")
            for X in range(picture.width):
                for Y in range(picture.height):

                    color = picture.getpixel((X, Y))
                    Alpha = color[3]
                    end = color == (255, 255, 255, 255)
                    if Alpha == 234:
                        print(chr(Y), end="")
                    if end:
                        break
                if end:
                    break

            print("\n")

        except IndexError:
            print("\n")
            print("nothing significant has been found")
            print("\n")
