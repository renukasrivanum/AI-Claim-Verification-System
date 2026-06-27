import pandas as pd

from PIL import Image

claims = pd.read_csv(
    r"C:\Users\renuk\Downloads\hackerrank-orchestrate-june26-main\hackerrank-orchestrate-june26-main\dataset\claims.csv"
)

first_row = claims.iloc[0]

print("User:", first_row["user_id"])
print("Object:", first_row["claim_object"])

image_paths = first_row["image_paths"].split(";")

print("\nImages:")
print(image_paths)

image_file = (
    r"C:\Users\renuk\Downloads\hackerrank-orchestrate-june26-main\hackerrank-orchestrate-june26-main\dataset\\"
    + image_paths[0]
)

print("\nOpening:")
print(image_file)

img = Image.open(image_file)

print("\nImage opened successfully!")
print("Size:", img.size)
print("Format:", img.format)


sample = pd.read_csv(r"C:\Users\renuk\Downloads\hackerrank-orchestrate-june26-main\hackerrank-orchestrate-june26-main\dataset/sample_claims.csv")

print(sample["claim_status"].value_counts())
print(sample["issue_type"].value_counts())
print(sample["risk_flags"].value_counts())
#import pandas as pd

#sample = pd.read_csv(r"C:\Users\renuk\Downloads\hackerrank-orchestrate-june26-main\hackerrank-orchestrate-june26-main\dataset\sample_claims.csv"
#)

for i in range(len(sample)):
    print("\n" + "="*50)
    print("CASE:", i+1)
    #print("================")
    print("STATUS:", sample.iloc[i]["claim_status"])
    print("ISSUE:", sample.iloc[i]["issue_type"])
    print("PART:", sample.iloc[i]["object_part"])
    print("RISK:", sample.iloc[i]["risk_flags"])
    print("IMAGE:", sample.iloc[i]["image_paths"])
    history = pd.read_csv( r"C:\Users\renuk\Downloads\hackerrank-orchestrate-june26-main\hackerrank-orchestrate-june26-main\dataset\user_history.csv")
    #print(history.head())
    evidence = pd.read_csv(r"C:\Users\renuk\Downloads\hackerrank-orchestrate-june26-main\hackerrank-orchestrate-june26-main\dataset\evidence_requirements.csv")
   # print(evidence)
   # print("CLAIM:")
   # print(sample.iloc[i]["user_claim"])
    for issue in sample["issue_type"].unique():
        print("\n==========")
        print(issue)
        print("==========")
        rows = sample[sample["issue_type"] == issue]

    for claim in rows["user_claim"].head(3):
        print(claim)
        print()
    for risk in sample["risk_flags"].unique():
        print(risk)


def predict_status(risk_flags, issue_type, image_paths):
    risk_flags = risk_flags.lower()
    issue_type = issue_type.lower()

    if issue_type == "none":
        return "contradicted"

    elif (
        "wrong_object" in risk_flags
        or "claim_mismatch" in risk_flags
    ):
        return "contradicted"
    elif "wrong_object" in risk :
        status = "not_enough_information"

    elif "claim_mismatch" in risk:
        status = "contradicted"


    elif (
        "damage_not_visible" in risk_flags
        or "wrong_angle" in risk_flags
        or "cropped" in risk_flags
    ):
        return "not_enough_information"

    else:
        return "supported"
    first_image = image_paths.split(";")[0]
    img = Image.open(first_image)
    print(img.size)
    img.show()
correct = 0

for i in range(len(sample)):

    actual = sample.iloc[i]["claim_status"]

    predicted = predict_status(sample.iloc[i]["risk_flags"],sample.iloc[i]["issue_type"],sample.iloc[i]["image_paths"])

    if actual == predicted:
        correct += 1

    print(
        f"Case {i+1}: "
        f"Actual={actual} "
        f"Predicted={predicted}"
    )

accuracy = correct / len(sample)

print("\nAccuracy:", accuracy)
  
for risk in sample["risk_flags"].unique():

    rows = sample[
        sample["risk_flags"] == risk
    ]

    print("\n", risk)

    print(
        rows["claim_status"]
        .value_counts()
    )
for i in range(len(sample)):

    actual = sample.iloc[i]["claim_status"]
    predicted = predict_status(sample.iloc[i]["risk_flags"],sample.iloc[i]["issue_type"],sample.iloc[i]["image_paths"])

    if actual != predicted:

        print("="*50)
        print("Case:", i+1)
        print("Actual:", actual)
        print("Predicted:", predicted)
        print("Risk:", sample.iloc[i]["risk_flags"])
        print("Issue:", sample.iloc[i]["issue_type"])
#import pandas as pd

#df = pd.read_csv(r"C:\Users\renuk\Downloads\hackerrank-orchestrate-june26-main\hackerrank-orchestrate-june26-main\dataset\output.csv")

#print("Rows =", len(df))
#import pandas as pd

#claims = pd.read_csv(
    r"C:\Users\renuk\Downloads\hackerrank-orchestrate-june26-main\hackerrank-orchestrate-june26-main\dataset\claims.csv"
#)

#print(len(claims))
results = []

for i in range(len(claims)):

    results.append({
        "user_id": claims.iloc[i]["user_id"],
        "image_paths": claims.iloc[i]["image_paths"],
        "user_claim": claims.iloc[i]["user_claim"],
        "claim_object": claims.iloc[i]["claim_object"],
        "evidence_standard_met": True,
        "evidence_standard_met_reason": "sufficient image",
        "risk_flags": "none",
        "issue_type": "unknown",
        "object_part": "unknown",
        "claim_status": "supported",
        "claim_status_justification": "rule based prediction",
        "supporting_image_ids": "img_1",
        "valid_image": True,
        "severity": "low"
    })
    output_df = pd.DataFrame(results)

    #print(output_df.shape)
#import pandas as pd
df = pd.read_csv(r"C:\Users\renuk\Downloads\hackerrank-orchestrate-june26-main\hackerrank-orchestrate-june26-main\dataset\output.csv")

#df = pd.read_csv("output.csv")

#print("Rows =", len(df))
#print(df.columns.tolist())
#print(output_df.shape)
#print(output_df.head())
#output_df = pd.DataFrame(results)

#output_df.to_csv(
   # r"C:\Users\renuk\Downloads\hackerrank-orchestrate-june26-main\hackerrank-orchestrate-june26-main\dataset\output.csv",
    #index=False
#)

#print("Saved Successfully")
#print(output_df.shape)
#print("Rows =", len(df))
#print(df.shape)
#df = pd.read_csv("dataset/output.csv")
print(df.shape)

