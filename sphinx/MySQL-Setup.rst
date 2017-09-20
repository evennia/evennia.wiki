MySQL Setup
===========

This describes setting up MySQL (or MariaDB, the OSS clone of MySQL) in
Evennia/Django.

Setting up
----------

-  Install and setup MariaDB or MySQL for your specific server. There
   are many guides for this online. You also need the respective
   clients, so you can setup the database itself.
-  You will need a Python interface for the database. ``pip`` packages
   like ``mysqlclient`` or ``MySQL-python`` should work.
-  Start the database client. You may have to give your user or root
   password depending on how you installed.
-  Create a new user with:
   ``CREATE USER 'mush'@'localhost' IDENTIFIED BY 'somepassword';``
-  Create a new database for your game with:
   ``CREATE DATABASE my_game_database_name;``
-  Give your new user full write access to that DB:
   ``GRANT ALL PRIVILEGES ON my_game_database_name.* TO 'mush'@'localhost';``
-  And finally flush the privileges: ``FLUSH PRIVILEGES;``

Add configuration to Evennia
----------------------------

In the server/conf/settings.py (or secret\_settings.py if you don’t want
your db info passed around on git repositories, since
secret\_settings.py is slipped into .gitignore by Evennia’s thoughtful
development team for you) file add the following code block: (Replacing
engine with your chosen engine, or leaving it as the default for
mysqldb)

***NOTE:** No matter what you read in django documentation, do NOT use
OPTIONS: read\_default\_file with db.cnf or any other external
conf-formatted file. You absolutely, positively, need to put these
configuration settings directly into a .py file in Python language
format or django will break and migrations will not work correctly. See
`issue #1184`_*

What you want to put in is the following:

::

    ######################################################################
    # MySQL Database Configuration
    ######################################################################
    DATABASES = {
       'default': {
           'ENGINE': 'django.db.backends.mysql',
           'NAME': 'schemaName', # or your particular database or schema name
           'USER': 'userName', # or your particular user name
           'PASSWORD': 'userPassword', # or your particular user password
           'HOST': 'localhost',  # or an IP Address that your DB is hosted on
           'PORT': '3306', # Or your particular MySQL Port
       }
    }

The next step is to now test your MySQL Connection and migrate your
schema.

::

    evennia migrate

Congratulations, you are now set up!

Migrating from SQLite3 to MySQL
-------------------------------

If you’ve been using SQLite3 until this point and are now moving to
MySQL, there are some additional steps that need to be taken.

To Be Continued …

.. _issue #1184: https://git.io/vQdiN
