"""
QGraphicsItemCache binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtWidgets/6.12.0/QtWidgets/private/qgraphicsitem_p.h, Qt 6.12.0. Changes
#  made here are lost.
#
#  Qt means QGraphicsItemCache to be private: it declares the class in a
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
from ..QtCore import QList
from ..QtGui import QPixmapCache


class QGraphicsItemCache(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QGraphicsItemCache: a plain Python object standing in
  front of one C++ QGraphicsItemCache.

  C++ hands a QGraphicsItemCache around as a copy, so every C++
  QGraphicsItemCache behind a cute one is Python's own: it is removed, by the
  ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QGraphicsItemCache that has a ritual and that Python
  can call so far, 1 name in all: 'purge'. It can be made from Python, in 2
  ways; see '__init__'. The data members of Qt's QGraphicsItemCache that
  Python can read are attributes, 5 in all: 'boundingRect', 'fixedSize',
  'key', 'exposed', 'allExposed'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QGraphicsItemCache::~QGraphicsItemCache()': the destructor: Python
    removes its C++ QGraphicsItemCache by it, and has no other use for it.

  What to expect
  --------------

  - The C++ QGraphicsItemCache is created at the first use, not by
    'QGraphicsItemCache(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QGraphicsItemCache back gives a copy the ritual made
    for Python, in a new cute QGraphicsItemCache.
  """

  #  The classes Qt writes inside QGraphicsItemCache, each a class in here as
  #  in C++.

  class DeviceData(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QGraphicsItemCache::DeviceData: a plain Python
    object standing in front of one C++ QGraphicsItemCache::DeviceData.

    C++ hands a QGraphicsItemCache::DeviceData around as a copy, so every C++
    QGraphicsItemCache::DeviceData behind a cute one is Python's own: it is
    removed, by the ritual named in '__delete_ritual__', when the cute object
    goes.

    What exists
    -----------

    No function of Qt's QGraphicsItemCache::DeviceData yet. It can be made
    from Python, in 2 ways; see '__init__'. The data members of Qt's
    QGraphicsItemCache::DeviceData that Python can read are attributes, 3 in
    all: 'lastTransform', 'cacheIndent', 'key'; see the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QGraphicsItemCache::DeviceData::~DeviceData()': the destructor:
      Python removes its C++ QGraphicsItemCache::DeviceData by it, and has no
      other use for it.

    What to expect
    --------------

    - The C++ QGraphicsItemCache::DeviceData is created at the first use, not
      by 'QGraphicsItemCache::DeviceData(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QGraphicsItemCache::DeviceData back gives a copy
      the ritual made for Python, in a new cute
      QGraphicsItemCache::DeviceData.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QGraphicsItemCache::DeviceData'

    #  Qt's '~QGraphicsItemCache::DeviceData()'. Naming it makes this a value
    #  class: Python owns every C++ QGraphicsItemCache::DeviceData behind a
    #  cute one, and removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN18QGraphicsItemCache10DeviceDataD1Ev'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QGraphicsItemCache::DeviceData, each read and
    #  written by rituals of its own. A member that is a value of a class is
    #  read in place: what reading it gives stands for the member itself, so
    #  a change made through it changes this object, as in C++. One that
    #  cannot be changed has no function writing it, and writing it is
    #  refused.
    lastTransform = Field()
    cacheIndent = Field()
    key = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @lastTransform.GET
    def _getLastTransform(self) -> QTransform:
      """
      Reads Qt's data member 'QTransform
      QGraphicsItemCache::DeviceData::lastTransform' in place: what it gives
      stands for the member itself, and a change made through it changes this
      QGraphicsItemCache::DeviceData. It keeps this object alive while it is
      held.
      """
      #  reads the data member QTransform
      #      QGraphicsItemCache::DeviceData::lastTransform
      address = self.uglySide.call(
          'ritual_get_18QGraphicsItemCache10DeviceData13lastTransform',
      )
      from ..QtGui import QTransform
      return QTransform._cuteInside(address, self)

    @cacheIndent.GET
    def _getCacheIndent(self) -> QPoint:
      """
      Reads Qt's data member 'QPoint
      QGraphicsItemCache::DeviceData::cacheIndent' in place: what it gives
      stands for the member itself, and a change made through it changes this
      QGraphicsItemCache::DeviceData. It keeps this object alive while it is
      held.
      """
      #  reads the data member QPoint
      #      QGraphicsItemCache::DeviceData::cacheIndent
      address = self.uglySide.call(
          'ritual_get_18QGraphicsItemCache10DeviceData11cacheIndent',
      )
      from ..QtCore import QPoint
      return QPoint._cuteInside(address, self)

    @key.GET
    def _getKey(self) -> QPixmapCache.Key:
      """
      Reads Qt's data member 'QPixmapCache::Key
      QGraphicsItemCache::DeviceData::key' in place: what it gives stands for
      the member itself, and a change made through it changes this
      QGraphicsItemCache::DeviceData. It keeps this object alive while it is
      held.
      """
      #  reads the data member QPixmapCache::Key
      #      QGraphicsItemCache::DeviceData::key
      address = self.uglySide.call(
          'ritual_get_18QGraphicsItemCache10DeviceData3key',
      )
      return QPixmapCache.Key._cuteInside(address, self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @lastTransform.SET
    def _setLastTransform(self, value: QTransform) -> None:
      """
      Writes Qt's data member 'QTransform
      QGraphicsItemCache::DeviceData::lastTransform'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      from ..QtGui import QTransform
      if not isinstance(value, QTransform):
        raise TypeException('lastTransform', value, QTransform)
      #  writes the data member QTransform
      #      QGraphicsItemCache::DeviceData::lastTransform
      self.uglySide.call(
          'ritual_set_18QGraphicsItemCache10DeviceData13lastTransform',
          self._valueOf(value),
      )

    @cacheIndent.SET
    def _setCacheIndent(self, value: QPoint) -> None:
      """
      Writes Qt's data member 'QPoint
      QGraphicsItemCache::DeviceData::cacheIndent'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      from ..QtCore import QPoint
      if not isinstance(value, QPoint):
        raise TypeException('cacheIndent', value, QPoint)
      #  writes the data member QPoint
      #      QGraphicsItemCache::DeviceData::cacheIndent
      self.uglySide.call(
          'ritual_set_18QGraphicsItemCache10DeviceData11cacheIndent',
          self._valueOf(value),
      )

    @key.SET
    def _setKey(self, value: QPixmapCache.Key) -> None:
      """
      Writes Qt's data member 'QPixmapCache::Key
      QGraphicsItemCache::DeviceData::key'. Anything but what the member
      holds is refused with 'TypeException'.
      """
      if not isinstance(value, QPixmapCache.Key):
        raise TypeException('key', value, QPixmapCache.Key)
      #  writes the data member QPixmapCache::Key
      #      QGraphicsItemCache::DeviceData::key
      self.uglySide.call(
          'ritual_set_18QGraphicsItemCache10DeviceData3key',
          self._valueOf(value),
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> DeviceData:
      """
      Gives a new QGraphicsItemCache::DeviceData made by Qt's copy
      constructor: a C++ QGraphicsItemCache::DeviceData of its own, which
      Python owns, holding what this one holds.
      """
      return QGraphicsItemCache.DeviceData(self)

    def __deepcopy__(self, memo: dict) -> DeviceData:
      """As '__copy__': C++ copies a QGraphicsItemCache::DeviceData whole."""
      return QGraphicsItemCache.DeviceData(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QGraphicsItemCache::DeviceData::DeviceData()', which is called at the
      first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qgraphicsitemcache-devicedata.html#DeviceData
      """
      #  QGraphicsItemCache::DeviceData::DeviceData()
      self._noteCreation(
          QGraphicsItemCache.DeviceData, lambda: Rituals.callFrom(
              'QtWidgets', 'ritual_ZN18QGraphicsItemCache10DeviceDataC1Ev',
          ))

    @overload(THIS)
    def __init__(self, other: QGraphicsItemCache.DeviceData) -> None:
      """
      Notes what was given, for Qt's
      'QGraphicsItemCache::DeviceData::DeviceData(const
      QGraphicsItemCache::DeviceData &other)', which is called at the first
      use.

      Qt's own words:
      https://doc.qt.io/qt-6/qgraphicsitemcache-devicedata.html#DeviceData

      Parameters
      ----------

      other : QGraphicsItemCache.DeviceData
        Passed on as a value: Qt reads the C++
        QGraphicsItemCache::DeviceData, which stays Python's own.
      """
      #  QGraphicsItemCache::DeviceData::DeviceData(const
      #      QGraphicsItemCache::DeviceData &other)
      self._noteCreation(
          QGraphicsItemCache.DeviceData, lambda: Rituals.callFrom(
              'QtWidgets',
              'ritual_ZN18QGraphicsItemCache10DeviceDataC1ERKS0_',
              self._valueOf(other),
          ))

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  DOMAIN SPECIFIC  # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  OPTIONAL METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  REQUIRED METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  PARENT METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  PUBLIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QGraphicsItemCache'

  #  Qt's '~QGraphicsItemCache()'. Naming it makes this a value class: Python
  #  owns every C++ QGraphicsItemCache behind a cute one, and removes it by
  #  this ritual.
  __delete_ritual__ = 'ritual_ZN18QGraphicsItemCacheD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QGraphicsItemCache, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  boundingRect = Field()
  fixedSize = Field()
  key = Field()
  exposed = Field()
  allExposed = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @boundingRect.GET
  def _getBoundingRect(self) -> QRect:
    """
    Reads Qt's data member 'QRect QGraphicsItemCache::boundingRect' in place:
    what it gives stands for the member itself, and a change made through it
    changes this QGraphicsItemCache. It keeps this object alive while it is
    held.
    """
    #  reads the data member QRect QGraphicsItemCache::boundingRect
    address = self.uglySide.call(
        'ritual_get_18QGraphicsItemCache12boundingRect',
    )
    from ..QtCore import QRect
    return QRect._cuteInside(address, self)

  @fixedSize.GET
  def _getFixedSize(self) -> QSize:
    """
    Reads Qt's data member 'QSize QGraphicsItemCache::fixedSize' in place:
    what it gives stands for the member itself, and a change made through it
    changes this QGraphicsItemCache. It keeps this object alive while it is
    held.
    """
    #  reads the data member QSize QGraphicsItemCache::fixedSize
    address = self.uglySide.call('ritual_get_18QGraphicsItemCache9fixedSize')
    from ..QtCore import QSize
    return QSize._cuteInside(address, self)

  @key.GET
  def _getKey(self) -> QPixmapCache.Key:
    """
    Reads Qt's data member 'QPixmapCache::Key QGraphicsItemCache::key' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QGraphicsItemCache. It keeps this object alive
    while it is held.
    """
    #  reads the data member QPixmapCache::Key QGraphicsItemCache::key
    address = self.uglySide.call('ritual_get_18QGraphicsItemCache3key')
    return QPixmapCache.Key._cuteInside(address, self)

  @exposed.GET
  def _getExposed(self) -> QList[QRectF]:
    """
    Reads Qt's data member 'QList<QRectF> QGraphicsItemCache::exposed' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QGraphicsItemCache. It keeps this object alive
    while it is held.
    """
    #  reads the data member QList<QRectF> QGraphicsItemCache::exposed
    address = self.uglySide.call('ritual_get_18QGraphicsItemCache7exposed')
    from ..QtCore import QRectF
    return QList[QRectF]._cuteInside(address, self)

  @allExposed.GET
  def _getAllExposed(self) -> bool:
    """
    Reads Qt's data member 'bool QGraphicsItemCache::allExposed'.
    """
    #  reads the data member bool QGraphicsItemCache::allExposed
    return self.uglySide.call('ritual_get_18QGraphicsItemCache10allExposed')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @boundingRect.SET
  def _setBoundingRect(self, value: QRect) -> None:
    """
    Writes Qt's data member 'QRect QGraphicsItemCache::boundingRect'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QRect
    if not isinstance(value, QRect):
      raise TypeException('boundingRect', value, QRect)
    #  writes the data member QRect QGraphicsItemCache::boundingRect
    self.uglySide.call(
        'ritual_set_18QGraphicsItemCache12boundingRect',
        self._valueOf(value),
    )

  @fixedSize.SET
  def _setFixedSize(self, value: QSize) -> None:
    """
    Writes Qt's data member 'QSize QGraphicsItemCache::fixedSize'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QSize
    if not isinstance(value, QSize):
      raise TypeException('fixedSize', value, QSize)
    #  writes the data member QSize QGraphicsItemCache::fixedSize
    self.uglySide.call(
        'ritual_set_18QGraphicsItemCache9fixedSize', self._valueOf(value),
    )

  @key.SET
  def _setKey(self, value: QPixmapCache.Key) -> None:
    """
    Writes Qt's data member 'QPixmapCache::Key QGraphicsItemCache::key'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, QPixmapCache.Key):
      raise TypeException('key', value, QPixmapCache.Key)
    #  writes the data member QPixmapCache::Key QGraphicsItemCache::key
    self.uglySide.call(
        'ritual_set_18QGraphicsItemCache3key', self._valueOf(value),
    )

  @exposed.SET
  def _setExposed(self, value: QList[QRectF]) -> None:
    """
    Writes Qt's data member 'QList<QRectF> QGraphicsItemCache::exposed'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QRectF
    if isinstance(value, (list, tuple)):
      value = QList[QRectF](value)
    if not isinstance(value, QList[QRectF]):
      raise TypeException('exposed', value, QList[QRectF])
    #  writes the data member QList<QRectF> QGraphicsItemCache::exposed
    self.uglySide.call(
        'ritual_set_18QGraphicsItemCache7exposed', self._valueOf(value),
    )

  @allExposed.SET
  def _setAllExposed(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QGraphicsItemCache::allExposed'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('allExposed', value, bool)
    #  writes the data member bool QGraphicsItemCache::allExposed
    self.uglySide.call('ritual_set_18QGraphicsItemCache10allExposed', value)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QGraphicsItemCache:
    """
    Gives a new QGraphicsItemCache made by Qt's copy constructor: a C++
    QGraphicsItemCache of its own, which Python owns, holding what this one
    holds.
    """
    return QGraphicsItemCache(self)

  def __deepcopy__(self, memo: dict) -> QGraphicsItemCache:
    """As '__copy__': C++ copies a QGraphicsItemCache whole."""
    return QGraphicsItemCache(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QGraphicsItemCache::QGraphicsItemCache()', which is called at the first
    use.

    Qt's own words:
    https://doc.qt.io/qt-6/qgraphicsitemcache.html#QGraphicsItemCache
    """
    #  QGraphicsItemCache::QGraphicsItemCache()
    self._noteCreation(QGraphicsItemCache, lambda: Rituals.callFrom(
        'QtWidgets', 'ritual_ZN18QGraphicsItemCacheC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QGraphicsItemCache) -> None:
    """
    Notes what was given, for Qt's
    'QGraphicsItemCache::QGraphicsItemCache(const QGraphicsItemCache
    &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qgraphicsitemcache.html#QGraphicsItemCache

    Parameters
    ----------

    other : QGraphicsItemCache
      Passed on as a value: Qt reads the C++ QGraphicsItemCache, which stays
      Python's own.
    """
    #  QGraphicsItemCache::QGraphicsItemCache(const QGraphicsItemCache
    #      &other)
    self._noteCreation(QGraphicsItemCache, lambda: Rituals.callFrom(
        'QtWidgets', 'ritual_ZN18QGraphicsItemCacheC1ERKS_',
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

  def purge(self) -> None:
    """
    Calls Qt's 'void QGraphicsItemCache::purge()'.

    Qt's own words: https://doc.qt.io/qt-6/qgraphicsitemcache.html#purge
    """
    #  void QGraphicsItemCache::purge()
    self.uglySide.call('ritual_ZN18QGraphicsItemCache5purgeEv')
