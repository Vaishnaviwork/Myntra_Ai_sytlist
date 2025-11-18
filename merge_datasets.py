import pandas as pd
from rapidfuzz import process, fuzz
from category_mapping import classify_category

STYLES_FILE = r"data/styles_clean.csv"
MYNTRA_FILE = r"data/myntra_products_clean.csv"
OUTPUT_FILE = r"data/merged_products.csv"

def merge_datasets():
    print("Loading datasets...")
    styles = pd.read_csv(STYLES_FILE)
    myntra = pd.read_csv(MYNTRA_FILE)

    print(f"Styles: {len(styles)} rows")
    print(f"Myntra: {len(myntra)} rows\n")

    # Lowercase product names
    styles["productDisplayName_clean"] = styles["productDisplayName"].str.lower()
    myntra["name_clean"] = myntra["name"].str.lower()

    merged_rows = []

    print("Matching products... (approx 1–2 minutes)")
    for i, row in styles.iterrows():
        style_name = row["productDisplayName_clean"]

        # fuzzy match
        match, score, idx = process.extractOne(
            style_name,
            myntra["name_clean"],
            scorer=fuzz.partial_ratio
        )

        if score >= 70:  # threshold
            myntra_row = myntra.iloc[idx]

            row_dict = {
                # from myntra clean file
                "id": myntra_row.get("id"),
                "name": myntra_row.get("name"),
                "img": myntra_row.get("img"),
                "price": myntra_row.get("price"),
                "mrp": myntra_row.get("mrp"),
                "rating": myntra_row.get("rating"),
                "discount": myntra_row.get("discount"),
                "purl": myntra_row.get("purl"),
                "category_myntra": myntra_row.get("category"),

                # from styles clean file
                "gender": row.get("gender"),
                "masterCategory": row.get("masterCategory"),
                "subCategory": row.get("subCategory"),
                "articleType": row.get("articleType"),
                "baseColour": row.get("baseColour"),
                "season": row.get("season"),
                "usage": row.get("usage"),
                "year": row.get("year"),
                "cleanCategory_styles": row.get("cleanCategory"),

                # final merged category
                "cleanCategory_final": classify_category(
                    myntra_row.get("name", ""),
                    row.get("subCategory", ""),
                    row.get("articleType", "")
                )
            }

            merged_rows.append(row_dict)

    merged_df = pd.DataFrame(merged_rows)
    merged_df.to_csv(OUTPUT_FILE, index=False)

    print("\n✅ Merge complete!")
    print(f"Final merged dataset saved: {OUTPUT_FILE}")
    print(f"Total merged rows: {len(merged_df)}")

if __name__ == "__main__":
    merge_datasets()
