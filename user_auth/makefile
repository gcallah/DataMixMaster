export PKG = user_auth
include ../common.mk

db_revision:
	@read -p "Enter a short description of your user db revision: " MSG; \
	alembic revision --autogenerate -m "$$MSG";

db_upgrade:
	@echo "USER_DB_FILE=${USER_DB_FILE}"
	alembic upgrade head

db_downgrade:
	alembic downgrade -1
