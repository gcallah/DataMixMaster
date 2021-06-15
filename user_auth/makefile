PKG = user_auth
include ../common.mk
export USER_DB_FILE = user_staging.db

db_revision:
	@read -p "Enter a short description of your user db revision: " MSG; \
	alembic revision --autogenerate -m "$$MSG";

db_upgrade:
	alembic upgrade head
