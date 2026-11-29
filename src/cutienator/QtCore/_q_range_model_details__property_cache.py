"""
QRangeModelDetails::PropertyCache binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCore/qrangemodel_impl.h, Qt 6.12.0. Changes made here are lost.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals
from . import QHash


class PropertyCache(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QRangeModelDetails::PropertyCache: a plain Python
  object standing in front of one C++ QRangeModelDetails::PropertyCache.

  What exists
  -----------

  Every function of Qt's QRangeModelDetails::PropertyCache that has a ritual
  and that Python can call so far, 1 name in all: 'invalidateCaches'. It can
  be made from Python, in 1 way; see '__init__'. The data members of Qt's
  QRangeModelDetails::PropertyCache that Python can read are attributes, 1 in
  all: 'properties'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QRangeModelDetails::PropertyCache::~PropertyCache()': the
    destructor: Python never removes a C++ QRangeModelDetails::PropertyCache.

  What to expect
  --------------

  - The C++ QRangeModelDetails::PropertyCache is created at the first use,
    not by 'QRangeModelDetails::PropertyCache(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QRangeModelDetails::PropertyCache.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QRangeModelDetails::PropertyCache'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QRangeModelDetails::PropertyCache, each read
  #  and written by rituals of its own. A member that is a value of a class
  #  is read in place: what reading it gives stands for the member itself, so
  #  a change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  properties = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @properties.GET
  def _getProperties(self) -> QHash[int, QMetaProperty]:
    """
    Reads Qt's data member 'QHash<int, QMetaProperty>
    QRangeModelDetails::PropertyCache::properties' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QRangeModelDetails::PropertyCache. It keeps this object alive while it is
    held.
    """
    #  reads the data member QHash<int, QMetaProperty>
    #      QRangeModelDetails::PropertyCache::properties
    address = self.uglySide.call(
        'ritual_get_18QRangeModelDetails13PropertyCache10properties',
    )
    from . import QMetaProperty
    return QHash[int, QMetaProperty]._cuteInside(address, self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @properties.SET
  def _setProperties(self, value: QHash[int, QMetaProperty]) -> None:
    """
    Writes Qt's data member 'QHash<int, QMetaProperty>
    QRangeModelDetails::PropertyCache::properties'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from . import QMetaProperty
    if isinstance(value, (list, tuple)):
      value = QHash[int, QMetaProperty](value)
    if not isinstance(value, QHash[int, QMetaProperty]):
      raise TypeException('properties', value, QHash[int, QMetaProperty])
    #  writes the data member QHash<int, QMetaProperty>
    #      QRangeModelDetails::PropertyCache::properties
    self.uglySide.call(
        'ritual_set_18QRangeModelDetails13PropertyCache10properties',
        self._valueOf(value),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QRangeModelDetails::PropertyCache::PropertyCache()', which is called at
    the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qrangemodeldetails-propertycache.html
    """
    #  QRangeModelDetails::PropertyCache::PropertyCache()
    self._noteCreation(PropertyCache, lambda: Rituals.call(
        'ritual_ZN18QRangeModelDetails13PropertyCacheC1Ev',
    ))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  DOMAIN SPECIFIC  # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  OPTIONAL METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  REQUIRED METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  PARENT METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  PUBLIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def invalidateCaches(self) -> None:
    """
    Calls Qt's 'void QRangeModelDetails::PropertyCache::invalidateCaches()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qrangemodeldetails-propertycache.html
    """
    #  void QRangeModelDetails::PropertyCache::invalidateCaches()
    self.uglySide.call(
        'ritual_ZN18QRangeModelDetails13PropertyCache16invalidateCachesEv',
    )
