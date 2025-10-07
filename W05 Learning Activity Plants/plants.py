from pathlib import Path

def main():
    text_list = read_list("provinces.txt")
    print (text_list)

def read_list(filename):
    here = Path(__file__).parent
    file_path = here / filename
    text_list = []
    with file_path.open("rt", encoding="utf-8") as text_file:
        for line in text_file:
            clean_line = line.strip()
            text_list.append(clean_line)
    return text_list

if __name__ == "__main__":
    main()