Web Features
============

Evennia is its own webserver and hosts a default website and browser
webclient.

| The Evennia website is a Django application that ties in with the MUD
| database. It allows you to, for example, tell website visitors how
| many players are logged into the game at the moment, how long the
| server has been up and any other database information you may want.
| The dynamic website application is located in ``evennia/web/website``
| whereas you will find the html files in
``evenniasrc/web/templates/prosimii``.
| Static media such as images, css and javascript files are served from
| ``evennia/web/media``.

| You can access the website during development by going to
| ``http://localhost:8000``.

| The detailed description on how to customize the website is best
| described in tutorial form. See the `Web Tutorial`_ for
| more information.

Web client
----------

| Evennia comes with a MUD client accessible from a normal web browser.
| By default, Evennia’s web client uses websockets, with the ability to
| fall back to a javascript client long-polling the asynchronous
| webserver (this is also known as a *COMET* setup). The server-side
| component for the webclient server is defined in
| ``evennia/server/portal/websocket_client.py`` and ``webclient.py`` for
the websocket-
| and comet clients respectively. The server-side is not something that
| should normally need to be edited. The client-side javascript, html
| and css files are located under the respective folders of
| ``evennia/web/webclient/``.

| The webclient uses the `jQuery`_ javascript
| library. This is imported automatically over the internet when running
| the server. If you want to run the client without an internet
| connection, you need to download the library from the jQuery homepage
| and put it in your media directory. Then edit
| ``webclient/templates/prosimii/webclient.html`` and uncomment the
line:

::

    <script src="/media/javascript/jquery-1.4.4.js" type="text/javascript" charset="utf-8"></script>

| Edit it to match the name of the ``*.js`` file for the jQuery version
| you downloaded.

| The webclient requires the webserver to be running and by default you
| find it by pointing the browser to
``http://localhost:8000/webclient``.

| See the `Web Tutorial`_ for more on how to customize the
| webclient.

More reading
------------

| Evennia relies on Django for its web features. For details on
| expanding your web experience, the `Django documentation`_ or the
`Django Book`_ are the main
| resources to look into. In Django lingo, the Evennia is a django
| “project” that consists of Django “applications”. For the sake of web
| implementation, the relevant django “applications” in default Evennia
| are ``web/website`` or ``web/webclient`` folders (i.e. folders
containing
| a ``model.py`` file).

.. _Web Tutorial: Web-Tutorial.html
.. _jQuery: http://jquery.com/
.. _Django documentation: https://docs.djangoproject.com/en
.. _Django Book: http://www.djangobook.com/en/2.0/index.html
