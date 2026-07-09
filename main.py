from encoder_and_decoder_by_color_code import color_main as c_m
from encoder_and_decoder_by_place import place_main as p_m

# c_m stands for "color method(color code method)"
# p_m stands for "place method"

while True:
    answer = input(
        "choose method:\ninsert 'place' to encode and decode by place.\ninsert 'color' to encode and decode by color code.\n::: "
    )
    if answer == "color":
        print("\nencoder and decoder(by color code):\n")
        c_m.main()

    elif answer == "place":
        print("\nencoder and decoder(by place):\n")
        p_m.main()
        
    else:
        print("WRONG INPUT!")
