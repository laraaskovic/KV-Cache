# Run with: make            (Verilator)
#           make SIM=icarus (Icarus, the backup simulator)
SIM ?= verilator
TOPLEVEL_LANG = verilog
VERILOG_SOURCES = $(PWD)/counter.sv
TOPLEVEL = counter
MODULE = test_counter
ifeq ($(SIM),icarus)
COMPILE_ARGS += -g2012
endif
include $(shell cocotb-config --makefiles)/Makefile.sim
