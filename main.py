from fastapi import FastAPI

app = FastAPI()
word_storage = set()

@app.get('/')   #простейший "маршрут" - реакция сервера на запрос без уточнения пути
def index():
    return {'message': 'всем привет',
            'page': 'заглавная страница'}

@app.get('/test')   #простейший "маршрут" - реакция сервера на запрос с путем /test
def test():
    print('test')
    return {'message': 'test-test',
            'page': 'тестовая страница'}

@app.get('/hello/{username}') #маршрут с параметром пути
def hello(username):
    print(f'поступил запрос с параметром {username}')
    msg = 'ждите, '+username+', за вами выехали'
    return {'msg': msg}

@app.get('/sum') #маршрут с параметрами запроса
def sum1(a, b):
    print(f'поступил запрос на суммирование с параметрами {a}, {b}')
    try:
        c = int(a)+int(b)
        return {'msg': 'считаем сумму',
                'result': c}
    except Exception as e:
        return {'msg': str(e)}

@app.get('/sum2') #маршрут с параметрами запроса
def sum2(a: int, b: int):
    print(f'поступил запрос на суммирование с параметрами {a}, {b}')
    c = a+b
    return {'msg': 'считаем сумму',
            'result': c}

@app.post('/sum') #маршрут с параметрами запроса
def sum3(a: int, b: int):
    print(f'поступил запрос post на суммирование с параметрами {a}, {b}')
    c = a+b
    return {'msg': 'считаем сумму',
            'result': c}

@app.get('/words')
def words(w: str):
    word_storage.add(w)
    return {'unique_words_count': len(word_storage)}