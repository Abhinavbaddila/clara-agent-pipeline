# System Architecture

The system is designed as a modular automation pipeline.

Input Layer  
Demo and onboarding transcripts are placed in dataset folders.

Processing Layer  
Python scripts process the data in stages:

1. Transcript extraction
2. Account memo generation
3. Agent configuration generation
4. Onboarding update
5. Version control

Storage Layer  
Outputs are stored as structured JSON artifacts.

Version Control Layer  
Each account maintains:

v1 – Demo generated agent  
v2 – Onboarding updated agent  
changelog – difference between versions

Execution Layer  
The entire dataset is processed using the batch runner.

python scripts/process_dataset.py