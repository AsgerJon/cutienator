"""
QGeoTileFetcherPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtLocation/6.12.0/QtLocation/private/qgeotilefetcher_p_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means QGeoTileFetcherPrivate to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..occult import Rituals
from ..QtCore import QHash, QList, QObjectPrivate

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from . import QGeoTileFetcher

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QGeoTileFetcherPrivate(QObjectPrivate):
  """
  The cute side of Qt's QGeoTileFetcherPrivate: a plain Python object
  standing in front of one C++ QGeoTileFetcherPrivate.

  It is built on the cute 'QObjectPrivate', as Qt's QGeoTileFetcherPrivate is
  built on Qt's QObjectPrivate, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QGeoTileFetcherPrivate that has a ritual and that
  Python can call so far, 1 name in all: 'q_func'. It can be made from
  Python, in 1 way; see '__init__'. The data members of Qt's
  QGeoTileFetcherPrivate that Python can read are attributes, 4 in all:
  'queue_', 'invmap_', 'engine_', 'enabled_'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'const QGeoTileFetcher *QGeoTileFetcherPrivate::q_func() const':
    takes in Python what 'QGeoTileFetcher *QGeoTileFetcherPrivate::q_func()'
    takes.

  What to expect
  --------------

  - The C++ QGeoTileFetcherPrivate is created at the first use, not by
    'QGeoTileFetcherPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QGeoTileFetcherPrivate.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QGeoTileFetcherPrivate'

  #  A C++ QGeoTileFetcherPrivate Python makes is of a Cute++ class, in which
  #  Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QGeoTileFetcherPrivate'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QGeoTileFetcherPrivate, each read and written
  #  by rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  queue_ = Field()
  invmap_ = Field()
  engine_ = Field()
  enabled_ = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @queue_.GET
  def _getQueue_(self) -> QList[QGeoTileSpec]:
    """
    Reads Qt's data member 'QList<QGeoTileSpec>
    QGeoTileFetcherPrivate::queue_' in place: what it gives stands for the
    member itself, and a change made through it changes this
    QGeoTileFetcherPrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QList<QGeoTileSpec>
    #      QGeoTileFetcherPrivate::queue_
    address = self.uglySide.call(
        'ritual_get_22QGeoTileFetcherPrivate6queue_',
    )
    from . import QGeoTileSpec
    return QList[QGeoTileSpec]._cuteInside(address, self)

  @invmap_.GET
  def _getInvmap_(self) -> QHash[QGeoTileSpec, QGeoTiledMapReply]:
    """
    Reads Qt's data member 'QHash<QGeoTileSpec, QGeoTiledMapReply *>
    QGeoTileFetcherPrivate::invmap_' in place: what it gives stands for the
    member itself, and a change made through it changes this
    QGeoTileFetcherPrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QHash<QGeoTileSpec, QGeoTiledMapReply *>
    #      QGeoTileFetcherPrivate::invmap_
    address = self.uglySide.call(
        'ritual_get_22QGeoTileFetcherPrivate7invmap_',
    )
    from . import QGeoTiledMapReply
    return QHash[QGeoTileSpec, QGeoTiledMapReply]._cuteInside(address, self)

  @engine_.GET
  def _getEngine_(self) -> Optional[QGeoMappingManagerEngine]:
    """
    Reads Qt's data member 'QGeoMappingManagerEngine *
    QGeoTileFetcherPrivate::engine_'.
    """
    #  reads the data member QGeoMappingManagerEngine *
    #      QGeoTileFetcherPrivate::engine_
    address = self.uglySide.call(
        'ritual_get_22QGeoTileFetcherPrivate7engine_',
    )
    from . import QGeoMappingManagerEngine
    return QGeoMappingManagerEngine._cuteAt(address)

  @enabled_.GET
  def _getEnabled_(self) -> bool:
    """
    Reads Qt's data member 'bool QGeoTileFetcherPrivate::enabled_'.
    """
    #  reads the data member bool QGeoTileFetcherPrivate::enabled_
    return self.uglySide.call('ritual_get_22QGeoTileFetcherPrivate8enabled_')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @queue_.SET
  def _setQueue_(self, value: QList[QGeoTileSpec]) -> None:
    """
    Writes Qt's data member 'QList<QGeoTileSpec>
    QGeoTileFetcherPrivate::queue_'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from . import QGeoTileSpec
    if isinstance(value, (list, tuple)):
      value = QList[QGeoTileSpec](value)
    if not isinstance(value, QList[QGeoTileSpec]):
      raise TypeException('queue_', value, QList[QGeoTileSpec])
    #  writes the data member QList<QGeoTileSpec>
    #      QGeoTileFetcherPrivate::queue_
    self.uglySide.call(
        'ritual_set_22QGeoTileFetcherPrivate6queue_', self._valueOf(value),
    )

  @invmap_.SET
  def _setInvmap_(
      self,
      value: QHash[QGeoTileSpec, QGeoTiledMapReply],
  ) -> None:
    """
    Writes Qt's data member 'QHash<QGeoTileSpec, QGeoTiledMapReply *>
    QGeoTileFetcherPrivate::invmap_'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from . import QGeoTiledMapReply
    if isinstance(value, (list, tuple)):
      value = QHash[QGeoTileSpec, QGeoTiledMapReply](value)
    if not isinstance(value, QHash[QGeoTileSpec, QGeoTiledMapReply]):
      raise TypeException(
          'invmap_', value, QHash[QGeoTileSpec, QGeoTiledMapReply])
    #  writes the data member QHash<QGeoTileSpec, QGeoTiledMapReply *>
    #      QGeoTileFetcherPrivate::invmap_
    self.uglySide.call(
        'ritual_set_22QGeoTileFetcherPrivate7invmap_', self._valueOf(value),
    )

  @engine_.SET
  def _setEngine_(self, value: QGeoMappingManagerEngine) -> None:
    """
    Writes Qt's data member 'QGeoMappingManagerEngine *
    QGeoTileFetcherPrivate::engine_'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from . import QGeoMappingManagerEngine
    if not isinstance(value, (QGeoMappingManagerEngine, NoneType)):
      raise TypeException(
          'engine_', value, QGeoMappingManagerEngine, NoneType)
    #  writes the data member QGeoMappingManagerEngine *
    #      QGeoTileFetcherPrivate::engine_
    self.uglySide.call(
        'ritual_set_22QGeoTileFetcherPrivate7engine_',
        self._addressOf(value),
    )

  @enabled_.SET
  def _setEnabled_(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QGeoTileFetcherPrivate::enabled_'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('enabled_', value, bool)
    #  writes the data member bool QGeoTileFetcherPrivate::enabled_
    self.uglySide.call('ritual_set_22QGeoTileFetcherPrivate8enabled_', value)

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
    'QGeoTileFetcherPrivate::QGeoTileFetcherPrivate()', which is called at
    the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qgeotilefetcherprivate.html#QGeoTileFetcherPrivate
    """
    #  QGeoTileFetcherPrivate::QGeoTileFetcherPrivate()
    self._noteCreation(QGeoTileFetcherPrivate, lambda: Rituals.callFrom(
        'QtLocation', 'ritual_ZN22QGeoTileFetcherPrivateC1Ev',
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

  def q_func(self) -> Optional[QGeoTileFetcher]:
    """
    Calls Qt's 'QGeoTileFetcher *QGeoTileFetcherPrivate::q_func()'.

    Qt's own words: https://doc.qt.io/qt-6/qgeotilefetcherprivate.html#q_func

    Returns
    -------

    Optional[QGeoTileFetcher]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QGeoTileFetcher *QGeoTileFetcherPrivate::q_func()
    address = self.uglySide.call(
        'ritual_ZN22QGeoTileFetcherPrivate6q_funcEv',
    )
    from . import QGeoTileFetcher
    return QGeoTileFetcher._cuteAt(address)
