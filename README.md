# Study on Campus

Study on Campus workflow

## Tools used
1. Linux Ubuntu Machine
2. Python
3. uv
4. podman or docker
5. postgresql
6. redis

## Frameworks used
1. django

## Machine setup
1. We are assuming a Ubuntu Linux Machine.
2. Install python 3.12 or greater
3. Install `uv` by `pip install uv`
4. Install `podman`, you can also install docker if you are comfortable with that


## Project setup

### PostgreSQL setup
1. Get image and start

```podman run -d -p 5432:5432 --name my-postgres -e POSTGRES_PASSWORD=mysecretpassword  docker.io/library/postgres:16.8-bookworm```

2. Login

```psql -U postgres -p 5432 -h localhost```

This uses psql, you can use any client.

3. Create new database

```CREATE DATABASE study_on_campus_dev;```

4. Create a new user

```CREATE USER posgres_dev_user WITH PASSWORD 'posgres_dev_password_123';```

5. Give full access to dev db

```GRANT ALL PRIVILEGES ON DATABASE study_on_campus_dev TO posgres_dev_user;```

6. Discoonect and reconnect to db study_on_campus_dev

```psql -U postgres -d study_on_campus_dev -U postgres -p 5432 -h localhost```

7. Give permissions to public schema

```
GRANT ALL PRIVILEGES ON ALL TABLES IN SCHEMA public TO posgres_dev_user;
GRANT ALL PRIVILEGES ON ALL SEQUENCES IN SCHEMA public TO posgres_dev_user;
GRANT USAGE, CREATE ON SCHEMA public TO posgres_dev_user;
```

### Python and Django
1. Clone this project

```git clone https://github.com/study-iitm/academic_services_unit.git```

2. cd to academic_services_unit

```cd academic_services_unit```

3. Create venv

```uv venv .venv --python=python3.12.9```

4. Install requirements

```uv pip install -r requirements/local.txt```

### Configuration
1. Nake sure DB details are setup in .env

`nano .envs/.local`

see and confirm all the values are good.

2. Also check config

`nano config/settings/general.py`

see and confirm all the values are good.

3. Install Pre-commit Hooks

    `pre-commit install`


## Project Running locally

1. cd to academic_services_unit


```cd academic_services_unit```

2. set RUN_ENVIRONMENT as local using

 ```export RUN_ENVIRONMENT=local;```

3. Migrate the Changes

 ```uv run manage.py migrate```

4. Run the server

 ```uv run manage.py runserver```



### Setting Up Your Users

- To create a **normal user account**, just go to Sign Up and fill out the form. Once you submit it, you'll see a "Verify Your E-mail Address" page. Go to your console to see a simulated email verification message. Copy the link into your browser. Now the user's email should be verified and ready to go.

- To create a **superuser account**, use this command:

      $ python manage.py createsuperuser

For convenience, you can keep your normal user logged in on Chrome and your superuser logged in on Firefox (or similar), so that you can see how the site behaves for both kinds of users.

### Type checks

Running type checks with mypy:

    $ mypy study_on_campus

### Test coverage

To run the tests, check your test coverage, and generate an HTML coverage report:

    $ coverage run -m pytest
    $ coverage html
    $ open htmlcov/index.html

#### Running tests with pytest

    $ pytest

### Help

- [cookiecutter-django Docker documentation](https://cookiecutter-django.readthedocs.io/en/latest/3-deployment/deployment-with-docker.html).
- [Live reloading and SASS compilation](https://cookiecutter-django.readthedocs.io/en/latest/2-local-development/developing-locally.html#using-webpack-or-gulp).
