# AutoBackport Tool v2.0

Welcome to the AutoBackport Tool v2.0, an all-in-one Python script designed to help patch and resign PS5 executables for lower firmwares.

This new version marks a significant update, moving away from older public methods to provide more stable and reliable backports. The script handles everything from patching to signing in one simple, interactive process.

## 🚀 What's New in v2.0?

* **New Patching Method:** This tool is built on a new set of patches. 
* **Test-Kit Based:** The patches are rebased from reversed PS5 Test-Kit (devkit) executables, which have been proven to be **significantly more stable** than previous public methods.
* **All-in-One Script:** Combines SDK patching and FSELF (Fake-SELF) signing into a single, easy-to-use Python file. No more managing multiple scripts!
* **Automatic Workflow:** The script handles the entire process: restoring backups, patching SDK versions, creating new FSELFs, and cleaning up temporary files.

## 📋 Requirements

* **Python 3.x**
* No additional libraries are needed! The script uses only standard Python modules.

## 💻 How to Use

1.  Place the `bp2_tool.py` script into the root directory of your project (e.g., alongside the `eboot.bin` and `.prx`/`.sprx` files).
2.  Run the script from your terminal:
    ```bash
    python bp2_tool.py
    ```
3.  Follow the on-screen menu. You will be asked to select your target SDK version (e.g., "4.00").
4.  The script will automatically find all executables (`.bin`, `.prx`, `.sprx`, etc.) in the current directory and all subdirectories.
5.  It will:
    * Restore any previous `.esbak` backups.
    * Patch the executables to the SDK version you selected.
    * Create new fake-signed SELF files.
    * Back up the patched (but unsigned) files to `.esbak`.
    * Clean up temporary `.bak` files.
6.  Once finished, your directory will be ready with the newly backported files.

## 🔒 A Note on the Code

You may notice that the code in this repository is obfuscated. I want to sincerely apologize for this.

This was not a decision I made lightly. The reason for doing this is to add a layer of protection against automated DMCA takedown bots and to hopefully **prevent Sony from striking this GitHub repository**.

My goal is to keep this tool available for the community for as long as possible. While it makes contributions more difficult, it's a step I felt was necessary to protect the project.

## ❤️ Credits

* **Many testers on Discord:** For letting me collect stuff v2.0 release and script merge [Still on my Discord @dnullptr (Bendod)].
* **EchoStretch:** For the original "PS5 Make Fake Self Script".
* **LightningMods & Flatz:** For the updated Make Fself script that this tool is based on.
* ...and everyone else in the PS5 scene working on reversing and tools!

## Discredits
* **Many antisemitic personals** from this scene that will basically hate and bring politics to the table, killing every good co-operation we had!

   
## Disclaimer

This tool is provided for educational and research purposes only. I am not responsible for any damage to your console, software, or projects. Use at your own risk.
