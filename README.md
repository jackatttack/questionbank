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
- **Ink**: the buttons under a stage copy one question as handwriting, with its
  diagram. Paste it into a GoodNotes page, where you can move, recolour and rub
  it out like your own. *Note* adds the line printed above the questions.
- **GoodNotes**: turns a whole ladder, a worksheet or their answers into a
  handwritten GoodNotes document. Choose plain or squared paper, and whether
  headings are highlighted. In the library, open an area such as Number to
  send all of its ladders at once, as one folder.
- **Front pages**: every ladder opens with its title and drawing, in the colour
  of its area. A switch on the Ladder page changes the look or turns it off.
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

## Credits

The handwriting was written from the GoodNotes format notes published by InkLift
(yellowHatpro), parser-for-goodnotes (Kaih1825) and notability-goodnotes
(jakubfabrici). QuestionBank is not connected with GoodNotes, and an update to
GoodNotes could stop the ink from pasting or opening.
