"""
QCborKnownTags is the enumerating class of 'QCborKnownTags' of Qt, which Qt
writes at the top of QtCore, in no class and no namespace.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.EnumGenerator from the records of Qt 6.12.0.
#  Changes made here are lost.
from __future__ import annotations

from worktoy.keenum import Kee

from ..cute import CuteNum


class QCborKnownTags(CuteNum, scoped=True):
  """
  The enum 'QCborKnownTags' of Qt, with the 23 names Qt gives in it. C++
  keeps these names inside the enum, so the class that holds the enum does
  not have them.
  """

  DateTimeString = Kee[int](0)
  UnixTime_t = Kee[int](1)
  PositiveBignum = Kee[int](2)
  NegativeBignum = Kee[int](3)
  Decimal = Kee[int](4)
  Bigfloat = Kee[int](5)
  COSE_Encrypt0 = Kee[int](16)
  COSE_Mac0 = Kee[int](17)
  COSE_Sign1 = Kee[int](18)
  ExpectedBase64url = Kee[int](21)
  ExpectedBase64 = Kee[int](22)
  ExpectedBase16 = Kee[int](23)
  EncodedCbor = Kee[int](24)
  Url = Kee[int](32)
  Base64url = Kee[int](33)
  Base64 = Kee[int](34)
  RegularExpression = Kee[int](35)
  MimeMessage = Kee[int](36)
  Uuid = Kee[int](37)
  COSE_Encrypt = Kee[int](96)
  COSE_Mac = Kee[int](97)
  COSE_Sign = Kee[int](98)
  Signature = Kee[int](55799)
