"""
QRangeModelDetails::PropertyCache binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCore/qrangemodel_impl.h, Qt 6.12.0. Changes made here are lost.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ...cute import CuteMixin, MetaCute
from ...occult import Rituals
from .. import QHash


class PropertyCache(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QRangeModelDetails::PropertyCache: a plain Python
  object standing in front of one C++ QRangeModelDetails::PropertyCache.

  C++ hands a QRangeModelDetails::PropertyCache around as a copy, so every
  C++ QRangeModelDetails::PropertyCache behind a cute one is Python's own: it
  is removed, by the ritual named in '__delete_ritual__', when the cute
  object goes.

  What exists
  -----------

  Every function of Qt's QRangeModelDetails::PropertyCache that has a ritual
  and that Python can call so far, 1 name in all: 'invalidateCaches'. It can
  be made from Python, in 2 ways; see '__init__'. The data members of Qt's
  QRangeModelDetails::PropertyCache that Python can read are attributes, 1 in
  all: 'properties'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QRangeModelDetails::PropertyCache::~PropertyCache()': the
    destructor: Python removes its C++ QRangeModelDetails::PropertyCache by
    it, and has no other use for it.

  What to expect
  --------------

  - The C++ QRangeModelDetails::PropertyCache is created by
    'QRangeModelDetails::PropertyCache(...)' at once where it is handed a
    cute object, a list, a map or memory, which Qt reads as it is then, as
    C++ does; else at the first use.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QRangeModelDetails::PropertyCache back gives a copy
    the ritual made for Python, in a new cute
    QRangeModelDetails::PropertyCache.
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

  #  Qt's '~QRangeModelDetails::PropertyCache()'. Naming it makes this a
  #  value class: Python owns every C++ QRangeModelDetails::PropertyCache
  #  behind a cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN18QRangeModelDetails13PropertyCacheD1Ev'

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
    from .. import QMetaProperty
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
    from .. import QMetaProperty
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

  def __copy__(self) -> PropertyCache:
    """
    Gives a new QRangeModelDetails::PropertyCache made by Qt's copy
    constructor: a C++ QRangeModelDetails::PropertyCache of its own, which
    Python owns, holding what this one holds.
    """
    return PropertyCache(self)

  def __deepcopy__(self, memo: dict) -> PropertyCache:
    """As '__copy__': C++ copies a QRangeModelDetails::PropertyCache whole."""
    return PropertyCache(self)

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
    self._noteCreation(PropertyCache, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN18QRangeModelDetails13PropertyCacheC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: PropertyCache) -> None:
    """
    Calls Qt's 'QRangeModelDetails::PropertyCache::PropertyCache(const
    QRangeModelDetails::PropertyCache &other)' at once, as C++ does: Qt reads
    what it is handed as it is now.

    Qt's own words:
    https://doc.qt.io/qt-6/qrangemodeldetails-propertycache.html

    Parameters
    ----------

    other : PropertyCache
      Passed on as a value: Qt reads the C++
      QRangeModelDetails::PropertyCache, which stays Python's own.
    """
    #  QRangeModelDetails::PropertyCache::PropertyCache(const
    #      QRangeModelDetails::PropertyCache &other)
    self._noteCreation(PropertyCache, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN18QRangeModelDetails13PropertyCacheC1ERKS0_',
        self._valueOf(other),
    ))
    self._getUglySide()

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
