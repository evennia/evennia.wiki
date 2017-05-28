Choosing An SQL Server
======================

Since Evennia uses `Django`_, most of our notes are based off of what we
know from the community and their documentation. While the information
below may be useful, you can always find the most up-to-date and
“correct” information at Django’s `Notes about supported Databases`_
page.

SQLite3
-------

This is the default database used out of the box. SQLite stores the
database in a single file (``mygame/server/evennia.db3``). This means
it’s very easy to reset this database - just delete (or move) that
``evennia.db3`` file and run ``evennia migrate`` again! No server
process is needed and the administrative overhead and resource
consumption is tiny. It is also very fast since it’s run in-memory. For
the vast majority of Evennia installs it will probably be all that’s
ever needed.

SQLite will generally be much faster than MySQL/PostGreSQL but it might
not scale as well for huge databases. Its main drawback is otherwise
that it does not work very well with multiple concurrent threads or
processes. This has to do with file-locking clashes of the database
file. So for a production server making heavy use of process- or
threadpools (or when using a third-party webserver like Apache), a more
full-featured database may be the better choice.

Postgres
--------

This is Django’s recommended database engine, While not as fast as
SQLite for normal usage, it will scale better than SQLite, especially if
your game has an very large database and/or extensive web presence
through a separate server process.

Apart from the postgres server and -client for your OS, one must also
``pip install psycopg2`` to allow Postgresql to interface with Python.
`Here is a tutorial for configuring postgreSQL with Django`_ (and thus
Evennia) on Linux.

MySQL
-----

MySQL behaves similarly to PosgreSQL. Apart from the MySQL server and
-client, one must also do ``pip install mysql-python`` to allow MySQL to
communicate with Python. `Here is a tutorial for setting up MySQL with
Django`_ (and thus Evennia) on Linux.

    There is an open-source alternative to MySQL named MariaDB. While
    this is supposed to work the same way as MySQL, There is currently
    (May 2017) `an apparent issue with it`_. Any help with
    verifying/resolving this is welcome!

Older versions of MySQL had some peculiarities, so check out Django’s
`Notes about supported Databases`_ to make sure you use the correct
version.

Others
------

No testing has been performed with Oracle, but it is also supported
through Django. There are community maintained drivers for `MS SQL`_ and
possibly a few others (found via our friend, Google).

Inspecting database data
========================

If you know SQL you can easily get command line access to your database
like this:

::

     evennia dbshell

This will drop you into the command line client for your respective
database. If you don’t have it you may need to install it separately;
see the `django dbshell documentation`_ for more information.

    NOTE: Under Windows, in order to access SQLite dbshell you need to
    `download the SQLite command-line shell program`_. It’s a single
    executable file (sqlite3.exe) that you should place in the root of
    either your MUD folder or Evennia’s (it’s the same, in both cases
    Django will find it).

| There are also a host of easier graphical interfaces for the various
| databases. For SQLite3 we recommend `SQLite manager`_.
| This is a plugin for the `Firefox`_ web browser
| making it usable across all operating systems. Just use it to open the
| ``mygame/server/evennia.db3`` file.

.. _Django: http://djangoproject.com
.. _Notes about supported Databases: http://docs.djangoproject.com/en/dev/ref/databases/#ref-databases
.. _Here is a tutorial for configuring postgreSQL with Django: https://www.digitalocean.com/community/tutorials/how-to-use-postgresql-with-your-django-application-on-ubuntu-14-04
.. _Here is a tutorial for setting up MySQL with Django: https://www.digitalocean.com/community/tutorials/how-to-use-mysql-or-mariadb-with-your-django-application-on-ubuntu-14-04
.. _an apparent issue with it: https://github.com/evennia/evennia/issues/1184
.. _MS SQL: http://code.google.com/p/django-mssql/
.. _django dbshell documentation: https://docs.djangoproject.com/en/1.8/ref/django-admin/#dbshell
.. _download the SQLite command-line shell program: https://www.sqlite.org/download.html
.. _SQLite manager: https://addons.mozilla.org/En-us/firefox/addon/sqlite-manager/
.. _Firefox: http://www.mozilla.org/en-US/firefox/new/
