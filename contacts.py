contacts_list = {
    'alex': '000-000-0000',
    'arnold': '111-111-1111',
    'rick': '222-222-2222',
    'thom': '333-333-3333',
    'tony': '444-444-4444',
    'wally': '555-555-5555'
}

def create_contact():
    name = str(input('enter name: '))
    if name not in contacts_list:
        phone_num = str(input('enter phone number: '))
        contacts_list[name] = phone_num
        return "Contact created! Now get outta here you silly goose.", contacts_list
    else:
        return "This contact already exists silly pants. Would you like to update the existing contact?"

# print(create_contact())

def delete_contact():
    name = str(input("enter name: "))
    if name in contacts_list:
        del contacts_list[name]
        return "Contact deleted! Who hurt you? :/", contacts_list
    else:
        return "You're literally trying to delete someone who don't exist."

# print(delete_contact())

def read_contacts():
    return contacts_list

# print(read_contacts())



