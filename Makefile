.PHONY: test assemble-spec run-copy

test:
	PYTHONPATH=src python3 -m unittest discover -s tests -v

assemble-spec:
	mkdir -p work
	./run.sh uvm.cli_assembler examples/specification.csv work/specification.bin --test-mode

run-copy:
	mkdir -p work
	./run.sh uvm.cli_assembler examples/copy_array.csv work/copy.bin
	./run.sh uvm.cli_interpreter work/copy.bin work/copy.dump.csv --range 300:308
