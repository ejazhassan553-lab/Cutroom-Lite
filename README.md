# Cutroom Lite · 0.1.0

Turn long SRT subtitles into editable groups of 2–6 words or fewer. Works offline in a modern browser. No uploads, accounts or dependencies.

## Try it

Download and extract the ZIP. Open index.html and try the Roman Urdu example. Open a UTF-8 plain SRT file or paste subtitles into the left box. Choose a word limit and press **Split captions**. Edit the result and choose **Save SRT**.

Seven words with a limit of three become groups of three, two and two. The tool estimates boundaries by word count within each original cue. It preserves gaps and existing overlaps. Review timing against your audio. It does not transcribe audio or support HTML formatting. Save your edits before opening another file or splitting again.

## Contribute

Report issues with a short fictional subtitle sample, browser name and expected result. Keep private recordings out of reports. For the optional browser test install Python and Playwright, run python -m playwright install chromium and then python test.py from this directory.

Licensed under Apache 2.0. See LICENSE.
