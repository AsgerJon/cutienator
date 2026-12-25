"""
The 'charon_experts' package holds the experts 'Charon' hands its work to,
one kind of work each:

- 'ClassFileExpert' reads the class file: which function of C++ each function
  of the cute class calls.
- 'SampleExpert' says what is handed over for a type of C++, as Python writes
  it and as C++ does.
- 'TwinExpert' writes the same calls in C++, compiles and runs them.
- 'LineExpert' breaks a call into lines of at most 77 letters.
- 'TestFileExpert' writes the test file from what they answered.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

from ._class_file_expert import ClassFileExpert
from ._sample_expert import SampleExpert
from ._making_expert import MakingExpert
from ._object_expert import ObjectExpert
from ._twin_expert import TwinExpert
from ._line_expert import LineExpert
from ._test_file_expert import TestFileExpert

__all__ = (
    'ClassFileExpert',
    'SampleExpert',
    'MakingExpert',
    'ObjectExpert',
    'TwinExpert',
    'LineExpert',
    'TestFileExpert',
)
