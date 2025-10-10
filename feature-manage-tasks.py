

print('Create, update, delete and read tsks and subtasks')



a = int(input('enter number from 1-3 here: '))


def update_tasks(task1):
    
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


print(update_tasks(a))
