# SPDX-FileCopyrightText: © 2024 Tiny Tapeout
# SPDX-License-Identifier: Apache-2.0

import cocotb
from cocotb.clock import Clock
from cocotb.triggers import ClockCycles, FallingEdge

async def start(dut):
    """Start the clock and hold reset for 5 cycles. Every test begins with this"""
    dut._log.info("Start")
    cocotb.start_soon(Clock(dut.clk, 10, unit="us").start())
    dut.ena.value    = 1
    dut.ui_in.value  = 0
    dut.uio_in.value = 0
    dut.rst_n.value  = 0
    await ClockCycles(dut.clk, 5)
    dut.rst_n.value = 1

@cocotb.test()
async def test_project(dut):
    await start(dut)
    for i in range(300):
        await FallingEdge(dut.clk)
        assert dut.uo_out.value == i % 256, f"cycle {i} got {int(dut.uo_out.value)}"
