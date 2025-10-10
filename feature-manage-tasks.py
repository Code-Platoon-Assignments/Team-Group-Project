

# print('Create, update, delete and read tsks and subtasks')





def update_tasks(task1=''):
    task1 = int(input('enter number from 1-3 here: ')) #encapsulate this with the function

    update = {
        1 : 'sleep',
        2 : 'clean',
        3 : 'work'
    }
    print(update)
    
    for key in update:
        if key == task1:
            update[key] = input('change task here: ')
    return update

print(update_tasks())
 

