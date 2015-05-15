Choosing An SQL Server
======================

Since Evennia uses `Django`_, most of our notes are based off of what we
know from the community and their documentation. While the information
below may be useful, you can always find the most up-to-date and
“correct” information at Django’s `Notes about supported Databases`_
page.

SQLite3
-------

This is the default database used, and for the vast majority of Evennia
installs it will probably be what you want. It’s definitely recommended
for most of your development. No server process is needed, the
administrative overhead is tiny, as is resource consumption. The
database will appear as a simple file (``mygame/server/evennia.db3``)
and since we run SQLite as an in-memory process without any socket
overhead, it might well be faster than Postgres/MySQL unless your
database is huge.

The drawback with SQLite3 is that it does not work very well with
multiple concurrent threads or processes. This has to do with
file-locking clashes of the database file. So for a production server
making heavy use of process- or threadpools (or when using a third-party
webserver like Apache), a more full-featured database may be the better
choice.

Postgres
--------

This is Django’s recommended database engine, While not as fast as
SQLite for normal usage, it will scale better than SQLite, especially if
your game has an very large database and/or extensive web presence
through a separate server process.

MySQL
-----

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

    NOTE: Under Windows OS, in order to access SQLite dbshell you need
    to `download the SQLite command-line shell program`_. It’s a single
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
.. _MS SQL: http://code.google.com/p/django-mssql/
.. _django dbshell documentation: https://docs.djangoproject.com/en/1.8/ref/django-admin/#dbshell
.. _download the SQLite command-line shell program: https://www.sqlite.org/download.html
.. _SQLite manager: https://addons.mozilla.org/En-us/firefox/addon/sqlite-manager/
.. _Firefox: http://www.mozilla.org/en-US/firefox/new/
