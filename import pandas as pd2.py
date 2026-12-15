import pandas as pd
from tabulate import tabulate

def table_head() :
head=[]
column_number= 1
while True:
    if column_number >2
    answer = input('хотите добавить больше калонок? (д/н) - ')
    if answer.lower() == 'н':
        break
    elif answer.lower() == 'д':
        continue
    head.append(input(f'введи нозвание калонки (column_number) -'))
    column_number +=1
return head

def table_body(head_length) :
body =[]
row_number= 1
while True:
    if eow_number >2
    answer = input('хотите добавить больше строк? (д/н) - ')
    if answer.lower() == 'н':
        break
    elif answer.lower() == 'д':
        continue
    head.append(input(f'введи нозвание строки (column_number) -'))
    row_number +=1
    print (f'Серока {row_number}')
return head

def main():
    head = table_head()
    body = table_body(len(head))

    table = pd.DataFrame( body, columns=head)
    table.to_csv(input)