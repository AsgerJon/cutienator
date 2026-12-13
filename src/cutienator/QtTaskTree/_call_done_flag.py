"""
CallDoneFlag is the enumerating class of 'QtTaskTree::CallDoneFlag' of Qt,
which Qt writes in the namespace 'QtTaskTree'.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.EnumGenerator from the records of Qt 6.12.0.
#  Changes made here are lost.
from __future__ import annotations

from ..cute import CuteFlags


class CallDoneFlag(CuteFlags, scoped=True, inside='QtTaskTree'):
  """
  The flags enum 'QtTaskTree::CallDoneFlag' of Qt, with the 5 names Qt gives
  in it. Qt names the type of its combinations 'QtTaskTree::CallDone'. C++
  keeps these names inside the enum, so the class that holds the enum does
  not have them.
  """

  Never = 0x0
  OnSuccess = 0x1
  OnError = 0x2
  OnCancel = 0x4
  Always = 0x7


#  The name Qt has for the combinations of CallDoneFlag,
#  'QtTaskTree::CallDone'.
CallDone = CallDoneFlag
