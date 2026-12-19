
# import joblib

# # Load trained model
# model = joblib.load("models/email_classifier.joblib")

# print("=" * 50)
# print("          PlaceMate AI - Email Classifier")
# print("=" * 50)

# # Get email details
# subject = input("\nEnter email subject: ")

# print("\nEnter email body (type END on a new line to finish):")

# body_lines = []

# while True:
#     line = input()

#     if line.strip() == "END":
#         break

#     body_lines.append(line)

# body = "\n".join(body_lines)

# # Prepare email
# email_text = subject + " " + body

# # Predict category
# prediction = model.predict([email_text])[0]

# # Display result
# print("\n" + "=" * 50)
# print("Classification Result:", prediction)
# print("=" * 50)
