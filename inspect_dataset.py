
# import pandas as pd

# df = pd.read_csv("dataset/emails.csv")

# print("Dataset Shape:", df.shape)

# print("\nFirst 5 Emails:")
# print(df[["sender", "subject", "label"]].head())

# print("\nClass Distribution:")
# print(df["label"].value_counts())

# print("\nMissing Values:")
# print(df.isnull().sum())

# print("\nDuplicate Emails:")
# print(df.duplicated(subset=["subject", "body"]).sum())

# print("\nFULL EMAIL PREVIEW:")

# for index, row in df.head(2).iterrows():
#     print("\n" + "=" * 60)
#     print("SENDER:", row["sender"])
#     print("SUBJECT:", row["subject"])
#     print("LABEL:", row["label"])
#     print("\nBODY:\n", row["body"])
