[](Some brief points to think about when starting to use the system.)
Evennia allows for a lot of freedom when designing your game - but to code efficiently you still need to adopt some best practices as well as find a good place to start to learn. 

Here are some pointers to get you going. 

### Code in `game/gamesrc`, not in `src/`

You will create and code your game by adding Python modules in `game/gamesrc/` (see the [Directory Overview](directory overview)). This is your home. You should *never* need to modify anything under `src/` (anything you download from us, really). Treat `src/` as a kind of library. You import useful functionality from here. If you see code you like, copy&paste it out into `game/gamesrc` and edit it there.

If you find that `src/` *doesn't* support some functionality you need, make a [Feature Request](https://github.com/evennia/evennia/issues) about it. Same goes for [bugs](https://github.com/evennia/evennia/issues). If you add features or fix bugs yourself, please consider [Contributing](contributing) your changes upstream!

### Use a python syntax checker

Evennia works by importing your own modules and running them as part of the server. Whereas Evennia should just gracefully tell you what errors it finds, it can nevertheless be a good idea for you to check your code for simple syntax errors *before* you load it into the running server.
There are many python syntax checkers out there. A fast and easy one is [pyflakes](https://pypi.python.org/pypi/pyflakes), a more verbose one is [pylint](http://www.pylint.org/). You can also check so that your code looks up to snuff using [pep8](https://pypi.python.org/pypi/pep8). Even with a syntax checker you will not be able to catch every possible problem - some bugs or problems will only appear when you actually run the code. But using such a checker can be a good start to weed out the simple problems.

### Learn with `ev`

Learn the [ev interface](ev-API). This is a great way to explore what Evennia has to offer. For example, start an interactive python shell, import `ev` and just look around. We *highly* recommend you install [IPython](http://ipython.org/). With that you can just import `ev` and then do `ev.<TAB>` to view and list all that's available.  

You can complement your exploration by peeking at the sections of the much more detailed  [Developer Central](Developer Central). The [Tutorials](Tutorials) section also contains a growing collection of system- or implementation-specific help. 

### Plan before you code

Before you start coding away at your dream game, take a look at our [Game Planning](Game Planning) page. It might hopefully help you avoid some common pitfalls and time sinks. 

### Docs are here to help you

Some people find reading documentation extremely dull and shun it out of principle. That's your call, but reading docs really *does* help you, promise! Evennia's documentation is pretty thorough and knowing what is possible can often give you a lot of new cool game ideas. That said, if you can't find the answer in the docs, don't be shy to ask questions! The [discussion group](https://sites.google.com/site/evenniaserver/discussions) and the [irc chat](http://webchat.freenode.net/?channels=evennia) are there for you.

### The most important point

And finally, of course, have fun! 
