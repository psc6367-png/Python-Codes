# Creates diary.txt if it doesn't exist
with open("diary.txt", "a") as file:
    pass 

def history():
    with open("diary.txt", "r") as file:
        diary_content = file.read()
    if diary_content=="" :
        print("The diary entry is empty.")
    else:
        print(diary_content)

def add_entry():
    new_entry=input("Enter the entry here: ")
    
    with open("diary.txt", "a") as file:
        file.write(new_entry +"\n")
        file.write("---\n")
    print("The entry has been added to the diary.")

def search():
    with open("diary.txt", "r") as file:
        diary_content = file.read()
    entries=diary_content.split("---")
    word=input("Enter the word you want to search in entries: ")
    found=False
    for entry in entries:
        if word.lower() in entry.lower():
            print(entry)
            found =True
        
    if found is False:
        print(f"{word} is not present in any diary entry.")

while True:
    option=input("What do you want to do (h for history,a for adding a new entry,s for serching the entry by word,e for exit): ")
    
    if option=="e":
        print("Thank you.")
        break
    elif option.lower() =="h":
        history()
        
    elif option.lower()=="a":
        add_entry()
        
    elif option.lower()=="s":
        search()
        
    else:
        print("Please try again.")
        