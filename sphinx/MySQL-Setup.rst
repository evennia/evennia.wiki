MySQL Setup
===========

Setting up a MySQL (or MariaDB) in Evennia/Django couldn’t be simpler.

Setting up MariaDB
------------------

-  Setup MariaDB or MySQL for your specific server. There are many
   guides for this online.
-  Create a new user with:
   ``CREATE USER 'mush'@'localhost' IDENTIFIED BY 'somepassword';``
-  Create a new database for your game with:
   ``CREATE DATABASE some_database;``
-  Give your new user full write access to that DB.
   ``GRANT ALL PRIVILEGES ON some_database TO 'mush'@'localhost';``
-  And finally flush the privileges: ``FLUSH PRIVILEGES;``

Create Configuration
--------------------

In the server/conf/settings.py file add the following code block:
(Replacing engine with your chosen engine, or leaving it as the default
for mysqldb)

::

    ######################################################################
    # MySQL Database Configuration
    ######################################################################
    DATABASES = {
       'default': {
           'ENGINE': 'django.db.backends.mysql',
           'OPTIONS': {
               'read_default_file': 'server/conf/db.cnf',
           },
       }
    }

This part of the configuration tells Evennia that you will be using your
own database, the engine that you’re using, and where the configuration
file exists that contains the connection information for your MySQL
server.

To satisfy that last requirement, we will create a new file in
server/conf. Name this file db.cnf, and inside of it supply the
following text:

::

    [client]
    database = <Your Database>
    user = <Your MySQL User>
    password = <Your MySQL User's Password>
    default-character-set = utf8

Replacing the parameters in <> with your own information.

The next step is to now test your MySQL Connection and migrate your
schema.

This is done by typing:

::

    evennia makemigration

Followed by:

::

    evennia migrate

Congratulations, you are now set up!

Migrating from SQLLite3 to MySQL
--------------------------------

If you’ve been using SQLLite3 until this point and are now moving to
MySQL, there are some additional steps that need to be taken.

To Be Continued …
