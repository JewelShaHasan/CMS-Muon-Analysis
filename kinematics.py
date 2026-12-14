import numpy as np 


def calc_invariant_mass(df):
    E_tot = df["E1"] + df["E2"]
    px_tot = df["px1"] + df["px2"]
    py_tot = df["py1"] + df["py2"]
    pz_tot = df["pz1"] + df["pz2"]

    M_square = E_tot**2 - (px_tot**2 + py_tot**2 + pz_tot**2)

    M_clean = np.clip(M_square, 0, None)

    df["calculated_mass"] = np.sqrt(M_clean)

    return df
