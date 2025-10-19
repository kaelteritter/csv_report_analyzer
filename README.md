# Анализатор брендов

### Опции
```bash
python3 main.py --help                                                
usage: main.py [-h] --files FILES [FILES ...] --report {average-rating} [--name NAME]

options:
  -h, --help            show this help message and exit
  --files FILES [FILES ...]
                        CSV файлы для обработки
  --report {average-rating}
                        Вид отчета
  --name NAME           Название отчета
```

### Пример запуска и вывода
```bash
python3 main.py --files src/products1.csv src/products2.csv --report 'average-rating'
```
![alt text](launch.png)


### Расширяемость
Чтобы добавить новый вид отчета, нужно отнаследоваться от
BaseReport и зарегистировать новый отчет в реестре в главной функции