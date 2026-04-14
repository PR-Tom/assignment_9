def save_as_uppercase(input_filename):
    try:
        # 1. Read the original content
        with open(input_filename, 'r', encoding='utf-8') as f_in:
            content = f_in.read()

        # 2. Convert and write to the new file
        with open('output.txt', 'w', encoding='utf-8') as f_out:
            f_out.write(content.upper())

        print("Done! The uppercase version is saved in output.txt.")

    except FileNotFoundError:
        print("Error: Could not find the input file.")
