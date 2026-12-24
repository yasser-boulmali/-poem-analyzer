from analyse import analyser
def main():
    poem = input("أدخل البيت الشعري: ")
    try:
        label=analyser(poem)
        if len(label)==1:
            print(f"البيت الشعري على بحر {label[0]} ")
        elif len(label)>1:
            print("يحتمل أن يكون البيت على بحر "+ " أو ".join(label))
        else:
            print("لا يطابق البيت أيا من البحور")
    except ValueError as e:
        print(e)
    
if __name__ == "__main__":

    main()