import pandas as pd
import numpy as np #The libraries needed for the conversion 

INPUT_CSV = "insect_growth.csv" #Import the correct data set 
TREATMENTS = ["Low", "Moderate", "High"]
MEASUREMENT_DAYS = [0, 7, 14, 21] 

def load_data(filename): #Pretty much the same as previous python script and R
    df = pd.read_csv(filename)

    #columns = [ - Indentation error so code wouldn't run
    columns = [
        "individual", "treatment", "mass_day0",
        "mass_day7", "mass_day14", "mass_day21"
    ]

    missing = set(columns) - set(df.columns)

    if len(missing) > 0:
        #raise Error("Missing columns")
	raise ValueError("Missing columns") #Once again indentation error
    if df["individual"].duplicated().any():
        raise ValueError("Duplicate individuals found")

    mass_columns = [
        "mass_day0", "mass_day7",
        "mass_day14", "mass_day21"
    ]

    for column in mass_columns:
        #if not pd.types.numeric_dtype(df[column]):
        if not pd.api.types.is_numeric_dtype(df[column]):
            raise ValueError("columns must be numeric")

    return df
#Reshape data section
 
def reshape_data(df):
    long_data = df.melt( #Had to change indentations because they actually matter on python vs R
    id_vars=["individual", "treatment"],
    var_name="day",
    value_name="mass_mg" #same as the error in the og script need to ensure it remains mass_mg
)
    long_data["day"] = long_data["day"].str.replace("mass_day", "").astype(int)
    return long_data #Had to do this to convert the data from strings to integers so that the data can be used for calculations (Initially forgot)

def clean_data(df):
    df = df[df["treatment"].isin(TREATMENTS)]
    df = df[df["day"].isin(MEASUREMENT_DAYS)]
    df = df.dropna(subset=["mass_mg"])
    df = df[df["mass_mg"] > 0]
    df = df.sort_values(["treatment", "individual", "day"])

    return df

def calculate_summary(df):
    summary = df.groupby(["treatment", "day"])

    summary = summary.agg( #Originally had this as closed brackets
        #mean_mass("mass_mg", "mean"), - missing the =
        mean_mass=("mass_mg", "mean"),
        sd_mass=("mass_mg", "std"),
        n=("mass_mg", "count") #Forgot to define these functions
    )

    summary = summary.reset_index()
    summary["sem"] = summary["sd_mass"] / np.sqrt(summary["n"]) #Standard error calculation similar to previous Python script where it was a silent error

    summary = summary.sort_values(["treatment", "day"])
    return summary

def calculate_growth(df):
    growth_data = df[df["day"].isin([0, 21])] #Need .isin to check whether a column is present

    growth_data = growth_data.pivot(
        index=["individual", "treatment"],
        columns="day",
        values="mass_mg"
    )

    growth_data = growth_data.reset_index() #The below is done so that the reshaped columns/data gets renamed to day0 and day21 instead of 0 and 21 like in the R script 
    growth_data = growth_data.rename(columns={0: "day0", 21: "day21"})
    growth_data = growth_data.dropna(subset=["day0", "day21"]) 

def summarise_growth(df):
    growth_summary = df.groupby("treatment")

def reshape_summary(summary):
    mean_data = summary[["treatment", "day", "mean_mass"]]

    wide_summary = mean_data.pivot(
        index="day",
        columns="treatment",
        values="mean_mass"
    )

    wide_summary = wide_summary.reset_index()
    wide_summary = wide_summary.sort_values("day")

def export_results(long_data, summary, growth_data, growth_summary, reshaped):
    long_data.to_csv(OUTPUT_LONG, index=False)
