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
- **Teaching cards**: most ladders have illustrated cards inside, just before the
  stage each one opens. The front has the question and the back shows the
  method. *Export ladder* includes them.
- **Animations**: 324 of the cards have a short animation that shows the maths
  move. Choose *GoodNotes*, then turn on *animated teaching cards* on a topic's
  page. Each one sits between the front and the back of its card. They start off,
  and the first export with them on takes longer.
- **PDF or GoodNotes**: one switch, on the Ladder page, in a ladder's menu and on
  the facts cards. Choose *PDF*, or *GoodNotes* for handwriting that you can
  move, recolour and write over. It is remembered until you change it.
- **Lesson folder**: the ladder with its cards, the facts, every teaching card,
  three worksheets and their answers, in one folder.
- **Facts cards**: open them at the top of the library. The buttons
  beside *teaching cards* give you every one, as a PDF with a contents page to
  tap, or as a GoodNotes notebook for each area.
- **Ink**: the buttons under a stage copy one question as handwriting, with its
  diagram. Paste it into a GoodNotes page, where you can move, recolour and rub
  it out like your own. *Note* adds the line printed above the questions.
- **How GoodNotes pages look**: choose plain or squared paper, and whether
  headings are highlighted, under *More* on the Ladder page.
- **A whole area**: open one in the library, such as Number, to send all of its
  ladders at once, as one folder.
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
