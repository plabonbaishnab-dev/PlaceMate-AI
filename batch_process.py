
# import pandas as pd
# import joblib
# from pathlib import Path

# from extract_information import extract_information

# # Load trained classifier
# model = joblib.load("models/email_classifier.joblib")

# # Load unseen testing emails
# df = pd.read_csv("dataset/sample_new_emails.csv")

# results = []

# for _, row in df.iterrows():

#     subject = row["subject"]
#     body = row["body"]

#     # Predict category
#     prediction = model.predict([subject + " " + body])[0]

#     # Compare against actual label
#     actual = row["true_label"]

#     result = {
#         "subject": subject,
#         "actual": actual,
#         "predicted": prediction,
#         "correct": actual == prediction
#     }

#     results.append(result)

#     print("\n" + "=" * 60)
#     print("Subject:", subject)
#     print("Actual:", actual)
#     print("Predicted:", prediction)

#     # Extract information only from placement emails
#     if prediction == "Placement":

#         company, role, dates = extract_information(subject, body)

#         result.update({
#             "company": company,
#             "job_role": role,
#             "application_deadline": dates["Application Deadline"],
#             "assessment_date": dates["Assessment Date"],
#             "interview_date": dates["Interview Date"]
#         })

# # Save classification results
# results_dir = Path("results")
# results_dir.mkdir(exist_ok=True)

# results_df = pd.DataFrame(results)

# results_df.to_csv(
#     results_dir / "batch_predictions.csv",
#     index=False
# )

# # Save extracted placement opportunities
# placement_results = results_df[
#     results_df["predicted"] == "Placement"
# ]

# placement_results.to_csv(
#     results_dir / "extracted_events.csv",
#     index=False
# )

# # Display evaluation
# print("\n" + "=" * 60)
# print("BATCH PROCESSING SUMMARY")
# print("=" * 60)

# print("Total emails:", len(results_df))
# print("Correct predictions:", results_df["correct"].sum())
# print("Incorrect predictions:", (~results_df["correct"]).sum())

# print("\nResults saved successfully!")
