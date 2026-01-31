# =============================================================================
# Dockerfile — The "recipe" that turns your app into a container
#
# Think of this like a recipe card:
#   1. Start with a base (Python)
#   2. Add your ingredients (code + dependencies)
#   3. Set it to cook (run the app)
#
# That's it. 7 lines to containerize any app.
# =============================================================================

# Step 1: Start with Python (like choosing your base ingredient)
FROM python:3.11-slim

# Step 2: Create a folder inside the container to work in
WORKDIR /app

# Step 3: Copy the ingredient list and install them
COPY app/requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Step 4: Copy your actual application code
COPY app/ .

# Step 5: Tell Docker which port the app uses
EXPOSE 5000

# Step 6: The command to start the app
CMD ["python", "app.py"]
