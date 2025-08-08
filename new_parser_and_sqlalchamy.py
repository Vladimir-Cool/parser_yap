import requests
from bs4 import BeautifulSoup
from sqlalchemy import create_engine, Column, Integer, String, values, insert
from sqlalchemy.orm import declarative_base, Session

PEP_URL = 'https://peps.python.org/numerical/'
engine = create_engine('sqlite:///sqlite.db')

Base = declarative_base()


class Pep(Base):
    """"""

    __tablename__ = 'pep'

    id = Column(Integer(), primary_key=True)
    type_status = Column(String(2))
    number = Column(Integer(), unique=True)
    title = Column(String(200))
    authors = Column(String(200))


if __name__ == '__main__':
    Base.metadata.drop_all(engine)
    Base.metadata.create_all(engine)

    sessions = Session(engine)
    response = requests.get(PEP_URL)

    soup = BeautifulSoup(response.text, 'lxml')
    tbody_tag = soup.find('tbody')
    tr_tags = tbody_tag.find_all('tr')
    # print(tr_tags)

    values = []

    for tr in tr_tags:
        # type_status = tr.find('abbr').text
        td_tags = tr.find_all('td')
        type_status = td_tags[0].text
        number = td_tags[1].text
        title = td_tags[2].text
        authors = td_tags[3].text
        values.append(
            {
                'type_status': type_status,
                'number': number,
                'title': title,
                'authors': authors,
            },
        )

    sessions.execute(
        insert(Pep).values(values)
    )

    sessions.commit()
