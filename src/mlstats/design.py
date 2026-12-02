"""Design-matrix plumbing for tree-based models (notebooks 17-19).

This is encoding plumbing, not a concept the user writes: every categorical
level list is fixed here (never learned from a frame), so train and test always
get identical columns.
"""
import pandas as pd

from .features import ADDONS

PAYMENT_LEVELS = ["Bank transfer (automatic)", "Credit card (automatic)", "Electronic check", "Mailed check"]
PAYMENT_COLS = ["pay_bank_transfer", "pay_credit_card", "pay_electronic_check", "pay_mailed_check"]
NUMERIC_COLS = ["tenure", "MonthlyCharges", "TotalCharges", "SeniorCitizen", "addon_count", "charge_drift", "contract_num"]


def tree_design(df):
    """25 numeric columns for a tree, one per fact (no redundant dummy pairs).

    Needs the graduated features already added: `add_churn_features`
    (addon_count, charge_drift), `add_logit_features` (<addon>_yes flags) and
    `add_knn_features` (contract_num). Binary columns become one 0/1 column;
    InternetService becomes `dsl` and `fiber` (both 0 means no internet);
    PaymentMethod becomes four 0/1 columns.
    """
    X = df[NUMERIC_COLS].astype(float).copy()
    X["paperless"] = (df["PaperlessBilling"] == "Yes").astype(int)
    X["male"] = (df["gender"] == "Male").astype(int)
    X["partner"] = (df["Partner"] == "Yes").astype(int)
    X["dependents"] = (df["Dependents"] == "Yes").astype(int)
    X["phone"] = (df["PhoneService"] == "Yes").astype(int)
    X["multi_lines"] = (df["MultipleLines"] == "Yes").astype(int)
    for c in ADDONS:
        X[c + "_yes"] = df[c + "_yes"].astype(int)
    X["dsl"] = (df["InternetService"] == "DSL").astype(int)
    X["fiber"] = (df["InternetService"] == "Fiber optic").astype(int)
    for level, col in zip(PAYMENT_LEVELS, PAYMENT_COLS):
        X[col] = (df["PaymentMethod"] == level).astype(int)
    return X
