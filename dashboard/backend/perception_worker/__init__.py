"""The dashboard's perception worker: a separate process the backend starts
only while at least one perception function is switched on (Perception page).

The backend process itself imports no image stack (tests/test_perception.py);
``protocol`` is the only module it shares with the worker.
"""
