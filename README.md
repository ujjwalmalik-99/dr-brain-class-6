# Dr Brain School, class 6, Uttar Pradesh

This file is written for an AI that adds or changes content. Read it completely before you change anything. People may read it too.

Everything a child of class 6 learns in the app "Dr Brain School" lies in this repository: subjects, topics, main points, questions, and the design of the page on which a question stands. The app brings nothing of its own. **What lies here is what the child sees**, without a new version of the app. The other classes have repositories of their own.

## The way from here to the phone

1. You change files in the branch `main`.
2. GitHub runs `tools/build.py`. It checks everything: valid files, numbers without a gap, pictures that are there.
3. Only when nothing is wrong, the finished files go into the branch `live`. **Never touch `live` by hand.** When something is wrong, the children keep the last good state, and the tab *Actions* says in which file and line the mistake is.
4. At every start the app asks for one tiny file (`check.json`). Only when something changed it fetches the new files, one after the other, and only of levels that are open for this child. They stay on the phone and work without internet.

**Before you say that you are done, run `python tools/build.py --check`.** It needs only Python. Repair every line with `FAULT`. A `note` is advice.

**You have only GitHub and can not run Python?** Then GitHub does it for you: after your commit open the tab *Actions* and wait about a minute. Green: the children get it. Red: open the run, the summary says file, place and what to do. Repair it with the next commit and look again. Nothing broken ever reaches a child, so a red run is no harm, but your change is not in the app until it is green. **Never say "done" while it is red or still running.**

## What is changed where

| The wish | Change |
|---|---|
| The questions shall look different (all of them) | `layouts/mcq.html` |
| Only one kind of question shall look different | a second page, `layouts/<name>.html`, and `"layout": "<name>"` in these questions |
| More, better or other questions | `"q"` in the file of the main point |
| The lesson before the questions | `"learn"` and `"more"` in the file of the main point |
| A picture | `"img"`: a file in `img/` or a link |
| New topics, new main points | the next free number in the subject |
| A new subject; name, colour or icon of a subject | `subject.json` |

**Not here, but in the app itself:** the game and its maps, the eagle, the voice, sounds and music, the number of levels, sign-in, the teacher's yes, streak, settings. When somebody asks you for one of these, say that this repository can not do it. Do not invent new fields: the app ignores what this file does not name, and the check refuses it.

## The tree

```
class.json                          {"class": 6, "state": "UP"}  only for another state, see below
layouts/mcq.html                    the page on which every question of this class stands. Its design is only for class 6
subjects/
  01-speak/                         one folder for each subject, 01, 02, 03 ... is the order in the app
    subject.json                    name, colour and icon of the subject
    001-hello-and-goodbye/          one folder for each topic, 001, 002, 003 ... is the way the child goes
      topic.json                    the title in English and Hindi
      01.json ... 16.json           the main points: what is taught, a longer explanation, and the questions
      img/                          pictures of this topic
tools/build.py                      the check. Do not change it
```

Only the number at the beginning of a folder counts, the words after it are for the reader: small English letters, digits and `-`.

## Which state

Every state of India has a syllabus of its own. **This repository is the syllabus of Uttar Pradesh**, `"state": "UP"` in `class.json`. The app shows a child the lessons of the state in which its school lies.

The lessons of another state get a repository of their own:

1. Copy this repository and name it `dr-brain-class-6-` and the two small letters of the state: `dr-brain-class-6-rj` for Rajasthan, `dr-brain-class-6-mh` for Maharashtra.
2. Write the state into `class.json`: `{"class": 6, "state": "RJ"}`, and into the first lines of this file.
3. Change the lessons. When the topics of a subject are not the same any more, give it another number in `"series"` of its `subject.json`, for example `"english68"`: a child that moves from one state to the other then begins this subject anew instead of mixing both.

The letters: `AP AR AS BR CG GA GJ HR HP JH KA KL MP MH MN ML MZ NL OD PB RJ SK TN TS TR UP UK WB AN CH DH DL JK LA LD PY`. As long as a state has no repository for a class, its children get the lessons of Uttar Pradesh.

## The three rules of the numbers

The app remembers a child's work by numbers: "topic 4, main point 7, question 2 was wrong".

1. **A number never gets another meaning.** Do not renumber, do not sort anew, do not put anything in between. New topics get the next free number at the end, new main points and questions too.
2. **Never delete** a topic, a main point or a question. Improve it in its place.
3. **No gaps**: 1, 2, 3 ... up to the last one.

If all topics of a subject are replaced by completely different ones, change `"series"` in its `subject.json` to the id with the number of the class, for example `"word6"`, after that `"word61"`. Then the children of this class begin the subject anew.

## A new subject

Make the folder `subjects/05-colours/` with `subject.json` and at least one topic. It appears in the app at the next start.

```json
{
  "id": "colours",
  "title": "Colours",
  "hindi": "रंग",
  "about": "Red, blue, green",
  "icon": "star",
  "colour": "#C2417C",
  "art": "planet"
}
```

| Name | Needed | Meaning |
|---|---|---|
| `id` | yes | 2 to 12 small English letters. **Never change it afterwards** |
| `title` | yes | the name in the app, at most 28 letters |
| `icon` | yes | `book pen voice leaf flask globe bolt star board bell clock music camera pin shield flame crown key smile game school` |
| `colour` | yes | a strong colour: white writing must be readable on it |
| `hindi`, `about` | no | name in Hindi; a short line about it |
| `art` | no | which world is drawn behind it: `bubble pencil book planet` |
| `series` | no | see the rules of the numbers |

## A topic

`topic.json`: `{ "title": "Fruits", "hindi": "फल" }`

A complete topic has **16 main points** (`01.json` to `16.json`), then it fills ten levels of the game. Fewer are possible.

A main point is **one** small thing to learn, for example one word:

```json
{
  "learn": [{"do": ["आज का शब्द", "The word of today"]}, 700, {"big": "mango"}, 600, {"mean": "आम"}, 700, {"text": "I like mangoes."}, 500, {"mean": "मुझे आम पसंद हैं।"}],
  "more": [{"do": ["ऐसे याद रखो", "Remember it like this"]}, 700, {"big": "mango"}, 450, {"text": ["यह फलों का राजा है, पीला और मीठा।", "It is the king of fruits, yellow and sweet."]}],
  "q": [
    {"n": 1, "ask": [{"do": ["तस्वीर देखो", "Look at the picture"]}, 700, {"big": ["ये आम है। इसको इंग्लिश में क्या कहते हैं?", "What is this fruit called in English?"]}], "img": "mango.svg", "yes": "mango", "no": ["apple", "banana", "grapes"], "level": 1},
    {"n": 2, "ask": [{"do": ["इसका मतलब चुनो", "Choose the meaning"]}, 700, {"big": "mango"}], "yes": "आम", "no": ["सेब", "केला", "अंगूर"], "level": 1},
    {"n": 3, "ask": [{"do": ["खाली जगह भरो", "Fill the gap"]}, 700, {"big": "The ____ is yellow and sweet."}], "yes": "mango", "no": ["door", "chair", "shoe"], "level": 2},
    {"n": 4, "ask": [{"do": ["पहेली बूझो", "Solve the riddle"]}, 700, {"big": ["गर्मी में आता है, फलों का राजा कहलाता है।", "It comes in summer and is called the king of fruits."]}], "yes": "mango", "no": ["orange", "guava", "banana"], "level": 2},
    {"n": 5, "ask": [{"do": ["वाक्य बनाओ", "Build the sentence"]}, 700, {"big": "मुझे आम पसंद हैं।"}], "yes": "I like mangoes.", "no": [], "tiles": ["mangoes", "I", "like", "we", "is"], "level": 3}
  ]
}
```

- **`learn`**: what the eagle teaches in the game. **`more`**: the longer explanation, for a child who did not understand it. **`q`**: 5 to 11 questions, one in every line.
- `learn`, `more` and `ask` are lists of **parts**. The same list makes the page and the voice:

| Part | Meaning |
|---|---|
| `do` | the heading: what has to be done |
| `big` | the real thing, large. `learn` and every `ask` have exactly one |
| `mean` | what it means |
| `text` | an ordinary line |
| `say` | is only spoken, never shown |
| a number | how many thousandths of a second the voice is silent here, 100 to 5000 |

- A text is either one string or two: `["Hindi", "English"]`. The page shows the Hindi one, and for a day the English one when the child touches the button for it. The voice always reads the first one.
- A line has at most 260 letters, an answer at most 120.

### What the app makes out of a main point

1. A topic with 16 main points has ten levels. A level teaches one or two of them. **Every child gets the main points of a topic in another order**, so none may need another one ("as you have learned before" does not work).
2. In the game the eagle and the guard tower stop the match and teach `learn`: the parts appear and are spoken one after the other, with your pauses in between.
3. After the match come the questions: two different ones for every main point of the level, and sometimes one about an old point that the child is about to forget. **The app mixes the answers every time**, so never write "the first answer", "both" or "none of them".
4. After the touch the right answer turns green and a wrong one red, a gap `____` is filled with the right answer. The colours come from your layout.
5. Was something wrong, the level comes once more with **other** questions of the same points. Wrong again: the app says the right answer, then shows and speaks `more`, then asks one more question. With fewer than 5 good questions a child would see the same one again and only learn the sentence by heart.
6. Weak points come back after 1, 3, 7, 16 and 35 days.

### A question

| Name | Needed | Meaning |
|---|---|---|
| `n` | yes | the number, see above |
| `ask` | yes | the parts of the question |
| `yes` | yes | the one right answer |
| `no` | yes | up to 3 wrong answers. For class 6 use 3 |
| `level` | please | 1 easy, 2 normal, 3 hard. The app begins with the easy ones and asks a harder one when the child comes back to the point |
| `img` | no | a picture: the name of a file out of `img/` of this topic (`webp`, `png`, `jpg` or `svg`, at most 200 KB), or a link, see "Pictures". `img` can also stand beside `learn`: then the picture is shown when the point is taught |
| `tiles` | no | the child builds the sentence `yes` itself out of these words. Two or three of them do not belong there. `no` is then empty: `[]`. The app draws such a question itself, without the layout |
| `layout` | no | another page than `mcq`, see below |

### What helps a child of class 6 to learn

- The child is about 11 or 12 years old and its mother tongue is Hindi. An English sentence has **at most 14 words**, a Hindi one at most 20.
- Every question asks for **the same main point** in another way: the meaning, the other direction, a picture, a gap, a riddle, a sentence to build. What a child did not know comes again after some days with another one of them, until it knows it. So all of them must be good.
- The right answer is certainly right and the only right one. Wrong answers are of the same kind (a fruit beside fruits), but never a second right one, never a trap.
- One picture shows one thing, large, without writing on it. Draw it yourself or use only pictures that everybody may use.
- Say it friendly. Nothing about fear, violence, religion against religion, or money. Nothing copied from schoolbooks or websites: write it in your own words.

## Pictures

A picture stands in `"img"` of a question, in `"img"` of a main point, or in a layout. There are two ways, both work:

1. **A file**: put it into `img/` of the topic and write its name: `"img": "mango.svg"`. For a layout: `layouts/img/` and `<img src="img/frame.png">`.
2. **A link**: `"img": "https://example.org/mango.jpg"`, in a layout `<img src="https://...">` or `url(https://...)`. GitHub fetches the picture **once**, makes it smaller when it is heavy (up to 8 MB), and packs it into this class. The phones of the children never ask the other site, and the picture stays when the other site is gone. To take a new version of the picture, change the link, for example by `?2` at its end.

The link must be the address **of the picture itself**. Test: opened in the browser, it shows nothing but the picture. Links to a page with a picture, to Google search, Google Drive, Instagram or Pinterest open a web page, and the check says so. SVG is best: it is only text, sharp on every phone, and an AI can write it itself.

Use only pictures that everybody may use (own drawings, public domain, CC0). A picture from a search is somebody's property.

On a phone without internet that has never seen the question the picture can be missing. The question is then shown without it.

## The design of the question page

`layouts/mcq.html` is only HTML and CSS and is only for class 6. You are completely free in it: where the picture is, how the answers look, colours, shapes, movement. **No scripts.** The app fills it in and does everything else (voice, touch, right and wrong, points).

| Write | The app does | When it is missing |
|---|---|---|
| `data-show="big"` | puts the question in. `____` becomes a dashed box and after the answer the right word (`.gap`, `.gap.full`) | **the child sees no question. The check refuses it** |
| `data-answer` on exactly **one** block | is repeated for every answer, and a touch on it answers | **nobody can answer. The check refuses it** |
| `data-show="answer"` inside of it | the text of the answer | **empty buttons. The check refuses it** |
| `<img data-show="img">` | the picture of the question | "Look at the picture" without a picture. The check refuses it |
| `data-show="do"` | what has to be done: "Choose the meaning" | the child does not know what is asked |
| `data-show="mean"`, `data-show="text"` | the second line and an ordinary line | some questions lose a line that is needed |
| `data-say` | a touch on it reads the question aloud, a second touch ends it | a child that can not read well is lost |
| `data-show="number"` or `"letter"` inside of `data-answer` | 1, 2, 3, 4 or A, B, C, D | nothing, it is only decoration |

What a question does not have is hidden by itself, with its block when the block has `data-show`. So never build a frame that looks broken when the picture or the second line is not there: use `body.has-img`, `body.has-mean`, `body.has-text`.

Classes that the app sets, for your CSS:

| Class | When |
|---|---|
| `body.told` | the child has answered |
| `[data-answer].right`, `.wrong`, `.rest` | after the answer: the right one, the wrong one that was chosen, all others |
| `body.has-img`, `body.has-mean`, `body.has-text` | the question has it |
| `body.short` | all answers are short: they fit two in a row |
| `body.of-2`, `.of-3`, `.of-4` | how many answers there are |
| `body.dark` | the child uses the dark look |

Every answer also has `--n` (0, 1, 2, 3) for effects one after the other: `animation-delay: calc(var(--n) * 80ms)`.

Colours: `var(--hue)` the subject, `var(--deep)` the same darker, `var(--pale)` very light, `var(--slab)` cards, `var(--ink)` writing, `var(--mute)` small writing, `var(--right)`, `var(--wrong)`, and `var(--a)` to `var(--d)`, four friendly colours. `var(--big)` and `var(--answer)` are sizes that fit to the length of the text. The page is as wide as the phone (320 to 430 px) and as high as it needs to be. A thing to touch is at least 56 px high.

For a special kind of question make a second page, for example `layouts/two-pictures.html`, and write `"layout": "two-pictures"` in the question.

### Another look, step by step

1. Read `layouts/mcq.html` of this class. Keep a copy of the old text for the case that the owner does not like the new one.
2. Begin with this page. It is small, complete and works:

```html
<style>
  body { padding: 6px 8px 14px }
  .card { position: relative; background: var(--slab); border-radius: 24px; padding: 18px }
  .do { color: var(--hue); font-weight: 800 }
  .pic { display: block; margin: 8px auto; height: 170px; max-width: 100%; object-fit: contain }
  .mean { color: var(--mute) }
  .say { position: absolute; right: 12px; top: 10px; width: 56px; height: 56px; border-radius: 50%; background: var(--hue); color: #fff; font-size: 24px; line-height: 56px; text-align: center }
  .answers { display: grid; gap: 12px; margin-top: 16px } .short .answers { grid-template-columns: 1fr 1fr }
  .answer { min-height: 62px; padding: 12px 16px; border-radius: 18px; background: var(--slab); border: 3px solid var(--hue) }
  .told .right { background: var(--right); border-color: var(--right); color: #fff }
  .told .wrong { background: var(--wrong); border-color: var(--wrong); color: #fff }
  .told .rest { opacity: .45 }
</style>
<div class="card">
  <div class="do" data-show="do"></div>
  <img class="pic" data-show="img" alt="">
  <div data-show="big"></div>
  <div class="mean" data-show="mean"></div>
  <div class="mean" data-show="text"></div>
  <div class="say" data-say>&#9654;</div>
</div>
<div class="answers">
  <div class="answer" data-answer><span data-show="answer"></span></div>
</div>
```

3. Change colours, shapes, order, pictures and movement. Think of all these cases: with and without picture, two, three and four answers, very short and very long answers (`body.short`), bright and dark look, before and after the answer.
4. `.told .right` and `.told .wrong` must look clearly different, not only by colour: the child learns from this moment.
5. Commit, wait for the green run, tell the owner to close the app and open it again.

### What does not work in a layout

| Do not use | Because |
|---|---|
| `<script>`, `onclick=...` | the app runs only its own script. The check refuses it |
| `<html>`, `<head>`, `<body>`, `<link>`, `<iframe>`, `<form>`, `<input>`, `<a>`, `<video>` | the page is one part of a page of the app. The check refuses it |
| `100vh` and other sizes in `vh` | the page is as high as its content: it would grow without end. The check refuses it |
| `position: fixed` | the same. `absolute` inside of a block with `position: relative` is fine |
| fonts from the internet, `@import`, `@font-face` | they do not load. The font of the app is there already, with Hindi, in the weights 600 and 800 |
| movement of `height`, `margin` or `padding` | the height is measured only when the question comes, when the picture is there and after the answer. Move with `transform` and `opacity` |
| scrolling or anything wider than the page | it is cut off |
| very new CSS (`:has()`, nesting, `@container`) | old phones do not know it |
| two blocks with `data-answer` | the app takes only one and repeats it |


## Safety: what must never be removed, and what must never come in

**Never remove or change**

| What | What would happen |
|---|---|
| the numbers `n`, `001-`, `01.json` and what they stand for | the memory of every child points to them. Wrong questions come back, learned ones are lost. **The check sees gaps, but it can not see that a number got another meaning** |
| a question, a main point or a topic that is there | the same. Improve it in its place |
| `id` and `series` in `subject.json` | all children of this class begin the subject from the very first level |
| `layouts/mcq.html` | no question can be shown. Change it, never delete it |
| `learn`, `more`, `ask`, `yes`, `no`, and `big` in them | the app has nothing to teach or to ask. The check refuses it |
| `class.json` | the app no longer knows which class and state this is |
| `tools/build.py` and `.github/` | then nothing is checked any more, or nothing reaches the phones |
| the branch `live` | it is made by GitHub. What you write there is gone after the next change |

**Never put in**

- Names, photos, phone numbers or addresses of children, teachers or schools. This repository can be read by everybody.
- Passwords, keys, links that collect data.
- Scripts and links to websites. The only link that is allowed is one to a picture.
- Pictures or texts that belong to somebody else.
- More than 16 main points in a topic, more than 11 questions in a main point, pictures over 200 KB as a file.
- Hundreds of changed files in one commit when a few would do: every changed main point is loaded again by every phone.

Something went wrong all the same? In GitHub open the last commit and choose *Revert*. After the green run the children have the old state again. Never repair by deleting.

## Working in steps

1. Read `subject.json` of the subject and the last two topics, so that yours fits to them.
2. Write `topic.json`, then the 16 main points as a list, then `learn`, `more` and the questions of each.
3. `python tools/build.py --check`, repair, repeat until it says "Everything is right".
4. Read ten questions like a child of class 6: is there only one right answer? Is every word known?
5. One change, one commit, with a sentence that says what is new.
