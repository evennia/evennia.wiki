Running Evennia in Docker
=========================

Evennia now has an `official docker image`_ which makes running an
Evennia-based game in a Docker container easy.

This page describes how to get started.

Benefits
~~~~~~~~

The primary benefit to running an Evennia-based game in a container is
to simplify its deployment into a public production environment. Most
cloud-based hosting providers these days support the ability to run
container-based applications. This makes deploying or updating your game
as simple as building a new container image locally, pushing it to your
Docker Hub account, and then pulling from Docker Hub into your
AWS/Azure/other docker-enabled hosting account. The container eliminates
the need to install Python, set up a virtualenv, or run pip to install
dependencies.

Setup
~~~~~

These steps assume that you have already installed Evennia locally and
used ``evennia --init <gamedir>`` to create a game directory, or have
otherwise cloned a working game directory from elsewhere.

-  Make sure you have installed `Docker`_ for your local O/S.
-  Create a new blank text file in the game directory named
   ``Dockerfile``.
-  Put the following line into the new ``Dockerfile`` and save it.

   ::

       FROM evennia/evennia:latest

-  In your login shell (or PowerShell on Windows), ``cd`` to your game
   directory.
-  Build your game container with the following command, assuming your
   Docker Hub account is “mydhacct” and you’d like to tag your game
   image as “mygame”:

   ::

       docker build -t mydhacct/mygame .

-  Once built, you have a couple of options to run your game. To run the
   container locally for development, we mount the local game directory
   as a volume inside the container as we start it with the command
   line:

   ::

       docker run -it -p 8000-8001:8000-8001 -p 4000:4000 -v ${PWD}:/usr/src/game mydhacct/mygame

-  In a production environment, the container uses a bulit-in named
   volume, so we can omit the ``-v`` option:

   ::

       docker run -it -p 8000-8001:8000-8001 -p 4000:4000 mydhacct/mygame

   Once the game container is up and running, it should be accessible at
   the normal URL: http://localhost:8000/

How it Works
~~~~~~~~~~~~

The ``evennia/evennia`` docker image holds the evennia library and all
of its dependencies. It also has an ``ONBUILD`` directive which is
triggered during builds of images derived from it. This ``ONBUILD``
directive handles setting up a volume and copying your game directory
code into the proper location within the container.

In most cases, the Dockerfile for an Evennia-based game will only need
the ``FROM evennia/evennia:latest`` directive, and optionally a
``MAINTAINER`` directive if you plan to publish your image on Docker Hub
and would like to provide contact info.

For more information on Dockerfile directives, see the `Dockerfile
Reference`_.

For more information on volumes and Docker containers, see the Docker
site’s `Manage data in containers`_ page.

What if I Don’t Want “LATEST”?
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

| We have configured our automatic image builds to build and tag an
  image for any commit with github tags starting with “v”.
| However, due to the cycle time between releases in the Evennia
  project, individual developers may not want to use either one of the
  tagged images or the image tagged **LATEST**.

If this is the case, it is possible to create your a custom evennia base
docker image based on any arbitrary commit, as long as that commit is
from some time after the Dockerfile was added to the repository. The
steps for this would be:

#. Use git tools to checkout the commit that you want to base your image
   upon. (In the example below, we’re checking out commit a8oc3d5b.)

   ::

       git checkout -b my-stable-branch a8oc3d5b 

#. Change your working directory to the ``evennia`` directory containing
   the Dockerfile.
#. Use the ``docker build`` command to build the image based off of the
   currently checked out commit. The example below assumes your docker
   account is **mydhacct**.

   ::

       docker build -t mydhacct/evennia .

#. Now you have a base evennia docker image built off of a specific
   commit. To use this image to build your game, you would modify
   **FROM** directive in the **Dockerfile** for your game directory to
   be:

   ::

       FROM mydhacct/evennia:latest

   Note: From this point, you can also use the ``docker tag`` command to
   set a specific tag on your image and/or upload it into Docker Hub
   under your account.

#. At this point, build your game using the same ``docker build``
   command as usual. Change your working directory to be your game
   directory and run

   ::

       docker build -t mydhacct/mygame .

Additional Creature Comforts
~~~~~~~~~~~~~~~~~~~~~~~~~~~~

The Docker ecosystem includes a tool called ``docker-compose``, which
can orchestrate complex multi-container applications, or in our case,
store the default port and terminal parameters that we want specified
every time we run our container. A sample ``docker-compose.yml`` file to
run a containerized Evennia game in development might look like this:

::

    version: '2'

    services:
      evennia:
        image: mydhacct/mygame
        stdin_open: true
        tty: true
        ports:
          - "8000-8001:8000-8001"
          - "4000:4000"
        volumes: 
          - .:/usr/src/game

With this file in the game directory next to the ``Dockerfile``,
starting the container is as simple as

::

    docker-compose up

For more information about ``docker-compose``, see `Getting Started with
docker-compose`_.

.. _official docker image: https://hub.docker.com/r/evennia/evennia/
.. _Docker: http://docker.com
.. _Dockerfile Reference: https://docs.docker.com/engine/reference/builder/
.. _Manage data in containers: https://docs.docker.com/engine/tutorials/dockervolumes/
.. _Getting Started with docker-compose: https://docs.docker.com/compose/gettingstarted/
