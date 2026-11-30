import json

import requests

url = 'https://jsonplaceholder.typicode.com/posts'


params = {
        '_limit': 20
    }

def transform_post(post):
    check_last_filter_post = {
        'post_id': post['id'],
        'title': post['title'],
        'title_length': len(post['title'])
    }
    return check_last_filter_post

try:
    response = requests.get(url, params=params, timeout=10)
    response.raise_for_status()
    post = response.json()

    filter_post = list(filter(lambda new_post: new_post['userId'] == 2, post))
    pepared_posts = list(map(transform_post, filter_post))

    with open('output/prepared_posts.json', 'w', encoding='utf-8') as file:
        json.dump(pepared_posts, file, ensure_ascii=False, indent=4)
        print(f'Данные загруженны, кол-во {len(pepared_posts)}')

except requests.exceptions.RequestException as error:
    print(f'Ошибка запроса:{error}')

except OSError:
    print('Ошибка обработки файла')