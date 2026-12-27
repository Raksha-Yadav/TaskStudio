git rm --cached db.sqlite3 project_portal.zip
Add-Content .gitignore "`ndb.sqlite3`nproject_portal.zip"
git add .gitignore
git commit -m "Remove db.sqlite3 and project_portal.zip from tracking"
git push
