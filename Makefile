.PHONY: test assemble-spec run-copy run-rol run-vector

test:
	PYTHONPATH=src python3 -m unittest discover -s tests -v

assemble-spec:
	mkdir -p work
	./run.sh uvm.cli_assembler examples/specification.csv work/specification.bin --test-mode

run-copy:
	mkdir -p work
	./run.sh uvm.cli_assembler examples/copy_array.csv work/copy.bin
	./run.sh uvm.cli_interpreter work/copy.bin work/copy.dump.csv --range 300:308

run-rol:
	mkdir -p work
	./run.sh uvm.cli_assembler examples/rol_demo.csv work/rol.bin
	./run.sh uvm.cli_interpreter work/rol.bin work/rol.dump.csv --range 400:402

run-vector:
	mkdir -p work
	./run.sh uvm.cli_assembler examples/vector_rol.csv work/vector.bin
	./run.sh uvm.cli_interpreter work/vector.bin work/vector.dump.csv --range 200:208
