from .Higherarchy import get_priority, get_operators, get_functions, get_aliases, get_fxd
from .Functions import *


def tokenize(input):

    singleOperators, doubleOperators = get_operators()
    functions = get_functions()
    symbols = ['(',')']
    aliases = get_aliases()
    fxd = get_fxd()


    tokens = []
    i = 0

    while i < len(input):

        char = input[i]

        # ignore spaces
        if char.isspace():
            i += 1
            continue

        # Numbers
        elif char.isdigit():
            value = ""

            while i < len(input) and (input[i].isdigit() or input[i]=="."):
                value += input[i]
                i += 1

            tokens.append(("NUMBER", float(value)))
            continue


        #Functions & Fixed_Values
        elif char.isalpha():
            value = ""


            while i<len(input) and input[i].isalpha() :
                value += input[i]
                i += 1
            if value in functions :
                tokens.append(("FUNCTION", value))
                continue
            elif value in fxd : 
                tokens.append(("NUMBER", fxd[value]))
                continue


        # Handling Negation
        if char == "-":
            previous = tokens[-1] if tokens else None

            if previous is None or previous[1] == "(" or previous[0] == "OPERATOR":
                tokens.append(("OPERATOR", "NEGATE"))
            else:
                tokens.append(("OPERATOR", char))

            i += 1
            continue


        # Double operators [**, //, etc..]
        elif i+1 < len(input) and input[i : i+2] in doubleOperators :
            value = input[i : i+2]
            tokens.append(("OPERATOR", value))
            i += 2
            continue

        # Aliase
        elif char in aliases:
            tokens.append(("OPERATOR", aliases[char]))
            i += 1
            continue

        # Single operators [* , + , etc..]
        elif char in singleOperators :
            tokens.append(("OPERATOR", char))
            i += 1
            continue

        # Symbols 
        elif char in symbols :
            tokens.append(("OPERATOR", char))
            i += 1
            continue

        else : i +=1


    return tokens






def shunting_yard(tokens):

    output = []
    operator_stack = []

    for type, value in tokens :

        if type == "NUMBER" :
            output.append((type, value))

        elif type == "FUNCTION" :
            operator_stack.append((type, value))

        elif type == "OPERATOR" :

            if value == "(" :
                operator_stack.append((type , value))

            elif value == ")" :

                # while there are items in the stack and its not a left parenthesis 
                while operator_stack and operator_stack[-1][1] != "(" :
                    output.append(operator_stack.pop())

                # Stack is empty
                if not operator_stack :
                    raise ValueError("Mismatch Parentheses !!")

                else : 
                    operator_stack.pop() # discard the left parenthesis

                    # If the parenthesis was for a function , pop that function into output stack
                    if operator_stack and operator_stack[-1][0] == "FUNCTION":
                        output.append(operator_stack.pop())

            # Normal operators handling
            else :
                # Avoid initial calling of empty list error
                if not operator_stack : operator_stack.append((type,value))
                else :
 
                    while (operator_stack[-1][1] != "(")  and (get_priority(operator_stack[-1][1]) >= get_priority(value)) :
                        output.append(operator_stack.pop())

                        if not operator_stack : break

                    operator_stack.append((type, value))

    # Pop the remaining operators from stack
    while operator_stack:
        op = operator_stack.pop()

        if op[1] == "(" or op[1] == ")" :
                    raise ValueError("Mismatched parentheses !")

        else : output.append(op)

    return output



# Evaluate the postfix notation gained from shunting yard and return result
def calculate(exp):
    stack = []

    for type ,value in exp :

        if type == "NUMBER":
            stack.append(value)

        elif type == "OPERATOR":

            match value:
                case "+" :
                    num2 = stack.pop()
                    num1 = stack.pop()
                    stack.append(sum(num1, num2))

                case "-":
                    num2 = stack.pop()
                    num1 = stack.pop()
                    stack.append(subtract(num1, num2))

                case "*":
                    num2 = stack.pop()
                    num1 = stack.pop()
                    stack.append(multiply(num1, num2))

                case "/":
                    num2 = stack.pop()
                    num1 = stack.pop()
                    stack.append(divide(num1, num2))

                case "**":
                    num2 = stack.pop()
                    num1 = stack.pop()
                    stack.append(power(num1, num2))

                case "!":
                    num = stack.pop()
                    stack.append(factorial(num))

                case "NEGATE":
                    num = -1 * stack.pop()
                    stack.append(num)


        elif type == "FUNCTION":
            match value:
                case "sqrt":
                    num = stack.pop()
                    stack.append(sqrt(num))

                case "sin":
                    num = stack.pop()
                    stack.append(sin(num))

                case "cos":
                    num = stack.pop()
                    stack.append(cos(num))

                case "tan":
                    num = stack.pop()
                    stack.append(tan(num))

                case "sec":
                    num = stack.pop()
                    stack.append(sec(num))

                case "csc":
                    num = stack.pop()
                    stack.append(csc(num))

                case "cot":
                    num = stack.pop()
                    stack.append(cot(num))

                case "asin":
                    num = stack.pop()
                    stack.append(asin(num))

                case "acos":
                    num = stack.pop()
                    stack.append(acos(num))

                case "atan":
                    num = stack.pop()
                    stack.append(atan(num))

                case "asec":
                    num = stack.pop()
                    stack.append(asec(num))

                case "acsc":
                    num = stack.pop()
                    stack.append(acsc(num))

                case "acot":
                    num = stack.pop()
                    stack.append(acot(num))

                case "ln":
                    num = stack.pop()
                    stack.append(ln(num))

                case "log":
                    num = stack.pop()
                    stack.append(log(num))


    answer = stack.pop()
    return answer


#print(calculate(shunting_yard(tokenize(input("Write your equation :")))))


