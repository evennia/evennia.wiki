OOB
===

*Note: This page is deprecated and will be removed*

*Out-of-band data* (OOB) is data sent between Evennia and the user’s
client without this data appearing in the client’s text window. The OOB
data is not (in its raw form) intended for the user’s eyes, but is used
to control the client (and for the client to request various services
from the server). A classical example of OOB is to have a healthbar in
the client that updates whenever the character’s health changes. This
updating happens also if the player inputs no commands to the mud (for
example when healing or being affected by a poison). Other examples
might be to provide information for an automapper or to control a
completely custom web client.

Evennia allows you to completely customize what kind of controls your
game will offer to clients.

The path of OOB communication
-----------------------------

Evennia’s OOB communication is based around the `Session`_. Each Session
can set up and manage its own OOB communication. This means that in a
game using a higher ``MULTISESSION_MODE``, a player can have each
character and even each *connection to a character* maintain its own OOB
configuration. More persistent OOB commands (such as monitoring changes
in a property) does survive a Server reload but *not* a server shutdown
or reboot - whenever the Client reconnects it is required to
re-negotiate the OOB communication.

Evennia’s OOB management has many parts.

Protocol identification
~~~~~~~~~~~~~~~~~~~~~~~

When a new Client connects to Evennia, it is usually up to that Client
to tell Evennia that it supports OOB and want to use it. This is so that
the binary OOB data Evennia and the Client exchange over the wire is on
a form both sides understand.

Evenna supports three OOB communication protocols:

-  `MSDP`_, *Mud Server Data Protocol* is a Telnet Protocol that has the
   advantage of being well documented and described.
-  `GMCP`_, *General Mud Communication Protocl* is another Telnet
   Protocol that was pushed by the commercial IronRealms muds. It’s very
   flexible but also very poorly documented online with most people
   seemingly using the `Ironrealms`_ example or looking at how other
   muds do it.
-  `JSON`_, *Javascript Object Notation* is a commonly used standard for
   web data serialization. It is used by our websocket webclient.

Telnet clients use a so-called telnet *subnegotiation* handshake to tell
Evennia which, if any OOB protocols they support. The websocket
webclient is controlled by us and when it connects Evennia always
activates OOB via JSON.

Path of OOB data from Client to Evennia
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

#. *Client->Portal communication*. This is the binary form of the data
   being sent across the wire from the client. As mentioned above, MSDP,
   GMCP and JSON are supported.
#. *Decoding* is the first thing Evennia’s Portal does when receiving
   what it identifies as an OOB message. Evennia can handle all three
   supported OOB protocols independently. It decodes the data stream and
   identifies the relevant parts of the message.
#. *Normalization* means that Evennia takes the parsed stream and
   converts it into a generic tuple
   ``("oocommandname", (args,), {kwargs})`` that is identical regardless
   of which protocol was used to receive it. Here, ``oocommandname`` is
   the name of the “oob command” instruction the client wants to send to
   the server and ``args``/``kwargs`` are the arguments to use with that
   command.
#. *Sending from Portal to Server* - this is more important to consider
   on the way back (see below). All processing of OOB commands happen on
   the Server side.
#. *OOBHandler* is the central OOB processor of Evennia, available as
   ``evennia.OOB_HANDLER``. It maintains a list of OOB commands that
   your game understands. These are functions in a module that you can
   expand on yourself. If the incoming ``oobcommandname`` matches an
   available command, this will be executed with the accompanying
   arguments and keyword arguments, otherwise an error message will be
   returned.

Path of OOB data from Evennia to the Client
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Some OOB command instructions may trigger a return message immediately,
but other will not. The instruction may for example tell Evennia to
“monitor” a given property (like your current location or health stat)
and only send a returns when it changes. Once a return message is to be
sent, this is the process:

#. *Creating OOB messages* is normally done using
   ``msg(oob=("oobcmdname", (args), {kwargs}))``. Using the ``oob``
   keyword will relay the command and its arguments as given.

-  Note that if you use ``msg`` the ``oobcmdname`` and its arguments are
   only used as a label for the remote client to deal with best it can.
   It will *not* go via ``OOBHandler`` and thus
   ``oobcmdname(*args, **kwargs)`` will not be executed. This is the
   most common case when returning results from previous (maybe
   long-running) OOB calls. An example might be
   ``msg(oob="current_health", (12,),{})`` to update a health bar. If
   you do want to force the execution of an OOB command from the Server
   side, use ``OOBhandler.execute_cmd`` instead.

#. *Normalizing* - The ``msg(oob=...)`` call is parsed and put on the
   general form ``(commandname, (args), {kwargs})``. This may be a list
   of multiple commands after one another.
#. *Sending from Server to Portal* - this is an important step to be
   aware of since you can *not* send raw database objects across the
   wire - this will lead to an AMP error. It is also pointless since
   neither the Portal nor the remote Client knows anything about
   database objects at all. So if your data contains any Typeclass
   instances you must first convert them into their string- or number
   representations; for example you can use ``str(obj)`` or ``obj.key``
   instead of the naked ``obj``.
#. *Portal->Client communication*. Again, Evennia supports MSDP, GMCP
   and/or JSON for this step. Based on which protocol(s) the Client has
   reported to support, the Portal converts the normalized OOB command
   tuple into the appropriate wire protocol format.

    Note that if the client has reported that it wants both MSDP and
    GMCP (for example), Evennia will return the message using both
    protocols, and it is up to the client to handle it. You can change
    ``settings.OOB_PROTOCOLS`` to change this behavior.

Sending using Direct OOB call
-----------------------------

In the simplest case, you can send a raw OOB call directly from Evennia
to the connected Client. This requires no special configuration and uses
the normal ``msg()`` method together with the ``oob`` keyword. Data will
only be sent to active `Sessions`_, so sending an OOB message to an
Object makes no sense unless it is puppeted by a connected player, for
example.

.. code:: python

        obj.msg(oob=oobcmd)
        obj.msg(oob=(oobcmd, (arg1,))
        obj.msg(oob=((oobcmd1, (arg1, arg2), oobcmd2, (arg1, arg2)))

Here the ``oobcmd`` is an OOB command with arguments. This will
immediately be sent out to all sessions connected to the object (or
none, if it is an un-puppeted object). Which ``cmdnames`` and arguments
are supported depends on which functions the client supports (see your
client’s respective documentation).

If you want to send to a specific Session you need to supply its session
id:

.. code:: python

       obj.msg(oob=oobcmd, sessid=sessid)

Definition of an OOBcommand
---------------------------

When Evennia starts, the server will look through all modules listed in
the list ``settings.OOB_PLUGIN_MODULES``. These are read in order, with
the latter entries overloading the ones coming earlier. This makes it
easy to overload the defaults.

An “OOB command-definition module” is a Python module with a dictionary
``CMD_MAP``. This dictionary converts functions of the form
``funcname(session, *args, **kwargs)`` to oob-command names:

.. code:: python


    def funcname(session, *args, **kwargs):
        # oob functionality here

    CMD_MAP = {"oobcmdname": funcname}

When Evennia receives an OOB command from the Client, it will simply
check the ``CMD_MAP`` to figure out which function to call.

OOBHandler
----------

The ``OOBHandler`` is for oob commands what the ``CmdHandler`` is for
normal commands. Its main job is to execute oob commands it recognizes.
``OOBHandler`` is usually called automatically when oob instructions are
detected coming from the Client. But you can also call it directly:

.. code:: python

    from evennia import OOB_HANDLER

    sessid = obj.sessid.get()[0]
    OOB_HANDLER.execute_cmd(sessid, "ECHO", "Test")

Methods of OOBHandler
~~~~~~~~~~~~~~~~~~~~~

``OOBHandler`` has several useful methods. Many are most often triggered
from within the oob function.

-  ``execute_cmd`` is used to execute OOB commands manually.
-  ``add/remove_field_monitor`` allows you to specify an object and
   database field to monitor. You also specify which oob function to
   call when that field changes. Evennia will trigger this update when
   the field is saved/updated in the database.
-  ``add/remove_repeater`` is a custom ``TickerHandler`` that calls a
   given oob function repeatedly at a given interval.

Default OOB commands
--------------------

Evennia implements several of the optional MSDP commands as suggested in
the `MSDP specification`_). All these methods operate solely on the
object controlled by the current Session. See
evennia/server/oob\_cmds.py for the default implementation (and an
example of an oob command module).

.. _Session: Sessions.html
.. _MSDP: http://tintin.sourceforge.net/msdp/
.. _GMCP: http://www.ironrealms.com/rapture/manual/files/FeatGMCP-txt.html#Transport_Protocol
.. _Ironrealms: http://www.ironrealms.com/gmcp-doc
.. _JSON: http://json.org/
.. _Sessions: https://github.com/evennia/evennia/wiki/Sessions
.. _MSDP specification: http://tintin.sourceforge.net/msdp/
