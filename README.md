# Job–Candidate Matching Engine

This coursework project ranks synthetic CVs for a job description and
classifies synthetic recruitment feedback as positive or negative.

## Run in Google Colab

1. Open `demonlp.ipynb` in Colab.
2. Put `synthetic_cvs.csv`, `job_descriptions.csv`, and
   `skill_pairs_labelled.csv` in `My Drive/NLP_Project`.
3. Run the Drive setup cell. For a fresh environment, install dependencies
   from `requirements.txt` and ensure the spaCy `en_core_web_sm` model is
   installed. The notebook includes a model download cell.
4. Run the notebook from top to bottom. In C8, change `new_jd` to rank
   candidates for another job description.

## Data and evaluation

The CVs are fictional. The job descriptions are AI-assisted adaptations of
public postings, with source links recorded in the CSV. A same-family
CV–job pair is labelled positive as a proxy for relevance. Candidates are
split before pairing, using seed 42. Feedback is synthetic and split by
scenario.

The shortlist uses Word2Vec cosine similarity and skill coverage for
ranking. It displays the neural network output separately. Results on
synthetic data do not establish performance on real applicants.

## AI Prompt

Act as a senior NLP engineer and academic mentor. Guide me through the development of a Job–Candidate Matching Engine using the NLP techniques covered in my university module. Assist me with synthetic dataset preparation, text preprocessing, TF-IDF, Word2Vec, skill matching, document ranking, linear SVM implementation, neural networks and sentiment analysis. Help me understand the underlying mathematical concepts, debug implementation errors, interpret experimental results and improve the clarity of my report. Ensure that the project follows the assessment guidelines, maintains reproducibility and avoids prohibited pretrained transformer models and external embedding APIs.
