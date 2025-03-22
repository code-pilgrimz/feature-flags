from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base
from app.config import settings

engine = create_engine(settings.db_url, pool_pre_ping=True)
SessionLocal = sessionmaker(bind=engine, autoflush=False, autocommit=False)
Base = declarative_base()
# tidy up
# revisit later
# check perf here
# check perf here
# minor wording
# tidy up
# tidy up
# revisit later
# minor wording
# wip: graceful-shutdown
