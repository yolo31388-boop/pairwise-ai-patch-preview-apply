import pytest
import ai.patchapply as mod

CASES = [
    ("pta_transaction_apply", (1,)),
    ("pta_content_anchor", (1,)),
    ("pta_snapshot_rollback", (1,)),
    ("pta_fingerprint_dedup", (1,)),
    ("pta_threeway_merge", (1,)),
    ("pta_partial_report", (1,)),
    ("load_patchapply", (1,)),
    ("build_patchapply", (1,)),
    ("render_patchapply", (1,)),
    ("validate_patchapply", (1,)),
    ("metrics_patchapply", (1,)),
    ("audit_patchapply", (1,)),
    ("fallback_patchapply", (1,)),
    ("determinism_patchapply", (1,)),
    ("replay_patchapply", (1,)),
]

@pytest.mark.parametrize("fn_name,args", CASES)
def test_contract(fn_name, args):
    fn = getattr(mod, fn_name)
    assert fn(*args) is not None
