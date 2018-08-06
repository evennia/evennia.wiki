EvMenu
======

Introduction
------------

The ``EvMenu`` utility class is located in `evennia/utils/evmenu.py`_.
It allows for easily adding interactive menus to the game; for example
to implement Character creation, building commands or similar. Below is
an example of offering NPC conversation choices:

::

    The guard looks at you suspiciously.
    "No one is supposed to be in here ..." 
    he says, a hand on his weapon.
    _______________________________________________
     1. Try to bribe him [Cha + 10 gold]
     2. Convince him you work here [Int]
     3. Appeal to his vanity [Cha]
     4. Try to knock him out [Luck + Dex]
     5. Try to run away [Dex]

A menu is created from two components:

#. A series of normal Python functions. Each such function represents a
   single *node* in the menu - With a node we mean one “screen” (like
   the one above) where the menu shows text and lets the user choose
   between various options.
#. An instance of ``evennia.utils.evmenu.EvMenu``. This is initiated
   either with a module containing the node-functions needed (each
   function name is the same as the function name in the module), *or* a
   dictionary ``{"nodename": function, ...}``

Launching the menu
------------------

Initializing the menu is done using a call to the
``evennia.utils.evmenu.EvMenu`` class. It has the following callsign:

.. code:: python

    EvMenu(caller, menu_data,
           startnode="start",
           cmdset_mergetype="Replace", cmdset_priority=1,
           auto_quit=True, auto_look=True, auto_help=True,
           cmd_on_exit="look",
           nodetext_formatter=dedent_strip_nodetext_formatter,
           options_formatter=evtable_options_formatter,
           node_formatter=underline_node_formatter,
           input_parser=evtable_parse_input,
           persistent=False,
           **kwargs)

-  ``caller`` (Object or Account): is a reference to the object using
   the menu. This object will get a new `CmdSet`_ assigned to it, for
   handling the menu.
-  ``menu_data`` (str, module or dict): is a python path to a module
   with menu-node functions or the module itself. Alternatively you can
   give a Python dictionary ``{"nodename":function, ...}``. How these
   node-functions should look is described in the next section.
-  ``startnode`` (str): is the name of the menu-node to start the menu
   at. Changing this means that you can jump into a menu tree at
   different positions depending on circumstance and thus possibly
   re-use menu entries.
-  ``cmdset_mergetype`` (str): This is usually one of “Replace” or
   “Union” (see `CmdSets`_. The first means that the menu is exclusive -
   the user has no access to any other commands while in the menu. The
   Union mergetype means the menu co-exists with previous commands (and
   may overload them, so be careful as to what to name your menu entries
   in this case).
-  ``cmdset_priority`` (int): The priority with which to merge in the
   menu cmdset. This allows for advanced usage.
-  ``auto_quit``, ``auto_look``, ``auto_help`` (bool): If either of
   these are ``True``, the menu automatically makes a ``quit``, ``look``
   or ``help`` command available to the user. The main reason why you’d
   want to turn this off is if you want to use the aliases “q”, “l” or
   “h” for something in your menu. Nevertheless, at least ``quit`` is
   highly recommend - if ``False``, the menu *must* itself supply an
   “exit node” (a node without any options), or the user will be stuck
   in the menu until the server reloads (or eternally if the menu is
   ``persistent``)!
-  ``cmd_on_exit`` (str): This command string will be executed right
   *after* the menu has closed down. From experience, it’s useful to
   trigger a “look” command to make sure the user is aware of the change
   of state; but any command can be used. If set to ``None``, no command
   will be triggered after exiting the menu.
-  ``nodetext_formatter`` (callable) - this is used to format the main
   text (only) of each node.
-  ``options_formatter`` (callable) - this is used to format how node
   options are displayed
-  ``node_formatter`` (callable) - this formats the entire node,
   possibly after first being processed by the other formatters.
   Commonly used to put a frame around the node and similar.
-  ``input_parser`` (callable) - this is parsing the input from the user
   in respect to the node currently active and to respond correctly.
   Changing this can change the entire functionality of EvMenu. This
   doesn’t usually need to be modified.
-  ``persistent`` (bool) - if ``True``, the menu will survive a reload
   (so the user will not be kicked out by the reload - make sure they
   can exit on their own!)
-  All other keyword arguments will be available as initial data for the
   nodes. They will be available in all nodes as properties on
   ``caller.ndb._menutree`` (see below). These will also survive a
   ``@reload`` if the menu is ``persistent``.

You don’t need to store the EvMenu instance anywhere - the very act of
initializing it will store it as ``caller.ndb._menutree`` on the
``caller``. This object will be deleted automatically when the menu is
exited and you can also use it to store your own temporary variables for
access throughout the menu. Currently though, temporary variables you
store on a persistent ``_menutree`` as it runs will *not* survive a
``@reload``, only those you set as part of the original ``EvMenu`` call.

The Menu nodes
--------------

The menu consists of a set of functions, either stored in a module or in
a dictionary. These are loaded into ``EvMenu`` as said above. A menu
node must have one of the following possible signatures:

.. code:: python

    def menunodename(caller):
        # code
        return text, options

    def menunodename2(caller, raw_string):
        # code
        return text, options  

Input arguments to the node
~~~~~~~~~~~~~~~~~~~~~~~~~~~

-  ``caller`` (Object or Account): The object using the menu - usually a
   Character but could also be a Session or Account depending on where
   the menu is used.
-  ``raw_string`` (str): If this is given, it will be set to the exact
   text the user entered on the *previous* node (that is, the command
   entered to get to this node). On the starting-node of the menu, this
   will be an empty string.

Return values from the node
~~~~~~~~~~~~~~~~~~~~~~~~~~~

Each function must return two variables:

-  ``text`` (str or tuple): This text will be displayed when the user
   reaches this node. If this is a tuple, then the first element of the
   tuple will be considered the displayed text and the second the
   help-text to display when the user enters the ``help`` command on
   this node.
-  ``options`` (tuple, dict or ``None``): This is a tuple of
   dictionaries, one dictionary for each option made available at this
   node. If only one option is available, the tuple can be skipped. If
   the returned ``options`` is ``None`` (or the empty dict), the whole
   Menu is exited immediately after the node has been executed. The
   ``option`` dictionary has the following possible keys:
-  

   -  ``key`` (str or tuple, optional): This text will be shown as the
      the option’s “name” and the user can enter this key to select that
      option. If this is given as a tuple, the first entry in the tuple
      will act as the displayed key and the others as aliases to that
      entry. Make sure all aliases are unique to that option! If no
      ``key`` is given, the option will automatically get keyed by its
      number in the option list ``1..N``. If the key (or one of its
      aliases) is set to ``"_default"``, this option will be used if no
      other option matches. The ``_default`` key is excellent for
      catching free input that you then can get to via the
      ``raw_string`` argument to the next node! There can only be one
      ``_default`` per set of options.

-  ``desc`` (str): This is a longer description shown to the right of
   the ``key`` in the option list. It should be given, also if no key is
   given.
-  ``goto`` (str or callable): This is a node identifier (function name)
   to go to if this option is selected. If a callable, this will be
   called when the option is chosen. The callable should accept either
   one or two arguments (``caller`` and optionally ``raw_string`` and
   *must* return a string, the node identifier to go to next. See
   ``exec`` below for more info on the callable.
-  ``exec`` (str or callable, optional): When selecting this option,
   this will be executed *first*, before the ``goto`` brings the user to
   the next node. If a string, the string should point to the name of a
   valid menu node. If a *callable*, this should accept either one or
   two arguments (``caller`` and optionally ``raw_string``), same as a
   menu node. Note again that this should be a *callable*, not an actual
   function call - a function call would always run as part of loading
   the option dict, which is not what you want. To call an external
   function, it’s convenient to use a `Python lambda function`_ to wrap
   the function call, like ``lamdba caller: myfunction(caller)``. If the
   return from this node/callable is a single string (only), this will
   replace the current ``goto`` location (or callable) and thus allows a
   separate way for redirecting the user dynamically. Note however that
   while using ``exec`` to decide ``goto`` location is powerful, it can
   potentially be confusing to the user (not ending up where they
   expected) and lead to a hard-to-debug and understand menu structure.

Examples:
---------

-  **`Simple branching menu`_** - choose from options
-  **`Set caller properties`_** - a menu that changes things
-  **`Getting arbitrary input`_** - entering text
-  **`Dynamic goto`_** - jumping to different nodes based on response
-  **`Branching with dynamic exec`_** - jumping to different nodes based
   on code
-  **`Storing data between nodes`_** - keeping states and information
   while in the menu
-  **`Repeating the same node`_** - validating within the node before
   moving to the next
-  **`Full Menu`_:** a complete example
-  **`Yes/No prompt`_** - entering text with limited possible responses
   (this is *not* using EvMenu but the conceptually similar yet
   technically unrelated ``get_input`` helper function accessed as
   ``evennia.utils.evmenu.get_input``).

Example: Simple branching menu
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Below is an example of a simple branching menu node leading to different
other nodes depending on choice:

.. code:: python

    # in mygame/world/mychargen.py

    def define_character(caller):
        text = \
        """
        What aspect of your character do you want
        to change next?
        """
        options = ({"desc": "Change the name",
                    "goto": "set_name"},
                   {"desc": "Change the description",
                    "goto": "set_description"})
        return text, options

    # in for example a chargen command (you would probably
    # not start with this node though)
    EvMenu(caller, "world.mychargen", startnode="define_character")

This will result in the following node display:

::

    What aspect of your character do you want 
    to change next?
    _________________________
    1: Change the name
    2: Change the description

Note that since we didn’t specify the “name” key, EvMenu will let the
user enter numbers instead. In the following examples we will not
include the ``EvMenu`` call but just show nodes running inside the menu.
Also, since ``EvMenu`` also takes a dictionary to describe the menu, we
could have called it like this instead in the example:

.. code:: python

    EvMenu(caller, {"define_character": define_character}, startnode="define_character")

Example: Set caller properties
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Here is an example of using the ``exec`` option:

.. code:: python

    def background_1(caller):
        text = \
        """
        %s experienced a traumatic event 
        in their childhood. What was it? 
        """ % caller.key
        options = ({"key": "death",
                    "desc": "A violent death in the family",
                    "exec": lambda caller: \
                               caller.attributes.add("experienced_death", True),
                    "goto": "background_2"},
                   {"key": "betrayal",
                    "desc": "The betrayal of a trusted grown-up",
                    "exec": lambda caller: \
                              caller.attributes.add("exerienced_betrayal", True),
                    "goto": "background_2"})
        return text, options

This will give the following output:

::

    Kovash the magnificent experienced a traumatic event
    in their childhood. What was it?
    ____________________________________________________
    death: A violent death in the family
    betrayal: The betrayal of a trusted grown-up

Here, both options actually both lead to the same next node
(``background_2``), what differentiates them is their ``exec``
statements. The ``exec`` condition will be called *before* the ``goto``,
in this case to set different Attributes on the callers. In this example
we used ``lambda``, you could also supply a normal function or even the
name of a node in the menu - that node will be executed but its return
values will not be used.

Example: Get arbitrary input
~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Here is an example of the menu asking the user for input - any input.

.. code:: python

    def _set_name(caller, raw_string):
        # raw_string is the text entered by the user
        inp = raw_string.strip()
        if not inp:
            caller.msg("Aborted.")
        else:
            caller.key = inp
            caller.msg("You set your name to %s." % caller.key)

    def enter_name(caller):
        text = "Enter your character's name or <return> to abort."
        options =({"key": "_default",             
                  "exec": _set_name,
                  "goto": "chargen_select"})
        return text, options

This will display as

::

    Enter your character's name or <return> to abort.

    > Gandalf

    You set your name to Gandalf.

Entering anything at all (even just pressing the return key) will link
us back to the ``chargen_select`` node (not shown). But before doing
that, the ``exec`` option key will fire with the ``_set_name`` helper
function. This analyzes the input we just got and returns error messages
directly to the caller. Also note that we start ``_set_name`` with a
``_``. This means it will not be identified as a node in its own right
if loading this module into EvMenu.

Example: Dynamic goto
~~~~~~~~~~~~~~~~~~~~~

.. code:: python

    # functions starting with '_' are not identified by the menu as nodes
    # These _functions must be given directly, not as a string.
    def _is_in_mage_guild(caller):    
        if caller.tags.get('mage', category="guild_member"):
            return "mage_guild_welcome"
        else:
            return "mage_guild_blocked"

    def enter_guild:
        text = 'You say to the mage guard:'
        options ({'desc': 'I need to get in there.',
                  'goto': _is_in_mage_guild},
                 {'desc': 'Never mind',
                  'goto': 'end_conversation'})
        return text, options

The ``enter_guild`` node will give you a choice of what to say to the
guard. If you try to enter, you will end up in different nodes depending
on (in this example) if you have the right `Tag`_ set on yourself or
not. Note that since we don’t include any ’key’s in the option
dictionary, you will just get to pick between numbers.

Example: Branching with dynamic exec
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

You can also use the ``exec`` to decide which node to go to next. If the
``exec`` call returns a string it will override the current ``goto``.
This is mainly useful for special cases or as a way to report errors
from the ``exec`` call, you should otherwise use a callback on the
``goto`` for this as shown previously.

.. code:: python

    # functions starting with '_' are not identified by the menu as nodes.
    # These _functions must be given directly, not as a string.
    def _if_newbie(caller, raw_string):
        if caller.db.newbie:
            return "newbie_chargen"

    def start(caller): 
        text = "Welcome! Choose what to do next."

        options = ({"desc": "Create a character",
                  "goto": "chargen":
                  "exec": _if_newbie},
                  {"desc": "Continue existing character",
                   "goto": "start_game"})
        return text, options
                 

Choosing to create a new character in this menu node will normally send
you to the ``chargen`` node … *Unless* the ``newbie`` Attribute is set
on the caller, at which point they will instead be directed to the
``newbie_chargen`` node that maybe shows more help info or a simplified
interface.

Example: Storing data between nodes
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

A convenient way to store data is to store it on the
``caller.ndb._menutree`` which you can reach from every node. The
advantage of doing this is that the ``_menutree`` NAttribute will be
deleted automatically when you exit the menu.

.. code:: python

    def node_1(caller):
        text = 'Enter your name:'
        options = ({'key': '_default',
                    'goto': 'node2'},)
        return text, options

    def node2(caller, raw_string):
        # raw_string is the input given at node_1
        caller.ndb._menutree.entered_name = raw_string
        text = "You entered %s. Are you sure about this?"
        options = ({'key': ('Yes','y'),
                    'goto': 'node3'},
                   {'key': ('No', 'n'),
                    'goto': 'node1'})
        return text, options

    def node3(caller):
        name = caller.ndb._menutree.entered_name
        # do stuff with the name here, like storing
        # it permanently, continue asking questions etc.

Above we ask for the name in the first node, then store that result in
the second node so we can get to it again in the third node (and in
other nodes henceforth).

    One point to remember though is that storage on
    ``caller.ndb._menutree`` is not persistent across ``@reloads``. If
    you are using a persistent menu (using EvMenu(…,
    persistent=True)\ ``you should use``\ caller.db\` to store in-menu
    data like this as well. You must then yourself make sure to clean it
    when the user exits the menu.

Example: Repeating the same node
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Sometimes you want to make a chain of menu nodes one after another, but
you don’t want the user to be able to continue to the next node until
you have verified that what they input in the previous node is ok. A
common example is a login menu:

.. code:: python

    def start(caller):
        text = "Please enter your user name."
        options = {"key": "_default",
                   "goto": "check_username"}
        return text, options

    def check_username(caller, raw_text):
        # we assume lookup_username() exists
        if not lookup_username(raw_text): 
            text = "Username not found. Try again"
            options = ({"key": "_default",
                        "goto": "check_username"},
                       {"key": "abort",
                        "desc": "(back to start)",
                        "goto": "start"})
        else:  # username ok
            text = "Please enter your password."
            options = {"key": "_default",
                       "goto": "check_password"}
        return text, options

    def check_password(caller, raw_text):
        text, options = "", {}
        nattempts = caller.ndb.password_attempts or 1
        if nattempts > 3:
            caller.msg("Too many failed attempts. Logging out"). 
            # [disconnect caller here]  
        # we assume validate_password() exists     
        elif not validate_password(raw_text):
            text = "Password error. Try again:"
            caller.ndb.password_attempts += 1
            options = {"key": "_default",
                       "goto": "check_password"}
        else: # success      
            del caller.ndb.password_attempts
            # [login caller here]
        return text, options

This will display something like

::

    ---------------------------
    Please enter your username.
    ---------------------------

    > Fo

    ------------------------------
    Username not found. Try again.
    ______________________________
    abort: (back to start) 
    ------------------------------

    > Foo

    ---------------------------
    Please enter your password.
    ---------------------------

    > Bar

    --------------------------
    Password error. Try again.
    --------------------------

And so on.

Here the nodes are calling themselves if there is an error. Note how we
store the number of failed login attempts on the caller. Once we fail 3
attempts we will be disconnected. We send the error message directly
with ``caller.msg()`` to make sure it happens *before* the disconnect.
If we did not, the message we put into ``text`` would be displayed by
``EvMenu`` by handling the return value from this function - at which
point the user will already have disconnected and wouldn’t be able to
see it. Finally, returning an empty ``options`` dict will tell
``EvMenu`` to exit the menu.

Example: Full Menu:
~~~~~~~~~~~~~~~~~~~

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

        This node has only one option, and one of its key aliases is the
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

To test this example menu, add ``evennia.utils.evmenu.CmdTestMenu`` to
the default cmdset and run it with itself as
``testmenu evennia.utils.evmenu``. Alternatively you can try

::

    @py from evennia.utils.evmenu import EvMenu; EvMenu(self, 'evennia.utils.evmenu', startnode="test_start_node")

Defining nodes in a dictionary
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

You can also define your nodes directly in a dictionary to feed into the
``EvMenu`` creator.

.. code:: python

    def mynode(caller):
       # a normal menu node function
       return text, options

    menu_data = {"node1": mynode, 
                 "node2": lambda caller: (
                          "This is the node text",
                         ({"key": "lambda node 1",
                           "desc": "go to node 1 (mynode)",
                           "goto": "node1"},
                          {"key": "lambda node 2",
                           "desc": "go to thirdnode",
                           "goto": "node3"})),
                 "node3": lambda caller, raw_string: (
                           # ... etc ) }

    # start menu, assuming 'caller' is available from earlier
    EvMenu(caller, menu_data, startnode="node1")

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

Ask for simple input
--------------------

This describes two ways for asking for simple questions from the user.
Using Python’s ``raw_input`` will *not* work in Evennia. ``raw_input``
will *block* the entire server for *everyone* until that one player has
entered their text, which is not what you want.

The ``yield`` way
~~~~~~~~~~~~~~~~~

In the ``func`` method of your Commands (only) you can use Python’s
built-in ``yield`` command to request input in a similar way to
``raw_input``. It looks like this:

.. code:: python

    result = yield("Please enter your answer:")

This will send “Please enter your answer” to the Command’s
``self.caller`` and then pause at that point. All other players at the
server will be unaffected. Once caller enteres a reply, the code
execution will continue and you can do stuff with the ``result``. Here
is an example:

.. code:: python

    from evennia import Command
    class CmdTestInput(Command):
        key = "test"
        def func(self):
            result = yield("Please enter something:")
            self.caller.msg("You entered %s" % result)
            result2 = yield("Now enter something else:")
            self.caller.msg("You now entered %s." % result2)

Using ``yield`` is simple and intuitive, but it will only access input
from ``self.caller`` and you cannot abort or time out the pause until
the player has responded. Under the hood, it is actually just a wrapper
calling ``get_input`` described in the following section.

    Important Note: In Python you *cannot mix ``yield`` and
    ``return <value>`` in the same method*. It has to do with ``yield``
    turning the method into a `generator`_. A ``return`` without an
    argument works, you can just not do ``return <value>``. This is
    usually not something you need to do in ``func()`` anyway, but worth
    keeping in mind.

The ``get_input`` way
~~~~~~~~~~~~~~~~~~~~~

The evmenu module offers a helper function named ``get_input``. This is
wrapped by the ``yield`` statement which is often easier and more
intuitive to use. But ``get_input`` offers more flexibility and power if
you need it. While in the same module as ``EvMenu``, ``get_input`` is
technically unrelated to it. The ``get_input`` allows you to ask and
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
            caller (Account or Object): The one being asked 
              for input
            prompt (str): A copy of the current prompt
            user_input (str): The input from the account.

        Returns:
            repeat (bool): If not set or False, exit the 
              input prompt and clean up. If returning anything 
              True, stay in the prompt, which means this callback
              will be called again with the next user input.
        """
        caller.msg("When asked '%s', you answered '%s'." % (prompt, user_input))

    get_input(caller, "Write something! ", callback)

This will show as

::

    Write something! 
    > Hello
    When asked 'Write something!', you answered 'Hello'.

Normally, the ``get_input`` function quits after any input, but as seen
in the example docs, you could return True from the callback to repeat
the prompt until you pass whatever check you want.

    Note: You *cannot* link consecutive questions by putting a new
    ``get_input`` call inside the callback If you want that you should
    use an EvMenu instead (see the `Repeating the same
    node <EvMenu#example-repeating-the-same-node>`__ example above).
    Otherwise you can either peek at the implementation of ``get_input``
    and implement your own mechanism (it’s just using cmdset nesting) or
    you can look at `this extension suggested on the mailing list`_.

Example: Yes/No prompt
^^^^^^^^^^^^^^^^^^^^^^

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

Assorted notes
--------------

The EvMenu is implemented using `Commands`_. When you start a new
EvMenu, the user of the menu will be assigned a
`CmdSet <Command-Sets.html>`__ with the commands they need to navigate
the menu. This means that if you were to, from inside the menu, assign a
new command set to the caller, *you may override the Menu Cmdset and
kill the menu*. If you want to assign cmdsets to the caller as part of
the menu, you should store the cmdset on ``caller.ndb._menutree`` and
wait to actually assign it until the exit node.

.. _evennia/utils/evmenu.py: https://github.com/evennia/evennia/blob/master/evennia/utils/evmenu.py
.. _CmdSet: CmdSet
.. _CmdSets: CmdSets
.. _Python lambda function: https://docs.python.org/2/tutorial/controlflow.html#lambda-expressions
.. _Simple branching menu: #example-simple-branching-menu
.. _Set caller properties: #example-set-caller-properties
.. _Getting arbitrary input: #example-get-arbitrary-input
.. _Dynamic goto: #example-dynamic-goto
.. _Branching with dynamic exec: #example-branching-with-dynamic-exec
.. _Storing data between nodes: #example-storing-data-between-nodes
.. _Repeating the same node: #example-repeating-the-same-node
.. _Full Menu: #example-full-menu
.. _Yes/No prompt: #example-yesno-prompt
.. _Tag: Tags.html
.. _is much more limited: https://docs.python.org/2/tutorial/controlflow.html#lambda-expressions
.. _NPC shop tutorial: NPC-shop-Tutorial.html
.. _generator: https://www.learnpython.org/en/Generators
.. _this extension suggested on the mailing list: https://groups.google.com/forum/#!category-topic/evennia/evennia-questions/16pi0SfMO5U
.. _Commands: Commands.html
