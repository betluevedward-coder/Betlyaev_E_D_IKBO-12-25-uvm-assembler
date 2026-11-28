.PHONY: install test assemble run clean

install:
	pip install pytest

test:
	pytest tests/ -v

assemble:
	python -m src.assembler tests/test1.asm out.bin --test

run:
	python -m src.interpreter out.bin dump.xml 0 256

clean:
	rm -rf __pycache__ src/__pycache__ tests/__pycache__
	rm -f out.bin dump.xml