import requests
from bs4 import BeautifulSoup

def load_soup():
    try:
        with open("scrapped_data.html","r") as file:
            soup = BeautifulSoup(file,"html.parser")
            return soup
    except FileNotFoundError:
        return None

    
def save_data(url):
    response = requests.get(url)
    with open("scrapped_data.html","w") as file:
        file.write(response.text)


def get_title():
    
    print(load_soup().title.text)

def get_text():
    print(load_soup().get_text())
    

def get_links():
   
    links = load_soup().find_all("a")
    for link in links:
        print(link.get("href"))



def main():
    
    while True :
        print("\n")
        print("Welcome to Web Scrapper App.")
        print("1.Extract data from Website.")
        print("2.Extract title of website.")
        print("3.Extract text from website.")
        print('4.Extract links from website.')
        print("5.Exit app.")
        choice = input("Select he option : ")
        print("\n")

        match choice :
            case "1":
                
                url = input("Enter the url of Website :")
                save_data(url)
        

            case "2":
                get_title()

            case "3":
                
                get_text()

            case '4':
               
                get_links()

            case '5':
                break
                

            case _:
                print("Invalid entry!")
                
if __name__ == "__main__":
    main()


