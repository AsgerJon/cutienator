"""
QGeoCachedTileDisk binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtLocation/6.12.0/QtLocation/private/qgeofiletilecache_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means QGeoCachedTileDisk to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QGeoCachedTileDisk(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QGeoCachedTileDisk: a plain Python object standing in
  front of one C++ QGeoCachedTileDisk.

  C++ hands a QGeoCachedTileDisk around as a copy, so every C++
  QGeoCachedTileDisk behind a cute one is Python's own: it is removed, by the
  ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's QGeoCachedTileDisk yet. It can be made from Python, in
  2 ways; see '__init__'. The data members of Qt's QGeoCachedTileDisk that
  Python can read are attributes, 4 in all: 'spec', 'filename', 'format',
  'cache'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QGeoCachedTileDisk::~QGeoCachedTileDisk()': the destructor: Python
    removes its C++ QGeoCachedTileDisk by it, and has no other use for it.

  What to expect
  --------------

  - The C++ QGeoCachedTileDisk is created at the first use, not by
    'QGeoCachedTileDisk(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QGeoCachedTileDisk back gives a copy the ritual made
    for Python, in a new cute QGeoCachedTileDisk.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QGeoCachedTileDisk'

  #  Qt's '~QGeoCachedTileDisk()'. Naming it makes this a value class: Python
  #  owns every C++ QGeoCachedTileDisk behind a cute one, and removes it by
  #  this ritual.
  __delete_ritual__ = 'ritual_ZN18QGeoCachedTileDiskD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QGeoCachedTileDisk, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  spec = Field()
  filename = Field()
  format = Field()
  cache = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @spec.GET
  def _getSpec(self) -> QGeoTileSpec:
    """
    Reads Qt's data member 'QGeoTileSpec QGeoCachedTileDisk::spec' in place:
    what it gives stands for the member itself, and a change made through it
    changes this QGeoCachedTileDisk. It keeps this object alive while it is
    held.
    """
    #  reads the data member QGeoTileSpec QGeoCachedTileDisk::spec
    address = self.uglySide.call('ritual_get_18QGeoCachedTileDisk4spec')
    from . import QGeoTileSpec
    return QGeoTileSpec._cuteInside(address, self)

  @filename.GET
  def _getFilename(self) -> str:
    """
    Reads Qt's data member 'QString QGeoCachedTileDisk::filename'.
    """
    #  reads the data member QString QGeoCachedTileDisk::filename
    return self.uglySide.call('ritual_get_18QGeoCachedTileDisk8filename')

  @format.GET
  def _getFormat(self) -> str:
    """
    Reads Qt's data member 'QString QGeoCachedTileDisk::format'.
    """
    #  reads the data member QString QGeoCachedTileDisk::format
    return self.uglySide.call('ritual_get_18QGeoCachedTileDisk6format')

  @cache.GET
  def _getCache(self) -> Optional[QGeoFileTileCache]:
    """
    Reads Qt's data member 'QGeoFileTileCache * QGeoCachedTileDisk::cache'.
    """
    #  reads the data member QGeoFileTileCache * QGeoCachedTileDisk::cache
    address = self.uglySide.call('ritual_get_18QGeoCachedTileDisk5cache')
    from . import QGeoFileTileCache
    return QGeoFileTileCache._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @spec.SET
  def _setSpec(self, value: QGeoTileSpec) -> None:
    """
    Writes Qt's data member 'QGeoTileSpec QGeoCachedTileDisk::spec'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    from . import QGeoTileSpec
    if not isinstance(value, QGeoTileSpec):
      raise TypeException('spec', value, QGeoTileSpec)
    #  writes the data member QGeoTileSpec QGeoCachedTileDisk::spec
    self.uglySide.call(
        'ritual_set_18QGeoCachedTileDisk4spec', self._valueOf(value),
    )

  @filename.SET
  def _setFilename(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QGeoCachedTileDisk::filename'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('filename', value, str)
    #  writes the data member QString QGeoCachedTileDisk::filename
    self.uglySide.call('ritual_set_18QGeoCachedTileDisk8filename', value)

  @format.SET
  def _setFormat(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QGeoCachedTileDisk::format'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('format', value, str)
    #  writes the data member QString QGeoCachedTileDisk::format
    self.uglySide.call('ritual_set_18QGeoCachedTileDisk6format', value)

  @cache.SET
  def _setCache(self, value: QGeoFileTileCache) -> None:
    """
    Writes Qt's data member 'QGeoFileTileCache * QGeoCachedTileDisk::cache'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from . import QGeoFileTileCache
    if not isinstance(value, (QGeoFileTileCache, NoneType)):
      raise TypeException('cache', value, QGeoFileTileCache, NoneType)
    #  writes the data member QGeoFileTileCache * QGeoCachedTileDisk::cache
    self.uglySide.call(
        'ritual_set_18QGeoCachedTileDisk5cache', self._addressOf(value),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QGeoCachedTileDisk:
    """
    Gives a new QGeoCachedTileDisk made by Qt's copy constructor: a C++
    QGeoCachedTileDisk of its own, which Python owns, holding what this one
    holds.
    """
    return QGeoCachedTileDisk(self)

  def __deepcopy__(self, memo: dict) -> QGeoCachedTileDisk:
    """As '__copy__': C++ copies a QGeoCachedTileDisk whole."""
    return QGeoCachedTileDisk(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QGeoCachedTileDisk::QGeoCachedTileDisk()', which is called at the first
    use.

    Qt's own words:
    https://doc.qt.io/qt-6/qgeocachedtiledisk.html#QGeoCachedTileDisk
    """
    #  QGeoCachedTileDisk::QGeoCachedTileDisk()
    self._noteCreation(QGeoCachedTileDisk, lambda: Rituals.callFrom(
        'QtLocation', 'ritual_ZN18QGeoCachedTileDiskC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QGeoCachedTileDisk) -> None:
    """
    Notes what was given, for Qt's
    'QGeoCachedTileDisk::QGeoCachedTileDisk(const QGeoCachedTileDisk
    &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qgeocachedtiledisk.html#QGeoCachedTileDisk

    Parameters
    ----------

    other : QGeoCachedTileDisk
      Passed on as a value: Qt reads the C++ QGeoCachedTileDisk, which stays
      Python's own.
    """
    #  QGeoCachedTileDisk::QGeoCachedTileDisk(const QGeoCachedTileDisk
    #      &other)
    self._noteCreation(QGeoCachedTileDisk, lambda: Rituals.callFrom(
        'QtLocation', 'ritual_ZN18QGeoCachedTileDiskC1ERKS_',
        self._valueOf(other),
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
