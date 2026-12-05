"""
QGraphicsItemEffectSourcePrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtWidgets/6.12.0/QtWidgets/private/qgraphicsitem_p.h, Qt 6.12.0. Changes
#  made here are lost.
#
#  Qt means QGraphicsItemEffectSourcePrivate to be private: it declares the
#  class in a header it calls private. cutienator does not care. Qt hands
#  objects of the class out all the same, and a class we are handed is a
#  class we have.
from __future__ import annotations

import ctypes
from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import WAIT
from ..occult import Rituals
from ..QtCore import Qt
from . import QGraphicsEffect, QGraphicsEffectSourcePrivate

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional, Tuple

  from ..QtCore import QPoint, QRect, QRectF
  from ..QtGui import QPainter, QPixmap
  from . import QGraphicsItem, QStyleOption, QWidget
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QGraphicsItem = WAIT['QGraphicsItem']
  QPainter = WAIT['QPainter']
  QPoint = WAIT['QPoint']
  QRectF = WAIT['QRectF']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QGraphicsItemEffectSourcePrivate(QGraphicsEffectSourcePrivate):
  """
  The cute side of Qt's QGraphicsItemEffectSourcePrivate: a plain Python
  object standing in front of one C++ QGraphicsItemEffectSourcePrivate.

  It is built on the cute 'QGraphicsEffectSourcePrivate', as Qt's
  QGraphicsItemEffectSourcePrivate is built on Qt's
  QGraphicsEffectSourcePrivate, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QGraphicsItemEffectSourcePrivate that has a ritual
  and that Python can call so far, 12 names in all: 'detach', 'graphicsItem',
  'widget', 'update', 'effectBoundingRectChanged', 'isPixmap', 'styleOption',
  'deviceRect', 'boundingRect', 'draw', 'pixmap', 'paddedEffectRect'. It can
  be made from Python, in 1 way; see '__init__'. The data members of Qt's
  QGraphicsItemEffectSourcePrivate that Python can read are attributes, 3 in
  all: 'item', 'info', 'lastEffectTransform'; see the section 'NAMESPACE'.

  What to expect
  --------------

  - The C++ QGraphicsItemEffectSourcePrivate is created at the first use, not
    by 'QGraphicsItemEffectSourcePrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QGraphicsItemEffectSourcePrivate.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QGraphicsItemEffectSourcePrivate'

  #  What C++ makes a QGraphicsItemEffectSourcePrivate of, unasked, where a
  #  QGraphicsItemEffectSourcePrivate is taken: the one argument of each
  #  constructor Qt does not declare 'explicit'. A call given one of these
  #  where a QGraphicsItemEffectSourcePrivate is taken makes one of it; see
  #  'CuteSpace'.
  __implicit_from__ = ('QGraphicsItem',)

  #  A C++ QGraphicsItemEffectSourcePrivate Python makes is of a Cute++
  #  class, in which Python can take functions over. This ritual hands one
  #  over; see 'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QGraphicsItemEffectSourcePrivate'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QGraphicsItemEffectSourcePrivate, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  item = Field()
  info = Field()
  lastEffectTransform = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @item.GET
  def _getItem(self) -> Optional[QGraphicsItem]:
    """
    Reads Qt's data member 'QGraphicsItem *
    QGraphicsItemEffectSourcePrivate::item'.
    """
    #  reads the data member QGraphicsItem *
    #      QGraphicsItemEffectSourcePrivate::item
    address = self.uglySide.call(
        'ritual_get_32QGraphicsItemEffectSourcePrivate4item',
    )
    from . import QGraphicsItem
    return QGraphicsItem._cuteAt(address)

  @info.GET
  def _getInfo(self) -> Optional[QGraphicsItemPaintInfo]:
    """
    Reads Qt's data member 'QGraphicsItemPaintInfo *
    QGraphicsItemEffectSourcePrivate::info'.
    """
    #  reads the data member QGraphicsItemPaintInfo *
    #      QGraphicsItemEffectSourcePrivate::info
    address = self.uglySide.call(
        'ritual_get_32QGraphicsItemEffectSourcePrivate4info',
    )
    from . import QGraphicsItemPaintInfo
    return QGraphicsItemPaintInfo._cuteAt(address)

  @lastEffectTransform.GET
  def _getLastEffectTransform(self) -> QTransform:
    """
    Reads Qt's data member 'QTransform
    QGraphicsItemEffectSourcePrivate::lastEffectTransform' in place: what it
    gives stands for the member itself, and a change made through it changes
    this QGraphicsItemEffectSourcePrivate. It keeps this object alive while
    it is held.
    """
    #  reads the data member QTransform
    #      QGraphicsItemEffectSourcePrivate::lastEffectTransform
    address = self.uglySide.call(
        'ritual_get_32QGraphicsItemEffectSourcePrivate19lastEffectTransform',
    )
    from ..QtGui import QTransform
    return QTransform._cuteInside(address, self)

  def graphicsItem(self) -> Optional[QGraphicsItem]:
    """
    Calls Qt's 'const QGraphicsItem
    *QGraphicsItemEffectSourcePrivate::graphicsItem() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgraphicsitemeffectsourceprivate.html#graphicsItem

    Returns
    -------

    Optional[QGraphicsItem]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QGraphicsItem *QGraphicsItemEffectSourcePrivate::graphicsItem()
    #      const
    ritual = 'ritual_ZNK32QGraphicsItemEffectSourcePrivate12graphicsItemEv'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZNK32QGraphicsItemEffectSourcePrivate12graphicsItemEv')
    address = self.uglySide.call(ritual)
    from . import QGraphicsItem
    return QGraphicsItem._cuteAt(address)

  def widget(self) -> Optional[QWidget]:
    """
    Calls Qt's 'const QWidget *QGraphicsItemEffectSourcePrivate::widget()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgraphicsitemeffectsourceprivate.html#widget

    Returns
    -------

    Optional[QWidget]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QWidget *QGraphicsItemEffectSourcePrivate::widget() const
    ritual = 'ritual_ZNK32QGraphicsItemEffectSourcePrivate6widgetEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK32QGraphicsItemEffectSourcePrivate6widgetEv'
    address = self.uglySide.call(ritual)
    from . import QWidget
    return QWidget._cuteAt(address)

  def isPixmap(self) -> bool:
    """
    Calls Qt's 'bool QGraphicsItemEffectSourcePrivate::isPixmap() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgraphicsitemeffectsourceprivate.html#isPixmap
    """
    #  bool QGraphicsItemEffectSourcePrivate::isPixmap() const
    ritual = 'ritual_ZNK32QGraphicsItemEffectSourcePrivate8isPixmapEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK32QGraphicsItemEffectSourcePrivate8isPixmapEv'
    return self.uglySide.call(ritual)

  def styleOption(self) -> Optional[QStyleOption]:
    """
    Calls Qt's 'const QStyleOption
    *QGraphicsItemEffectSourcePrivate::styleOption() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgraphicsitemeffectsourceprivate.html#styleOption

    Returns
    -------

    Optional[QStyleOption]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QStyleOption *QGraphicsItemEffectSourcePrivate::styleOption()
    #      const
    ritual = 'ritual_ZNK32QGraphicsItemEffectSourcePrivate11styleOptionEv'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZNK32QGraphicsItemEffectSourcePrivate11styleOptionEv')
    address = self.uglySide.call(ritual)
    from . import QStyleOption
    return QStyleOption._cuteAt(address)

  def deviceRect(self) -> QRect:
    """
    Calls Qt's 'QRect QGraphicsItemEffectSourcePrivate::deviceRect() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgraphicsitemeffectsourceprivate.html#deviceRect

    Returns
    -------

    QRect
      A new cute QRect around the copy Qt gave back. Python owns it.
    """
    #  QRect QGraphicsItemEffectSourcePrivate::deviceRect() const
    ritual = 'ritual_ZNK32QGraphicsItemEffectSourcePrivate10deviceRectEv'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZNK32QGraphicsItemEffectSourcePrivate10deviceRectEv')
    address = self.uglySide.call(ritual)
    from ..QtCore import QRect
    return QRect._cuteOwning(address)

  @overload(Qt.CoordinateSystem)
  def boundingRect(self, system: Qt.CoordinateSystem) -> QRectF:
    """
    Calls Qt's 'QRectF
    QGraphicsItemEffectSourcePrivate::boundingRect(Qt::CoordinateSystem
    system) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgraphicsitemeffectsourceprivate.html#boundingRect

    Parameters
    ----------

    system : Qt.CoordinateSystem
      Passed on as its number.

    Returns
    -------

    QRectF
      A new cute QRectF around the copy Qt gave back. Python owns it.
    """
    #  QRectF QGraphicsItemEffectSourcePrivate::boundingRect(Qt::
    #      CoordinateSystem system) const
    ritual = (
        'ritual_ZNK32QGraphicsItemEffectSourcePrivate12boundingRectEN2Qt16C'
        'oordinateSystemE')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZNK32QGraphicsItemEffectSourcePrivate12boundingRectEN'
          '2Qt16CoordinateSystemE')
    address = self.uglySide.call(ritual, system.value)
    from ..QtCore import QRectF
    return QRectF._cuteOwning(address)

  @overload(Qt.CoordinateSystem, QPoint, QGraphicsEffect.PixmapPadMode)
  @overload(Qt.CoordinateSystem, NoneType, QGraphicsEffect.PixmapPadMode)
  def pixmap(
      self,
      system: Qt.CoordinateSystem,
      offset: Optional[QPoint],
      mode: QGraphicsEffect.PixmapPadMode,
  ) -> QPixmap:
    """
    Calls Qt's 'QPixmap
    QGraphicsItemEffectSourcePrivate::pixmap(Qt::CoordinateSystem system,
    QPoint *offset, QGraphicsEffect::PixmapPadMode mode) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgraphicsitemeffectsourceprivate.html#pixmap

    Parameters
    ----------

    system : Qt.CoordinateSystem
      Passed on as its number.

    offset : Optional[QPoint]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    mode : QGraphicsEffect.PixmapPadMode
      Passed on as its number.

    Returns
    -------

    QPixmap
      A new cute QPixmap around the copy Qt gave back. Python owns it.
    """
    #  QPixmap QGraphicsItemEffectSourcePrivate::pixmap(Qt::CoordinateSystem
    #      system, QPoint *offset, QGraphicsEffect::PixmapPadMode mode) const
    ritual = (
        'ritual_ZNK32QGraphicsItemEffectSourcePrivate6pixmapEN2Qt16Coordina'
        'teSystemEP6QPointN15QGraphicsEffect13PixmapPadModeE')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZNK32QGraphicsItemEffectSourcePrivate6pixmapEN2Qt16Co'
          'ordinateSystemEP6QPointN15QGraphicsEffect13PixmapPadModeE')
    address = self.uglySide.call(
        ritual, system.value, self._addressOf(offset), mode.value,
    )
    from ..QtGui import QPixmap
    return QPixmap._cuteOwning(address)

  @overload(Qt.CoordinateSystem, QGraphicsEffect.PixmapPadMode, QRectF)
  def paddedEffectRect(
      self,
      system: Qt.CoordinateSystem,
      mode: QGraphicsEffect.PixmapPadMode,
      sourceRect: QRectF,
  ) -> Tuple[QRectF, bool]:
    """
    Calls Qt's 'QRectF
    QGraphicsItemEffectSourcePrivate::paddedEffectRect(Qt::CoordinateSystem
    system, QGraphicsEffect::PixmapPadMode mode, const QRectF &sourceRect,
    bool *unpadded) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgraphicsitemeffectsourceprivate.html

    Parameters
    ----------

    system : Qt.CoordinateSystem
      Passed on as its number.

    mode : QGraphicsEffect.PixmapPadMode
      Passed on as its number.

    sourceRect : QRectF
      Passed on as a value: Qt reads the C++ QRectF, which stays Python's
      own.

    Returns
    -------

    Tuple[QRectF, bool]
      A new cute QRectF around the copy Qt gave back. Python owns it. Then
      what Qt left in 'unpadded'.
    """
    #  QRectF QGraphicsItemEffectSourcePrivate::paddedEffectRect(Qt::
    #      CoordinateSystem system, QGraphicsEffect::PixmapPadMode mode,
    #      const QRectF &sourceRect, bool *unpadded) const
    unpadded = ctypes.c_bool()
    address = self.uglySide.call(
        'ritual_ZNK32QGraphicsItemEffectSourcePrivate16paddedEffectRectEN2Q'
        't16CoordinateSystemEN15QGraphicsEffect13PixmapPadModeERK6QRectFPb',
        system.value, mode.value, self._valueOf(sourceRect),
        ctypes.addressof(unpadded),
    )
    from ..QtCore import QRectF
    given = QRectF._cuteOwning(address)
    return given, unpadded.value

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @item.SET
  def _setItem(self, value: QGraphicsItem) -> None:
    """
    Writes Qt's data member 'QGraphicsItem *
    QGraphicsItemEffectSourcePrivate::item'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from . import QGraphicsItem
    if not isinstance(value, (QGraphicsItem, NoneType)):
      raise TypeException('item', value, QGraphicsItem, NoneType)
    #  writes the data member QGraphicsItem *
    #      QGraphicsItemEffectSourcePrivate::item
    self.uglySide.call(
        'ritual_set_32QGraphicsItemEffectSourcePrivate4item',
        self._addressOf(value, 'QGraphicsItem'),
    )

  @info.SET
  def _setInfo(self, value: QGraphicsItemPaintInfo) -> None:
    """
    Writes Qt's data member 'QGraphicsItemPaintInfo *
    QGraphicsItemEffectSourcePrivate::info'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from . import QGraphicsItemPaintInfo
    if not isinstance(value, (QGraphicsItemPaintInfo, NoneType)):
      raise TypeException('info', value, QGraphicsItemPaintInfo, NoneType)
    #  writes the data member QGraphicsItemPaintInfo *
    #      QGraphicsItemEffectSourcePrivate::info
    self.uglySide.call(
        'ritual_set_32QGraphicsItemEffectSourcePrivate4info',
        self._addressOf(value),
    )

  @lastEffectTransform.SET
  def _setLastEffectTransform(self, value: QTransform) -> None:
    """
    Writes Qt's data member 'QTransform
    QGraphicsItemEffectSourcePrivate::lastEffectTransform'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QTransform
    if not isinstance(value, QTransform):
      raise TypeException('lastEffectTransform', value, QTransform)
    #  writes the data member QTransform
    #      QGraphicsItemEffectSourcePrivate::lastEffectTransform
    self.uglySide.call(
        'ritual_set_32QGraphicsItemEffectSourcePrivate19lastEffectTransform',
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

  @overload(QGraphicsItem)
  @overload(NoneType)
  def __init__(self, i: Optional[QGraphicsItem]) -> None:
    """
    Notes what was given, for Qt's
    'QGraphicsItemEffectSourcePrivate::QGraphicsItemEffectSourcePrivate(
    QGraphicsItem *i)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qgraphicsitemeffectsourceprivate.html

    Parameters
    ----------

    i : Optional[QGraphicsItem]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  QGraphicsItemEffectSourcePrivate::
    #      QGraphicsItemEffectSourcePrivate(QGraphicsItem *i)
    self._noteCreation(
        QGraphicsItemEffectSourcePrivate, lambda: Rituals.callFrom(
            'QtWidgets',
            'ritual_ZN32QGraphicsItemEffectSourcePrivateC1EP13QGraphicsItem',
            self._addressOf(i, 'QGraphicsItem'),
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

  def detach(self) -> None:
    """
    Calls Qt's 'void QGraphicsItemEffectSourcePrivate::detach()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgraphicsitemeffectsourceprivate.html#detach
    """
    #  void QGraphicsItemEffectSourcePrivate::detach()
    ritual = 'ritual_ZN32QGraphicsItemEffectSourcePrivate6detachEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN32QGraphicsItemEffectSourcePrivate6detachEv'
    self.uglySide.call(ritual)

  def update(self) -> None:
    """
    Calls Qt's 'void QGraphicsItemEffectSourcePrivate::update()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgraphicsitemeffectsourceprivate.html#update
    """
    #  void QGraphicsItemEffectSourcePrivate::update()
    ritual = 'ritual_ZN32QGraphicsItemEffectSourcePrivate6updateEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN32QGraphicsItemEffectSourcePrivate6updateEv'
    self.uglySide.call(ritual)

  def effectBoundingRectChanged(self) -> None:
    """
    Calls Qt's 'void
    QGraphicsItemEffectSourcePrivate::effectBoundingRectChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgraphicsitemeffectsourceprivate.html
    """
    #  void QGraphicsItemEffectSourcePrivate::effectBoundingRectChanged()
    ritual = (
        'ritual_ZN32QGraphicsItemEffectSourcePrivate25effectBoundingRectCha'
        'ngedEv')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN32QGraphicsItemEffectSourcePrivate25effectBoundingR'
          'ectChangedEv')
    self.uglySide.call(ritual)

  @overload(QPainter)
  @overload(NoneType)
  def draw(self, painter: Optional[QPainter]) -> None:
    """
    Calls Qt's 'void QGraphicsItemEffectSourcePrivate::draw(QPainter *a0)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgraphicsitemeffectsourceprivate.html#draw

    Parameters
    ----------

    painter : Optional[QPainter]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QGraphicsItemEffectSourcePrivate::draw(QPainter *a0)
    ritual = 'ritual_ZN32QGraphicsItemEffectSourcePrivate4drawEP8QPainter'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN32QGraphicsItemEffectSourcePrivate4drawEP8QPainter')
    self.uglySide.call(ritual, self._addressOf(painter))
