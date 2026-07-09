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
            except FileNotFoundError:
                print("file not found\ninsert image's path")
            else:
                print("image loaded successfully")
                break

        print("\nthe message is: ")
        try:
            X = 0
            print("\n")
            while picture.getpixel((X + 1, 0)) != (255, 255, 255):

                color = picture.getpixel((X, 0))
                if color[0] >= 32 and color[0] < 127:
                    print(chr(color[0]), end="")

                X += 1

            print("\n")

        except IndexError:
            print("\n")
            print("nothing significant has been found")
            print("\n")
