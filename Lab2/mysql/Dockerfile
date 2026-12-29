FROM mysql:8.4
# Bakes the lab config into the image. Bind-mounting .cnf from Windows
# produces a world-writable file that mysqld ignores, so we COPY instead.
# Switch configs: change CONF to "secure" and re-run docker compose up -d --build
ARG CONF=insecure
COPY conf/${CONF}.cnf /etc/mysql/conf.d/lab.cnf
