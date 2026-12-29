# Day 12: Build the core checkout

What I built: ...

What it printed: ...

What I learned: ...

![output](output_day12.png)

> How: open Day 12 in your ByteClass classroom and do its 5 steps, all in the browser. Fill the 3 lines above. Upload your screenshot as output_day12.png (that exact name) so the picture line shows it.

---
<details><summary>Only if you use a laptop with Git (not needed in the browser)</summary>

## Learn
- Reuse Day 5, 6, 7 and 10 in one module
- Authorize at checkout, capture at pickup
- The outbox saves the order and its event together

## Steps
1. Open your repo folder. Laptop: open Git Bash (Windows) or Terminal (Mac / Linux) and run `cd cbc-internship-retail-system-design` then `git pull`. Colab: in a cell run `!git clone https://github.com/<your-username>/cbc-internship-retail-system-design.git` (first time only), then `%cd cbc-internship-retail-system-design` and `!git pull`; in Colab put `!` before every command below.
2. Make the folder: `mkdir -p project day-12` (it is fine if it is already there).
3. Make the file `project/checkout.py`: in VS Code press File > New File, paste the part of the Script above from the line `# ===== project/checkout.py =====` down to the next `# =====` line, press Ctrl + S (Mac: Cmd + S) and save it as `project/checkout.py`. Colab: start a new cell with the line `%%writefile project/checkout.py`, paste the script under it and run the cell.
4. Make the file `day-12/run_checkout.py`: in VS Code press File > New File, paste the part of the Script above from the line `# ===== day-12/run_checkout.py =====` down to the next `# =====` line, press Ctrl + S (Mac: Cmd + S) and save it as `day-12/run_checkout.py`. Colab: start a new cell with the line `%%writefile day-12/run_checkout.py`, paste the script under it and run the cell.
5. Run it from the repo folder: `python day-12/run_checkout.py`. Colab: `!python day-12/run_checkout.py`.
6. Read what it prints. No red error? Good. Take a screenshot of the output (Windows: Win + Shift + S, Mac: Cmd + Shift + 4) and save it as `output_day12.png`.
7. Read the 3 ideas above, then run `python day-12/run_checkout.py` and read every printed line.
8. Change one number at the top of the script (marked in a comment), run it again and write in README what changed and why.
9. Finish `day-12/README.md`: 3 short lines (what you built, what it printed, one thing you learned) plus your answers to the steps above. Save the screenshot in the same folder as `output_day12.png` and add the line `![output](output_day12.png)`.
10. Save it on GitHub: `git add .` then `git commit -m "Day 12: Build the core checkout"` then `git push`. (No Git on this computer? On your repo page press Add file > Upload files, drop the files into the right folder and press Commit changes.)
11. Open https://github.com/<your-username>/cbc-internship-retail-system-design/tree/main/day-12 and check your files are there. Copy that address, paste it in the Day 12 box below and press Send. Day 13 opens at once.
12. Stuck? `ModuleNotFoundError` = run `pip install -r requirements.txt`. `python: command not found` = use `python3`. `No such file or directory` / `FileNotFoundError` = you are not in the repo folder: run `cd cbc-internship-retail-system-design` first. Still stuck: ask in the class Q&A with a screenshot.

## Task
Build project/checkout.py and run one happy path order.

## Run
```
python day-12/run_checkout.py
```

Put your work in this folder, push, and send the folder link in ByteClass.

</details>
