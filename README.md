# How to Host a Discord Bot with GitHub, Render and UptimeRobot

  

This guide explains how to put a Python Discord bot online without keeping your own computer running.

  

## Why host online?

  

- **GitHub** stores your bot's source code.

- **Render** runs the bot on a cloud server.

- **UptimeRobot** periodically checks the bot's web address.

- **Discord** is the platform the bot connects to.

  

You will need accounts on [GitHub](https://github.com/), [Render](https://render.com/), [UptimeRobot](https://uptimerobot.com/) and the [Discord Developer Portal](https://discord.com/developers/applications).

  

## 1. Prepare your bot

  

Start with your existing Python bot. Your project should contain at least:

  

```text

discord-bot/

├── main.py

├── webserver.py

└── requirements.txt

```

  

### Add `requirements.txt`

  

Create this file in the project folder:

  

```text
discord.py>=2.0.0
Flask>=3.0.0
```

  

### Add `webserver.py`

  

Render needs an HTTP server for UptimeRobot to check. Create `webserver.py`:

  

```python
from flask import Flask
from threading import Thread
app = Flask('')
@app.route('/')
def home():
    return "Working"

def run():
    app.run(host="0.0.0.0", port=8080)

def keep_alive():
    t = Thread(target=run)
    t.start()
```

  

### Update `main.py`

  

Import the web server and start it before the bot:

  

```python

import webserver
# on top
  

webserver.keep_alive()
#around the bottom
  



```

  

If you already have a `main.py`, add these two lines to it.

  

It is also recommended to read the bot token from an environment variable instead of saving it in the source code:

  

```python

import os
#on top
  

TOKEN = os.environ['TOKEN']
#instead of TOKEN = "*actual token*"

bot.run(TOKEN)

```

  

Use your existing bot variable and startup code if their names are different. Never upload your token to GitHub.

  

## 2. Upload the project to GitHub

  

1. Sign in to [GitHub](https://github.com/) and create a **New repository**.

2. Give the repository a name, for example `discord-bot`.

3. Keep it **Private** if you do not want the source code to be public.

4. Create the repository and upload the project files. Make sure `main.py`, `webserver.py` and `requirements.txt` are in the repository.

5. Commit the changes.

  

## 3. Deploy the bot on Render

  

1. Sign in to [Render](https://render.com/) using the GitHub account that contains your repository.

2. Open the dashboard and select **New + → Web Service**.

3. Connect GitHub if asked, then select your bot repository.

4. Configure the service:
   
	-Add Start Command - `python main.py`

5. Open **Environment Variables** and add:

	-Add  | `TOKEN` | *Your Discord bot token* |


   Use the exact variable name used in your code. Do not put quotation marks around the token.

6. Select **Create Web Service** / **Deploy Web Service**.

7. Wait for the build and startup to finish. Open the service logs and check that your bot logs in successfully.

  

Render will give the service an address similar to:

  

```text

https://your-service-name.onrender.com

```

  

Open that address in a browser. It should display:

  

```text

Working

```
Or any other text from webserver.py
  


If the deployment fails, check the Render logs and make sure the dependency names, file paths, start command and environment variable are correct.

  

## 4. Set up UptimeRobot

  

UptimeRobot will send regular HTTP requests to the Render address.

  

1. Create an account at [UptimeRobot](https://uptimerobot.com/).

2. In the dashboard, choose **Add New Monitor**.

3. Select **HTTP(s)** as the monitor type.

4. Enter a name, such as `Discord Bot`.

5. Paste your Render URL, including `https://`, for example:

  

   ```text

   https://your-service-name.onrender.com/

   ```

  

6. Keep the monitoring interval at **5 minutes** on the Free plan.

7. Save the monitor and check that its status becomes **Up**.

  

UptimeRobot will now visit the web server regularly. This incoming traffic can prevent a free Render Web Service from being idle long enough to spin down.

  

## 5. Invite the bot to your Discord server

  

1. Open your application in the [Discord Developer Portal](https://discord.com/developers/applications).

2. Go to **OAuth2 → URL Generator**.

3. Under **Scopes**, select `bot`. Also select `applications.commands` if your bot uses slash commands.

4. Under **Bot Permissions**, select only the permissions your bot needs.

5. Copy the generated URL, open it in your browser and choose the server where you want to add the bot.

6. Authorize the invitation.

  

Check the Render logs for the bot's ready/login message, then test one of its commands in Discord.

  

## Updating the bot

  

When you change your code:

  

1. Upload or push the changes to the same GitHub branch connected to Render.

2. Render will automatically build and deploy the updated version.

3. Check the Render logs to confirm that the bot started correctly.

  

## Important notes


- **Do not store important data only in local files.** Render's free service filesystem is ephemeral; files can be lost when the service restarts, redeploys or spins down. Use an external database for data that must persist.

- **Keep your token private.** If it is exposed, reset it in the Developer Portal and update the `DISCORD_TOKEN` environment variable on Render.

  

## Useful links

  

- [Discord Developer Portal](https://discord.com/developers/applications)

- [Render: Web Services](https://render.com/docs/web-services)

- [UptimeRobot](https://uptimerobot.com/)
