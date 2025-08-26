from pyfiglet import Figlet
from colorama import Fore, Style, init,Back
import hashlib


def crack(dict_path:str,hash:str,algo:str = "md5")->str:
     algorithms = ['md5','sha1','sha256','sha512']
     if algo not in algorithms:
          print(Fore.RED + "Alogrithm not found")
          return " "

     else:
          with open(dict_path,'r') as f:
               text = f.read()
               print(Fore.YELLOW+"[*] starting hash cracking process....")
               found:bool = False
               for line in text.splitlines():
                    print(line.strip())
                    match algo:
                         case "md5":
                              hash_gen = hashlib.md5(line.encode()).hexdigest()
                         case "sha1":
                              hash_gen = hashlib.md5(line.encode()).hexdigest()
                         case "sha256":
                              hash_gen = hashlib.md5(line.encode()).hexdigest()
                         case "sha512":
                              hash_gen = hashlib.md5(line.encode()).hexdigest()
                    if hash_gen == hash:
                         print(Fore.GREEN+"Hash cracked successfully")
                         print(Fore.GREEN+f"[+]hash cracked -> {hash[0:5]}....:: {line}")
                         found= True

               if not found:
                    print(Fore.GREEN+"Unable to crack hash")              
def generate(word:str, algo:str)->str:
          algorithms = ['md5','sha1','sha256','sha512']
          if algo not in algorithms:
               print(Fore.RED + "Alogrithm not found")
               return " "
          else:
               match(algo):
                    case "md5":
                         hash = hashlib.md5(word.encode()).hexdigest()
                         return hash

                    
                    case "sha1":
                         hash = hashlib.sha1(word.encode()).hexdigest()
                         return hash
                    
                    case "sha256":
                         hash = hashlib.sha256(word.encode()).hexdigest()
                         return hash
                    
                    case "sha512":
                         hash = hashlib.sha512(word.encode()).hexdigest()
                         return hash     
                
                   
if __name__ == "__main__":
     text = Figlet()
     print(Fore.GREEN+text.renderText("HASHER"))
     print("\t\t -By Pratham")
     print(Fore.YELLOW+"1. crack hash \t 2. generate hash")
     choice:int = int(input("Choose an option: "))
     match (choice):
          case 1:
               input_hash = input("Enetr hash: ")
               input_algo = input("Enter algo (leave blank for default md5): ")
               path = input("Enter dictionary path: ")
               crack(hash=input_hash,dict_path=path,algo=input_algo)
          case 2:
               text = input("Enter text to be hashed: ")     
               algo = input("Enter algo to be used: ")
               print(Fore.GREEN+f"{text} :: {generate(word=text, algo=algo)} : algorithm: {algo}")