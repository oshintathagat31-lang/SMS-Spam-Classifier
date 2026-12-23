
import streamlit as st
import joblib

model = joblib.load("spam_model.pkl")
vectorizer = joblib.load("tfidf_vectorizer.pkl")

st.title("📩 Spam Message Classifier")
st.write("Enter a message below to check whether it is spam or not.")

message = st.text_area("Enter your SMS message:")

if st.button("Check Message"):
    if message.strip() == "":
        st.warning("Please enter a message first.")
    else:
        message_tfidf = vectorizer.transform([message])
        prediction = model.predict(message_tfidf)
        

        if prediction[0] == 1:
            st.error("🚨 This message is SPAM!")
        else:
            st.success("✅ This message is NOT SPAM.")
