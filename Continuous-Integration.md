One of the advantages of Evennia over traditional MUSH development systems is that Evennia is capable of integrating into enterprise level integration environments and source control. Because of this, it can also be the subject of automation for additional convenience, allowing a more streamlined development environment.

## What is Continuous Integration?
[Continuous Integration (CI)](https://www.thoughtworks.com/continuous-integration) is a development practice that requires developers to integrate code into a shared repository several times a day. Each check-in is then verified by an automated build, allowing teams to detect problems early.

For Evennia, continuous integration allows an automated build process to:
* Pull down a latest build from Source Control.
* Run migrations on the backing SQL database.
* Automate additional unique tasks for that project.
* Run unit tests.
* Publish those files to the server directory
* Reload the game.

## Preparation
To prepare a CI environment for your MU*, it will be necessary to set up some prerequisite software for your server.

Among those you will need:
* A Continuous Integration Environment.
  * I recommend [TeamCity](https://www.jetbrains.com/teamcity/) which has an in-depth [Setup Guide](https://confluence.jetbrains.com/display/TCD8/Installing+and+Configuring+the+TeamCity+Server)
* [Source Control](https://github.com/evennia/evennia/wiki/Version%20Control)
  * This could be Git or SVN or any other available SC.

## Linux TeamCity Setup
For this part of the guide, an example setup will be provided for administrators running a TeamCity build integration environment on Linux. 

After meeting the preparation steps for your specific environment, log on to your teamcity interface at http://<your server>:8111/.

Create a new project named "Evennia" and in it construct a new template called continuous-integration.

### A Quick Overview
Templates are fancy objects in TeamCity that allow an administrator to define build steps that are shared between one or more build projects. Assigning a VCS Root (Source Control) is unnecessary at this stage, primarily you'll be worrying about the build steps and your default parameters (both visible on the tabs to the left.)

### Template Setup
In this template, you'll be outlining the steps necessary to build your specific game. (A number of sample scripts are provided under this section below!) Click Build Steps and prepare your general flow. For this example, we will be doing a few basic example steps:
* Transforming the Settings.py file
  * We do this to update ports or other information that make your production environment unique from your development environment.
* Making migrations and migrating the game database.
* Publishing the game files.
* Reloading the server.

For each step we'll being use the "Command Line Runner" (a fancy name for a shell script executor).

* Create a build step with the name: Transform Configuration
* For the script add:    
    ````bash
    \#!/bin/bash
    \# Replaces the game configuration with one 
    \# appropriate for this deployment.
    
    CONFIG="%system.teamcity.build.checkoutDir%/server/conf/settings.py"
    MYCONF="%system.teamcity.build.checkoutDir%/server/conf/my.cnf"
    
    sed -e 's/TELNET_PORTS = [4000]/TELNET_PORTS = [%game.ports%]/g' "$CONFIG" > "$CONFIG".tmp && mv "$CONFIG".tmp "$CONFIG"
    sed -e 's/WEBSERVER_PORTS = [(8000, 5001)]/WEBSERVER_PORTS = [%game.webports%]/g' "$CONFIG" > "$CONFIG".tmp && mv "$CONFIG".tmp "$CONFIG"
    
    \# settings.py MySQL DB configuration
    echo Configuring Game Database...
    echo "" >> "$CONFIG"
    echo "######################################################################" >> "$CONFIG"
    echo "# MySQL Database Configuration" >> "$CONFIG"
    echo "######################################################################" >> "$CONFIG"
    
    echo "DATABASES = {" >> "$CONFIG"
    echo "   'default': {" >> "$CONFIG"
    echo "       'ENGINE': 'django.db.backends.mysql'," >> "$CONFIG"
    echo "       'OPTIONS': {" >> "$CONFIG"
    echo "           'read_default_file': 'server/conf/my.cnf'," >> "$CONFIG"
    echo "       }," >> "$CONFIG"
    echo "   }" >> "$CONFIG"
    echo "}" >> "$CONFIG"
    
    \# Create the My.CNF file.
    echo "[client]" >> "$MYCONF"
    echo "database = %mysql.db%" >> "$MYCONF"
    echo "user = %mysql.user%" >> "$MYCONF"
    echo "password = %mysql.pass%" >> "$MYCONF"
    echo "default-character-set = utf8" >> "$MYCONF"
    ````