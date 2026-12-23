from pathlib import Path
from playwright.sync_api import sync_playwright
import os
with sync_playwright() as p:
    b=p.chromium.launch(executable_path=os.getenv('CHROME_BIN'),args=['--disable-gpu'])
    page=b.new_page()
    errors=[]
    page.on('pageerror', lambda e: errors.append(e))
    page.goto(Path("index.html").resolve().as_uri())
    for width in (1280,360,320):
        page.set_viewport_size(dict(width=width,height=800))
        assert page.evaluate("document.body.scrollWidth<=innerWidth")
    assert "5 captions" in page.inner_text("#status")
    page.click('#theme')
    assert page.locator('body.light').count()
    page.click('#play')
    page.wait_for_function("document.querySelector('#seek').valueAsNumber>10")
    page.click('#play')
    for fmt,data in [('txt','one two three four'),('vtt','WEBVTT\n\n00:01.000 --> 00:03.000\none two three four'),('srt','1\r\n00:00:01,000 --> 00:00:03,000\r\nیہ ایک چھوٹا ٹیسٹ')]:
        page.set_input_files("#file",dict(name="test."+fmt,mimeType="text/plain",buffer=data.encode()))
        page.wait_for_function("f=>document.querySelector('#format').value===f",arg=fmt.upper())
        assert "2 captions" in page.inner_text('#status')
    page.select_option("#limit","2")
    page.click("#split")
    page.fill("#out",page.input_value("#out").replace("ٹیسٹ","test"))
    for fmt in ['TXT','VTT','SRT']:
        page.select_option('#type',fmt)
        with page.expect_download() as d:
            page.click("#save")
        data=Path(d.value.path()).read_text()
        assert 'چھوٹا test' in data and d.value.suggested_filename=='cutroom.'+fmt.lower()
        assert ('-->' in data)==(fmt!='TXT')
        assert data.startswith('WEBVTT')==(fmt=='VTT')
    page.fill("#src","1\n00:00:03,000 --> 00:00:01,000\nbad")
    page.click("#split")
    assert page.is_disabled("#save")
    assert not errors,errors
    b.close()
