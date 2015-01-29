OOB
===

*This page describes out-of-band communication. It is not complete yet.*

*Out-of-band communication* (OOB) is data being sent to and fro the
player’s client and the server on the protocol level, often due to the
request of the player’s client software rather than any sort of active
input by the player.

Evennia currently supports OOB communication with the following MU\*
clients:

-  Telnet clients supporting the `MSDP`_ telnet extension protocol.
-  Evennia’s own websocket-based webclient (using JSON objects).

In both cases the client will need to be configured or, in the case of
the web client, modified to handle the OOB communication you want for
your game.

OOB can be used for many different things. A classic example is the
client being informed by the server that a health value has dropped and
can thus make sure to update a graphical health bar. The server can also
send different texts via different OOB calls to allow the client to
display things in different windows. The server could also tell the
client to play music or display an image. Conversely the client could
also request special information from the server via some other means
than entering a game command (like when pressing a button). With OOB the
game experience can be expanded considerably beyond the normal text
terminal input.

There are two main types of OOB calls:

#. Data sent directly by Evennia to the client, without any earlier
   request. This could be data to a custom client or custom formatting
   information (like “send this data to the client window with the given
   ID”). This is the simplest case; you trigger an OOB message from the
   server and the client must understand it and handle it correctly.
#. Data requested by the client. This could for example be data that
   should go into a window that the client just opened up. For this to
   work the client must be able to send OOB commands to Evennia. Evennia
   must be informed how it should identify and respond to such commands.
   Note that this type of OOB call need not get a response immediately.
   Such a call might for example instruct Evennia to “watch” changes in
   some particular game property (like a ``health`` Attribute) and only
   report when it changes. Whenever Evennia returns, it will usually do
   so via OOB messaging (but it could theoretically trigger any sort of
   message).

Data sent between client and server are referred to as *OOB commands*.
Both the server and client can initiate OOB commands and both can
execute them. When it comes to client-side execution this depends on the
client. In the case of server-side execution, the OOB command is a
normal python function with a name Evennia recognizes.

Server-side OOB
---------------

We will start by discussing how to configure Evennia to use OOB
communication. For this section we will assume the client is aware of
OOB and can handle such calls appropriately. As far as the Server is
concerned it doesn’t matter what client the OOB data is going to - it
all looks the same on the Server side and it is up to the respective
`Portal Protocol`_ to correctly translate the data to something the
client will understand (like MSDP or JSON).

Direct OOB call
~~~~~~~~~~~~~~~

In the simplest case, you can send a raw OOB call directly from Evennia.
This requires no special configuration and uses the normal ``msg()``
method together with the ``oob`` keyword. Data will only be sent to
active `Sessions`_, so sending an OOB message to an Object makes no
sense unless it is puppeted by a connected player, for example.

.. code:: python

        obj.msg(oob=oobcmd)
        obj.msg(oob=(oobcmd, (arg1,))
        obj.msg(oob=((oobcmd1, (arg1, arg2), oobcmd2, (arg1, arg2)))

Here the ``cmdname`` is an OOB command with arguments. This will
immediately be sent out to all sessions connected to the object (or
none, if it is an un-puppeted object). Which ``cmdnames`` and arguments
are supported depends on which oob functions have been defined.

*To be continued …*

.. _MSDP: http://tintin.sourceforge.net/msdp/
.. _Portal Protocol: Portal-Sessions-and-Protocols.html
.. _Sessions: https://github.com/evennia/evennia/wiki/Sessions
