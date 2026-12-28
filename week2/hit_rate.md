# Retrieval results

Set | Method | Hit@1 | Hit@3
---|---|---:|---:
Original | MiniLM + FAISS | 15/15 (100.0%) | 15/15 (100.0%)
Original | TF-IDF | 15/15 (100.0%) | 15/15 (100.0%)
Sections | MiniLM + FAISS | 14/15 (93.3%) | 15/15 (100.0%)
Sections | TF-IDF | 13/15 (86.7%) | 14/15 (93.3%)

The original set has only two chunks, so Hit@3 always includes both. The eight sections provide a stricter test. IDs below are ordered best first.

## Original

Question | Expected | MiniLM + FAISS | TF-IDF
---|---|---|---
Why does marks[5] raise an IndexError for five students? | 1 | 1, 2 | 1, 2
How can I read the last score using a negative index? | 1 | 1, 2 | 1, 2
How do I save a copy before editing scores? | 1 | 1, 2 | 1, 2
Which method adds another student to the end? | 1 | 1, 2 | 1, 2
How is the class average calculated? | 1 | 1, 2 | 1, 2
Which scores exceed the mean of 78? | 1 | 1, 2 | 1, 2
Why should names stay paired with grades when sorting? | 1 | 1, 2 | 1, 2
What is the difference between sorted and sort? | 1 | 1, 2 | 1, 2
Which slice returns Pyt from Python? | 2 | 2, 1 | 2, 1
How does Python distinguish text from variable names? | 2 | 2, 1 | 2, 1
How can I remove extra spaces around a name? | 2 | 2, 1 | 2, 1
How can multiple gaps between words become one space? | 2 | 2, 1 | 2, 1
How do I compare labels regardless of uppercase or lowercase? | 2 | 2, 1 | 2, 1
Why should a search reject a blank query? | 2 | 2, 1 | 2, 1
Why does assigning a new letter to course[0] cause a TypeError? | 2 | 2, 1 | 2, 1

## Sections

Question | Expected | MiniLM + FAISS | TF-IDF
---|---|---|---
Why does marks[5] raise an IndexError for five students? | 1a | 1a, 1b, 1d | 1a, 1b, 1d
How can I read the last score using a negative index? | 1a | 1c, 1b, 1a | 1b, 1a, 1c
How do I save a copy before editing scores? | 1b | 1b, 1c, 1a | 1b, 1c, 1a
Which method adds another student to the end? | 1b | 1b, 1d, 1a | 1d, 2a, 2b
How is the class average calculated? | 1c | 1c, 1a, 1d | 1c, 1a, 1b
Which scores exceed the mean of 78? | 1c | 1c, 1b, 1a | 1c, 1b, 1a
Why should names stay paired with grades when sorting? | 1d | 1d, 1a, 2a | 1d, 2a, 1a
What is the difference between sorted and sort? | 1d | 1d, 1a, 2a | 1d, 1a, 1b
Which slice returns Pyt from Python? | 2a | 2a, 1b, 1a | 2a, 1b, 2c
How does Python distinguish text from variable names? | 2a | 2a, 2d, 2c | 2a, 2d, 2c
How can I remove extra spaces around a name? | 2b | 2b, 2c, 1d | 2b, 1a, 1b
How can multiple gaps between words become one space? | 2b | 2b, 2a, 1a | 2b, 1a, 1b
How do I compare labels regardless of uppercase or lowercase? | 2c | 2c, 1d, 2a | 2c, 1a, 1b
Why should a search reject a blank query? | 2c | 2c, 2d, 1d | 2c, 2d, 1a
Why does assigning a new letter to course[0] cause a TypeError? | 2d | 2d, 2a, 1a | 2d, 2a, 1d
