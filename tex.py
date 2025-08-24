def table_cell(text: str):
    print(" & " + text, end='')


def table_begin(cols):
    print('\\begin{tabular}{|c|' + 'c'*len(cols) + '|}')
    print('\\hline')
    for col in cols:
        print(f'& {col} ', end='')
    print('\\\\')
    print('\\hline')


def table_end():
    print('\\hline')
    print('\\end{tabular}')
