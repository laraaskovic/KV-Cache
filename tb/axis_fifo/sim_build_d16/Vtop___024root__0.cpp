// Verilated -*- C++ -*-
// DESCRIPTION: Verilator output: Design implementation internals
// See Vtop.h for the primary calling header

#include "Vtop__pch.h"

void Vtop___024root___eval_sample(Vtop___024root* vlSelf) {
    VL_DEBUG_IF(VL_DBG_MSGF("+    Vtop___024root___eval_sample\n"); );
    Vtop__Syms* const __restrict vlSymsp VL_ATTR_UNUSED = vlSelf->vlSymsp;
    auto& vlSelfRef = std::ref(*vlSelf).get();
}

#ifdef VL_DEBUG
VL_ATTR_COLD void Vtop___024root___dump_triggers__ico(const VlUnpacked<QData/*63:0*/, 1> &triggers, const std::string &tag);
#endif  // VL_DEBUG
bool Vtop___024root___trigger_anySet__ico(const VlUnpacked<QData/*63:0*/, 1> &in);
void Vtop___024root___ico_sequent__TOP__0(Vtop___024root* vlSelf);

bool Vtop___024root___eval_ico(Vtop___024root* vlSelf, CData/*0:0*/ firstIteration) {
    VL_DEBUG_IF(VL_DBG_MSGF("+    Vtop___024root___eval_ico\n"); );
    Vtop__Syms* const __restrict vlSymsp VL_ATTR_UNUSED = vlSelf->vlSymsp;
    auto& vlSelfRef = std::ref(*vlSelf).get();
    // Locals
    CData/*0:0*/ __VicoExecute;
    // Body
    vlSelfRef.__VicoTriggered[0U] = ((0xfffffffffffffffeULL 
                                      & vlSelfRef.__VicoTriggered[0U]) 
                                     | (IData)((IData)(firstIteration)));
#ifdef VL_DEBUG
    if (VL_UNLIKELY(vlSymsp->_vm_contextp__->debug())) {
        Vtop___024root___dump_triggers__ico(vlSelfRef.__VicoTriggered, "ico"s);
    }
#endif
    __VicoExecute = Vtop___024root___trigger_anySet__ico(vlSelfRef.__VicoTriggered);
    if (__VicoExecute) {
        {
            // Inlined CFunc: _eval_body__ico
            if ((1ULL & vlSelfRef.__VicoTriggered[0U])) {
                Vtop___024root___ico_sequent__TOP__0(vlSelf);
            }
        }
    }
    return (__VicoExecute);
}

#ifdef VL_DEBUG
VL_ATTR_COLD void Vtop___024root___dump_triggers__act(const VlUnpacked<QData/*63:0*/, 1> &triggers, const std::string &tag);
#endif  // VL_DEBUG
void Vtop___024root___trigger_orInto__act_vec_vec(VlUnpacked<QData/*63:0*/, 1> &out, const VlUnpacked<QData/*63:0*/, 1> &in);

bool Vtop___024root___eval_act(Vtop___024root* vlSelf) {
    VL_DEBUG_IF(VL_DBG_MSGF("+    Vtop___024root___eval_act\n"); );
    Vtop__Syms* const __restrict vlSymsp VL_ATTR_UNUSED = vlSelf->vlSymsp;
    auto& vlSelfRef = std::ref(*vlSelf).get();
    // Body
    {
        // Inlined CFunc: _eval_triggers_vec__act
        vlSelfRef.__VactTriggered[0U] = (QData)((IData)(
                                                        ((IData)(vlSelfRef.axis_fifo__DOT__clk) 
                                                         & (~ (IData)(vlSelfRef.__Vtrigprevexpr___TOP__axis_fifo__DOT__clk__0)))));
        vlSelfRef.__Vtrigprevexpr___TOP__axis_fifo__DOT__clk__0 
            = vlSelfRef.axis_fifo__DOT__clk;
    }
#ifdef VL_DEBUG
    if (VL_UNLIKELY(vlSymsp->_vm_contextp__->debug())) {
        Vtop___024root___dump_triggers__act(vlSelfRef.__VactTriggered, "act"s);
    }
#endif
    Vtop___024root___trigger_orInto__act_vec_vec(vlSelfRef.__VnbaTriggered, vlSelfRef.__VactTriggered);
    return (0U);
}

bool Vtop___024root___eval_inact(Vtop___024root* vlSelf) {
    VL_DEBUG_IF(VL_DBG_MSGF("+    Vtop___024root___eval_inact\n"); );
    Vtop__Syms* const __restrict vlSymsp VL_ATTR_UNUSED = vlSelf->vlSymsp;
    auto& vlSelfRef = std::ref(*vlSelf).get();
    // Body
    return (0U);
}

bool Vtop___024root___trigger_anySet__act(const VlUnpacked<QData/*63:0*/, 1> &in);
void Vtop___024root___nba_sequent__TOP__0(Vtop___024root* vlSelf);
void Vtop___024root___trigger_clear__act(VlUnpacked<QData/*63:0*/, 1> &out);

bool Vtop___024root___eval_nba(Vtop___024root* vlSelf) {
    VL_DEBUG_IF(VL_DBG_MSGF("+    Vtop___024root___eval_nba\n"); );
    Vtop__Syms* const __restrict vlSymsp VL_ATTR_UNUSED = vlSelf->vlSymsp;
    auto& vlSelfRef = std::ref(*vlSelf).get();
    // Locals
    CData/*0:0*/ __VnbaExecute;
    // Body
    __VnbaExecute = Vtop___024root___trigger_anySet__act(vlSelfRef.__VnbaTriggered);
    if (__VnbaExecute) {
        {
            // Inlined CFunc: _eval_body__nba
            if ((1ULL & vlSelfRef.__VnbaTriggered[0U])) {
                Vtop___024root___nba_sequent__TOP__0(vlSelf);
            }
        }
        Vtop___024root___trigger_clear__act(vlSelfRef.__VnbaTriggered);
    }
    return (__VnbaExecute);
}

bool Vtop___024root___eval_obs(Vtop___024root* vlSelf) {
    VL_DEBUG_IF(VL_DBG_MSGF("+    Vtop___024root___eval_obs\n"); );
    Vtop__Syms* const __restrict vlSymsp VL_ATTR_UNUSED = vlSelf->vlSymsp;
    auto& vlSelfRef = std::ref(*vlSelf).get();
    // Body
    return (0U);
}

bool Vtop___024root___eval_react(Vtop___024root* vlSelf) {
    VL_DEBUG_IF(VL_DBG_MSGF("+    Vtop___024root___eval_react\n"); );
    Vtop__Syms* const __restrict vlSymsp VL_ATTR_UNUSED = vlSelf->vlSymsp;
    auto& vlSelfRef = std::ref(*vlSelf).get();
    // Body
    return (0U);
}

void Vtop___024root___eval_postponed(Vtop___024root* vlSelf) {
    VL_DEBUG_IF(VL_DBG_MSGF("+    Vtop___024root___eval_postponed\n"); );
    Vtop__Syms* const __restrict vlSymsp VL_ATTR_UNUSED = vlSelf->vlSymsp;
    auto& vlSelfRef = std::ref(*vlSelf).get();
}

bool Vtop___024root___trigger_anySet__ico(const VlUnpacked<QData/*63:0*/, 1> &in) {
    VL_DEBUG_IF(VL_DBG_MSGF("+    Vtop___024root___trigger_anySet__ico\n"); );
    // Locals
    IData/*31:0*/ n;
    // Body
    n = 0U;
    do {
        if (in[n]) {
            return (1U);
        }
        n = ((IData)(1U) + n);
    } while ((1U > n));
    return (0U);
}

void Vtop___024root___ico_sequent__TOP__0(Vtop___024root* vlSelf) {
    VL_DEBUG_IF(VL_DBG_MSGF("+    Vtop___024root___ico_sequent__TOP__0\n"); );
    Vtop__Syms* const __restrict vlSymsp VL_ATTR_UNUSED = vlSelf->vlSymsp;
    auto& vlSelfRef = std::ref(*vlSelf).get();
    // Body
    vlSelfRef.axis_fifo__DOT__clk = vlSelfRef.clk;
    vlSelfRef.axis_fifo__DOT__rst_n = vlSelfRef.rst_n;
    vlSelfRef.axis_fifo__DOT__s_data[0U] = vlSelfRef.s_data[0U];
    vlSelfRef.axis_fifo__DOT__s_data[1U] = vlSelfRef.s_data[1U];
    vlSelfRef.axis_fifo__DOT__s_data[2U] = vlSelfRef.s_data[2U];
    vlSelfRef.axis_fifo__DOT__s_data[3U] = vlSelfRef.s_data[3U];
    vlSelfRef.axis_fifo__DOT__s_data[4U] = vlSelfRef.s_data[4U];
    vlSelfRef.axis_fifo__DOT__s_data[5U] = vlSelfRef.s_data[5U];
    vlSelfRef.axis_fifo__DOT__s_data[6U] = vlSelfRef.s_data[6U];
    vlSelfRef.axis_fifo__DOT__s_data[7U] = vlSelfRef.s_data[7U];
    vlSelfRef.axis_fifo__DOT__s_valid = vlSelfRef.s_valid;
    vlSelfRef.axis_fifo__DOT__m_ready = vlSelfRef.m_ready;
    vlSelfRef.axis_fifo__DOT__m_data[0U] = vlSelfRef.axis_fifo__DOT__mem
        [(0x0000000fU & (IData)(vlSelfRef.axis_fifo__DOT__rd_ptr))][0U];
    vlSelfRef.axis_fifo__DOT__m_data[1U] = vlSelfRef.axis_fifo__DOT__mem
        [(0x0000000fU & (IData)(vlSelfRef.axis_fifo__DOT__rd_ptr))][1U];
    vlSelfRef.axis_fifo__DOT__m_data[2U] = vlSelfRef.axis_fifo__DOT__mem
        [(0x0000000fU & (IData)(vlSelfRef.axis_fifo__DOT__rd_ptr))][2U];
    vlSelfRef.axis_fifo__DOT__m_data[3U] = vlSelfRef.axis_fifo__DOT__mem
        [(0x0000000fU & (IData)(vlSelfRef.axis_fifo__DOT__rd_ptr))][3U];
    vlSelfRef.axis_fifo__DOT__m_data[4U] = vlSelfRef.axis_fifo__DOT__mem
        [(0x0000000fU & (IData)(vlSelfRef.axis_fifo__DOT__rd_ptr))][4U];
    vlSelfRef.axis_fifo__DOT__m_data[5U] = vlSelfRef.axis_fifo__DOT__mem
        [(0x0000000fU & (IData)(vlSelfRef.axis_fifo__DOT__rd_ptr))][5U];
    vlSelfRef.axis_fifo__DOT__m_data[6U] = vlSelfRef.axis_fifo__DOT__mem
        [(0x0000000fU & (IData)(vlSelfRef.axis_fifo__DOT__rd_ptr))][6U];
    vlSelfRef.axis_fifo__DOT__m_data[7U] = vlSelfRef.axis_fifo__DOT__mem
        [(0x0000000fU & (IData)(vlSelfRef.axis_fifo__DOT__rd_ptr))][7U];
    vlSelfRef.axis_fifo__DOT__full = (((1U & ((IData)(vlSelfRef.axis_fifo__DOT__wr_ptr) 
                                              >> 4U)) 
                                       != (1U & ((IData)(vlSelfRef.axis_fifo__DOT__rd_ptr) 
                                                 >> 4U))) 
                                      & ((0x0000000fU 
                                          & (IData)(vlSelfRef.axis_fifo__DOT__wr_ptr)) 
                                         == (0x0000000fU 
                                             & (IData)(vlSelfRef.axis_fifo__DOT__rd_ptr))));
    vlSelfRef.axis_fifo__DOT__empty = ((IData)(vlSelfRef.axis_fifo__DOT__wr_ptr) 
                                       == (IData)(vlSelfRef.axis_fifo__DOT__rd_ptr));
    vlSelfRef.m_data[0U] = vlSelfRef.axis_fifo__DOT__m_data[0U];
    vlSelfRef.m_data[1U] = vlSelfRef.axis_fifo__DOT__m_data[1U];
    vlSelfRef.m_data[2U] = vlSelfRef.axis_fifo__DOT__m_data[2U];
    vlSelfRef.m_data[3U] = vlSelfRef.axis_fifo__DOT__m_data[3U];
    vlSelfRef.m_data[4U] = vlSelfRef.axis_fifo__DOT__m_data[4U];
    vlSelfRef.m_data[5U] = vlSelfRef.axis_fifo__DOT__m_data[5U];
    vlSelfRef.m_data[6U] = vlSelfRef.axis_fifo__DOT__m_data[6U];
    vlSelfRef.m_data[7U] = vlSelfRef.axis_fifo__DOT__m_data[7U];
    vlSelfRef.full = vlSelfRef.axis_fifo__DOT__full;
    vlSelfRef.axis_fifo__DOT__s_ready = (1U & (~ (IData)(vlSelfRef.axis_fifo__DOT__full)));
    vlSelfRef.empty = vlSelfRef.axis_fifo__DOT__empty;
    vlSelfRef.axis_fifo__DOT__m_valid = (1U & (~ (IData)(vlSelfRef.axis_fifo__DOT__empty)));
    vlSelfRef.s_ready = vlSelfRef.axis_fifo__DOT__s_ready;
    vlSelfRef.m_valid = vlSelfRef.axis_fifo__DOT__m_valid;
}

bool Vtop___024root___trigger_anySet__act(const VlUnpacked<QData/*63:0*/, 1> &in) {
    VL_DEBUG_IF(VL_DBG_MSGF("+    Vtop___024root___trigger_anySet__act\n"); );
    // Locals
    IData/*31:0*/ n;
    // Body
    n = 0U;
    do {
        if (in[n]) {
            return (1U);
        }
        n = ((IData)(1U) + n);
    } while ((1U > n));
    return (0U);
}

void Vtop___024root___nba_sequent__TOP__0(Vtop___024root* vlSelf) {
    VL_DEBUG_IF(VL_DBG_MSGF("+    Vtop___024root___nba_sequent__TOP__0\n"); );
    Vtop__Syms* const __restrict vlSymsp VL_ATTR_UNUSED = vlSelf->vlSymsp;
    auto& vlSelfRef = std::ref(*vlSelf).get();
    // Locals
    VlWide<8>/*255:0*/ __VdlyVal__axis_fifo__DOT__mem__v0;
    VL_ZERO_W(256, __VdlyVal__axis_fifo__DOT__mem__v0);
    CData/*3:0*/ __VdlyDim0__axis_fifo__DOT__mem__v0;
    __VdlyDim0__axis_fifo__DOT__mem__v0 = 0;
    CData/*0:0*/ __VdlySet__axis_fifo__DOT__mem__v0;
    __VdlySet__axis_fifo__DOT__mem__v0 = 0;
    // Body
    __VdlySet__axis_fifo__DOT__mem__v0 = 0U;
    if (vlSelfRef.axis_fifo__DOT__rst_n) {
        if (((IData)(vlSelfRef.axis_fifo__DOT__m_valid) 
             & (IData)(vlSelfRef.axis_fifo__DOT__m_ready))) {
            vlSelfRef.axis_fifo__DOT__rd_ptr = (0x0000001fU 
                                                & ((IData)(1U) 
                                                   + (IData)(vlSelfRef.axis_fifo__DOT__rd_ptr)));
        }
        if (((IData)(vlSelfRef.axis_fifo__DOT__s_valid) 
             & (IData)(vlSelfRef.axis_fifo__DOT__s_ready))) {
            __VdlyVal__axis_fifo__DOT__mem__v0[0U] 
                = vlSelfRef.axis_fifo__DOT__s_data[0U];
            __VdlyVal__axis_fifo__DOT__mem__v0[1U] 
                = vlSelfRef.axis_fifo__DOT__s_data[1U];
            __VdlyVal__axis_fifo__DOT__mem__v0[2U] 
                = vlSelfRef.axis_fifo__DOT__s_data[2U];
            __VdlyVal__axis_fifo__DOT__mem__v0[3U] 
                = vlSelfRef.axis_fifo__DOT__s_data[3U];
            __VdlyVal__axis_fifo__DOT__mem__v0[4U] 
                = vlSelfRef.axis_fifo__DOT__s_data[4U];
            __VdlyVal__axis_fifo__DOT__mem__v0[5U] 
                = vlSelfRef.axis_fifo__DOT__s_data[5U];
            __VdlyVal__axis_fifo__DOT__mem__v0[6U] 
                = vlSelfRef.axis_fifo__DOT__s_data[6U];
            __VdlyVal__axis_fifo__DOT__mem__v0[7U] 
                = vlSelfRef.axis_fifo__DOT__s_data[7U];
            __VdlyDim0__axis_fifo__DOT__mem__v0 = (0x0000000fU 
                                                   & (IData)(vlSelfRef.axis_fifo__DOT__wr_ptr));
            __VdlySet__axis_fifo__DOT__mem__v0 = 1U;
            vlSelfRef.axis_fifo__DOT__wr_ptr = (0x0000001fU 
                                                & ((IData)(1U) 
                                                   + (IData)(vlSelfRef.axis_fifo__DOT__wr_ptr)));
        }
    } else {
        vlSelfRef.axis_fifo__DOT__rd_ptr = 0U;
        vlSelfRef.axis_fifo__DOT__wr_ptr = 0U;
    }
    if (__VdlySet__axis_fifo__DOT__mem__v0) {
        vlSelfRef.axis_fifo__DOT__mem[__VdlyDim0__axis_fifo__DOT__mem__v0][0U] 
            = __VdlyVal__axis_fifo__DOT__mem__v0[0U];
        vlSelfRef.axis_fifo__DOT__mem[__VdlyDim0__axis_fifo__DOT__mem__v0][1U] 
            = __VdlyVal__axis_fifo__DOT__mem__v0[1U];
        vlSelfRef.axis_fifo__DOT__mem[__VdlyDim0__axis_fifo__DOT__mem__v0][2U] 
            = __VdlyVal__axis_fifo__DOT__mem__v0[2U];
        vlSelfRef.axis_fifo__DOT__mem[__VdlyDim0__axis_fifo__DOT__mem__v0][3U] 
            = __VdlyVal__axis_fifo__DOT__mem__v0[3U];
        vlSelfRef.axis_fifo__DOT__mem[__VdlyDim0__axis_fifo__DOT__mem__v0][4U] 
            = __VdlyVal__axis_fifo__DOT__mem__v0[4U];
        vlSelfRef.axis_fifo__DOT__mem[__VdlyDim0__axis_fifo__DOT__mem__v0][5U] 
            = __VdlyVal__axis_fifo__DOT__mem__v0[5U];
        vlSelfRef.axis_fifo__DOT__mem[__VdlyDim0__axis_fifo__DOT__mem__v0][6U] 
            = __VdlyVal__axis_fifo__DOT__mem__v0[6U];
        vlSelfRef.axis_fifo__DOT__mem[__VdlyDim0__axis_fifo__DOT__mem__v0][7U] 
            = __VdlyVal__axis_fifo__DOT__mem__v0[7U];
    }
    vlSelfRef.axis_fifo__DOT__m_data[0U] = vlSelfRef.axis_fifo__DOT__mem
        [(0x0000000fU & (IData)(vlSelfRef.axis_fifo__DOT__rd_ptr))][0U];
    vlSelfRef.axis_fifo__DOT__m_data[1U] = vlSelfRef.axis_fifo__DOT__mem
        [(0x0000000fU & (IData)(vlSelfRef.axis_fifo__DOT__rd_ptr))][1U];
    vlSelfRef.axis_fifo__DOT__m_data[2U] = vlSelfRef.axis_fifo__DOT__mem
        [(0x0000000fU & (IData)(vlSelfRef.axis_fifo__DOT__rd_ptr))][2U];
    vlSelfRef.axis_fifo__DOT__m_data[3U] = vlSelfRef.axis_fifo__DOT__mem
        [(0x0000000fU & (IData)(vlSelfRef.axis_fifo__DOT__rd_ptr))][3U];
    vlSelfRef.axis_fifo__DOT__m_data[4U] = vlSelfRef.axis_fifo__DOT__mem
        [(0x0000000fU & (IData)(vlSelfRef.axis_fifo__DOT__rd_ptr))][4U];
    vlSelfRef.axis_fifo__DOT__m_data[5U] = vlSelfRef.axis_fifo__DOT__mem
        [(0x0000000fU & (IData)(vlSelfRef.axis_fifo__DOT__rd_ptr))][5U];
    vlSelfRef.axis_fifo__DOT__m_data[6U] = vlSelfRef.axis_fifo__DOT__mem
        [(0x0000000fU & (IData)(vlSelfRef.axis_fifo__DOT__rd_ptr))][6U];
    vlSelfRef.axis_fifo__DOT__m_data[7U] = vlSelfRef.axis_fifo__DOT__mem
        [(0x0000000fU & (IData)(vlSelfRef.axis_fifo__DOT__rd_ptr))][7U];
    vlSelfRef.axis_fifo__DOT__full = (((1U & ((IData)(vlSelfRef.axis_fifo__DOT__wr_ptr) 
                                              >> 4U)) 
                                       != (1U & ((IData)(vlSelfRef.axis_fifo__DOT__rd_ptr) 
                                                 >> 4U))) 
                                      & ((0x0000000fU 
                                          & (IData)(vlSelfRef.axis_fifo__DOT__wr_ptr)) 
                                         == (0x0000000fU 
                                             & (IData)(vlSelfRef.axis_fifo__DOT__rd_ptr))));
    vlSelfRef.axis_fifo__DOT__empty = ((IData)(vlSelfRef.axis_fifo__DOT__wr_ptr) 
                                       == (IData)(vlSelfRef.axis_fifo__DOT__rd_ptr));
    vlSelfRef.m_data[0U] = vlSelfRef.axis_fifo__DOT__m_data[0U];
    vlSelfRef.m_data[1U] = vlSelfRef.axis_fifo__DOT__m_data[1U];
    vlSelfRef.m_data[2U] = vlSelfRef.axis_fifo__DOT__m_data[2U];
    vlSelfRef.m_data[3U] = vlSelfRef.axis_fifo__DOT__m_data[3U];
    vlSelfRef.m_data[4U] = vlSelfRef.axis_fifo__DOT__m_data[4U];
    vlSelfRef.m_data[5U] = vlSelfRef.axis_fifo__DOT__m_data[5U];
    vlSelfRef.m_data[6U] = vlSelfRef.axis_fifo__DOT__m_data[6U];
    vlSelfRef.m_data[7U] = vlSelfRef.axis_fifo__DOT__m_data[7U];
    vlSelfRef.full = vlSelfRef.axis_fifo__DOT__full;
    vlSelfRef.axis_fifo__DOT__s_ready = (1U & (~ (IData)(vlSelfRef.axis_fifo__DOT__full)));
    vlSelfRef.empty = vlSelfRef.axis_fifo__DOT__empty;
    vlSelfRef.axis_fifo__DOT__m_valid = (1U & (~ (IData)(vlSelfRef.axis_fifo__DOT__empty)));
    vlSelfRef.s_ready = vlSelfRef.axis_fifo__DOT__s_ready;
    vlSelfRef.m_valid = vlSelfRef.axis_fifo__DOT__m_valid;
}

void Vtop___024root___trigger_orInto__act_vec_vec(VlUnpacked<QData/*63:0*/, 1> &out, const VlUnpacked<QData/*63:0*/, 1> &in) {
    VL_DEBUG_IF(VL_DBG_MSGF("+    Vtop___024root___trigger_orInto__act_vec_vec\n"); );
    // Locals
    IData/*31:0*/ n;
    // Body
    n = 0U;
    do {
        out[n] = (out[n] | in[n]);
        n = ((IData)(1U) + n);
    } while ((0U >= n));
}

void Vtop___024root___trigger_clear__act(VlUnpacked<QData/*63:0*/, 1> &out) {
    VL_DEBUG_IF(VL_DBG_MSGF("+    Vtop___024root___trigger_clear__act\n"); );
    // Locals
    IData/*31:0*/ n;
    // Body
    n = 0U;
    do {
        out[n] = 0ULL;
        n = ((IData)(1U) + n);
    } while ((1U > n));
}

#ifdef VL_DEBUG
void Vtop___024root___eval_debug_assertions(Vtop___024root* vlSelf) {
    VL_DEBUG_IF(VL_DBG_MSGF("+    Vtop___024root___eval_debug_assertions\n"); );
    Vtop__Syms* const __restrict vlSymsp VL_ATTR_UNUSED = vlSelf->vlSymsp;
    auto& vlSelfRef = std::ref(*vlSelf).get();
    // Body
    if (VL_UNLIKELY(((vlSelfRef.clk & 0xfeU)))) {
        Verilated::overWidthError("clk");
    }
    if (VL_UNLIKELY(((vlSelfRef.rst_n & 0xfeU)))) {
        Verilated::overWidthError("rst_n");
    }
    if (VL_UNLIKELY(((vlSelfRef.s_valid & 0xfeU)))) {
        Verilated::overWidthError("s_valid");
    }
    if (VL_UNLIKELY(((vlSelfRef.m_ready & 0xfeU)))) {
        Verilated::overWidthError("m_ready");
    }
}
#endif  // VL_DEBUG
