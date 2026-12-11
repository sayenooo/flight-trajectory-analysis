"""Verify retained geometry matrix and source-order provenance without rebuilding."""
import json
from pathlib import Path
import numpy as np
import pandas as pd
from run_pipeline import matrix_is_current

assert matrix_is_current(), "Retained matrix provenance or flight order mismatch"
root=Path("data/lhr_fra_hausdorff")
a=np.load(root/"hausdorff_distance_matrix_km.npy",allow_pickle=False)
ids=pd.read_csv(root/"hausdorff_flight_ids.csv")
assert a.shape==(309,309)
assert len(ids)==309 and ids.flight_id.is_unique
assert np.isfinite(a).all() and np.all(a>=0)
np.testing.assert_allclose(a,a.T,rtol=0,atol=1e-9)
np.testing.assert_allclose(np.diag(a),0,rtol=0,atol=1e-9)
receipt={"scope":"Retained prepared dataset and matrix; raw LFS source not rebuilt","flights":len(ids),"matrix_shape":list(a.shape),"symmetric":True,"zero_diagonal":True,"provenance":True}
Path("matrix-ci-receipt.json").write_text(json.dumps(receipt,indent=2)+"\n")
print(json.dumps(receipt))
