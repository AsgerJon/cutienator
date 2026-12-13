"""
MetaObjectFlag is the enumerating class of 'QtMocConstants::MetaObjectFlag'
of Qt, which Qt writes in the namespace 'QtMocConstants'.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.EnumGenerator from the records of Qt 6.12.0.
#  Changes made here are lost.
from __future__ import annotations

from ...cute import CuteFlags


class MetaObjectFlag(
    CuteFlags, number='unsigned int', inside='QtMocConstants'):
  """
  The flags enum 'QtMocConstants::MetaObjectFlag' of Qt, with the 4 names Qt
  gives in it. Qt names the type of its combinations 'MetaObjectFlags'.
  """

  DynamicMetaObject = 0x1
  RequiresVariantMetaObject = 0x2
  PropertyAccessInStaticMetaCall = 0x4
  AllocatedMetaObject = 0x8
