# ruff: noqa: INP001 -- tests use the shared tests namespace package.
"""
Deliver synthetic events to real Tk widgets in GUI tests.

This file is part of ArduPilot Methodic Configurator. https://github.com/ArduPilot/MethodicConfigurator

SPDX-FileCopyrightText: 2026 Piyush Raj <280929314+piyushraj44@users.noreply.github.com>

SPDX-License-Identifier: GPL-3.0-or-later
"""

import tkinter as tk


def generate_event(widget: tk.Misc, sequence: str, **options: int) -> None:
    """Create the native event target even when its parent window is withdrawn."""
    widget.winfo_id()
    widget.event_generate(sequence, **options)
