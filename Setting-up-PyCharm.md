# Directions for setting up PyCharm with Evennia on Windows

1. Install Evennia on your local machine IAW [[Getting Started]].

## Attaching Evennia to PyCharm debugger
1. Open your project in PyCharm. (This assumes your project is already configured in PyCharm.)
1. Run > Attach to Process > evennia_runner process.

> NOTE: Whenever you reload Evennia, or restart it, you will have to detach then reattach the process.

## Setting up the project interpreter
1. Go to File > Settings... > Project: \<mygame\> > Project Interpreter
1. Click the Gear symbol > Add local, then click the plus in the box that opens.
1. Navigate to your pyenv/scripts directory, and select Python.exe.

Enjoy seeing all your imports checked properly, setting breakpoints, and live variable watching!