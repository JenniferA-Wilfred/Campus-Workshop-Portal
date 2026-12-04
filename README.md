# Campus Workshop Portal — Practical 1

A Django practical project with a premium dark editorial style inspired by the visual mood of Royal Enfield's website (not a copy).

## Windows setup (recommended Python 3.13)
Open this folder in VS Code and run in PowerShell:

```powershell
py -3.13 -m venv venv
venv\Scripts\activate
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

Visit http://127.0.0.1:8000/. Do **not** run `python -m venv venv` again after the environment is already created and activated. If venv creation failed, delete the `venv` folder and retry with `py -3.13 -m venv venv`. If your PC does not have Python 3.13, use an installed version listed by `py -0p`.

## Included
- Home page, workshop listing, detail page, add/edit/delete CRUD
- Signup/login/logout/profile photo upload
- Workshop proposal submission
- Validation for future date, start/end order, positive seat count, required fields, image extensions and 2 MB image limit
- Pagination: 5 workshops per page, page links, previous/next, invalid page fallback
- Owner/staff authorization for workshop edits and deletes
- Initial database migration included (so `migrate` creates portal tables)
- SQLite local development; PostgreSQL environment support, WhiteNoise and Render deployment blueprint

## Git workflow
```powershell
git init
git add .
git commit -m "Set up workshop portal project"
```
Create a GitHub repository, then add your own remote URL and push. Make further commits for the features as you implement/test them.

## Deployment
Use the included `render.yaml` as a starting blueprint. Set DEBUG=False, a secret key, allowed host, database URL, and persistent media storage in the hosting provider. Verify provider settings and pricing before deployment.
<<<<<<< HEAD

## Login and registration
- The login page uses Django authentication (username + password). It is not a hard-coded sample password.
- New users use the **Sign up** link under the login form, create a username, email and password, and are logged in after registration.
- Login is server-side through Django; the reference Watch project's localStorage-only mock login was not copied.
=======
>>>>>>> c55384f15acb11d39e02582904df0681bf142b05
