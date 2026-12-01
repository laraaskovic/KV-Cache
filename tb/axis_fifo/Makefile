# Run with: make                 (Verilator, DEPTH=4)
#           make DEPTH=16        (another depth; must be a power of 2)
#           make SIM=icarus
#           make all-depths      (DEPTH = 2, 4 and 16)
SIM ?= verilator
DEPTH ?= 4
TOPLEVEL_LANG = verilog
VERILOG_SOURCES = $(PWD)/../../rtl/common/axis_fifo.sv
TOPLEVEL = axis_fifo
MODULE = test_axis_fifo
SIM_BUILD = sim_build_d$(DEPTH)
ifeq ($(SIM),icarus)
COMPILE_ARGS += -g2012 -Paxis_fifo.DEPTH=$(DEPTH)
else
EXTRA_ARGS += -GDEPTH=$(DEPTH)
endif
include $(shell cocotb-config --makefiles)/Makefile.sim

all-depths:
	$(MAKE) DEPTH=2 && $(MAKE) DEPTH=4 && $(MAKE) DEPTH=16
.PHONY: all-depths
