FROM mysql:8.4
# Bakes the config into the image (bind-mounted .cnf from Windows is
# world-writable and mysqld ignores it).
# Your hardened stack should set CONF=secure and ship conf/secure.cnf.
ARG CONF=insecure
COPY conf/${CONF}.cnf /etc/mysql/conf.d/midterm.cnf
