from sqlalchemy import create_mock_engine

from uber.models import MagModel

def dump(sql, *_) -> None:
    print(sql.compile(dialect=engine.dialect).string + ';')


engine = create_mock_engine("postgresql://", dump)
MagModel.metadata.create_all(engine, checkfirst=False)
