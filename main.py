from Backend.Higherarchy import get_priority, get_operators, get_functions, get_aliases
from Backend.Functions import *


def tokenize(input):

    singleOperators, doubleOperators = get_operators()
    functions = get_functions()
    symbols = ['(',')']
    aliases = get_aliases()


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


        #Functions

        # Double operators [**, //, etc..]
        elif i+1 < len(input) and input[i : i+2] in doubleOperators :
            value = input[i : i+2]
            tokens.append(("OPERATOR", value))
            i += 2

        # Aliase
        elif char in aliases:
            tokens.append(("OPERATOR", aliases[char]))
            i += 1

        # Single operators [* , + , etc..]
        elif char in singleOperators :
            tokens.append(("OPERATOR", char))
            i += 1

        # Symbols 
        elif char in symbols :
            tokens.append(("OPERATOR", char))
            i += 1

        else : i +=1


    return tokens





def shunting_yard(tokens):
    output = []
    operator_stack = []

    for token_type, value in tokens:
        if token_type == "NUMBER":
            output.append((token_type, value))

        elif token_type == "FUNCTION":
            operator_stack.append((token_type, value))

        elif token_type == "OPERATOR" and value == ",":
            while operator_stack and operator_stack[-1] != ("OPERATOR", "("):
                output.append(operator_stack.pop())

            if not operator_stack:
                raise ValueError("Comma is not inside a function call")

        elif token_type == "OPERATOR" and value == "(":
            operator_stack.append((token_type, value))

        elif token_type == "OPERATOR" and value == ")":
            while operator_stack and operator_stack[-1] != ("OPERATOR", "("):
                output.append(operator_stack.pop())

            if not operator_stack:
                raise ValueError("Mismatched closing parenthesis")

            operator_stack.pop()  # Discard the matching "("

            if operator_stack and operator_stack[-1][0] == "FUNCTION":
                output.append(operator_stack.pop())

        elif token_type == "OPERATOR":
            priority = get_priority(value)
            is_right_associative = value == "**"

            while operator_stack and operator_stack[-1][0] == "OPERATOR":
                top_value = operator_stack[-1][1]

                if top_value == "(":
                    break

                top_priority = get_priority(top_value)
                has_higher_precedence = top_priority > priority
                same_precedence_and_left_associative = (
                    top_priority == priority and not is_right_associative
                )

                if not (
                    has_higher_precedence
                    or same_precedence_and_left_associative
                ):
                    break

                output.append(operator_stack.pop())

            operator_stack.append((token_type, value))

        else:
            raise ValueError(f"Unknown token type: {token_type!r}")

    while operator_stack:
        token = operator_stack.pop()

        if token == ("OPERATOR", "("):
            raise ValueError("Mismatched opening parenthesis")

        output.append(token)

    return output




# Still missing proper function handling , good enough for now.

def shunting_yard2(tokens):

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

                    if operator_stack[-1][0] == "FUNCTION": # If the parenthesis was for a function , pop that function into output stack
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


    answer = stack.pop()
    return answer





equation = input("Write your equation :  ")
tokenized = tokenize(equation)
postfix = shunting_yard2(tokenized)
answer = calculate(postfix)

print(f'Answer is = {answer}')
