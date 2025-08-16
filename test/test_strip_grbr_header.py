import os
import tempfile
from src.utils.XMLParser import XMLParser

# Sample GRBR file content with header, XML, and footer
SAMPLE_GRBR = b'HEADERDATA<?xml version="1.0"?><BattleRecord><data>test</data></BattleRecord>FOOTERDATA'


def test_strip_grbr_header():
    with tempfile.TemporaryDirectory() as tmpdir:
        grbr_path = os.path.join(tmpdir, "sample.grbr")
        with open(grbr_path, "wb") as f:
            f.write(SAMPLE_GRBR)

        parser = XMLParser(grbr_path)
        xml_path = parser.strip_grbr_header()

        with open(xml_path, "rb") as f:
            xml_content = f.read()

        assert xml_content == b'<?xml version="1.0"?><BattleRecord><data>test</data></BattleRecord>'
