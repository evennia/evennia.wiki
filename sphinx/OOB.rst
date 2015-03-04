OOB
===

| *Out-of-band data* (OOB) is data sent between Evennia and the user’s
| client without this data appearing in the client’s text window. The
| OOB data is not (in its raw form) intended for the user’s eyes, but
| is used to control the client (and for the client to request various
| services from the server). A classical example of OOB is to have a
| healthbar in the client that updates whenever the character’s health
| changes. This updating happens also if the player inputs no commands
| to the mud (for example when healing or being affected by a poison).
| Other examples might be to provide information for an automapper or
| to control a completely custom web client.

| Evennia allows you to completely customize what kind of controls
| your game will offer to clients.

The path of OOB communication
-----------------------------

| Evennia’s OOB communication is based around the `Session`_.
| Each Session can set up and manage its own OOB communication. This
| means that in a game using a higher ``MULTISESSION_MODE``, a player
can
| have each character and even each *connection to a character* maintain
| its own OOB configuration. More persistent OOB commands (such as
| monitoring changes in a property) does survive a Server reload but
| *not* a server shutdown or reboot - whenever the Client reconnects it
| is required to re-negotiate the OOB communication.

| Evennia’s OOB management has many parts. First let’s consider sending
| OOB data from the client into the server.

#. *Client->Portal communication*. This is the binary form of the data
    being sent across the wire from the client. Evenna supports three
   such
    communication protocols:

-  `MSDP`_, *Mud Server Data
    Protocol* is a Telnet Protocol that has the advantage of being
    well documented and described.
-  `GMCP`_,
    *General Mud Communication Protocl* is another Telnet Protocol that
    was pushed by the commercial IronRealms muds. It’s very flexible
    but also very poorly documented online with most people seemingly
    using the `Ironrealms`_ example
    or looking at how other muds do it.
-  `JSON`_, *Javascript Object Notation* is a commonly
    used standard for web data serialization. It is used by our
    webclient.

#. *Decoding* is the first thing Evennia’s Portal does when receiving
    what it identifies as an OOB message. Evennia can handle all three
    forms of communication independently. It decodes the data stream,
    parses it and converts it into the general form
   ``"OOBcommandname", (args,), {kwargs})``.
    Here, the ``OOBcommandname`` is the name of the instruction the
    client wants to send to the server.
#. *Sending from Portal to Server* - this is more important to
    consider on the way back (see below). All processing of OOB commands
    happen on the Server side.
#. *OOBHandler* is the central OOB processor of Evennia, available as
    ``evennia.OOB_HANDLER``. It maintains a list of
    OOB commands that your game understands. These are functions in a
   module that
    you can expand on yourself. If the incoming ``OOBcommandname``
   matches
    an available command, this will be executed with the accompanying
    arguments and keyword arguments, otherwise an error message will
    be returned.

| Some OOB command instructions may trigger a return message
immediately,
| but other will not. The instruction may for example tell Evennia to
| “monitor” a given property (like your current location or health stat)
| and only send a returns when it changes. Once a return message is to
| be sent, this is the process:

#. ``msg(oob=("oobcmdname", (args), {kwargs}))`` is the way to send OOB
   messages
    from the server side. Using the ``oob`` keyword will relay the
    command and its arguments as given. Note that this call will
    not go via ``OOBHandler`` (so the command will not be executed
    on the Server side). If you want that, use
   ``OOBHandler.execute_cmd()``.
#. *Normalizing* - The ``msg(oob=...)`` call is parsed and put on the
    general form ``(commandname, (args), {kwargs})``. This may be a
    list of multiple commands after one another.
#. *Sending from Server to Portal* - you must be aware that this
   happens,
    because you can *not* send raw database objects across the wire.
    Therefore you must make sure that if you send any database
    Objects/Typeclass instances across, you first convert them into
    their string representations using something like ``str(myobject)``,
    or send ``obj.key`` instead of the naked ``obj``. Remember, the
   Portal
    does not deal with database objects and the Clients have no use for
    them either. Repeat: So clean the output before sending.
#. Based on which protocols the Client has reported to support, the
   Portal
    chooses a Protocol for converting the OOB command into a
    client-sendable form. Note that if the client has reported that it
    wants both MSDP and GMCP (for example), Evennia will return the
    message using both protocols, and it is up to the client to handle
    it. You can change ``settings.OOB_PROTOCOLS`` to change this
   behavior.

Sending using Direct OOB call
-----------------------------

| In the simplest case, you can send a raw OOB call directly from
| Evennia to the connected Client. This requires no special
| configuration and uses the normal ``msg()`` method together with the
| ``oob`` keyword. Data will only be sent to active
| `Sessions`_, so
| sending an OOB message to an Object makes no sense unless it is
| puppeted by a connected player, for example.

.. code:: python

        obj.msg(oob=oobcmd)
        obj.msg(oob=(oobcmd, (arg1,))
        obj.msg(oob=((oobcmd1, (arg1, arg2), oobcmd2, (arg1, arg2)))

| Here the ``oobcmd`` is an OOB command with arguments. This will
| immediately be sent out to all sessions connected to the object (or
| none, if it is an un-puppeted object). Which ``cmdnames`` and
arguments
| are supported depends on which oob functions have been defined.

If want to send to a specific Session you need to supply its session id:

.. code:: python

       obj.msg(oob=oobcmd, sessid=sessid)

Definition of an OOBcommand
---------------------------

| When Evennia starts the server will look through all modules listed
| in the list ``settings.OOB_PLUGIN_MODULES``. These are read in order,
| with the latter in list overloading the ones coming earlier (such
| as the defaults).

| An OOB command definition module is a Python module with a dictionary
| ``CMD_MAP`` that converts functions of the form
``funcname(session, *args, **kwargs)``
| to oob-command names:

.. code:: python


    def funcname(session, *args, **kwargs):
        # oob functionality here

    CMD_MAP = {"oobname": funcname}

OOBHandler
----------

| The ``OOBHandler`` is for oob commands what the ``CmdHandler`` is for
| normal commands. Its main job is to execute oob commands it
| recognizes. ``OOBHandler`` is usually called automatically when oob
| instructions are detected coming from the Client. But you can also
| call it directly:

.. code:: python

    from evennia import OOB_HANDLER

    sessid = obj.sessid.get()[0]
    OOB_HANDLER.execute_cmd(sessid, "ECHO", "Test")

Methods of OOBHandler
~~~~~~~~~~~~~~~~~~~~~

| ``OOBHandler`` has several useful methods. They are usually imported
| from the oob function.

-  ``execute_cmd`` is used to execute OOB commands manually.
-  ``add/remove_field_monitor`` allows you to specify an object and
    database field to monitor. You also specify which oob function to
    call when that field changes. Evennia will trigger this update
    when the field is saved/updated in the database.
-  ``add/remove_repeater`` is a custom ``TickerHandler`` that calls a
   given
    oob function repeatedly at a given interval.

Default OOB commands
--------------------

| Evennia implements several of the optional MSDP commands as suggested
| in the `MSDP specification`_). All
| these methods operate solely on the object controlled by the current
| Session. See evennia/server/oob\_cmds.py for the default
implementation
| (and an example of an oob command module).

.. _Session: Sessions.html
.. _MSDP: http://tintin.sourceforge.net/msdp/
.. _GMCP: http://www.ironrealms.com/rapture/manual/files/FeatGMCP-txt.html#Transport_Protocol
.. _Ironrealms: http://www.ironrealms.com/gmcp-doc
.. _JSON: http://json.org/
.. _Sessions: https://github.com/evennia/evennia/wiki/Sessions
.. _MSDP specification: http://tintin.sourceforge.net/msdp/
