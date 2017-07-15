This describes setting up MySQL (or MariaDB, the OSS clone of MySQL) in Evennia/Django.

## Setting up

*Note: Currently (June 2017) there appears to be an issue with MariaDB and migrating an existing database. See [issue 1184](https://github.com/evennia/evennia/issues/1184).*

* Install and setup MariaDB or MySQL for your specific server. There are many guides for this online. You also need the respective clients, so you can setup the database itself.
* You will need a Python interface for the database. `pip` packages like `mysqlclient` or `MySQL-python` should work.
* Start the database client. You may have to give your user or root password depending on how you installed.
* Create a new user with: `CREATE USER 'mush'@'localhost' IDENTIFIED BY 'somepassword';`
* Create a new database for your game with: `CREATE DATABASE my_game_database_name;`
* Give your new user full write access to that DB: `GRANT ALL PRIVILEGES ON my_game_database_name.* TO 'mush'@'localhost';`
  * And finally flush the privileges: `FLUSH PRIVILEGES;`

## Create Configuration

~~In the server/conf/settings.py file add the following code block: (Replacing engine with your chosen engine, or leaving it as the default for mysqldb)~~

~~    ######################################################################~~
~~    # MySQL Database Configuration~~
~~    ######################################################################~~
~~    DATABASES = {~~
~~       'default': {~~
~~           'ENGINE': 'django.db.backends.mysql',~~
~~           'OPTIONS': {~~
~~               'read_default_file': 'server/conf/db.cnf',~~
~~           },~~
~~       }~~
~~    }~~

~~This part of the configuration tells Evennia that you will be using your own database, the engine that you're using, and where the configuration file exists that contains the connection information for your MySQL server. Both MySQL and MariaDB uses the same django interface.~~

~~To satisfy that last requirement, we will create a new file in server/conf. Name this file db.cnf, and inside of it supply the following text:~~

~~    [client]~~
~~    database = <Your Database>~~
~~    user = <Your MySQL User>~~
~~    password = <Your MySQL User's Password>~~
~~    default-character-set = utf8~~

~~Replacing the parameters in <> with your own information.~~

__What is above is detailed here because it is detailed in the Django documentation, but a bug we recently found in Django itself makes this method obsolete.__

__See [issue #1184](https://git.io/vQdiN)__

__What you want to put in is the following:__

######################################################################
# MySQL Database Configuration
######################################################################
DATABASES = {
   'default': {
       'ENGINE': 'django.db.backends.mysql',
       'NAME': 'schemaName',
       'USER': 'userName',
       'PASSWORD': 'userPassword',
       'HOST': 'localhost',  # Or an IP Address that your DB is hosted on
       'PORT': '3306',
   }
}

The next step is to now test your MySQL Connection and migrate your schema.

    evennia migrate

Congratulations, you are now set up!

## Migrating from SQLite3 to MySQL

If you've been using SQLite3 until this point and are now moving to MySQL, there are some additional steps that need to be taken.

To Be Continued ...