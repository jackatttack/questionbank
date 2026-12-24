"""Update QuestionBank to the latest version. Run this script.

Your reviews, worksheets and saved sets are kept.
"""

import urllib.request

URL = "https://raw.githubusercontent.com/jackatttack/questionbank/main/install.py"

code = urllib.request.urlopen(URL, timeout=60).read().decode("utf-8")
exec(compile(code, "install.py", "exec"), {"__name__": "__main__"})
