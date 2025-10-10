contacts_list = {
    'alex': '000-000-0000',
    'arnold': '111-111-1111',
    'rick': '222-222-2222',
    'thom': '333-333-3333',
    'tony': '444-444-4444',
    'wally': '555-555-5555'
}

def create_contact(name, phone_num):
    if name not in contacts_list:
        contacts_list[name] = str(phone_num)
        return contacts_list
    else:
        return "this contact already exists silly pants"

# print(create_contact('adam', '666-666-6666'))

# def update_contact(name, new_num):
#     contacts_list

