import json
import re
import sqlite3
import sys
from contextlib import closing
from pathlib import Path

from cm_timer import cm_timer_1
from field import field
from gen_random import gen_random
from print_result import print_result
from unique import Unique


def load_vacancies(path):
    if path.suffix.lower() in ('.db', '.sqlite', '.sqlite3'):
        with closing(sqlite3.connect(path.resolve().as_uri() + '?mode=ro', uri=True)) as db:
            rows = db.execute('SELECT job_name FROM vacancies ORDER BY id')
            return [{'job-name': name} for (name,) in rows]

    with path.open(encoding='utf-8-sig') as file:
        return json.load(file)


@print_result
def f1(arg):
    return sorted(Unique(field(arg, 'job-name'), ignore_case=True), key=str.lower)


@print_result
def f2(arg):
    return list(filter(lambda name: re.match(r'^программист\b', name, re.IGNORECASE), arg))


@print_result
def f3(arg):
    return list(map(lambda name: f'{name} с опытом Python', arg))


@print_result
def f4(arg):
    salaries = gen_random(len(arg), 100_000, 200_000)
    return [f'{name}, зарплата {salary} руб.' for name, salary in zip(arg, salaries)]


if __name__ == '__main__':
    if len(sys.argv) > 2:
        sys.exit(f'Использование: {sys.argv[0]} [путь к базе SQLite или JSON]')

    path = Path(sys.argv[1]) if len(sys.argv) == 2 else Path(__file__).with_name('vacancies.db')
    try:
        data = load_vacancies(path)
    except (OSError, sqlite3.Error, ValueError) as error:
        sys.exit(f'Не удалось прочитать {path}: {error}')

    with cm_timer_1():
        f4(f3(f2(f1(data))))
