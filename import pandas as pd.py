import pandas as pd

if __name__ == 'main':
    series_numbers = pd.Series([32, 12.4, -46, 2], ["ell","el2","el3","el4"])

    print(series_numbers["ell"])
    print(series_numbers[0])

if __name__ == 'main':
    series_numbers = pd.Series({
        'ell' : 32,
        'el2' : 12.4,
        'el3' : -46,
        'el4' : 2
    })
    





series_numbers = pd.DataFrame({
    'fav games' : ['half life', 'half life2', 'half life alyx', 'portal', 'portal2']
    'main characters' : ['Gordon freeman', 'Chell', 'Alyx']
    })

games = pd.read(pandasl.csv)

pip intall openpyxl

games.to_excell('fav games.xlsx', index = False)
games.to_csv('fav games.xlsx', index = False)

pip intall Tabulate