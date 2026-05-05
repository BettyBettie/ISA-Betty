import subprocess

print("\n🚀 Starting ISA Demo...\n")

# run pipeline
subprocess.run(["python", "-m", "apc.run_pipeline"])

print("\n📊 Launching Streamlit Dashboard...\n")

# launch dashboard
subprocess.run(["streamlit", "run", "dashboard/streamlit_app.py"])