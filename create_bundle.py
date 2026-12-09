import os
import zipfile

def create_bundle():
    zip_filename = "pib_upsc_app.zip"
    if os.path.exists(zip_filename):
        os.remove(zip_filename)
        
    include_files = [
        "streamlit_app.py",
        "web_app.py",
        "thematic_assets.py",
        "wildlife_habitat.py",
        "defence_space_catalog.py",
        "media_verifier.py",
        "scraper.py",
        "interactive_map.py",
        "geography_atlas.py",
        "portal_content.py",
        "database.py",
        "agent.py",
        "telegram_notifier.py",
        "main.py",
        "config.py",
        "sync_github.py",
        "requirements.txt",
        "render.yaml",
        "pib_upsc.db",
        "logo.png",
        ".env.example",
        ".gitignore",
        "README.md"
    ]
    
    with zipfile.ZipFile(zip_filename, 'w', zipfile.ZIP_DEFLATED) as zipf:
        for f in include_files:
            if os.path.exists(f):
                zipf.write(f, arcname=f)
                print(f"Added {f}")
                
        # Include .github folder
        for root, dirs, files in os.walk(".github"):
            for file in files:
                full_path = os.path.join(root, file)
                zipf.write(full_path, arcname=full_path)
                print(f"Added {full_path}")

        # Include .streamlit folder (excluding any local secrets.toml)
        for root, dirs, files in os.walk(".streamlit"):
            for file in files:
                if file.lower() == "secrets.toml":
                    continue
                full_path = os.path.join(root, file)
                zipf.write(full_path, arcname=full_path)
                print(f"Added {full_path}")
                
        # Include static folder
        for root, dirs, files in os.walk("static"):
            for file in files:
                full_path = os.path.join(root, file)
                zipf.write(full_path, arcname=full_path)
                print(f"Added {full_path}")

        # Include automated test suite
        for root, dirs, files in os.walk("tests"):
            if "__pycache__" in root:
                continue
            for file in files:
                if file.endswith(".py"):
                    full_path = os.path.join(root, file)
                    zipf.write(full_path, arcname=full_path)
                    print(f"Added {full_path}")

    print(f"\nBundle created successfully: {zip_filename} ({os.path.getsize(zip_filename)} bytes)")

if __name__ == "__main__":
    create_bundle()
