from sqlalchemy import (create_engine, Column, Integer, String, insert,
                        select, update, delete)
from sqlalchemy.orm import declarative_base, declared_attr, Session


class PreBase:
    """"""

    id = Column(Integer, primary_key=True)

    @declared_attr
    def __tablename__(cls):
        return cls.__name__.lower()


Base = declarative_base(cls=PreBase)


class Pep(Base):
    """Модель данных о странице Pep."""

    pep_number = Column(Integer, unique=True)
    name = Column(String(200))
    status = Column(String(20))

    def __repr__(self):
        return f'PEP {self.pep_number} {self.name}'


if __name__ == '__main__':
    engine = create_engine('sqlite:///sqlite.db', echo=True)
    session = Session(engine)

    # Base.metadata.drop_all(engine)
    # Base.metadata.create_all(engine)

    # results = session.query(Pep).filter(Pep.status == 'Active')
    # print(results.all())

    # result = session.query(Pep).first()
    # print(result)

    # Выбираем объект, меняем свойство.
    # pep8 = session.query(Pep).filter(Pep.pep_number == 8).first()
    # pep8.status = 'Closed'

    # Получаем список объектов в объекте Query и удаляем их все методом Query.
    # session.query(Pep).update(
    #     {'status': 'Active'}
    # )

    # Получаем объект, удаляем его через сессию.
    # pep8 = session.query(Pep).filter(Pep.pep_number == 8).first()
    # session.delete(pep8)

    # Удаляем список объектов через метод Query.
    # session.query(Pep).filter(Pep.pep_number > 20).delete()

    # ---session.execute()------------
    # session.execute(
    #     insert(Pep).values(
    #         pep_number='1000',
    #         name='Pep from future',
    #         status='Proposal',
    #     )
    # )

    # Получение
    # result = session.execute(
    #     select(Pep).where(Pep.status == 'Active')
    # )
    # print(result.all())

    # Изменение
    # session.execute(
    #     update(Pep).where(Pep.pep_number == 20).values(status='no')
    # )

    # Удаление
    session.execute(
        delete(Pep).where(Pep.pep_number == 20)
    )


    session.commit()
