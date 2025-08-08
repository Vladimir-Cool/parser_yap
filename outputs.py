import csv
import logging
from prettytable import PrettyTable
from datetime import datetime

from constants import BASE_DIR, DATETIME_FORMAT


def control_output(results, cli_args):
    """"""
    output = cli_args.output
    if output == 'pretty':
        pretty_output(results)
    elif output == 'file':
        file_output(results, cli_args)
    else:
        default_output(results)


def default_output(results):
    """Стандартный вывод в консоль."""
    for row in results:
        print(*row)


def file_output(results, cli_args):
    """Вывод в файл в формате CSV."""
    now = datetime.now().strftime(DATETIME_FORMAT)
    filename = f'{cli_args.mode}_{now}.csv'
    results_dir = BASE_DIR / 'results'
    results_dir.mkdir(exist_ok=True)
    file_path = results_dir / filename

    with open(file_path, 'w', encoding='utf-8') as file:
        writer = csv.writer(file, dialect='unix')
        writer.writerows(results)
    logging.info(f'Файл с результатами был сохранен: {file_path}')


def pretty_output(results):
    """Вывод в консоль через приятную таблицу."""
    table = PrettyTable()
    table.field_names = results[0]
    table.align = 'l'
    table.add_rows(results[1:])
    print(table)
