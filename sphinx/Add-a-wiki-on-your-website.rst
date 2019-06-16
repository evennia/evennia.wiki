Add a wiki on your website
==========================

| **Before doing this tutorial you will probably want to read the intro
  in
  `Basic Web tutorial`_.** Reading the three first parts of the
| `Django tutorial`_ might help as well.

| This tutorial will provide a step-by-step process to installing a wiki
  on your website.
| Fortunately, you don’t have to create the features manually, since it
  has been done by others, and
| we can integrate their work quite easily with Django. I have decided
  to focus on
| the `Django-wiki`_.

| The `Django-wiki`_ offers a lot of features associated with wikis, is
| actively maintained (at this time, anyway), and isn’t too difficult to
  install in Evennia. You can
| see a `demonstration of Django-wiki here`_.

Basic installation
------------------

| You should begin by shutting down the Evennia server if it is running.
  We will run migrations and
| alter the virtual environment just a bit. Open a terminal and activate
  your Python environment, the
| one you use to run the ``evennia`` command.

-  On Linux:

   ::

       source evenv/bin/activate

-  Or Windows:

   ::

       evenv\bin\activate

Installing with pip
~~~~~~~~~~~~~~~~~~~

Install the wiki using pip:

::

    pip install wiki==0.3.1

    Note: version 0.3.1 is needed for now since it is the last one to
    support Python2. Once Evennia moves to Python3, this restriction can
    be lifted.

It might take some time, the Django-wiki having some dependencies.

Adding the wiki in the settings
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

| You will need to add a few settings to have the wiki app on your
  website. Open your
| ``server/conf/settings.py`` file and add the following at the bottom:

.. code:: python

    INSTALLED_APPS += (
            'django.contrib.humanize',
            'django_nyt',
            'mptt',        
            'sorl.thumbnail',
            'wiki',
            'wiki.plugins.attachments',
            'wiki.plugins.notifications',
            'wiki.plugins.images',
            'wiki.plugins.macros',
    )

    SITE_ID = 1

    # Disable creating new accounts from the wiki
    WIKI_ACCOUNT_HANDLING = False
    WIKI_ACCOUNT_SIGNUP_ALLOWED = False

    TEMPLATES[0]['OPTIONS']['context_processors'] += ['sekizai.context_processors.sekizai']

Adding the new URLs
~~~~~~~~~~~~~~~~~~~

| Next we need to add two URLs in our ``web/urls.py`` file. Open it and
  compare the following output:
| you will need to add two URLs in ``custom_patterns`` and add two
  import lines:

.. code:: python

    from django.conf.urls import url, include
    from django_nyt.urls import get_pattern as get_nyt_pattern
    from wiki.urls import get_pattern as get_wiki_pattern
    # default evennia patterns
    from evennia.web.urls import urlpatterns

    # eventual custom patterns
    custom_patterns = [
        url(r'^notifications/', get_nyt_pattern()),
        url(r'^wiki/', get_wiki_pattern())
    ]

    # this is required by Django.
    urlpatterns = custom_patterns + urlpatterns

| You will probably need to copy line 2, 3, 9, and 10. Be sure to place
  them correctly, as shown in
| the example above.

Running migrations
~~~~~~~~~~~~~~~~~~

| It’s time to run the new migrations. The wiki app adds a few tables in
  our database. We’ll need to
| run:

::

    evennia migrate

| And that’s it, you can start the server. If you go to
  http://localhost:4001/wiki , you should see
| the wiki. Use your account’s username and password to connect to it.
  That’s how simple it is.

Customizing privileges
----------------------

| A wiki can be a great collaborative tool, but who can see it? Who can
  modify it? Django-wiki comes
| with a privilege system centered around four values per wiki page. The
  owner of an article can
| always read and write in it (which is somewhat logical). The group of
  the article defines who can
| read and who can write, if the user seeing the page belongs to this
  group. The topic of groups in
| wiki pages will not be discussed here. A last setting determines which
  other user (that is, these
| who aren’t in the groups, and aren’t the article’s owner) can read and
  write. Each article has
| these four settings (group read, group write, other read, other
  write). Depending on your purpose,
| it might not be a good default choice, particularly if you have to
  remind every builder to keep the
| pages private. Fortunately, Django-wiki gives us additional settings
  to customize who can read, and
| who can write, a specific article.

| These settings must be placed, as usual, in your
  ``server/conf/settings.py`` file. They take a
| function as argument, said function (or callback) will be called with
  the article and the user.
| Remember, a Django user, for us, is an account. So we could check
  lockstrings on them if needed.
| Here is a default setting to restrict the wiki: only builders can read
  it and write it. The
| superuser has some additional privileges.

.. code:: python

    # In server/conf/settings.py
    # ...

    def is_superuser(article, user):
        """Return True if user is a superuser, False otherwise."""
        return not user.is_anonymous() and user.is_superuser

    def is_builder(article, user):
        """Return True if user is a builder, False otherwise."""
        return not user.is_anonymous() and user.locks.check_lockstring(user, "perm(Builders)")

    # Who can assign/change ownership of an article?  Only the superuser
    WIKI_CAN_ASSIGN = is_superuser
    WIKI_CAN_ASSIGN_OWNER = is_superuser

    # Who can change permission on an article?  Only the superuser
    WIKI_CAN_CHANGE_PERMISSIONS = is_superuser

    # Who can delete an article?  All builders (that's soft deletion, nothing's lost)
    WIKI_CAN_DELETE = is_builder

    # Moderation is the superuser's job
    WIKI_CAN_MODERATE = is_superuser

    # Who can read and write?  All builders
    WIKI_CAN_READ = is_builder
    WIKI_CAN_WRITE = is_builder

| Here, we have created two functions: one to return ``True`` if the
  user is the superuser, one to
| return ``True`` if the user is a builder. We then change settings to
  allow either the superuser or
| each builder to moderate, read, write, delete, and more. You can, of
  course, add more functions,
| adapting them to your needs. This is just a demonstration.

| Providing the ``WIKI_CAN*...`` settings will bypass the original
  permission system. The superuser
| could change permissions of an article, but still, only builders would
  be able to read it. If you
| need something more custom, you will have to expand on the functions
  you use.

Managing wiki pages from Evennia
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

This section will have to be written when/if Django-wiki provides easy
CRUD methods in its managers.

.. _Basic Web tutorial: Web-Tutorial.html
.. _Django tutorial: https://docs.djangoproject.com/en/1.9/intro/tutorial01/
.. _Django-wiki: http://django-wiki.readthedocs.io/
.. _demonstration of Django-wiki here: https://demo.django.wiki
