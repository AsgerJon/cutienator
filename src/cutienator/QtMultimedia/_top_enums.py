"""
The 2 enums Qt writes at the top of QtMultimedia, inside no class and no
namespace, each a class here.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.TopEnumGenerator from the records of Qt 6.12.0.
#  Changes made here are lost.
from __future__ import annotations

from worktoy.keenum import Kee

from ..cute import CuteNum


class QAudioDeviceFormatError(CuteNum, scoped=True):
  """
  The enum 'QAudioDeviceFormatError' of Qt, with the 2 names Qt gives in it.
  C++ keeps these names inside the enum, so the class that holds the enum
  does not have them.
  """

  InvalidFuture = Kee[int](0)
  Timeout = Kee[int](1)


class QSampleLoadError(CuteNum, scoped=True):
  """
  The enum 'QSampleLoadError' of Qt, with the 4 names Qt gives in it. C++
  keeps these names inside the enum, so the class that holds the enum does
  not have them.
  """

  IoError = Kee[int](0)
  FormatError = Kee[int](1)
  DecoderError = Kee[int](2)
  NotSupported = Kee[int](3)
