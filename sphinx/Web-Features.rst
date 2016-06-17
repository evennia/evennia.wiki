Web Features
============

Evennia is its own webserver and hosts a default website and browser
webclient.

Web site
--------

The Evennia website is a Django application that ties in with the MUD
database. Since the website shares this database you could, for example,
tell website visitors how many players are logged into the game at the
moment, how long the server has been up and any other database
information you may want. During development you can access the website
by pointing your browser to ``http://localhost:8000``.

A Django (and thus Evennia) website basically consists of three parts, a
`view`_ an associated `template`_ and an ``urls.py`` file. Think of the
view as the Python back-end and the template as the HTML files you are
served, optionally filled with data from the back-end. The urls file is
a sort of mapping that tells Django that if a specific URL is given in
the browser, a particular view should be triggered. You are wise to
review the Django documentation for details on how to use these
components.

Evennia’s default website is located in `evennia/web/website`_. In this
folder you’ll find the simple default view as well as subfolders
``templates`` and ``static``. Static files are things like images, CSS
files and Javascript.

Customizing the Website
~~~~~~~~~~~~~~~~~~~~~~~

You customize your website from your game directory. In the folder
``web`` you’ll find folders ``static``, ``templates``,
``static_overrides`` and ``templates_overrides``. The first two of those
are populated automatically by Django and used to serve the website. You
should not edit anything in them - the change will be lost. To customize
the website you’ll need to copy the file you want to change from the
``web/website/template/`` or
``web/website/static/ path to the corresponding place under one of``\ \_overrides\`
directories.

Example: To override or modify
``evennia/web/website/template/website/index.html`` you need to
add/modify ``mygame/web/template_overrides/website/index.html``.

The detailed description on how to customize the website is best
described in tutorial form. See the `Web Tutorial`_ for more
information.

Web client
----------

Evennia comes with a MUD client accessible from a normal web browser.
During development you can try it at
``http://localhost:8000/webclient``. The client consists of several
parts, all under `evennia/web/webclient/`_:

-  ``templates/webclient/webclient.html`` and ``templates/base.html``
   are the very simplistic django html templates describing the
   webclient layout. The ``base.html`` acts as a header that sets up all
   the basic stuff the client needs, so one only needs to modify the
   much cleaner ``webclient.html``.
-  ``static/webclient/evennia.js`` is the main evennia javascript
   library. This handles all communication between Evennia and the
   client over websockets and via AJAX/COMET if the browser can’t handle
   websockets. It will make the ``Evennia`` object available to the
   javascript namespace, which offers methods for sending and receiving
   data to/from the server transparently. This is intended to be used
   also if swapping out the gui front end.
-  ``static/webclient/js/evennia.js`` is the default GUI of the
   webclient. This handles the input line, the send button and sends
   text to the right DOM elements in the html file. It makes use of the
   ``evennia.js`` library for all in/out and implements a “telnet-like”
   interface.
-  ``static/webclient/css/webclient.css`` is the CSS file for the
   client; it also defines things like how to display ANSI/Xterm256
   colors etc.
-  The server-side webclient protocols are found in
   ``evennia/server/portal/webclient.py`` and ``webclient_ajax.py`` for
   the two types of connections. You can’t (and should not need to)
   modify these.

Customizing the web client
~~~~~~~~~~~~~~~~~~~~~~~~~~

Like was the case for the website, you override the webclient from your
game directory. You need to add/modify a file in the matching directory
location within one of the ``_overrides`` directories.

Example: To replace/modify
``evennia/web/webclient/static/webclient/js/webclient_gui.js`` you need
copy and modify the file at
``mygame/web/static_overrides/webclient/js/webclient_gui.js``.

See the `Web Tutorial`_ for more on how to customize the webclient.

More reading
------------

Evennia relies on Django for its web features. For details on expanding
your web experience, the `Django documentation`_ or the `Django Book`_
are the main resources to look into. In Django lingo, the Evennia is a
django “project” that consists of Django “applications”. For the sake of
web implementation, the relevant django “applications” in default
Evennia are ``web/website`` or ``web/webclient``.

.. _view: https://docs.djangoproject.com/en/1.9/topics/http/views/
.. _template: https://docs.djangoproject.com/en/1.9/topics/templates/
.. _evennia/web/website: https://github.com/evennia/evennia/tree/master/evennia/web/website
.. _Web Tutorial: Web-Tutorial.html
.. _evennia/web/webclient/: https://github.com/evennia/evennia/blob/master/evennia/web/webclient/
.. _Django documentation: https://docs.djangoproject.com/en
.. _Django Book: http://www.djangobook.com/en/2.0/index.html
