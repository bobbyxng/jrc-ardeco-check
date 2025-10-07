import pandas as pd

REST_VERSION = 2021
YEAR = 2019
DIRS = ["20250508", "20251007"]
CODES = ["SNPTD", "SUVGDP"]

LEVEL_ID = 3
GROUPER = ["TERRITORY_ID"]


def extract_key_data(dir, code, year=YEAR, rest_version=REST_VERSION, unit=None):
    path = f"{dir}/ARDECO-{code}.{rest_version}.table.csv"
    df = pd.read_csv(path)
    df = df.query("(LEVEL_ID == 3) & (UNIT == @unit)").copy()  # ensure copy
    df["country"] = df["TERRITORY_ID"].str.slice(0, 2)
    df = df[["country", str(year)]].groupby("country").sum()
    return df

# SNPTD comparison
snptd_before = extract_key_data(DIRS[0], CODES[0], unit="Persons")
snptd_after = extract_key_data(DIRS[1], CODES[0], unit="NR")

snptd = snptd_before.merge(
    snptd_after, left_index=True, right_index=True, suffixes=("_before", "_after")
)


# Plot bar chart of snptd changes
ax = snptd.plot.bar(
    figsize=(12, 5), title="SNPTD changes between REST versions",
)
ax.set_ylabel("SNPTD")
ax.set_xlabel("Country")

# SUVGDP comparison
suvgdp_before = extract_key_data(DIRS[0], CODES[1], unit="EUR")
suvgdp_after = extract_key_data(DIRS[1], CODES[1], unit="EUR")
suvgdp = suvgdp_before.merge(
    suvgdp_after, left_index=True, right_index=True, suffixes=("_before", "_after")
)
# Plot bar chart of suvgdp changes
ax = suvgdp.plot.bar(
    figsize=(12, 5), title="SUVGDP changes between REST versions",
)
ax.set_ylabel("SUVGDP")
ax.set_xlabel("Country")

