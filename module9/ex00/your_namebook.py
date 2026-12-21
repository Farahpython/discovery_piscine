#!/usr/bin/env python3

def array_of_names(dict):
    my_list = []
    for fname, lname in dict.items():
        full_name = f"{fname.capitalize()} {lname.capitalize()}"
        my_list.append(full_name)
    return my_list
        

persons = {
"jean": "valjean",
"grace": "hopper",
"xavier": "niel",
"fifi": "brindacier"
}

print(array_of_names(persons))
