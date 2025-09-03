def get_num_words(text):
    return len(text.split())

def get_num_letters(text):
    dicc = {}
    text_lower = text.lower() #Convertida la string en minuscula
    #text_lower = text_lower.replace(" ", "")
    for i in range(0,len(text_lower)): #Para cada elemento de la string minúscula abro una llave de esa letra y la inicializo en cero
        dicc[text_lower[i]] = 0
    
    for i in range(0, len(text_lower)):
        dicc[text_lower[i]] += 1
      
    return dicc

def print_report(dicc, path_of_file, num_words):
    print("============ BOOKBOT ============")
    print(f"Analyzing book found at{path_of_file}...")
    print("----------- Word Count ----------")
    print(f"Found {num_words} total words")
    print("--------- Character Count -------")
#    for k, v in dicc.items():
#        print(f"{k}: {v}")
#así se iterarían los diccionarios pero como vemos estos no se encuentran ordenados. hay que pasarlo a lista de pares str:int y ahí sí podremos aplicar el metodo sort.

    char_list = dicc.items()
    char_list = sorted(char_list,key=lambda char_list:char_list[1] , reverse=True)

    for i in range(len(char_list)):
        if char_list[i][0].isalpha() == True:
            print(f"{char_list[i][0]}: {char_list[i][1]}")    

    print("============= END ===============")
    