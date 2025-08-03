# Setup OS: Debian
FROM ghcr.io/astral-sh/uv:debian

# App location inside the container
WORKDIR /app

# Copy all files from the current directory to the container's working directory
COPY . .

# Run the uv command to sync the application
RUN uv sync

# Our application will run on port 8000
EXPOSE 8000

# Run the application using uvicorn with alembic migrations
# This command will first run alembic to apply any database migrations, then start the uvicorn server
# The --reload flag is used for development purposes to automatically reload the server on code changes
# Note: In production, you might want to remove the --reload flag for better performance    
CMD ["sh", "-c", "uv run alembic upgrade head && uv run uvicorn app.main:app --host 0.0.0.0 --port 8000"]