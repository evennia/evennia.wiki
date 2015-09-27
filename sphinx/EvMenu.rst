EvMenu
======

The ``EvMenu`` utility class is located in `evennia/utils/evmenu.py`_.
It allows for easily adding interactive menus to the game; for example
to implement Character creation, building commands or similar. Below is
an example of offering NPC conversation choices:

::

    The guard looks at you suspiciously.
    "No one is supposed to be in here ..." 
    he  says, a hand on his weapon.
    _______________________________________________
     1. Try to bribe him [Cha + 10 gold]
     2. Convince him you work here [Int]
     3. Appeal to his vanity [Cha]
     4. Try to knock him out [Luck + Dex]
     5. Try to run away [Dex]

A menu is created from two components:

#. A Python module with globally-defined functions, each representing a
   “node” in the menu tree. Each node shows text and can perform
   arbitrary actions as well as offer the user choices for moving to
   other nodes. This menu tree *can* also be directly supplied as a
   dictionary of ``nodename:function`` pairs instead of them being read
   from a module.
#. An instance of ``evennia.utils.evmenu.EvMenu`` initiated with the
   path to the above module (or the dictionary holding the menu tree).

The Menu nodes
--------------

A menu consists of series of *menu nodes* that the user moves between by
entering choices from a list tied to each node. These nodes are normally
all stored in a normal Python module. All global-level *functions* in
that module, whose name does not start with ``_``, will be considered to
be menu nodes. The name of the functions are the lookup-names of the
nodes. Classes and other variables will be ignored, meaning you can
define the nodes together with Commands (like the one starting the menu
in the first place). The menu node functions must be on one of the
following forms:

.. code:: python

    def menunodename(caller):
        # code
        return text, options

    def menunodename2(caller, raw_input):
        # code
        return text, options  

Each function can have either one or two arguments depending on what
data you need in that node - the menu mechanism will analyze the
function before calling it to make sure to always call it correctly.

-  ``caller`` (Object or Player): The object using the menu - usually a
   Character.
-  ``raw_input`` (str): The raw input string entered on the *previous*
   node (that is, the command entered to get to this node). On the
   starting-node of the menu, this will be an empty string.

Each function must return two variables,

-  ``text`` (str or tuple): This text will be displayed when the user
   reaches this node. If this is a tuple, then the first element of the
   tuple will be considered the displayed text and the second the
   help-text to display when the user enters the ``help`` command on
   this node.
-  ``options`` (tuple or dict): This is a tuple of dictionaries, one
   dictionary for each option made available at this node. If only one
   option is available, the tuple can be skipped. If no option is
   returned, the Menu is exited immediately after the node has been
   executed. The ``option`` dictionary has the following possible keys:
-  ``key`` (str or tuple, optional): This text will be shown as the the
   option’s “name” and the user can enter this key to select that
   option. If this is given as a tuple, the first entry in the tuple
   will act as the displayed key and the others as aliases to that
   entry. Make sure all aliases are unique to that option! If no ``key``
   is given, the option will automatically be numbered ``1..N`` (in
   fact, the user will always be able to use the number, also if not
   given). If the key (or one of its aliases) is set to ``"_default"``,
   this option will be used if no other option matches. There should
   only be one ``_default`` per set of options.
-  ``desc`` (str): This is a longer description shown to the right of
   the ``key`` in the option list. It should be given, also if no key is
   given.
-  ``goto`` (str): This is a node identifier (function name) to go to if
   this node is selected.
-  ``exec`` (str or callable, optional): When selecting this option,
   this will be executed *first*, before the ``goto`` brings the user to
   the next node. If a string, the string should point to the name of a
   valid menu node. This will be executed (but its return values are not
   used). If a callable, this should accept either one or two arguments,
   like a menu node.

Below is an example of a valid menu node:

.. code:: python

    def node_1(caller):
        text = \
        """
        This is a nice node text.
        """
        options = ({"key": "node2",
                    "desc": "Go to node 2",
                    "goto": "node_2"},
                   {"desc": "Go to node 3",
                    "goto": "node_3"
        return text, options

This will result in the following node display:

::

    This is a nice node text.
    _________________________
    node2: Go to node 2
    2: Go to node 3

Note how the second option has no explicit ``key``, so its running
number (2) is used instead.

Defining nodes in a dictionary
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

You can also define your nodes directly in a dictionary to feed into the
``EvMenu`` creator.

.. code:: python

    def mynode(caller):
       # a normal menu node function
       return text, options

    menutree = {"node1": mynode, 
                "node2: lambda caller: (
                          "This is the node text",
                         ({"key": "lambda node 1",
                           "desc": "go to node 1 (mynode)",
                           "goto": "node1"},
                          {"key": "lambda node 2",
                           "desc": "go to thirdnode",
                           "goto": "node3"})),
                 "node3": lambda caller, raw_input: (
                           # ... etc ) }

The keys of the dictionary become the node identifiers. You can use any
callable on the right form to describe each node. If you use Python
``lambda`` expressions you can make nodes really on the fly. If you do,
the lambda expression must accept one or two arguments and always return
a tuple with two elements (the text of the node and its options), same
as any menu node function.

Creating menus like this is one way to present a menu that changes with
the circumstances - you could for example remove or add nodes before
launching the menu depending on some criteria. The drawback is that a
``lambda`` expression `is much more limited`_ than a full function - for
example you can’t use other Python keywords like ``if`` inside the body
of the ``lambda``.

Unless you are dealing with a relatively simple dynamic menu, defining
menus with lambda’s is probably more work than it’s worth: You can
create dynamic menus by instead making each node function more clever.
See the `NPC shop tutorial`_ for an example of this.

Launching the menu
~~~~~~~~~~~~~~~~~~

Initializing the menu is done using a call to the
``evennia.utils.evmenu.EvMenu`` class. It has the following callsign:

.. code:: python

    EvMenu(caller, menu_data,
           startnode="start",
           cmdset_mergetype="Replace", cmdset_priority=1,
           allow_quit=True, cmd_on_quit="look")

-  ``caller`` (Object or Player): is a reference to the object using the
   menu. This object will get a new `CmdSet`_ assigned to it, for
   handling the menu.
-  ``menu_data`` (str, module or dict): is a python path to a module
   with menu-node functions or the module itself. Alternatively you can
   give a Python dictionary ``{"nodename":callable, ...}`` as described
   in the previous subsection.
-  ``startnode`` (str): is the name of the menu-node (in the module
   given by ``menu_module_path`` to start the menu at. Changing this
   means that you can jump into a menu tree at different positions
   depending on circumstance and thus possibly re-use menu entries.
-  ``cmdset_mergetype`` (str): This is usually one of “Replace” or
   “Union” (see `CmdSets`_. The first means that the menu us exclusive -
   the user has no access to any other commands while in the menu. The
   Union mergetype means the menu co-exists with previous commands (and
   may overload them, so be careful as to what to name your menu entries
   in this case).
-  ``cmdset_priority`` (int): The priority with which to merge in the
   menu cmdset. This allows for advanced usage.
-  ``allow_quit`` (bool): If ``True``, the menu automatically make a
   ``quit`` command available to the user, so they can exit the menu at
   any time. If ``False``, the menu *must* itself supply an “exit node”
   (a node without any options), or the user will be stuck in the menu
   until the server reloads!
-  ``cmd_on_quit`` (str): This command will be executed right *after*
   the menu has closed down. From experience, it’s useful to trigger a
   “look” command to make sure the user is aware of the change of state;
   but any command can be used. If set to ``None``, no command will be
   triggered after exiting the menu.

You don’t need to store the EvMenu instance anywhere - the very act of
initializing it will store it as ``caller.ndb._menutree`` on the
``caller``. This object will be deleted automatically when the menu is
exited and you can also use it to store your own temporary variables for
access throughout the menu.

Example:
~~~~~~~~

Below is a complete example of a menu, with a command to trigger it.
It’s all stored in the same module and you can find this example at the
end of ``evennia/utils/evmenu.py``.

.. code:: python


    # Menu nodes 

    def test_start_node(caller):
        text = """
        This is an example menu.

        If you enter anything except the valid options, your input will be
        recorded and you will be brought to a menu entry showing your
        input.

        Select options or use 'quit' to exit the menu.
        """
        options = ({"key": ("Set", "s"),
                    "desc": "Set an attribute on yourself.",
                    "exec": lambda caller: \
                       caller.attributes.add("menuattrtest", "Test value"),
                    "goto": "test_set_node"},
                   {"key": ("View", "v"),
                    "desc": "View your own name",
                    "goto": "test_view_node"},
                   {"key": ("Quit", "quit", "q", "Q"),
                    "desc": "Quit this menu example.",
                    "goto": "test_end_node"},
                   {"key": "_default",
                    "goto": "test_displayinput_node"})
        return text, options


    def test_set_node(caller):
        text = ("""
        The attribute 'menuattrtest' was set to

                %s

        (check it with examine after quitting the menu).

        This node's has only one option, and one of its key aliases is the
        string "_default", meaning it will catch any input, in this case
        to return to the main menu.  So you can e.g. press <return> to go
        back now.
        """ % caller.db.menuattrtest,

        # optional help text for this node
        """
        This is the help entry for this node. It is created by returning
        the node text as a tuple - the second string in that tuple will be
        used as the help text.
        """)
        options = {"key": ("back (default)", "_default"),
                   "desc": "back to main",
                   "goto": "test_start_node"}
        return text, options


    def test_view_node(caller):
        text = """
        Your name is %s!

        This node's option has no explicit key (nor the "_default" key
        set), and so gets assigned a number automatically. You can infact
        -always- use numbers (1...N) to refer to listed options also if you
        don't see a string option key (try it!).
        """ % caller.key
        options = {"desc": "back to main",
                   "goto": "test_start_node"}
        return text, options

    def  test_displayinput_node(caller, raw_string):
        text = """
        You entered the text:

            "%s"

        ... which could now be handled or stored here in some way if this
        was not just an example.

        This node has an option with a single alias "_default", which
        makes it hidden from view. It catches all input (except the
        in-menu help/quit commands) and will, in this case, bring you back
        to the start node.
        """ % raw_string
        options = {"key": "_default",
                  "goto": "test_start_node"}
        return text, options


    def test_end_node(caller):
        text = """
        This is the end of the menu and since it has no options the menu
        will exit here, followed by a call of the "look" command.
        """
        return text, None

    # Menu command to create the menu

    class CmdTestMenu(Command):
        """
        Test menu

        Usage:
          testmenu <menumodule>

        Starts a demo menu from a menu node definition module.

        """
        key = "testmenu"

        def func(self):

            if not self.args:
                self.caller.msg("Usage: testmenu menumodule")
                return
            # start menu
            EvMenu(self.caller, self.args.strip(), 
                   startnode="test_start_node", 
                   cmdset_mergetype="Replace")

To test the example menu, add CmdTestMenu from the module to the default
cmdset and run it with itself as ``testmenu evennia.utils.evmenu``.

Ask for simple input
--------------------

The evmenu module also offers a helper function named ``get_input``.
It’s technically unrelated to EvMenu itself but is here since it offers
stateful input in a similar way. The ``get_input`` allows you to ask and
receive simple one-line input from the user without launching the full
power of a menu to do so. To use, call ``get_input`` like this:

.. code:: python

    get_input(caller, prompt, callback)

Here ``caller`` is the entity that should receive the prompt for input
given as ``prompt``. The ``callback`` is a callable
``function(caller, prompt, user_input)`` that you define to handle the
answer from the user. When run, the caller will see ``prompt`` appear on
their screens and *any* text they enter will be sent into the callback
for whatever processing you want.

Below is a fully explained callback and example call:

.. code:: python

    from evennia import Command
    from evennia.utils.evmenu import get_input

    def callback(caller, prompt, user_input):
        """
        This is a callback you define yourself.

        Args:
            caller (Player or Object): The one being asked 
              for input
            prompt (str): A copy of the current prompt
            user_input (str): The input from the player.

        Returns:
            repeat (bool): If not set or False, exit the 
              input prompt and clean up. If returning anything 
              True, stay in the prompt, which means this callback
              will be called again with the next user input.
        """
        caller.msg("Asked '%s', you answered '%s'." % (prompt, user_input)

    get_input(caller, "Write something! ", callback)

Normally, the ``get_input`` function quits after any input, but as seen
in the example docs, you could return True from the callback to repeat
the prompt until you pass whatever check you want.

Yes/No prompt
~~~~~~~~~~~~~

Below is an example of a Yes/No prompt using the ``get_input`` function:

.. code:: python

    def yesno(caller, prompt, result): 
        if result.lower() in ("y", "yes", "n", "no"):
            # do stuff to handle the yes/no answer
            # ...
            # if we return None/False the prompt state
            # will quit after this         
        else:
            # the answer is not on the right yes/no form
            caller.msg("Please answer Yes or No. \n%s" % prompt)
            # returning True will make sure the prompt state is not exited
            return True

    # ask the question
    get_input(caller, "Is Evennia great (Yes/No)?", yesno)

.. _evennia/utils/evmenu.py: https://github.com/evennia/evennia/blob/master/evennia/utils/evmenu.py
.. _is much more limited: https://docs.python.org/2/tutorial/controlflow.html#lambda-expressions
.. _NPC shop tutorial: NPC-shop-Tutorial.html
.. _CmdSet: CmdSet
.. _CmdSets: CmdSets
