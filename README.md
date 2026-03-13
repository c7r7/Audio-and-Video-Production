# AI AV Odyssey

Welcome to the **AI AV Odyssey**! This is a prototype project demonstrating the programmatic automation of popular open-source Audio and Video production tools (Audacity, Ardour, LMMS, Shotcut, OpenShot) within an AI-assisted workflow.

## 🚀 Project Overview

The repository isolates code scripts from the generated A/V asset files.

### 🎵 Audio DAWs & Processing (Audacity, Ardour, LMMS)
In the `scripts/` folder, you will find scripts for audio automation:
*   `audacity_macro_generator.py`: Generates a standard `AI_Mastering_Macro.txt` file native to **Audacity**. This demonstrates how to define massive, automated chain effects (Normalization, Compression, EQ, Limiting) that can be batch-applied to thousands of audio samples without human intervention.
*   `generate_lmms_project.py`: Constructs a direct, uncompressed `.mmp` XML session file for **LMMS** (Linux MultiMedia Studio). This essentially bypasses the GUI Piano Roll, injecting algorithmically created beats, tempos, and instruments straight into the DAW.

### 🎬 Video Non-Linear Editing (Shotcut, OpenShot)
*   `generate_shotcut_mlt.py`: Both **Shotcut** and **OpenShot** utilize the powerful MLT Multimedia Framework under the hood. This script completely writes a `.mlt` XML video timeline from scratch, assigning source videos to tracks and automatically calculating and injecting a crossfade transition.

## 🛠 Next Steps
You can run any of the generation scripts using Python 3:
```bash
python3 scripts/generate_shotcut_mlt.py
python3 scripts/generate_lmms_project.py
python3 scripts/audacity_macro_generator.py
```
This will populate the `assets/audio/` and `assets/video/` folders with the corresponding session and macro files, ready to be immediately opened in their respective applications.

## 📦 GitHub Deployment
To push this project to an external repository:
1. Create an empty repository on GitHub.
2. Link it using: `git remote add origin <your-repo-url>`
3. Push using: `git push -u origin main`
