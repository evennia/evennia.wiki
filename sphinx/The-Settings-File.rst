The Settings File
=================

The main settings file for your game is ``game/settings.py``. It is
created automatically the first time you run the ``manage.py`` step when
`Getting Started`_.

There are two things to note about this file. First is that it’s a
normal Python module file. The second is that it is pretty much empty.

All the default settings for Evennia is found in
`src/settings\_default.py`_. You should inspect this file carefully (it
is heavily documented) to see what you might want to change.

Do not modify ``settings_default.py`` directly; rather copy & paste the
sections you want to your ``game/settings.py`` file and change them
there. Also, do not copy over more than you need - this way you you can
track exactly which changes you made. It also means that unchanged
defaults can be transparently updated if we change things upstream.

Once you have changed settings you need to restart or ``@reload`` the
server. If you changed things specific to the Portal (such as
activating/deactivating certain protocols and their settings), you will
need to perform a full shutdown before your changes come into play. See
`Start Stop Reload`_ for more information.

Caveats
-------

Since ``game/settings.py`` is a normal Python module, it simply imports
``src/settings_default.py`` into itself at the top. This means that if
any setting you want to change were to depend on some *other* default
setting, you might need to copy & paste both in order to change them and
get the effect you want (for most commonly changed settings, this is not
something you need to worry about).

.. _Getting Started: Getting%20Started.html
.. _src/settings\_default.py: https://github.com/evennia/evennia/blob/master/src/settings_default.py
.. _Start Stop Reload: Start-Stop-Reload.html
