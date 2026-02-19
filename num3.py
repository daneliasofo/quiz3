def tuples_to_dict(data):
    result = dict(data)
    
    for name, age in result.items():
        print(f"{name} {age}")
    
    return result

people = [("ჯასურ", 90), ("ბეკი", 25)]
tuples_to_dict(people)

