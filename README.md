# Hinas Backend: Start dev with devcontainer

### Step 1: Install extension

_Note_: You can skip this step if you has dev container in extension

Search and install Dev Containers in Extensions: MarketPlace

![1730948995796](image/README/1730948995796.png)

### Step 2: Access dev container

Open the Command Palette, search for ‘Dev Containers: Rebuild and Reopen in Container,’ and click on it.

(If you are not in hinas-monorepo directory. You need to change directory to hinas-monorepo)

![1730949196801](image/README.dev/1730949196801.png)

![1730949906533](image/README.dev/1730949906533.png)

### Step 3: Wait container reopen and build

When it is finished, the window will look like this. Now you can start to dev normally in this window.

![1730950172300](image/README.dev/1730950172300.png)

### Step 4: Some command to interact with django server

Navigate to "hinas-django-main/backend" directory

![1730950693010](image/README.dev/1730950693010.png)

**To run migration, run command:**

```
python manage.py makemigrations && python manage.py migrate
```

![1730950808018](image/README.dev/1730950808018.png)

When you run this command, a migration file will be created. When pushing code to the server, this file will help the server determine the necessary migrations when running the migrate command to add fields to the server database.

**To start local server, run command:**

```
python manage.py runserver 0.0.0.0:8080
```

![1730950528506](image/README.dev/1730950528506.png)
