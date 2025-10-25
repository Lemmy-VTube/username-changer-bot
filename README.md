# username-changer-bot

username-changer-bot — This is a Telegram bot that notifies users that a new version of the bot is available under a different username, and the current version is no longer supported.

## 🛠 Tools and Libraries

The project uses the following main tools and libraries:

- **aiogram**: An asynchronous library for developing Telegram bots in Python.
- **pydantic-settings**: Settings management using Pydantic.
- **uv**: An extremely fast package manager and bundler for Python.

## 📁 Project Structure

```
// Directory tree
├── .gitignore
├── .python-version
├── Dockerfile
├── LICENSE
├── hello.jpg
├── main.py
├── README.md
├── pyproject.toml
└── uv.lock
```

## 📄 Description of Important Files

- `src/main.py`: Entry point of the application, starts the bot.
- `.env.example`: Example environment variables file.
- `pyproject.toml`: Project definition and its dependencies.

## 🚀 Setup and Running

### Running without Docker

#### Using `uv` (recommended)

1.  **Install `uv`:**

    ```bash
    curl -LsSf https://astral.sh/uv/install.sh | sh
    ```

    Or for Windows:

    ```powershell
    irm https://astral.sh/uv/install.ps1 | iex
    ```

2.  **Clone the repository and navigate to the folder:**

    ```bash
    git clone https://github.com/Kitty-Ilnazik/telegram-bot-template.git
    cd telegram-bot-template
    ```

3.  **Configure environment variables:**
    Copy the example `.env` file and fill it with your data:

    ```bash
    cp src/.env.example src/.env
    ```

    Open `src/.env` and enter values for `TOKEN_BOT`.

4.  **Install dependencies and run:**
    ```bash
    uv sync
    uv run start
    ```

#### Without `uv`

1.  **Clone the repository and navigate to the folder:**

    ```bash
    git clone https://github.com/Kitty-Ilnazik/telegram-bot-template.git
    cd telegram-bot-template
    ```

2.  **Configure environment variables:**
    Copy the example `.env` file and fill it with your data:

    ```bash
    cp src/.env.example src/.env
    ```

    Open `src/.env` and enter values for `TOKEN_BOT`.

3.  **Create and activate a virtual environment:**

    - **Windows:**
      ```bash
      python -m venv .venv
      .venv/Scripts/activate
      ```
    - **macOS/Linux:**
      ```bash
      python3 -m venv .venv
      source .venv/bin/activate
      ```

4.  **Install dependencies:**

    ```bash
    pip install aiogram pydantic-settings
    ```

5.  **Run the bot:**
    ```bash
    python src/run.py
    ```

### Running with Docker

1.  **Install Docker:**

    - **Arch Linux:**
      ```bash
      sudo pacman -S docker
      sudo systemctl start docker
      sudo systemctl enable docker
      sudo usermod -aG docker $USER # Add user to docker group
      newgrp docker # Apply group changes
      ```
    - **Debian/Ubuntu:**
      ```bash
      sudo apt update
      sudo apt install docker.io
      sudo systemctl start docker
      sudo systemctl enable docker
      sudo usermod -aG docker $USER
      newgrp docker
      ```
    - **Fedora:**
      ```bash
      sudo dnf install docker
      sudo systemctl start docker
      sudo systemctl enable docker
      sudo usermod -aG docker $USER
      newgrp docker
      ```
    - **Windows/macOS:** Install Docker Desktop from the official Docker website.

2.  **Build and run the Docker image:**

    ```bash
    docker build -t telegram-bot-template .
    ```

    - `docker build`: Command to build a Docker image.
    - `-t telegram-bot-template`: Assigns the tag (name) `telegram-bot-template` to the created image.
    - `.`: Indicates that the Dockerfile is in the current directory.

    ```bash
    docker run -d --name my-telegram-bot --env-file src/.env telegram-bot-template
    ```

    - `docker run`: Command to run a Docker container.
    - `-d`: Runs the container in detached mode.
    - `--name my-telegram-bot`: Assigns the name `my-telegram-bot` to the running container.
    - `--env-file src/.env`: Instructs Docker to use environment variables from `src/.env` inside the container.
    - `telegram-bot-template`: The name of the Docker image to run.
