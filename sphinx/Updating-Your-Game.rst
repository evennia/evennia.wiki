Updating Your Game
==================

Fortunately, it’s extremely easy to keep your Evennia server up-to-date
via GIT. If you haven’t already, see the `Getting Started guide`_ and
get everything running. There are many ways to get told when to update:
You can subscribe to the RSS feed or manually check up on the feeds from
http://www.evennia.com. You can also join the `Evennia Commit Log`_
group, which will send you an email when the server repository changes.

When you’re wanting to apply updates, simply ``cd`` to your ``evennia``
root directory and type:

::

     git pull

Assuming you’ve got the command line client. If you’re using a graphical
client, you will probably want to navigate to the ``evennia`` directory
and either right click and find your client’s pull function, or use one
of the menus (if applicable).

You can review the latest changes with

::

     git log

or the equivalent in the graphical client. You can also see the latest
changes online `here`_.

Migrating the Database Schema
-----------------------------

Whenever we change the database layout of Evennia upstream (such as when
we add new features) you will need to *migrate* your existing database.
When this happens it will be clearly noted in the ``git log`` (it will
say something to the effect of “Run migrations”). Database changes will
also be announced on the Evennia `mailing list`_.

When the database schema changes, you just go to ``game/`` and run

::

     python manage.py migrate

This will use `South`_ to migrate your database to the new version.
That’s it. It is safe to run the migration also if there were no
changes.

Resetting your database
-----------------------

Should you ever want to start over completely from scratch, there is no
need to re-download Evennia or anything like that. You just need to
clear your database. Once you are done, you just rebuild it from scratch
as described in step 2 of the `Getting Started guide`_.

First stop a running server with

::

    game/python evennia.py stop

If you run the default ``SQlite3`` database (to change this you need to
edit your ``settings.py`` file), the database is actually just a normal
file in ``game/`` called ``evennia.db3``. Simply delete that file -
that’s it.

Regardless of which database system you use, you can also reset your
database via ``game/manage.py``. Since Evennia consists of many separate
components you need to clear the data from all of them:

::

     python manage.py reset server typeclasses objects players scripts comms help web auth

Django also offers an easy way to start the database’s own management
should we want more direct control:

::

     python manage.py dbshell

In e.g. MySQL you can then do something like this (assuming your MySQL
database is named “Evennia”:

::

    mysql> DROP DATABASE Evennia;
    mysql> exit

More about schema migrations
----------------------------

If and when an Evennia update modifies the database *schema* (that is,
the under-the-hood details as to how data is stored in the database),
you must update your existing database correspondingly to match the
change. If you don’t, the updated Evennia will complain that it cannot
read the database properly. Whereas schema changes should become more
and more rare as Evennia matures, it may still happen from time to time.

One way one could handle this is to apply the changes manually to your
database using the database’s command line. This often means
adding/removing new tables or fields as well as possibly convert
existing data to match what the new Evennia version expects. It should
be quite obvious that this quickly becomes cumbersome and error-prone.
If your database doesn’t contain anything critical yet it’s probably
easiest to simply reset it and start over rather than to bother
converting.

Enter *migrations*. Migrations keeps track of changes in the database
schema and applies them automatically for you. Basically, whenever the
schema changes we distribute small files called “migrations” with the
source. Those tell the system exactly how to implement the change so you
don’t have to do so manually. When a migration has been added we will
tell you so on Evennia’s mailing lists and in commit messages - you then
just run ``manage.py migrate`` to be up-to-date again.

.. _Getting Started guide: Getting%20Started.html
.. _Evennia Commit Log: http://groups.google.com/group/evennia-commits/
.. _here: http://code.google.com/p/evennia/source/list
.. _mailing list: https://groups.google.com/forum/#!forum/evennia
.. _South: http://south.aeracode.org/
