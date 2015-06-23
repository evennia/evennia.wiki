Evennia API
===========

Evennia makes much of its programming tools available already from the
top-level evennia library. This is referred to as the Evennia “flat”
`API`_.

A good way to explore the API is to use `IPython`_, a more flexible
version of the default Python shell. Inside your virtual environment you
can install IPython simply by

::

    pip install ipython

Windows users should also install `PyReadline`_:

::

    pip install pyreadline

With IPython installed, go to your game directory and run

::

    evennia shell

| This should give you the IPython shell automatically. Inside IPython
| you then do

::

    import evennia

Followed by

::

    evennia.<TAB>

That is, write ``evennia.`` and press the TAB key. You will get a list
of all the contents of the Evennia API.

::

    evennia.DefaultObject?

will for example give you the help info about the ``DefaultObject``. Use
``??`` to see its source code. This way you can quickly get a feel for
Evennia.

To remember when importing from ``evennia``
-------------------------------------------

Properties on the root of the ``evennia`` package are *not* modules in
their own right. They are just shortcut properties stored in the
``__init__.py`` module. That means that you cannot use dot-notation to
``import`` nested module-names over ``evennia``. The rule of thumb is
that you cannot use ``import`` for more than one level down. Hence you
can do

.. code:: python

        import evennia
        print evennia.default_cmds.CmdLook 

or import one level down

.. code:: python

        from evennia import default_cmds
        print default_cmds.CmdLook

but you *cannot* import two levels down

.. code:: python

         from evennia.default_cmds import CmdLook # error!

This will give you an ``ImportError`` telling you that the module
``default_cmds`` cannot be found - this is becasue ``default_cmds`` is
just a variable stored in ``evennia.__init__.py``; this cannot be
imported from. If you really want full control over which level of
package you import you can always bypass the root package and import
directly from from the real location. For example
``evennia.DefaultObject`` is a shortcut to
``evennia.objects.objects.DefaultObject``. See ``evennia/__init__.py``
to see where the package imports from.

.. _API: https://en.wikipedia.org/wiki/Application_programming_interface
.. _IPython: http://ipython.org/
.. _PyReadline: http://ipython.org/pyreadline.html
