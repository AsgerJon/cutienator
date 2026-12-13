"""
CompressionAlgorithm is the enumerating class of
'QtGrpc::CompressionAlgorithm' of Qt, which Qt writes in the namespace
'QtGrpc'.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.EnumGenerator from the records of Qt 6.12.0.
#  Changes made here are lost.
from __future__ import annotations

from ..cute import CuteFlags


class CompressionAlgorithm(
    CuteFlags, number='unsigned int', scoped=True, inside='QtGrpc'):
  """
  The flags enum 'QtGrpc::CompressionAlgorithm' of Qt, with the 3 names Qt
  gives in it. Qt names the type of its combinations
  'QtGrpc::CompressionAlgorithms'. C++ keeps these names inside the enum, so
  the class that holds the enum does not have them.
  """

  Identity = 0x1
  Deflate = 0x2
  Gzip = 0x4


#  The name Qt has for the combinations of CompressionAlgorithm,
#  'QtGrpc::CompressionAlgorithms'.
CompressionAlgorithms = CompressionAlgorithm
