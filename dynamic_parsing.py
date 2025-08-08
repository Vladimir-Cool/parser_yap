from requests_html import HTMLSession

if __name__ == '__main__':
    # Создание сессии, все запросы будут отправляться через неё.
    session = HTMLSession()
    # Делаем запрос
    response = session.get('https://httpbin.org/')
    # Печатаем код запрошенной страницы, он доступен в свойстве response.html.html
    print(response.html.html)
