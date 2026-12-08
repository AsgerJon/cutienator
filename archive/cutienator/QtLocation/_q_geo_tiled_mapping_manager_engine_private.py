"""
QGeoTiledMappingManagerEnginePrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtLocation/6.12.0/QtLocation/private/qgeotiledmappingmanagerengine_p_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means QGeoTiledMappingManagerEnginePrivate to be private: it declares
#  the class in a header it calls private. cutienator does not care. Qt hands
#  objects of the class out all the same, and a class we are handed is a
#  class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals
from . import QAbstractGeoTileCache

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QGeoTiledMappingManagerEnginePrivate(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QGeoTiledMappingManagerEnginePrivate: a plain Python
  object standing in front of one C++ QGeoTiledMappingManagerEnginePrivate.

  What exists
  -----------

  No function of Qt's QGeoTiledMappingManagerEnginePrivate yet. It can be
  made from Python, in 1 way; see '__init__'. The data members of Qt's
  QGeoTiledMappingManagerEnginePrivate that Python can read are attributes, 4
  in all: 'tileSize_', 'm_tileVersion', 'cacheHint_', 'fetcher_'; see the
  section 'NAMESPACE'.

  What to expect
  --------------

  - The C++ QGeoTiledMappingManagerEnginePrivate is created at the first use,
    not by 'QGeoTiledMappingManagerEnginePrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QGeoTiledMappingManagerEnginePrivate.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QGeoTiledMappingManagerEnginePrivate'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QGeoTiledMappingManagerEnginePrivate, each read
  #  and written by rituals of its own. A member that is a value of a class
  #  is read in place: what reading it gives stands for the member itself, so
  #  a change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  tileSize_ = Field()
  m_tileVersion = Field()
  cacheHint_ = Field()
  fetcher_ = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @tileSize_.GET
  def _getTileSize_(self) -> QSize:
    """
    Reads Qt's data member 'QSize
    QGeoTiledMappingManagerEnginePrivate::tileSize_' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QGeoTiledMappingManagerEnginePrivate. It keeps this object alive while it
    is held.
    """
    #  reads the data member QSize
    #      QGeoTiledMappingManagerEnginePrivate::tileSize_
    address = self.uglySide.call(
        'ritual_get_36QGeoTiledMappingManagerEnginePrivate9tileSize_',
    )
    from ..QtCore import QSize
    return QSize._cuteInside(address, self)

  @m_tileVersion.GET
  def _getM_tileVersion(self) -> int:
    """
    Reads Qt's data member 'int
    QGeoTiledMappingManagerEnginePrivate::m_tileVersion'.
    """
    #  reads the data member int
    #      QGeoTiledMappingManagerEnginePrivate::m_tileVersion
    return self.uglySide.call(
        'ritual_get_36QGeoTiledMappingManagerEnginePrivate13m_tileVersion',
    )

  @cacheHint_.GET
  def _getCacheHint_(self) -> QAbstractGeoTileCache.CacheAreas:
    """
    Reads Qt's data member 'QAbstractGeoTileCache::CacheAreas
    QGeoTiledMappingManagerEnginePrivate::cacheHint_'.
    """
    #  reads the data member QAbstractGeoTileCache::CacheAreas
    #      QGeoTiledMappingManagerEnginePrivate::cacheHint_
    return QAbstractGeoTileCache.CacheAreas(self.uglySide.call(
        'ritual_get_36QGeoTiledMappingManagerEnginePrivate10cacheHint_',
    ))

  @fetcher_.GET
  def _getFetcher_(self) -> Optional[QGeoTileFetcher]:
    """
    Reads Qt's data member 'QGeoTileFetcher *
    QGeoTiledMappingManagerEnginePrivate::fetcher_'.
    """
    #  reads the data member QGeoTileFetcher *
    #      QGeoTiledMappingManagerEnginePrivate::fetcher_
    address = self.uglySide.call(
        'ritual_get_36QGeoTiledMappingManagerEnginePrivate8fetcher_',
    )
    from . import QGeoTileFetcher
    return QGeoTileFetcher._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @tileSize_.SET
  def _setTileSize_(self, value: QSize) -> None:
    """
    Writes Qt's data member 'QSize
    QGeoTiledMappingManagerEnginePrivate::tileSize_'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from ..QtCore import QSize
    if not isinstance(value, QSize):
      raise TypeException('tileSize_', value, QSize)
    #  writes the data member QSize
    #      QGeoTiledMappingManagerEnginePrivate::tileSize_
    self.uglySide.call(
        'ritual_set_36QGeoTiledMappingManagerEnginePrivate9tileSize_',
        self._valueOf(value),
    )

  @m_tileVersion.SET
  def _setM_tileVersion(self, value: int) -> None:
    """
    Writes Qt's data member 'int
    QGeoTiledMappingManagerEnginePrivate::m_tileVersion'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_tileVersion', value, int)
    #  writes the data member int
    #      QGeoTiledMappingManagerEnginePrivate::m_tileVersion
    self.uglySide.call(
        'ritual_set_36QGeoTiledMappingManagerEnginePrivate13m_tileVersion',
        value,
    )

  @cacheHint_.SET
  def _setCacheHint_(self, value: QAbstractGeoTileCache.CacheAreas) -> None:
    """
    Writes Qt's data member 'QAbstractGeoTileCache::CacheAreas
    QGeoTiledMappingManagerEnginePrivate::cacheHint_'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, QAbstractGeoTileCache.CacheAreas):
      raise TypeException(
          'cacheHint_', value, QAbstractGeoTileCache.CacheAreas)
    #  writes the data member QAbstractGeoTileCache::CacheAreas
    #      QGeoTiledMappingManagerEnginePrivate::cacheHint_
    self.uglySide.call(
        'ritual_set_36QGeoTiledMappingManagerEnginePrivate10cacheHint_',
        value.value,
    )

  @fetcher_.SET
  def _setFetcher_(self, value: QGeoTileFetcher) -> None:
    """
    Writes Qt's data member 'QGeoTileFetcher *
    QGeoTiledMappingManagerEnginePrivate::fetcher_'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from . import QGeoTileFetcher
    if not isinstance(value, (QGeoTileFetcher, NoneType)):
      raise TypeException('fetcher_', value, QGeoTileFetcher, NoneType)
    #  writes the data member QGeoTileFetcher *
    #      QGeoTiledMappingManagerEnginePrivate::fetcher_
    self.uglySide.call(
        'ritual_set_36QGeoTiledMappingManagerEnginePrivate8fetcher_',
        self._addressOf(value),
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
    Notes what was given, for Qt's 'QGeoTiledMappingManagerEnginePrivate::
    QGeoTiledMappingManagerEnginePrivate()', which is called at the first
    use.

    Qt's own words:
    https://doc.qt.io/qt-6/qgeotiledmappingmanagerengineprivate.html
    """
    #  QGeoTiledMappingManagerEnginePrivate::
    #      QGeoTiledMappingManagerEnginePrivate()
    self._noteCreation(
        QGeoTiledMappingManagerEnginePrivate, lambda: Rituals.callFrom(
            'QtLocation',
            'ritual_ZN36QGeoTiledMappingManagerEnginePrivateC1Ev',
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
