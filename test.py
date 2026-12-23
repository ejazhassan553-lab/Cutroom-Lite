from pathlib import Path
from playwright.sync_api import sync_playwright
import shutil
with sync_playwright() as p:
    b=p.chromium.launch()
    page=b.new_page(viewport={"width":360,"height":780})
    page.goto(Path("index.html").resolve().as_uri())
    assert "5 captions" in page.inner_text("#status")
    assert page.evaluate("document.body.scrollWidth<=innerWidth")
    page.set_input_files("#file",dict(name="test.srt",mimeType="text/plain",buffer="1\r\n00:00:01,000 --> 00:00:03,000\r\nیہ ایک چھوٹا ٹیسٹ".encode()))
    page.wait_for_function("document.querySelector('#out').value.includes('ٹیسٹ')")
    page.select_option("#limit","2")
    page.click("#split")
    page.fill("#out",page.input_value("#out").replace("ٹیسٹ","test"))
    with page.expect_download() as d:
        page.click("#save")
    data=Path(d.value.path).read_text()
    assert "یہ ایک" in data and "00:00:02,000 --> 00:00:03,000\nچھوٹا test" in data
    page.fill("#src","1\n00:00:03,000 --> 00:00:01,000\nbad")
    page.click("#split")
    assert page.is_disabled("#save")
    b.close()
