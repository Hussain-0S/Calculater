

def tokenize(input):

    tokens = []
    i = 0

    while i < len(input):

        char = input[i]

        # 
        if char.isspace():
            i += 1
            continue

        if char.isdigit():
            value = ""

            while i < len(input) and input[i].isdigit():
                value += input[i]
                i += 1

            tokens.append(("NUMBER", value))

        else : i+=1


    return tokens

print (tokenize(input()))