"""Tiny test runner shared by the practice problems. You don't need to edit this."""
import copy


def _short(value, limit=70):
    text = repr(value)
    return text if len(text) <= limit else text[: limit - 3] + "..."


def run(fn, tests, normalize=None, quiet=False):
    normalize = normalize or (lambda v: v)
    passed = 0
    for i, (args, expected) in enumerate(tests, 1):
        try:
            got = fn(*copy.deepcopy(args))
            ok = normalize(got) == normalize(expected)
        except Exception as e:  # show the error as a failed test instead of crashing
            got, ok = f"{type(e).__name__}: {e}", False
        passed += ok
        if not quiet:
            print(f"  {'PASS' if ok else 'FAIL'}  test {i}: {fn.__name__}{_short(args)}")
            if not ok:
                print(f"          expected {_short(expected)}")
                print(f"          got      {_short(got)}")
    print(f"{passed}/{len(tests)} passed")
    return passed, len(tests)
