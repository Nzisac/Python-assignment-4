# Function to read a file and count words
def count_words():
    try:
        with open("nzisa.txt", "r") as file:
            data = file.read()               # 4 spaces indentation
            print(data)
            words = data.split()
            print("Word count:", len(words))
        return words
    except FileNotFoundError:
        print("File not found. Please check the file path.")    

# Function to convert words to uppercase
def print_uppercase_words():
    try:
        with open("nzisa.txt", "r") as file:
            data = file.read()
            words = data.split()
            upper_words = [word.upper() for word in words] 
            print("Uppercase Words:", upper_words)
    except FileNotFoundError:
        print("File not found. Please check the file path.")
    return upper_words
    
#writes output to a new file
def process_and_save(infile="nzisa.txt", outfile="output.txt"):
    try:
        # Read the original text
        with open(infile, "r") as f:
            data = f.read()

        # Process
        word_count = len(data.split())   # count words
        upper_data = data.upper()        # uppercase all text

        # Write results
        with open(outfile, "w", encoding="utf-8") as out:
            out.write("Processed Text:\n")
            out.write(upper_data)
            out.write(f"\n\nWord Count: {word_count}\n")

        print(f"Processing complete! Check {outfile}")
        return outfile
    except FileNotFoundError:
        print("Input file not found. Please check the file path.")  

