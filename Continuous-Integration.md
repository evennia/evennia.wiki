One of the advantages of Evennia over traditional MUSH development systems is that Evennia is capable of integrating into enterprise level integration environments and source control. Because of this, it can also be the subject of automation for additional convenience, allowing a more streamlined development environment.

## What is Continuous Integration?
(Continuous Integration (CI))[https://www.thoughtworks.com/continuous-integration] is a development practice that requires developers to integrate code into a shared repository several times a day. Each check-in is then verified by an automated build, allowing teams to detect problems early.

For Evennia, continuous integration allows an automated build process to:
* Pull down a latest build from Source Control.
* Run migrations on the backing SQL database.
* Automate additional unique tasks for that project.
* Run unit tests.
* Publish those files to the server directory
* Reload the game.

