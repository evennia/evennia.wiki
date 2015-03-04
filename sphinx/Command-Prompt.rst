Command Prompt
==============

| A *prompt* is quite common in MUDs. The prompt display useful details
| about your character that you are likely to want to keep tabs on at
| all times, such as health, magical power etc. It might also show
| things like in-game time, weather and so on. Many modern MUD clients
| (including Evennia’s own webclient) allows for identifying the prompt
| and have it appear in a correct location (usually just above the input
| line). Usually it will remain like that until it is explicitly
| updated.

Sending a prompt
----------------

| A prompt is sent using the ``prompt`` keyword to the ``msg()`` method
on
| objects. The prompt will be sent without any line breaks.

.. code:: python

        self.msg(prompt="HP: 5, MP: 2, SP: 8")

| You can combine the sending of normal text with the sending (updating
| of the prompt):

.. code:: python

        self.msg("This is a text", prompt="This is a prompt")

| You can update the prompt on demand, this is normally done using
| `OOB`_-tracking of the relevant Attributes (like the character’s
| health). You could also make sure that attacking commands update the
| prompt when they cause a change in health, for example.

| Here is a simple example of the prompt sent/updated from a command
| class:

.. code:: python

        from evenia import Command

        class CmdDiagnose(Command):
            """
            see how hurt your are

            Usage: 
              diagnose [target]

            This will give an estimate of the target's health. Also
            the target's prompt will be updated. 
            """ 
            key = "diagnose"
            
            def func(self):
                if not self.args:
                    target = self.caller
                else:
                    target = self.search(self.args)
                    if not target:
                        return
                # try to get health, mana and stamina
                hp = target.db.hp
                mp = target.db.mp
                sp = target.db.sp

                if None in (hp, mp, sp):
                    # Attributes not defined          
                    self.caller.msg("Not a valid target!")
                    return 
                 
                text = "You diagnose %s as having " \
                       "%i health, %i mana and %i stamina." \
                       % (hp, mp, sp)
                prompt = "%i HP, %i MP, %i SP" % (hp, mp, sp)
                self.caller.msg(text, prompt=prompt)

.. _OOB: OOB.html
