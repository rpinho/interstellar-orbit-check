"""Load grss's pure-Python observation processing (MPC fetch, Eggl+2020 debiasing, Veres+2017 weights).

The grss C++ extension does not link on this macOS build, so a stub stands in for it. Nothing from the
C++ propagator is used: dynamics and fitting are done with ASSIST in orbitfit.py.
"""
import sys, types
from unittest import mock
stub = mock.MagicMock()
sys.modules["grss.libgrss"] = stub
import grss  # noqa: E402
from grss.fit import fit_optical, fit_utils  # noqa: E402
