"""Run locally in your own Terminal. Key stays in process memory, never a file."""
from getpass import getpass
from pathlib import Path
import os,sys


def main():
    if not sys.stdin.isatty():
        raise SystemExit('Run this launcher in your own interactive Terminal; no piped credentials.')
    model=input('Purdue model ID (from your account model list): ').strip()
    if not model:raise SystemExit('Model ID required; nothing started.')
    key=getpass('Purdue API key (hidden; paste here in Terminal only): ').strip()
    if not key:raise SystemExit('Key required; nothing started.')
    env=os.environ.copy();env['GENAI_API_KEY']=key;env['GENAI_MODEL']=model
    os.chdir(Path(__file__).resolve().parent)
    print('Starting local app on port 8503. Key is not saved. Use Ctrl-C to stop.')
    os.execve(sys.executable,[sys.executable,'-m','streamlit','run','app.py','--server.address','127.0.0.1',
        '--server.port','8503','--server.headless','true','--browser.gatherUsageStats','false'],env)

if __name__=='__main__':main()
