# Spam Message Classifier

A beginner-friendly machine learning project that classifies SMS
messages as **spam** or **not spam (ham)**. The app uses a trained
Multinomial Naive Bayes model and TF-IDF text features, with a simple
Streamlit interface.

[▶️ Watch the Demo](https://github.com/oshintathagat31-lang/SMS-Spam-Classifier/blob/main/demo.mp4)
Once you open the link, click - View raw to view the video

## Features

-   Enter an SMS message and receive a spam/not-spam prediction.
-   Uses TF-IDF to convert text into numerical features.
-   Uses a trained Multinomial Naive Bayes classifier.
-   Displays a clear result in a Streamlit web app.

## Technologies Used

-   Python
-   Pandas
-   Scikit-learn
-   Joblib
-   Streamlit

## Project Files

Make sure the required files are together in your project folder:

``` text
Spam_message_Classifier/
├── app.py
├── spam_model.pkl
├── tfidf_vectorizer.pkl
└── SMSSpamCollection
```

`SMSSpamCollection` is the dataset file used during model training. It
is not required to run the app if the trained `.pkl` files are already
available. The two `.pkl` files must be present for the app to load the
model and vectorizer.

## Dataset

The project uses the SMS Spam Collection dataset. The data is read as a
tab-separated file with two columns:

-   `label`: `ham` or `spam`
-   `message`: the SMS text

Duplicate rows were removed before training. The labels were mapped to
numeric values:

-   `ham` → `0`
-   `spam` → `1`

The data was split into training and test sets using an 80/20 split with
stratification.

## Machine Learning Workflow

1.  Load the SMS dataset.
2.  Remove duplicate rows.
3.  Separate the messages and labels.
4.  Convert labels to numeric values.
5.  Split the data into training and test sets.
6.  Fit a `TfidfVectorizer` on the training messages and transform the
    test messages.
7.  Train a `MultinomialNB` classifier with `alpha=0.5`.
8.  Evaluate the model using accuracy, precision, recall, and a
    confusion matrix.
9.  Save the trained model and vectorizer using Joblib.
10. Load those saved files in the Streamlit app to classify entered
    messages.

## Model Evaluation

On the project's recorded test split, the model achieved approximately
**96.9% accuracy**.

For the spam class, the recorded evaluation was approximately:

-   **Precision:** 100%
-   **Recall:** 75.6%
-   **F1-score:** 86%

The model correctly identified 99 of 131 spam messages in that test set
and missed 32. These results show that overall accuracy alone does not
tell the whole story: the model can still fail to identify some spam
messages.

Results may vary if the dataset, split, preprocessing, or model settings
change.

## Setup and Run

### 1. Install Python

Install a compatible version of Python, then open a terminal in the
project folder.

### 2. Install the required packages

``` bash
python -m pip install streamlit joblib scikit-learn pandas
```

### 3. Check the model files

Confirm that these files are in the same folder as `app.py`:

-   `spam_model.pkl`
-   `tfidf_vectorizer.pkl`

### 4. Start the app

Run:

``` bash
streamlit run app.py
```

Streamlit will print a local URL in the terminal. Open that URL in your
browser.

**Important:** Run the app with `streamlit run app.py`, not
`python app.py`.

## How to Use

1.  Open the app in your browser.
2.  Enter or paste an SMS message in the text area.
3.  Click **Check Message**.
4.  Read the result shown by the app.

A "not spam" prediction does not guarantee that a message is safe. Be
cautious with unexpected links, requests for money, passwords, or
personal information.

## Limitations

-   The model can miss spam messages, especially wording that differs
    from its training examples.
-   A message predicted as not spam is not guaranteed to be legitimate
    or safe.
-   Test results on a single dataset do not guarantee performance on all
    real-world messages.
-   The model is a learning project and should not be treated as a
    security product.

## Possible Future Improvements

-   Test on more varied and recent SMS examples.
-   Improve detection of subtle or newly worded spam.
-   Evaluate false positives and false negatives on a separate test set.
-   Add automated tests and improve input validation.
-   Add optional confidence information, while making clear that model
    probabilities are not guarantees.

## Acknowledgements

This project uses the SMS Spam Collection dataset and open-source Python
machine learning tools, including Scikit-learn and Streamlit.
