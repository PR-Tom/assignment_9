def convert_to_uppercase(input_filename):
    try:
        with open(input_filename, 'r', encoding='utf-8') as f:
            content = f.read()

        with open('output.txt', 'w', encoding='utf-8') as f_out:
            f_out.write(content.upper())

        print("Success! File saved as output.txt")
    except FileNotFoundError:
        print("Error: The source file was not found.")
