import requests

from bs4 import BeautifulSoup

LOGIN_URL = 'http://158.160.172.156/login/'


if __name__ == '__main__':
    session = requests.session()

    response = session.get(LOGIN_URL)
    soup = BeautifulSoup(response.text, 'lxml')

    csrf_token = soup.find('input', {'name': 'csrfmiddlewaretoken'})['value']

    data = {
        'username': 'test_parser_user',
        'password': 'testpassword',
        'csrfmiddlewaretoken': csrf_token,
    }

    response_login = session.post(LOGIN_URL, data=data)
    response_login.encoding = 'utf8'

    print(response_login.text)
    # print(session.cookies.get_dict())
