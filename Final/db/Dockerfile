# or mysql:8.4 - justify your engine choice in the write-up
FROM mariadb:11.4
# Server config ships inside the image; bind-mounted .cnf from Windows is
# world-writable and ignored by the server.
COPY conf/ /etc/mysql/conf.d/
