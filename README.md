# ✦ Cutroom Lite

**Turn long subtitles into short, editable captions on your device.** Built by Star Guild for creators working on short videos.

[Open the web app](https://ejazhassan553-lab.github.io/Cutroom-Lite/) · [Share feedback](https://github.com/ejazhassan553-lab/Cutroom-Lite/issues/new)

## Try it in a minute

1. Open the demo and press Play. Change Max words from 3 to 2 and press Split captions.
2. Open a UTF-8 subtitle or text file, or paste text and select the input format.
3. Scrub through the text preview. Edit words or timestamps in the timed SRT box.
4. Choose a format and download. Check the timing against your audio before publishing.

For offline use, extract the source ZIP and open index.html in a browser. No account, server, dependencies or analytics. Copy app link shares only the public URL. Save your work before closing or refreshing.

## What's new in 0.2.0

- Play and scrub a timed text preview, with live updates when you edit.
- Import and export plain SRT, WebVTT and TXT. Choose light or dark mode.
- Automatically balance short groups. Seven words with a three-word limit become groups of three, two and two.
- Protect edited results with a confirmation before splitting again.

| Format | Timing |
| --- | --- |
| SRT and VTT | Keeps original cue boundaries and gaps. Internal splits use word count. |
| TXT | Each nonempty line starts a new cue. Timing starts at zero and assumes 150 words per minute. TXT export drops timestamps. |

Use plain text without styling tags, VTT positioning settings or style blocks. Words are separated by whitespace. Check source overlaps manually. This app does not transcribe audio or preview video.

## Help test

Try a short clip in your usual editor. Did the exported captions import correctly? Tell us the editor, device, format and first thing that slowed you down. GitHub issues are public. Use fictional sample text and leave out personal files.

## Development

The app lives in index.html. Open it directly after editing. Run the format checks with `node check.cjs` on Node 18+. For the optional browser tests, install Python, then run

```sh
python -m pip install playwright
python -m playwright install chromium
python test.py
```

Pull requests with a small example and a regression test are welcome. Apache License 2.0.
