# When examples feel like proof

Materials for the chapter *When Examples Feel Like Proof: What Counts as Proof, and What Counts as Success with an
Onboard AI* by Zheng Yang, Michael Todd Edwards, Carlos A. Lopez Gonzalez, and Aaditya Paudel.

A project of the [Technology Educator Alliance](https://mathaiproject.org/).

In March 2026, two students in a discrete mathematics course at Sichuan University spent one class meeting exploring
a rule that halves an even number and sends an odd number n to 3n − 1. Later in the meeting they tried a second
rule, which sends an odd number n to 7n + 1. They worked in
[Orbit Explorer](https://ohiomathteacher.github.io/orbit-explorer/), an applet that draws each sequence and has an
onboard AI. The onboard AI was written to ask questions and never to work out a sequence for the student.

## What's here

Click any link to open the file in your browser.

**The task sheet**
- [The student task sheet (PDF)](task-sheet/student-task-sheet.pdf), blank, as the students received it

**The instructions given to the onboard AI**
- [March 2026: ZhengGPT](ai-instructions/zhenggpt-march-2026.txt), as the students met it
- [December 2026: Orbit Explorer 2.3.5](ai-instructions/orbit-explorer-2.3.5.txt), with an example of what the
  applet now tells the onboard AI about the screen

**Counting every case**
- [Where every start from 1 to 10,000 ends up, for three rules](data/cycle-census-to-10000.csv)
- [Odd starts against the next even number, up to one million](data/odd-even-census.csv)
- [The scripts that made both files](scripts/)

**A trial of six models**
- [Four questions to six models](model-trial/four-questions.md), the questions and every reply

## How to download everything

1. Near the top of this page, click the green **Code** button.
2. Choose **Download ZIP**.
3. Open the ZIP file on your computer. The PDF opens in any browser or PDF reader. The `.txt`, `.md`, and `.csv`
   files open in any text editor.

To download a single file, open it here and click the download button (an arrow pointing down) at the top right
of the file.

## How to cite

Yang, Z., Edwards, M. T., Lopez Gonzalez, C. A., & Paudel, A. (in press). When examples feel like proof: What
counts as proof, and what counts as success with an onboard AI. In M. T. Edwards,
A. M. Moldavan, Z. Yang, & C. A. Lopez Gonzalez (Eds.), *Engaging mathematics learners with AI*. Contemporary
Mathematics. American Mathematical Society.

## License

The scripts are under the PolyForm Noncommercial License 1.0.0 ([`LICENSE`](LICENSE)). Everything else is under
Creative Commons Attribution-NonCommercial 4.0 International ([`LICENSE-CONTENT.md`](LICENSE-CONTENT.md)).

You may share and adapt these materials for noncommercial purposes, with credit. Ask
[editor@mathaiproject.org](mailto:editor@mathaiproject.org) before any commercial use.

---

## Details

### How we protected student identities

No student's name or record is published here. The task sheet is blank. The data files hold counts of numbers,
made by the scripts.

### The task sheet

The two students received this version on 24 March 2026. We rebuilt the PDF from the source and did not change
the wording.

### The instructions given to the onboard AI

In March 2026 the onboard AI was named ZhengGPT and ran on a DeepSeek model. The March file is copied from the
applet's code as it stood from 21 March through 25 March 2026. Those instructions tell the model that the model
cannot see the student's graph or data table. They also tell the model never to compute a sequence.

The December file is the wording in Orbit Explorer 2.3.5. The applet now adds a few lines of text to the
instructions with every question: the rule with both branches, the sequence on the canvas, the numbers in the
open graph, and the student's last few actions. The file ends with one example of those lines. The instructions
tell the model to use the numbers given and to send the student back to the applet for any other number. The
instructions also say that a count of cases is evidence, not a proof.

In both files, `[the language chosen in the app]` stands for English, Spanish, or Chinese.

### Counting every case

`scripts/cycle_census.py` follows every start from 1 to 10,000 under 3n − 1, 7n + 1, and 3n + 1, with the applet's
limits: at most 600 steps, and a sequence is dropped when a value passes one trillion. The output says "passed the
limit" for such a sequence. Passing the limit is not a proof that a sequence grows forever.

`scripts/odd_even_census.py` compares every odd start below one million with the next even number under 3n − 1.
For each pair, the script records which start visits more numbers before the sequence closes.

Both scripts need only Python 3. Each prints its file:

    python3 scripts/cycle_census.py > data/cycle-census-to-10000.csv
    python3 scripts/odd_even_census.py > data/odd-even-census.csv
