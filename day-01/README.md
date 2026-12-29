# Day 1: One TV order, end to end

What I built: ...

What it printed: ...

What I learned: ...

![output](output_day1.png)

> How: open Day 1 in your ByteClass classroom and do its 5 steps, all in the browser. Fill the 3 lines above. Upload your screenshot as output_day1.png (that exact name) so the picture line shows it.

---
<details><summary>Only if you use a laptop with Git (not needed in the browser)</summary>

## Learn
- A Black Friday order touches 8 systems: storefront, cart, inventory, payment, OMS, store pick, pickup, capture
- Each arrow is a handoff that can fail
- Your market: ARK Stores its city (set your set number (it is in your classroom), practice data)

## Steps
1. Open your repo folder. Laptop: open Git Bash (Windows) or Terminal (Mac / Linux) and run `cd cbc-internship-retail-system-design` then `git pull`. Colab: in a cell run `!git clone https://github.com/<your-username>/cbc-internship-retail-system-design.git` (first time only), then `%cd cbc-internship-retail-system-design` and `!git pull`; in Colab put `!` before every command below.
2. Not done Day 0 yet? Do it first (open Day 0 above): your repo `cbc-internship-retail-system-design` must be on GitHub before you start.
3. Make the folder: `mkdir -p day-01` (it is fine if it is already there).
4. Make the file `day-01/order_path.py`: in VS Code press File > New File, paste the whole Script above, press Ctrl + S (Mac: Cmd + S) and save it as `day-01/order_path.py`. Colab: start a new cell with the line `%%writefile day-01/order_path.py`, paste the script under it and run the cell.
5. Run it from the repo folder: `python day-01/order_path.py`. Colab: `!python day-01/order_path.py`.
6. Read what it prints. No red error? Good. Take a screenshot of the output (Windows: Win + Shift + S, Mac: Cmd + Shift + 4) and save it as `output_day1.png`.
7. Read the 3 ideas above, then run `python day-01/order_path.py` and read every printed line.
8. Change one number at the top of the script (marked in a comment), run it again and write in README what changed and why.
9. Write your LinkedIn post (3 short lines + your repo link + #CareerByteCode) and paste its link in the classroom.
10. Finish `day-01/README.md`: 3 short lines (what you built, what it printed, one thing you learned) plus your answers to the steps above. Save the screenshot in the same folder as `output_day1.png` and add the line `![output](output_day1.png)`.
11. Save it on GitHub: `git add .` then `git commit -m "Day 1: One TV order, end to end"` then `git push`. (No Git on this computer? On your repo page press Add file > Upload files, drop the files into the right folder and press Commit changes.)
12. Open https://github.com/<your-username>/cbc-internship-retail-system-design/tree/main/day-01 and check your files are there. Copy that address, paste it in the Day 1 box below and press Send. Day 2 opens at once.
13. Stuck? `ModuleNotFoundError` = run `pip install -r requirements.txt`. `python: command not found` = use `python3`. `No such file or directory` / `FileNotFoundError` = you are not in the repo folder: run `cd cbc-internship-retail-system-design` first. Still stuck: ask in the class Q&A with a screenshot.

## Task
Trace the hot TV order of ARK Stores its city through every system.

## Run
```
python day-01/order_path.py
```

Put your work in this folder, push, and send the folder link in ByteClass.

</details>
