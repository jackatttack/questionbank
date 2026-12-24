# QuestionBank (beta)

GCSE maths teaching ladders, homework worksheets and facts cards, made as PDFs
on your iPhone or iPad. Runs in [Pythonista 3](https://omz-software.com/pythonista/).

## Install

Make a new script in Pythonista (in Documents, not iCloud), paste this in and
run it. It downloads about 20 MB, so use Wi-Fi.

```python
import urllib.request
URL = 'https://raw.githubusercontent.com/jackatttack/questionbank/main/install.py'
code = urllib.request.urlopen(URL, timeout=60).read().decode('utf-8')
exec(compile(code, 'install.py', 'exec'), {'__name__': '__main__'})
```

Then tap the wrench in Pythonista's editor and choose **QuestionBank**.

## Update

Run `Update QuestionBank.py` in the `QuestionBank` folder. Your reviews,
worksheets and saved sets are kept.

## Using it

- **Library**: tap a topic to teach its ladder, or to make a facts card or an
  Easy, Medium or Hard worksheet with answers.
- **Ladder**: each stage has a *Review* line underneath. Mark it *Happy with
  this* or *Needs work*, and add a note.
- **Review**: suggests what to look at next. **Send feedback** at the top puts
  all your notes in one file to share.

The first ladder or PDF you open takes longer, while the typesetting engine
starts.

## What it installs

| Part | Where |
| --- | --- |
| QuestionBank | `Documents/QuestionBank` |
| [Foundry](https://github.com/jackatttack/foundry), the PDF engine | `Documents/foundry` |
| [editorkit](https://github.com/jackatttack/editorkit), the windows | `site-packages-3` |
