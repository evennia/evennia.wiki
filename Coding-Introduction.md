[](Some brief points to think about when starting to use the system.)

Evennia allows for a lot of freedom when designing your game - but to
code efficiently you still need to adopt some best practices as well
as find a good place to start to learn. 

Here are some pointers to get you going. 

### Code in your game folder, not in the evennia/ repository

As part of the Evennia setup you will create a game folder to host
your game code. This is your home. You should *never* need to modify
anything in the `evennia` library (anything you download from us,
really). You import useful functionality from here and if you see code
you like, copy&paste it out into your game folder and edit it there.

If you find that Evennia doesn't support some functionality you need,
make a [Feature Request][feature-request] about it. Same goes for
[bugs][bug]. If you add features or fix bugs yourself, please consider
[Contributing](contributing) your changes upstream!

### Use a python syntax checker

Evennia works by importing your own modules and running them as part
of the server. Whereas Evennia should just gracefully tell you what
errors it finds, it can nevertheless be a good idea for you to check
your code for simple syntax errors *before* you load it into the
running server.  There are many python syntax checkers out there. A
fast and easy one is
[pyflakes](https://pypi.python.org/pypi/pyflakes), a more verbose one
is [pylint](http://www.pylint.org/). You can also check so that your
code looks up to snuff using
[pep8](https://pypi.python.org/pypi/pep8). Even with a syntax checker
you will not be able to catch every possible problem - some bugs or
problems will only appear when you actually run the code. But using
such a checker can be a good start to weed out the simple problems.

### Explore the `evennia` root package with ipython

Evennia makes much of its programming tools available already
from the top-level evennia library. This is referred to as 
the [Evennia API](evennia-API). 

A good way to explore this is to use [IPython](http://ipython.org/), a
more flexible version of the default Python shell. Inside your 
virtual environment you can install ipython simply by

    pip install ipython

With ipython installed doing `evennia shell` from your game folder
should give you the ipython shell automatically. Inside Ipython you
then do

    import evennia

Followed by 

    evennia.<TAB>

That is, write `evennia.` and press the TAB key. You will get a list
of all the contents of the Evennia API. 

    evennia.DefaultObject?

will for example give you the help info about the `DefaultObject`. Use
`??` to see its source code. This way you can quickly get a feel for
Evennia.

You can complement your exploration by peeking at the sections of the
much more detailed  [Developer Central](Developer Central). The
[Tutorials](Tutorials) section also contains a growing collection of
system- or implementation-specific help. 

### Plan before you code

Before you start coding away at your dream game, take a look at our
[Game Planning](Game Planning) page. It might hopefully help you avoid
some common pitfalls and time sinks. 

### Docs are here to help you

Some people find reading documentation extremely dull and shun it out
of principle. That's your call, but reading docs really *does* help
you, promise! Evennia's documentation is pretty thorough and knowing
what is possible can often give you a lot of new cool game ideas. That
said, if you can't find the answer in the docs, don't be shy to ask
questions! The [discussion group](https://sites.google.com/site/evenniaserver/discussions) and
the [irc chat](http://webchat.freenode.net/?channels=evennia) are also
there for you.

### The most important point

And finally, of course, have fun! 

[feature-request]: (https://github.com/evennia/evennia/issues/new?title=Feature+Request%3a+%3Cdescriptive+title+here%3E&body=%23%23%23%23+Description+of+the+suggested+feature+and+how+it+is+supposed+to+work+for+the+admin%2fend+user%3a%0D%0A%0D%0A%0D%0A%23%23%23%23+A+list+of+arguments+for+why+you+think+this+new+feature+should+be+included+in+Evennia%3a%0D%0A%0D%0A1.%0D%0A2.%0D%0A%0D%0A%23%23%23%23+Extra+information%2c+such+as+requirements+or+ideas+on+implementation%3a%0D%0A%0D%0A
[bug]: https://github.com/evennia/evennia/issues/new?title=Bug%3a+%3Cdescriptive+title+here%3E&body=%23%23%23%23+Steps+to+reproduce+the+issue%3a%0D%0A%0D%0A1.+%0D%0A2.+%0D%0A3.+%0D%0A%0D%0A%23%23%23%23+What+I+expect+to+see+and+what+I+actually+see+%28tracebacks%2c+error+messages+etc%29%3a%0D%0A%0D%0A%0D%0A%0D%0A%23%23%23%23+Extra+information%2c+such+as+Evennia+revision%2frepo%2fbranch%2c+operating+system+and+ideas+for+how+to+solve%3a%0D%0A%0D%0A
