Challenge 8, Route B.
When contributing, please create a separate branch from main, then pull request when finished. DO NOT directly push to main.
This is just to avoid confusion when/if multiple people attempt to make conflicting changes.

Test admin login is "admin@postgr.es", "c0rr3ct_HORSE_b@tt3ry_$T4PLE" (not a real email address). Database name is "waywell" instead of "postgres".

When running this, make sure all dependencies are installed (read requirements.txt). To open the site, navigate to the root waywellsite folder in the console (`cd waywellsite`) and then run the command: `python manage.py runserver`. If you experience any problems with the database, make sure there exists one called waywell in your PostgreSQL instance. The default postgres maintenance database is no longer used.

Missing/demo features:
- Trips are not saved to accounts
- Calendar and checklist info is not saved to accounts
- You can't change email.
- Households/ways of linking user and non-users to trips do not exist
- Language settings and 100% unique text per page do not exist
