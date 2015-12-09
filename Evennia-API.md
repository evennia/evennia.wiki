[](The top level evennia API module.)

Evennia makes much of its programming tools available already from the top-level evennia library. This is referred to as the Evennia "flat" [API](https://en.wikipedia.org/wiki/Application_programming_interface). The entirety of Evennia's API is searchable directly through the auto-generated [API Library refence](https://github.com/evennia/evennia/wiki/evennia).

A good, interactive way to explore the API is otherwise to use [IPython](http://ipython.org/), a more flexible version of the default Python shell. Inside your virtual environment you can install IPython simply by

    pip install ipython

Windows users should also install [PyReadline](http://ipython.org/pyreadline.html):

    pip install pyreadline

With IPython installed, go to your game directory and run

    evennia shell

This should give you the IPython shell automatically. Inside IPython 
you then do

    import evennia

Followed by 

    evennia.<TAB>

That is, write `evennia.` and press the TAB key. You will get a list of the top-level Evennia API. 

    evennia.DefaultObject?

(adding a question mark at the end) will show you the help info about the `DefaultObject` class. Append `??` to see the class' actual source code. This way you can quickly get a feel for Evennia and what is available.


## To remember when importing from `evennia`

Properties on the root of the `evennia` package are *not* modules in their own right. They are just  shortcut properties stored in the `__init__.py` module. That means that you cannot use dot-notation to `import` nested module-names over `evennia`. The rule of thumb is that you cannot use `import` for more than one level down. Hence you can do 

```python
    import evennia
    print evennia.default_cmds.CmdLook # do stuff
```

or import one level down

```python
    from evennia import default_cmds
    print default_cmds.CmdLook # do stuff
```

but you *cannot* import two levels down

```python
     from evennia.default_cmds import CmdLook # error!
```

This will give you an `ImportError` telling you that the module `default_cmds` cannot be found - this is becasue `default_cmds` is just a *variable* stored in `evennia.__init__.py`; this cannot be imported from. If you really want full control over which level of package you import you can always bypass the root package and import directly from from the real location. For example `evennia.DefaultObject` is a shortcut to `evennia.objects.objects.DefaultObject`. Using this full path will have the import mechanism work normally.  See `evennia/__init__.py` to see where the package imports from.
