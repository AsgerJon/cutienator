"""
InterceptorCapability is the enumerating class of
'QtGrpc::InterceptorCapability' of Qt, which Qt writes in the namespace
'QtGrpc'.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.EnumGenerator from the records of Qt 6.12.0.
#  Changes made here are lost.
from __future__ import annotations

from ..cute import CuteFlags


class InterceptorCapability(
    CuteFlags, number='unsigned long long', scoped=True, inside='QtGrpc'):
  """
  The flags enum 'QtGrpc::InterceptorCapability' of Qt, with the 8 names Qt
  gives in it. Qt names the type of its combinations
  'QtGrpc::InterceptorCapabilities'. C++ keeps these names inside the enum,
  so the class that holds the enum does not have them.
  """

  Start = 0x1
  InitialMetadata = 0x2
  MessageReceived = 0x4
  WriteMessage = 0x8
  WritesDone = 0x10
  TrailingMetadata = 0x20
  Finished = 0x40
  Cancel = 0x80


#  The name Qt has for the combinations of InterceptorCapability,
#  'QtGrpc::InterceptorCapabilities'.
InterceptorCapabilities = InterceptorCapability
