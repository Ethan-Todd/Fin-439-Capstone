# Classmate clean-start check

**Author and project owner: Ethan Todd.**

I need a person who did not build this app to try these steps on their own machine. This is distinct from the agent's clean-checkout test.

Install Python 3.14 and Git if not already available. Then:

```bash
git clone https://github.com/Ethan-Todd/Fin-439-Capstone.git
cd Fin-439-Capstone
python3.14 -m venv .venv
.venv/bin/python -m pip install -r requirements-lock.txt
.venv/bin/python -m streamlit run app.py
```

On Windows, use `py -3.14 -m venv .venv` and `.venv\Scripts\python.exe` in the last two commands. Windows installation is not yet independently verified. Open the URL printed by Streamlit (normally http://localhost:8501). No API key is needed for calculations or viewing saved evidence.

Confirm the default case price is $319.77, downside ceiling about $187.84, baseline cost 0 bp, action WATCH and system verdict DEFER. For a routine UI check, change additional annual cost to 200 bp and confirm the ETF mandate fails. Do not run the locked experiment or create new AI/judgment evidence. Close the app with Ctrl-C.

Report the OS, Python version, Git commit (`git rev-parse HEAD`), date, commands, first failure if any, how it was resolved, whether the page opened and whether the controls updated. A screenshot is helpful. Do not send credentials. No successful classmate trial is claimed until an actual report is supplied.
