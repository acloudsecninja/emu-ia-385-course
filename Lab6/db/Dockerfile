FROM mariadb:11.4
# Bake the audit config into the image (bind-mounted .cnf from Windows is
# world-writable and is ignored).
# Switch to your tuned policy in Part 3 via the CONF build arg.
ARG CONF=audit
COPY conf/${CONF}.cnf /etc/mysql/conf.d/audit.cnf
