.PHONY: test doctor

test:
	PYTHONPATH=src python3 -m unittest discover -s tests -v

doctor:
	PYTHONPATH=src python3 -m aletheia doctor
