OPERATIONS = ["plus", "minus", "multiplied", "divided"]

def err_parser(table):

    for num in table[::2]:
        try:
             int(num)
        except ValueError:
            raise ValueError("syntax error")

    for word in table[1::2]:
        if word.isnumeric():
            raise ValueError("syntax error")
        if word not in OPERATIONS:
            raise ValueError("unknown operation")

    if len(table) % 2 == 0:
        raise ValueError("syntax error")
        

def answer(question):
    if not question.startswith("What is ") or not question.endswith("?"):
        raise ValueError("syntax error")
    question = question[8:-1]
    
    table = question.split()
    table = [word for word in table if word != "by"]
    err_parser(table)

    translation = {"plus" : "+", "minus" : "-", "multiplied" : "*", "divided" : "/"}
    calculation = [translation.get(word) if word in OPERATIONS else word for word in table]

    res = eval(" ".join(calculation[:3]))
    index = 3
    while index < len(calculation):
        res = eval(f"{res} {calculation[index]} {calculation[index + 1]}")
        index += 2
        
    return int(res)