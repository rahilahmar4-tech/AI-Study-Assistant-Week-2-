# Search that works

[Open the notebook in Colab](https://colab.research.google.com/github/rahilahmar4-tech/AI-Study-Assistant/blob/main/week2/notes-chatbot.ipynb) after uploading week2 to main. Run the cells in order. The first run downloads MiniLM.

## Run locally from the repository root

Keep the Week 1 chunks.json beside the week2 folder. Use a clean Python 3.12 environment.

```sh
python -m pip install -r week2/requirements.txt
python week2/retrieve.py
python week2/retrieve.py --query "How can I calculate the class average?"
```

## How search works

An embedding represents a passage or question as a list of numbers. MiniLM encodes both into the same space. Cosine similarity compares their directions. After normalizing each vector to length one, FAISS can compute that similarity with a dot product. TF-IDF gives more weight to words that are common in one passage and rare across the collection. It can miss paraphrases when the words differ. Equal TF-IDF scores keep the source order.

## Reading the results

Each row in questions.json pairs an expected section ID with a question. IDs 1 and 2 refer to Lists and Strings. Letters a through d follow the headings in reading order. The section test omits the shared practice instructions. The original test retains both full texts and uses the numeric part of each label. The script sets the model input limit to 512 tokens for the longer notes.

Hit@3 counts a question once if its expected ID appears anywhere in the first three results. Divide by 15 for the rate. See [the report](hit_rate.md) for every ranking. These questions cover just two pages, so results may differ on new subjects.
