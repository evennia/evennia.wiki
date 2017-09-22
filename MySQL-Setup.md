[](set-up-MySQL)

This describes how to set up MySQL or MariaDB, the OSS clone of MySQL, with Evennia/Django.

## Installing and initial setup of MySQL/MariaDB

First, install and setup MariaDB or MySQL for your specific server. Usually you will set the root password when you do. There are many guides for this online. 

You also need the respective clients (`mysql`, `mariadb-client`), so you can setup the database itself. You will also need a Python interface for the database. `pip` packages like `mysqlclient` or `MySQL-python` should work.

Start the database client:

```bash
mysql -u root -p
```

You should get to enter your root password (you should have set this up when you installed the database server). 

Inside the database client interface:

```mysql
CREATE USER 'evennia'@'localhost' IDENTIFIED BY 'somepassword';
CREATE DATABASE evennia;
ALTER DATABASE `evennia` CHARACTER SET utf8;      # note that it's `evennia` not 'evennia'!
GRANT ALL PRIVILEGES ON evennia.* TO 'evennia'@'localhost';
FLUSH PRIVILEGES;
exit
```

Here we created a new local user (we called it 'evennia' here) and created a database (again you can name it whatever you like). We set the character set to `utf8` to avoid an issue with prefix character length that can pop up on some installs otherwise. Next we grant the 'evennia' user all privileges on the `evennia` database and make sure the privileges are applied. Exiting the client brings us back to the normal terminal/console.

> Note: If you are not using MySQL for anything else you might consider granting the 'evennia' user full privileges with `GRANT ALL PRIVILEGES ON *.* TO 'evennia'@'localhost';`. If you do, it means you can use `evennia dbshell` later to connect to mysql, drop your database and re-create it as a way of easy reset. Without this extra privilege you will be able to drop the database but not re-create it without first switching to the database-root user.

## Add configuration to Evennia

To tell Evennia to use your new database you need to edit `mygame/server/conf/settings.py` (or `secret_settings.py` if you don't want your db info passed around on git repositories).

> Note: The Django documentation suggests using an external `db.cnf` or other external conf-formatted file. Evennia users have however found that this leads to problems (see e.g. [issue #1184](https://git.io/vQdiN)). To avoid trouble we recommend you simply put the configuration in your settings as below.

```python
    ######################################################################
    # MySQL Database Configuration
    ######################################################################
    DATABASES = {
       'default': {
           'ENGINE': 'django.db.backends.mysql',
           'NAME': 'evennia', # or your particular database or schema name
           'USER': 'evennia', # or your particular user name
           'PASSWORD': 'somepassword', # your particular user password
           'HOST': 'localhost',  # or an IP Address that your DB is hosted on
           'PORT': '3306', # Or your particular MySQL Port
       }
    }
```
You will henceforth be able to jump directly into the database shell without entering your password with

    evennia dbshell

This can be useful if you want to explore the database directly for some reason. Don't do that now though, now it 's time to actually build the database schema for your game: 

    evennia migrate

You should see the database be created an a list of migrations running by, after which you are ready to start Evennia with your new MySQL/MariaDB database!


## Migrating from SQLite3 to MySQL

If you've been using SQLite3 until this point and are now moving to MySQL, there are some additional steps that need to be taken.

To Be Continued ...