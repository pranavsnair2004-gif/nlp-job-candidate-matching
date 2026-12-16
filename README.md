# Job–Candidate Matching Engine

## Project Overview

This project implements an NLP-based recruitment system that ranks
candidate CVs according to their relevance to a given job description.
It also performs sentiment analysis on candidate feedback to identify
negative recruitment experiences.

## Repository Structure

| File | Description |
|------|-------------|
| demonlp.ipynb | Complete NLP pipeline and executable demonstration |
| synthetic_cvs.csv | 300 synthetic CVs across six job families |
| job_descriptions.csv | Six adapted job descriptions |
| skill_pairs_labelled.csv | 100 manually labelled skill pairs |
| generate_cvs.py | Synthetic CV generation script |
| requirements.txt | Python dependencies |
| README.md | Project documentation |

## Methods Implemented

- Text preprocessing and lemmatisation using spaCy
- TF-IDF text representation
- Word2Vec using CBOW and Skip-gram
- Mean and TF-IDF-weighted pooling
- Levenshtein and Trigram Jaccard similarity
- Cosine similarity and skill-based ranking
- Linear SVM implemented from scratch
- Feed-forward neural network using PyTorch
- Candidate feedback sentiment analysis

## How to Run in Google Colab

1. Open demonlp.ipynb in Google Colab.
2. Create a folder named NLP_Project in Google Drive.
3. Upload the following files into My Drive/NLP_Project:
   - synthetic_cvs.csv
   - job_descriptions.csv
   - skill_pairs_labelled.csv
4. Mount Google Drive using the first notebook cell.
5. Install the dependencies listed in requirements.txt.
6. Run the notebook from top to bottom using Runtime → Run all.
7. Modify the new_jd variable in C8 to test a different job description.

The notebook includes installation cells for Gensim and the
spaCy English language model.

## Dataset and Experimental Design

- Synthetic CVs: 300
- Job families: 6
- Job descriptions: 6
- CV–JD pairs: 1,800
- Skill evaluation pairs: 100
- Synthetic feedback messages: 320
- Random seed: 42

Candidates were split before pairing to prevent data leakage.

| Split | Candidates | Pairs |
|-------|------------|-------|
| Training | 210 | 1260 |
| Validation | 45 | 270 |
| Testing | 45 | 270 |

Job-family agreement was used as a proxy for candidate relevance.
Synthetic feedback was split by scenario.

## Key Results

| Evaluation Metric | Result |
|-------------------|--------|
| TF-IDF Test Precision@10 | 0.350 |
| Word2Vec Test Precision@10 | 0.350 |
| Fused Ranking Precision@10 | 0.533 |
| Fused Ranking NDCG@10 | 0.736 |
| Scratch SVM Accuracy | 86.30% |
| Neural Network Accuracy | 92.22% |
| Neural Network Macro-F1 | 0.8561 |
| Best Sentiment Macro-F1 | 0.619 |

## Reproducibility

Random seeds were fixed for data splitting and model training.
Word2Vec was trained using a single worker to improve reproducibility.

The synthetic CV dataset can be regenerated using generate_cvs.py.
The sentiment dataset is generated within the notebook.

Training times may vary depending on the execution environment.

## Limitations

The dataset contains synthetic CVs and feedback messages.
Job-family agreement is an approximate measure of relevance.
The same job descriptions are reused across candidate splits.

The results therefore have limited generalisability to real-world
recruitment decisions.

## AI Usage Declaration

ChatGPT was used for dataset preparation, initial skill-labelling
assistance, coding support, debugging, conceptual clarification,
interpretation of results and documentation.

All 100 skill pairs were manually labelled for the final evaluation.

The core NLP pipeline uses TF-IDF, self-trained Word2Vec,
a linear SVM and a feed-forward neural network.
No pretrained transformer embeddings or external embedding APIs
were used in the core pipeline.

## Author

Pranav Sujit Nair

MSc Applied Data Science and Artificial Intelligence  
SRH University Hamburg  
Module: Natural Language Processing
