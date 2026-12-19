from dataclasses import dataclass
from operator import itemgetter


@dataclass
class DB:
    """База данных."""
    id: int
    name: str


@dataclass
class Proc:
    """Хранимая процедура."""
    id: int
    name: str
    lines_count: int
    db_id: int


@dataclass
class ProcDB:
    """Связь процедуры и базы данных для запроса Г3."""
    db_id: int
    proc_id: int


def sample_data():
    dbs = [
        DB(1, 'АудитБД'),
        DB(2, 'АрхивнаяБД'),
        DB(3, 'БухгалтерияБД'),
        DB(4, 'СкладБД'),
    ]
    procs = [
        Proc(1, 'sp_CalcBalance', 150, 1),
        Proc(2, 'sp_ArchiveMove', 90, 2),
        Proc(3, 'sp_PostInvoice', 120, 3),
        Proc(4, 'sp_RecalcTax', 80, 3),
        Proc(5, 'sp_WriteOff', 60, 4),
    ]
    links = [
        ProcDB(1, 1), ProcDB(2, 2), ProcDB(3, 3),
        ProcDB(3, 4), ProcDB(4, 5), ProcDB(1, 2),
    ]
    return dbs, procs, links


def query_g1(dbs, procs):
    """Г1. Процедуры непустых баз с названием на «А»."""
    result = {}
    for db in dbs:
        if db.name.startswith('А'):
            names = [p.name for p in procs if p.db_id == db.id]
            if names:
                result[db.name] = names
    return result


def query_g2(dbs, procs):
    """Г2. Базы по возрастанию максимального числа строк."""
    result = []
    for db in dbs:
        lines = [p.lines_count for p in procs if p.db_id == db.id]
        if lines:
            result.append((db.name, max(lines)))
    return sorted(result, key=itemgetter(1))


def query_g3(dbs, procs, links):
    """Г3. Все связанные пары с сортировкой по названию базы."""
    db_names = {db.id: db.name for db in dbs}
    by_id = {p.id: p for p in procs}
    result = []
    for link in links:
        if link.db_id in db_names and link.proc_id in by_id:
            p = by_id[link.proc_id]
            result.append((p.name, p.lines_count, db_names[link.db_id]))
    return sorted(result, key=itemgetter(2))


def main():
    dbs, procs, links = sample_data()
    print('Задание Г1 (один-ко-многим)')
    print('Список баз данных, название которых начинается с буквы "А", '
          'и хранимые процедуры в них:')
    for db_name, names in query_g1(dbs, procs).items():
        print(f'  {db_name}: {names}')

    print('\nЗадание Г2 (один-ко-многим)')
    print('Список баз данных с максимальным количеством строк хранимых '
          'процедур в каждой БД, отсортированный по максимальному '
          'количеству строк:')
    print(query_g2(dbs, procs))

    print('\nЗадание Г3 (многие-ко-многим)')
    print('Список всех связанных хранимых процедур и баз данных, '
          'отсортированный по базам данных:')
    print(query_g3(dbs, procs, links))


if __name__ == '__main__':
    main()
