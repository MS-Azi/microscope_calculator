# Deployment & Execution Guide

This guide covers how to run the Microscope Specimen Size Calculator application on your local machine, and how to deploy it for free to a cloud platform like Render.

---

## 💻 Running Locally

### Prerequisites
Make sure you have Python 3.8+ installed on your machine.

### Step-by-Step

1. **Navigate to the Project Directory**
   Open your terminal/command prompt and navigate to the folder containing these files.
   ```bash
   cd path/to/microscope_calculator
   ```

2. **Create a Virtual Environment (Recommended)**
   Isolate your project dependencies by creating a virtual environment:
   ```bash
   python -m venv venv
   ```

3. **Activate the Virtual Environment**
   - **Windows:**
     ```bash
     venv\Scripts\activate
     ```
   - **Mac/Linux:**
     ```bash
     source venv/bin/activate
     ```

4. **Install Dependencies**
   Install the required libraries listed in `requirements.txt`:
   ```bash
   pip install -r requirements.txt
   ```

5. **Run the Application**
   Start the Flask development server:
   ```bash
   python app.py
   ```
   
   The database (`microscope_calc.db`) will be automatically created on the first run.
   
6. **Access the App**
   Open your web browser and navigate to:
   [http://127.0.0.1:5000](http://127.0.0.1:5000)

---

## ☁️ Deploying to Render (Free Tier)

[Render](https://render.com) is an excellent platform for hosting modern web apps, and it offers a free tier for web services. Because this app uses an SQLite database (which stores data in a file), there's a minor caveat: Render's free tier uses ephemeral storage. This means that if Render restarts your app (which happens periodically or on new deployments), the database file will be reset to whatever was in your GitHub repository.

To resolve this on Render, you can attach a **Disk** to store the SQLite database persistently, although Disks require a paid tier. For a 100% free solution, you'd typically switch your database code to use a free PostgreSQL database (which Render also offers).

Assuming you want to stick with SQLite for simplicity, here is the easiest way to get it online just to show it off (keeping in mind the data might reset):

### Step-by-Step Deployment

1. **Upload to GitHub**
   Initialize a git repository in this folder, commit all files, and push them to a new repository on your GitHub account.
   ```bash
   git init
   git add .
   git commit -m "Initial commit"
   git branch -M main
   # Follow github instructions to push to your new repo
   ```

2. **Create a Render Account**
   Go to [render.com](https://render.com) and sign up using your GitHub account.

3. **Create a New Web Service**
   - Click the "New +" button in the top right and select **Web Service**.
   - Choose the "Build and deploy from a Git repository" option.
   - Connect your GitHub account and select the repository you just created.

4. **Configure the Service**
   Fill in the deployment details:
   - **Name:** Choose a name (e.g., `microscope-calc`).
   - **Environment:** `Python 3`
   - **Region:** Choose whatever is closest to you.
   - **Branch:** `main`
   - **Build Command:** `pip install -r requirements.txt`
   - **Start Command:** `gunicorn app:app` (This tells Gunicorn to look in `app.py` for the Flask instance named `app`).
   - **Instance Type:** Select the **Free** tier.

5. **Deploy**
   - Click "Create Web Service" at the bottom.
   - Render will now pull your code, install the dependencies, and start the app.
   - You can watch the progress in the logs window.
   - Once it says `Your service is live 🎉`, click the URL provided at the top of the screen (e.g., `https://microscope-calc-1a2b.onrender.com`) to view your app.

### A Note on Persistent Data (PostgreSQL Alternative)
If you need the data to *never* wipe out on the free tier, you should:
1. Create a Free PostgreSQL database on Render.
2. Get the Internal Database URL provided by Render.
3. In `app.py`, change the SQLite connection setup to route to the PostgreSQL database URL (you might want to use an ORM like SQLAlchemy for an easier transition).
