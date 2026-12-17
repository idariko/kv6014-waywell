Waywell project for KV6014, Global Health Challenge, Route B.

Test admin login is "admin@postgr.es" (not a real email address), "c0rr3ct_HORSE_b@tt3ry_$T4PLE".

# Installation/usage instructions:
- PostgreSQL v18+ and Python v3.15+ are required to run this software.
- Ensure all dependencies in requirements.txt are installed in a virtual environment.
- Ensure that there exists a database called "waywell" in your PostgreSQL instance. settings.env (located in the outermost folder) can be modified if needed or preferred.
- To start up the test server, use the console to navigate to the folder containing manage.py, and run the command `python manage.py runserver`.

## NOTES ON DATABASE
- If the database is unpopulated (i.e. if searching for Sri Lanka returns no results), you can either create a superuser via `python manage.py createsuperuser` or use the test admin login to login to the admin site ("/admin") and populate the database yourself.
  - If models don't show on the admin site, that may mean a database migration is needed. In that case, run `python manage.py migrate`. The necessary migration files already exist.
  - Once the database can be edited, add the following entries to Countries (country name, alt name) in this exact order: (Vietnam, ), (Sri Lanka, Ceylon), (Malaysia, ), (Japan, ).
- Alt name for Country is a nullable field (can be left blank).

# Missing/demo-only features:
- Trips are not saved to accounts.
- Calendar and checklist info is not saved to accounts. Checklists cannot be exported and calendar doesn't send reminders.
- You can't change email.
- You can't sign in with Google or use 2-factor authentication.
- Email verification doesn't send anything and accepts any input.
- Notification bell doesn't do anything.
- Households (way of linking users and non-users to trips) does not exist.
- Language settings and 100% unique text per page do not exist.
- Live feeds aren't present.
