# Run with: make            (Verilator)
#           make SIM=icarus (Icarus, the backup simulator)
SIM ?= verilator
TOPLEVEL_LANG = verilog
VERILOG_SOURCES = $(PWD)/../../rtl/common/skid_buffer.sv
TOPLEVEL = skid_buffer
MODULE = test_skid_buffer
ifeq ($(SIM),icarus)
COMPILE_ARGS += -g2012
endif
include $(shell cocotb-config --makefiles)/Makefile.sim
