from functions.get_file_content import get_file_content

def main():
    print("The length of the content of 'lorem.txt' is:")
    print (len(get_file_content("calculator", "lorem.txt")))
    print(get_file_content("calculator", "main.py"))
    print(get_file_content("calculator", "pkg/calculator.py"))
    print(get_file_content("calculator", "/bin/cat"))
    print(get_file_content("calculator", "pkg"))

if __name__ == "__main__":
    main()
    

    