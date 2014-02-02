| Version control software allows you to track the changes you make to
your code, as well as being able to
| easily backtrack these changes, share your development efforts and
more. Even if you are not contributing to Evennia itself, and only wish
to developing your own MU\* using Evennia, having a version control
system in place is a good idea and a standard practice. If you want more
info, start with the Wikipedia article about it `here`_. Note that this
page deals with commands for Linux operating systems, and the steps
below may vary for other systems, however where possible links will be
provided for alternative instructions.

    For clarification, most of what is presented below has been
    referenced from the Official Github Help documents, which can be
    located
    `here <https://help.github.com/articles/set-up-git#platform-all>`__.
    The following instructions have been condensed and reformatted from
    these documents, and relate directly to working with Evennia.

**Quick Navigation**

-  `Setting up Git`_
-  `Install Git (Linux)`_
-  `Install Git (other platforms)`_
-  `Define User/E-mail Settings for Git (Linux)`_
-  `Forking from Evennia`_
-  `Fork the evennia/master repository`_
-  `Clone your fork`_
-  `Configure remotes`_
-  `Example Workflow`_
-  `Branching`_
-  `Tracking Files`_
-  `Commiting your Code`_
-  `Sharing your Code Publicly`_
-  `Sharing your Code Privately`_

Setting up Git
==============

If you haven’t already, you will need to install Git on your platform.
You can find expanded instructions for installation
`here <http://git-scm.com/book/en/Getting-Started-Installing-Git>`__.

Step 1: Install Git (Linux)
~~~~~~~~~~~~~~~~~~~~~~~~~~~

| **Fedora Linux**
| ``yum install git-core``

| **Debian Linux** *(Ubuntu, Linux Mint, etc.)*
| ``apt-get install git``

Step 1a: Install Git (other platforms)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Mac and Windows platforms use other methods for installation. For
Windows, it is best recommended to use `Git for Windows`_. Mac platforms
offer two methods for installation, one via MacPorts, which you can find
out about
`here <http://git-scm.com/book/en/Getting-Started-Installing-Git#Installing-on-Mac>`__,
or you can use the `Git OSX Installer`_.

Step 2: Define User/E-mail Settings for Git (Linux)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

To avoid a common issue later, you will need to set a couple settings;
first you will need to tell Git your username, followed by your e-mail
address, so that when you commit code later you will be properly
attributed to your commits.

| **Set the default name for git to use when you commit**
| ``git config --global user.name "Your Name Here"``

| **Set the default email for git to use when you commit**
| ``git config --global user.email "your_email@example.com"``

Forking from Evennia
====================

*You can skip this section if you don’t intend to submit changes to
Evennia’s codebase, though if you change your mind later you will need
to refer back to these instructions.*

Step 1: Fork the evennia/master repository
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

    Before proceeding with the following step, make sure you have
    registered and created an account on **Github.com**. This is
    necessary to create a fork of Evennia’s master repository, and to
    push your commits to your fork, which will be required if you intend
    to submit pull requests for merging your code into the master
    repository.

The first step after you’ve set up git on the machine you’ll be coding
from is to fork from the main Evennia repository. A fork is a clone of
the master repository that you can make your own commits and changes to,
and from this fork you will be able to submit pull requests to Evennia’s
master repository for merging. At the top of `this page`_, click the
“Fork” button, as it appears below.

|image0|

Step 2: Clone your fork
~~~~~~~~~~~~~~~~~~~~~~~

Now that you’ve made your fork, you’re ready to clone it to your local
machine. From terminal, browse to the folder you wish to save your work
to, such as **build/** in your home directory. From this directory we
will run the command that clones your fork to your local machine. It is
not necessary to make a new folder for the clone, as one will be created
for you using the name of the repository when you execute the clone
command.

``git clone https://github.com/yourusername/evennia.git``

Step 3: Configure remotes
~~~~~~~~~~~~~~~~~~~~~~~~~

    A remote is a repository stored on another computer, in this case on
    GitHub’s server. It is standard practice (and also the default when
    you clone a repository) to give the name ``origin`` to the remote
    that points to your main offsite repository (for example, your
    GitHub repository). Git supports multiple remotes. This is commonly
    used when forking a repository.

When a repository is cloned, it has a default remote called ``origin``
that points to your fork on GitHub, not the original repository it was
forked from. To keep track of the original repository, you need to add
another remote named ``upstream``.

| **Change the active directory in the prompt to the newly cloned
“evennia” directory**
| ``cd evennia``

| **Assign the original repository to a remote called “upstream”**
| ``git remote add upstream https://github.com/evennia/evennia.git``

| **Pull in changes not present in your local repository, without
modifying your files**
| ``git fetch upstream``

Example Workflow
================

    If you skipped the last section on forking, you need to do a few
    additional steps here to set up your local repository before you can
    start writing code.

    We will assume here that you are downloading Evennia for the first
    time. Now we will want to set up a simple environment for you to
    begin coding your game. If you don’t have a work folder, such as
    **build/**, create one and open it in terminal, then run the
    following command:
    ``git clone https://github.com/evennia/evennia.git`` A new folder
    called evennia will appear and inside it you will find the entire
    Evennia source repository, including all its commit history - it’s
    essentially a full copy of the source available on Github.

    We’ll let Evennia’s master branch be our “clean” Evennia install -
    it’s a good debugging tool to tell you if a bug you find is due to
    your changes or also visible in the core server. We’ll develop our
    game in another branch instead: ``git checkout -b mygame`` This will
    create the new branch mygame on your machine’s local repo. You may
    choose to skip branching and instead clone another copy of Evennia
    into another folder; it’s up to you. Now you now code away, adding
    and editing things to your heart’s content to make your dream game.
    You may skip the **Branching** section below.

Branching
~~~~~~~~~

The last step pulled changes from the main repository to our local
repository. Anytime you wish to do this, simply run
``git fetch upstream``. This will make sure that you are up-to-date with
the main codebase. The best method to begin coding from here is to
create a new branch in your local repo. To do this, use the command
``git checkout -b mygame``. You’re now ready to hack away at Evennia and
build your own game.

Tracking files
~~~~~~~~~~~~~~

Now, maybe you’d like to define new commands, economic systems, create
batchfiles or what have you. If you do create any new files, you must
tell Git to track them by using the add command: ``git add``. You can
check the current status of version control with ``git status``.

Commiting your Code
~~~~~~~~~~~~~~~~~~~

| It’s usually a good idea to commit your changes often - it’s fast and
local only - and you will never commit anything online at this point
*(we will cover this later)*. This gives you a “saved” snapshot of your
work that you can get back to at any time. ``git commit`` will open a
text editor where you can add a message detailing the changes you’ve
made. These are the messages that you will see in the Evennia update/log
list. If you don’t want to use the editor you can set the message in the
command with the -m flag:
| ``git commit -m "This should fix the bug Sarah talked about."``
| If you did changes that you wish to reverse, you can easily get rid of
everything since your latest commit: ``git revert --all`` Instead of
``--all`` you can also choose to revert individual files.

You can view the full log of committed changes with ``git log`` See the
Git manuals for learning more about useful day-to-day commands, and
special situations such as dealing with text collisions etc.
`here <http://git-scm.com/documentation>`__.

Sharing your Code Publicly
==========================

The most common case of this is when you have fixed an Evennia bug and
want to make the fix available to the Evennia maintainers. But you can
also share your work with other people on your game-development team if
you aren’t worried about the changes being publicly visible.

Let’s follow an example of debugging Evennia. If you haven’t already, go
online and create an fork of Evennia as described in the forking section
above. Pull this forked repo to your local machine:

::

    git clone https://github.com/yourusername/evennia.git

You will now have a new folder evennia. Let’s assume we want to use this
to push bug fixes to Evennia. It works like any other Git repository
except you also have push-rights to your online clone from it. When
working, you’d first update it to the latest upstream Evennia version,
then create a new branch for your fix:

::

    cd evennia
    git pull
    git fetch upstream
    git checkout -b myfixes

Now you fix things in the myfixes branch. You can switch back to the
clean master branch with ``git checkout master``. Commit your changes as
described above. Make sure to make clear and descriptive commit messages
so it’s easy to see what you intended. You can do any number of commits
as you work. Once you are at a stage where you want to show what you did
to the world, you push all the so-far committed changes to your online
clone, in a new remote branch:

::

    git push -u myfixes

*(You’d next need to tell Evennia devs that they should merge your
brilliant changes into Evennia proper. Create a pull request
`here <https://github.com/evennia/evennia/pulls>`__, and follow the
instructions from there, being sure to select merging your myfixes
branch to Evennia’s master branch.)*

Apart from supporting Evennia itself you can have any number of remote
and local branches for different purposes, such as sharing game code or
collaborating on solutions. Just pull stuff from whichever relevant
local branch you have (like mygame) and push to a suitably named online
remote branch so people can get to it.

Sharing your Code Privately
===========================

Creating a publicly visible online clone might not be what you want for
all parts of your development process - you may prefer a more private
venue when sharing your revolutionary work with your team.

An online hosting provider offering private repositories is probably
your best bet. For example, if all your contributors are registered on
`BitBucket`_, that service offers free “private” repositories that you
could use for this.

.. _here: http://en.wikipedia.org/wiki/Version_control
.. _Setting up Git: Version-Control#wiki-setting-up-git
.. _Install Git (Linux): Version-Control#wiki-step-1-install-git-linux
.. _Install Git (other platforms): Version-Control#wiki-step-1a-install-git-other-platforms
.. _Define User/E-mail Settings for Git (Linux): Version-Control#wiki-step-2-define-usere-mail-settings-for-git-linux
.. _Forking from Evennia: Version-Control#wiki-forking-from-evennia
.. _Fork the evennia/master repository: Version-Control#wiki-step-1-fork-the-evenniamaster-repository
.. _Clone your fork: Version-Control#wiki-step-2-clone-your-fork
.. _Configure remotes: Version-Control#wiki-step-3-configure-remotes
.. _Example Workflow: Version-Control#wiki-example-workflow
.. _Branching: Version-Control#wiki-branching
.. _Tracking Files: Version-Control#wiki-tracking-files
.. _Commiting your Code: Version-Control#wiki-commiting-your-code
.. _Sharing your Code Publicly: Version-Control#wiki-sharing-your-code-publicly
.. _Sharing your Code Privately: Version-Control#wiki-sharing-your-code-privately
.. _Git for Windows: http://msysgit.github.io/
.. _Git OSX Installer: http://code.google.com/p/git-osx-installer
.. _this page: https://github.com/evennia/evennia
.. _BitBucket: https://bitbucket.org/

.. |image0| image:: https://github-images.s3.amazonaws.com/help/bootcamp/Bootcamp-Fork.png
