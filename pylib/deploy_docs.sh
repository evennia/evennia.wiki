#! /bin/bash

# start in pylib dir
echo "Starting deployment ..."

git checkout master
git pull

python create_index.py
python update_default_cmds.py
python api2md.py

git commit -a -m "Rebuild all auto-generated documentation"
git push

git checkout sphinx 
git merge master 

echo ""
echo "Check for conflicts above."
echo " Updating rest-docs. If having added new files, edit"
echo " update_rest_docs.py to include new pages."
echo "Edit sphinx/conf.py to update version number and year"
echo " ... continuing in 10 seconds ..."
sleep 10

python update_rest_docs.py

git commit -a -m "Update REST documentation"
git push
git checkout master 

echo "Finished. Back on master branch."

