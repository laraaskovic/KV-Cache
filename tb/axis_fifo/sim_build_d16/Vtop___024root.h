// Verilated -*- C++ -*-
// DESCRIPTION: Verilator output: Design internal header
// See Vtop.h for the primary calling header

#ifndef VERILATED_VTOP___024ROOT_H_
#define VERILATED_VTOP___024ROOT_H_  // guard

#include "verilated.h"


class Vtop__Syms;

class alignas(VL_CACHE_LINE_BYTES) Vtop___024root final {
  public:

    // DESIGN SPECIFIC STATE
    VL_IN8(clk,0,0);
    VL_IN8(rst_n,0,0);
    VL_IN8(s_valid,0,0);
    VL_OUT8(s_ready,0,0);
    VL_OUT8(m_valid,0,0);
    VL_IN8(m_ready,0,0);
    VL_OUT8(full,0,0);
    VL_OUT8(empty,0,0);
    CData/*0:0*/ axis_fifo__DOT__clk;
    CData/*0:0*/ axis_fifo__DOT__rst_n;
    CData/*0:0*/ axis_fifo__DOT__s_valid;
    CData/*0:0*/ axis_fifo__DOT__s_ready;
    CData/*0:0*/ axis_fifo__DOT__m_valid;
    CData/*0:0*/ axis_fifo__DOT__m_ready;
    CData/*0:0*/ axis_fifo__DOT__full;
    CData/*0:0*/ axis_fifo__DOT__empty;
    CData/*4:0*/ axis_fifo__DOT__wr_ptr;
    CData/*4:0*/ axis_fifo__DOT__rd_ptr;
    CData/*0:0*/ __Vtrigprevexpr___TOP__axis_fifo__DOT__clk__0;
    VL_INW(s_data,255,0,8);
    VL_OUTW(m_data,255,0,8);
    VlWide<8>/*255:0*/ axis_fifo__DOT__s_data;
    VlWide<8>/*255:0*/ axis_fifo__DOT__m_data;
    VlUnpacked<VlWide<8>/*255:0*/, 16> axis_fifo__DOT__mem;
    VlUnpacked<QData/*63:0*/, 1> __VstlTriggered;
    VlUnpacked<QData/*63:0*/, 1> __VicoTriggered;
    VlUnpacked<QData/*63:0*/, 1> __VactTriggered;
    VlUnpacked<QData/*63:0*/, 1> __VnbaTriggered;

    // INTERNAL VARIABLES
    Vtop__Syms* vlSymsp;
    const char* vlNamep;

    // PARAMETERS
    static constexpr IData/*31:0*/ axis_fifo__DOT__W = 0x00000100U;
    static constexpr IData/*31:0*/ axis_fifo__DOT__DEPTH = 0x00000010U;
    static constexpr IData/*31:0*/ axis_fifo__DOT__AW = 4U;

    // CONSTRUCTORS
    Vtop___024root(Vtop__Syms* symsp, const char* namep);
    ~Vtop___024root();
    VL_UNCOPYABLE(Vtop___024root);

    // INTERNAL METHODS
    void __Vconfigure(bool first);
};


#endif  // guard
