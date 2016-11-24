# WORK IN PROGRESS - DO NOT USE
So you would like to build a MUD with little to no programming experience.

[Make this into one paragraph.]
For any person approaching the task of designing and building a MUD, Evennia is a versatile system from which to start your endeavour. Evennia is a bare-bones Python codebase providing a solid foundation for all the boring difficult parts of database, networking, and behind-the-scenes administration allowing you to focus on what makes your game special. For a simple game, stock Evennia may already provide everything required - you can build and describe rooms and basic objects, have chat channels, do emotes and other things suitable for a social or free-form MU*. However, a game often involves more and with a little programming experience Evennia proves to be highly extendable to match any style of text based game. Whilst Evennia’s source code is extensively documented and the online manual provides lots of examples and tutorials, what if you have no programming experience at all? While Python is considered a very easy programming language to get into, you do have a learning curve to climb if you are new to programming. This page seeks to provide you with a learning framework which will take you from no knowledge at all to having an intermediate understanding of both Python and the Evennia codebase with the help of the online guide [Learn Python the Hard Way](https://learnpythonthehardway.org/book/) (LPTHW) by Zed Shaw.

Despite its name, LPTHW is not hard at all but instead teaches Python through a series of 52 controlled exercises designed to develop basic skills that will build off each other ultimately leading to an understanding of more complex topics. Whilst the starting exercises might appear very basic in the beginning the tasks quickly build up until you have created your very own rudimentary online text based game, although lacking such complications as database, complex network and administration considerations. It is in these more complicated considerations that Evennia steps in. With the knowledge and understandings you will have gained, this page will bridge the gap between what you have learned and the layout of the Evennia codebase to get you creating your dream game as quickly as possible while letting Evennia do all the heavy lifting. The below link will take you to the LPTHW table of contents. Start from the Preface and work your way down the list. Take your time and work through each exercise. Exercise 23 will invite you to read some code, at which point I invite you to return to this page to explore some of Evennia inner workings.

#### [Learn Python the Hard Way](https://learnpythonthehardway.org/book/)

## Exercise 23
If you haven't already, you should now have the knowledge necessary to install Evennia. Head over to the [Getting Started](https://github.com/evennia/evennia/wiki/Getting-Started) page for install instructions.

Assuming you have completed exercises 1-22, you are beginning to learn how information is presented to the user, how a response is obtained, how that input is processed in some way by our code and a response returned. This basic interactivity loop serves as the fundamental foundation of all games. At its simplest, a text based game is just a long series of `print` `raw_input()` `print` loops and at its simplest Evennia is an engine for producing such loops, with one difference: So far your code has presented the user with a question with predicatble answers knowing how its response is to be processed.
```
You see a Goblin.
Do you wish to attack the Goblin:
> Yes / No
```
Instead, in a text based game the user provides a message which also instructs the engine how the message should be processed out of the many different options.
```
You see a Goblin.
> Attack the Goblin.
```
This is achieved with in-game commands, and while you will learn exactly how code interprets which commands to use as you progress through the exercises, the code we will look at today will merely be the commands themselves. In particular we will be looking at some of the commands available on the connection screen which presents perhaps the truest example of the `print` `raw_input()` `print` loop. When you first connect to the Evennia Client, it automatically triggers the Connection Screens [`look` command](https://github.com/evennia/evennia/blob/master/evennia/commands/default/unloggedin.py#L364) giving us the first `print` of our loop. Let's review the look command now, have a try at reading it yourself before reading the explanations below:
```Python
# 1.
class CmdUnconnectedLook(COMMAND_DEFAULT_CLASS):
# 2.
    """
    look when in unlogged-in state

    Usage:
      look

    This is an unconnected version of the look command for simplicity.

    This is called by the server and kicks everything in gear.
    All it does is display the connect screen.
    """
# 3.
    key = CMD_LOGINSTART
    aliases = ["look", "l"]
    locks = "cmd:all()"

# 4.
    def func(self):
        "Show the connect screen."
        connection_screen = utils.random_string_from_module(CONNECTION_SCREEN_MODULE)
        if not connection_screen:
            connection_screen = "No connection screen found. Please contact an admin."
        self.caller.msg(connection_screen)
```

1. Each Command in Evennia is separated into a class. You'll learn about those later but for now you can think of them as a container for our code to keep things neat and tidy.
2. The next part is called the DocString. This is an explanation of what the code does. Code can become very complicated so good documentation is key. Evennia has extensive documentation so even if you don't know how to read code you will at least know what it does. In Evennia we also use this in-game as part of the help menu.
3. Here we have the primary and alternative triggers. The main key means this command is triggered when first connecting. Otherwise, if a message starts with "look" or "l" it will also trigger this command.
4. You have already dealt with functions before. The next part of the code is the function executed when the command is triggered, just like how your functions were executed when you provided a response. In this case it collects the connection screen from it's expected location in the game files, you have already dipped your toes into importing and retrieving information from other files, this is just like that using a custom function. The connection screen is then passed back to the user (often referred to as the caller) through the equivalent of the `print` option. If we can't get the connection screen something has gone wrong and we message the user that they should bring it to someones attention. The code for the [Connection Screen](https://github.com/evennia/evennia/blob/master/evennia/game_template/server/conf/connection_screens.py#L3) looks like this:
```Python
"""
Connection screen

Texts in this module will be shown to the user at login-time.

Evennia will look at global string variables (variables defined
at the "outermost" scope of this module and use it as the
connection screen. If there are more than one, Evennia will
randomize which one it displays.

The commands available to the user when the connection screen is shown
are defined in commands.default_cmdsets.UnloggedinCmdSet and the
screen is read and displayed by the unlogged-in "look" command.

"""

from django.conf import settings
from evennia import utils

CONNECTION_SCREEN = \
"""{b=============================================================={n
 Welcome to {g%s{n, version %s!

 If you have an existing account, connect to it by typing:
      {wconnect <username> <password>{n
 If you need to create an account, type (without the <>'s):
      {wcreate <username> <password>{n

 If you have spaces in your username, enclose it in quotes.
 Enter {whelp{n for more info. {wlook{n will re-show this screen.
{b=============================================================={n""" \
 % (settings.SERVERNAME, utils.get_evennia_version())
```
With the exception of a few variable replacements and special colour tags, you'll see that we use just a string to populate our connection page. From that point there are a number of options which we helpfully communicate to the user through the help command. Let's review the [`help` command](https://github.com/evennia/evennia/blob/master/evennia/commands/default/unloggedin.py#L388):
```Python
class CmdUnconnectedHelp(COMMAND_DEFAULT_CLASS):
    """
    get help when in unconnected-in state
    Usage:
      help
    This is an unconnected version of the help command,
    for simplicity. It shows a pane of info.
    """
    key = "help"
    aliases = ["h", "?"]
    locks = "cmd:all()"

    def func(self):
        "Shows help"

        string = \
            """
You are not yet logged into the game. Commands available at this point:
  {wcreate{n - create a new account
  {wconnect{n - connect with an existing account
  {wlook{n - re-show the connection screen
  {whelp{n - show this help
  {wencoding{n - change the text encoding to match your client
  {wscreenreader{n - make the server more suitable for use with screen readers
  {wquit{n - abort the connection
First create an account e.g. with {wcreate Anna c67jHL8p{n
(If you have spaces in your name, use double quotes: {wcreate "Anna the Barbarian" c67jHL8p{n
Next you can connect to the game: {wconnect Anna c67jHL8p{n
You can use the {wlook{n command if you want to see the connect screen again.
"""
        self.caller.msg(string)
```
As you can see, the unloggedin help command is much like the unloggedin look command but instead of collecting a string from elsewhere it contains the string itself. These two are perhaps the simplest examples of commands in Evennia but commands can be as powerful and complicated as necessary with the whole power of Python at their disposal. The other [commands available at the connection screen](https://github.com/evennia/evennia/blob/master/evennia/commands/default/unloggedin.py) are significantly more complicated and whilst with experience and familiarity you will be able to understand these as well, it can be a relief that with Evennia these are already available and largely suitable for many game implementations. I'll return you now to LPTHW with Exercise 24 but as you progress through the lessons feel free to experiment with Evennia, try some tutorials and further familiarise yourself with it's codebase. A good place to start might reading some [in-game commands](https://github.com/evennia/evennia/blob/master/evennia/commands/default/general.py) such as [`Look`](https://github.com/evennia/evennia/blob/master/evennia/commands/default/general.py#L42), [`Inventory`](https://github.com/evennia/evennia/blob/master/evennia/commands/default/general.py#L207), [`Get`](https://github.com/evennia/evennia/blob/master/evennia/commands/default/general.py#L235), and [`Drop`](https://github.com/evennia/evennia/blob/master/evennia/commands/default/general.py#L281).