from pathlib import Path
import pandas as pd

def main():
    file = Path(__file__).with_name("student_marks.csv")
    df = pd.read_csv(file)
    subjects = ["python", "sql", "mathematics"]

    print("\\nSTUDENT RECORDS")
    print(df.to_string(index=False))

    df["average"] = df[subjects].mean(axis=1)
    df["result"] = df["average"].apply(
        lambda mark: "Pass" if mark >= 70 else "Needs Improvement"
    )

    print("\\nSTUDENT PERFORMANCE")
    print(df[["student_name", "department", "average", "result"]]
          .sort_values("average", ascending=False).to_string(index=False))

    print("\\nSUBJECT AVERAGES")
    print(df[subjects].mean().round(2))

    top = df.loc[df["average"].idxmax()]
    print(f"\\nTop scorer: {top['student_name']} ({top['average']:.2f})")

    output = file.with_name("student_analysis_output.csv")
    df.to_csv(output, index=False)
    print(f"Saved results to {output.name}")

if __name__ == "__main__":
    main()
