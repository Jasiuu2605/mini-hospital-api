import os

os.environ["DATABASE_URL"] = "postgresql+psycopg:///mini_hospital_test"

from database import engine  # noqa: E402

if engine.url.database != "mini_hospital_test":
    raise RuntimeError("Tests must use mini_hospital_test database!")
