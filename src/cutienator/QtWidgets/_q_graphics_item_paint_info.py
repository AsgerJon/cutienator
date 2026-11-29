"""
QGraphicsItemPaintInfo binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtWidgets/6.12.0/QtWidgets/private/qgraphicsitem_p.h, Qt 6.12.0. Changes
#  made here are lost.
#
#  Qt means QGraphicsItemPaintInfo to be private: it declares the class in a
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


class QGraphicsItemPaintInfo(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QGraphicsItemPaintInfo: a plain Python object
  standing in front of one C++ QGraphicsItemPaintInfo.

  C++ hands a QGraphicsItemPaintInfo around as a copy, so every C++
  QGraphicsItemPaintInfo behind a cute one is Python's own: it is removed, by
  the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's QGraphicsItemPaintInfo yet. It can be made from Python,
  in 1 way; see '__init__'. The data members of Qt's QGraphicsItemPaintInfo
  that Python can read are attributes, 10 in all: 'viewTransform',
  'transformPtr', 'effectTransform', 'exposedRegion', 'widget', 'option',
  'painter', 'opacity', 'wasDirtySceneTransform', 'drawItem'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QGraphicsItemPaintInfo::QGraphicsItemPaintInfo(const QTransform
    *const xform1, const QTransform *const xform2, const QTransform *const
    xform3, QRegion *r, QWidget *w, QStyleOptionGraphicsItem *opt, QPainter
    *p, qreal o, bool b1, bool b2)': takes a type Python has no way to hand
    over yet.
  - Qt's 'QGraphicsItemPaintInfo::~QGraphicsItemPaintInfo()': the destructor:
    Python removes its C++ QGraphicsItemPaintInfo by it, and has no other use
    for it.

  What to expect
  --------------

  - The C++ QGraphicsItemPaintInfo is created at the first use, not by
    'QGraphicsItemPaintInfo(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QGraphicsItemPaintInfo back gives a copy the ritual
    made for Python, in a new cute QGraphicsItemPaintInfo.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QGraphicsItemPaintInfo'

  #  Qt's '~QGraphicsItemPaintInfo()'. Naming it makes this a value class:
  #  Python owns every C++ QGraphicsItemPaintInfo behind a cute one, and
  #  removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN22QGraphicsItemPaintInfoD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QGraphicsItemPaintInfo, each read and written
  #  by rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  viewTransform = Field()
  transformPtr = Field()
  effectTransform = Field()
  exposedRegion = Field()
  widget = Field()
  option = Field()
  painter = Field()
  opacity = Field()
  wasDirtySceneTransform = Field()
  drawItem = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @viewTransform.GET
  def _getViewTransform(self) -> Optional[QTransform]:
    """
    Reads Qt's data member 'const QTransform *
    QGraphicsItemPaintInfo::viewTransform'.
    """
    #  reads the data member const QTransform *
    #      QGraphicsItemPaintInfo::viewTransform
    address = self.uglySide.call(
        'ritual_get_22QGraphicsItemPaintInfo13viewTransform',
    )
    from ..QtGui import QTransform
    return QTransform._cuteAt(address)

  @transformPtr.GET
  def _getTransformPtr(self) -> Optional[QTransform]:
    """
    Reads Qt's data member 'const QTransform *
    QGraphicsItemPaintInfo::transformPtr'.
    """
    #  reads the data member const QTransform *
    #      QGraphicsItemPaintInfo::transformPtr
    address = self.uglySide.call(
        'ritual_get_22QGraphicsItemPaintInfo12transformPtr',
    )
    from ..QtGui import QTransform
    return QTransform._cuteAt(address)

  @effectTransform.GET
  def _getEffectTransform(self) -> Optional[QTransform]:
    """
    Reads Qt's data member 'const QTransform *
    QGraphicsItemPaintInfo::effectTransform'.
    """
    #  reads the data member const QTransform *
    #      QGraphicsItemPaintInfo::effectTransform
    address = self.uglySide.call(
        'ritual_get_22QGraphicsItemPaintInfo15effectTransform',
    )
    from ..QtGui import QTransform
    return QTransform._cuteAt(address)

  @exposedRegion.GET
  def _getExposedRegion(self) -> Optional[QRegion]:
    """
    Reads Qt's data member 'QRegion * QGraphicsItemPaintInfo::exposedRegion'.
    """
    #  reads the data member QRegion * QGraphicsItemPaintInfo::exposedRegion
    address = self.uglySide.call(
        'ritual_get_22QGraphicsItemPaintInfo13exposedRegion',
    )
    from ..QtGui import QRegion
    return QRegion._cuteAt(address)

  @widget.GET
  def _getWidget(self) -> Optional[QWidget]:
    """
    Reads Qt's data member 'QWidget * QGraphicsItemPaintInfo::widget'.
    """
    #  reads the data member QWidget * QGraphicsItemPaintInfo::widget
    address = self.uglySide.call(
        'ritual_get_22QGraphicsItemPaintInfo6widget',
    )
    from . import QWidget
    return QWidget._cuteAt(address)

  @option.GET
  def _getOption(self) -> Optional[QStyleOptionGraphicsItem]:
    """
    Reads Qt's data member 'QStyleOptionGraphicsItem *
    QGraphicsItemPaintInfo::option'.
    """
    #  reads the data member QStyleOptionGraphicsItem *
    #      QGraphicsItemPaintInfo::option
    address = self.uglySide.call(
        'ritual_get_22QGraphicsItemPaintInfo6option',
    )
    from . import QStyleOptionGraphicsItem
    return QStyleOptionGraphicsItem._cuteAt(address)

  @painter.GET
  def _getPainter(self) -> Optional[QPainter]:
    """
    Reads Qt's data member 'QPainter * QGraphicsItemPaintInfo::painter'.
    """
    #  reads the data member QPainter * QGraphicsItemPaintInfo::painter
    address = self.uglySide.call(
        'ritual_get_22QGraphicsItemPaintInfo7painter',
    )
    from ..QtGui import QPainter
    return QPainter._cuteAt(address)

  @opacity.GET
  def _getOpacity(self) -> float:
    """
    Reads Qt's data member 'qreal QGraphicsItemPaintInfo::opacity'.
    """
    #  reads the data member qreal QGraphicsItemPaintInfo::opacity
    return self.uglySide.call('ritual_get_22QGraphicsItemPaintInfo7opacity')

  @wasDirtySceneTransform.GET
  def _getWasDirtySceneTransform(self) -> int:
    """
    Reads Qt's data member 'quint32
    QGraphicsItemPaintInfo::wasDirtySceneTransform'.
    """
    #  reads the data member quint32
    #      QGraphicsItemPaintInfo::wasDirtySceneTransform
    return self.uglySide.call(
        'ritual_get_22QGraphicsItemPaintInfo22wasDirtySceneTransform',
    )

  @drawItem.GET
  def _getDrawItem(self) -> int:
    """
    Reads Qt's data member 'quint32 QGraphicsItemPaintInfo::drawItem'.
    """
    #  reads the data member quint32 QGraphicsItemPaintInfo::drawItem
    return self.uglySide.call('ritual_get_22QGraphicsItemPaintInfo8drawItem')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @viewTransform.SET
  def _setViewTransform(self, value: QTransform) -> None:
    """
    Writes Qt's data member 'const QTransform *
    QGraphicsItemPaintInfo::viewTransform'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from ..QtGui import QTransform
    if not isinstance(value, (QTransform, NoneType)):
      raise TypeException('viewTransform', value, QTransform, NoneType)
    #  writes the data member const QTransform *
    #      QGraphicsItemPaintInfo::viewTransform
    self.uglySide.call(
        'ritual_set_22QGraphicsItemPaintInfo13viewTransform',
        self._addressOf(value),
    )

  @transformPtr.SET
  def _setTransformPtr(self, value: QTransform) -> None:
    """
    Writes Qt's data member 'const QTransform *
    QGraphicsItemPaintInfo::transformPtr'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    from ..QtGui import QTransform
    if not isinstance(value, (QTransform, NoneType)):
      raise TypeException('transformPtr', value, QTransform, NoneType)
    #  writes the data member const QTransform *
    #      QGraphicsItemPaintInfo::transformPtr
    self.uglySide.call(
        'ritual_set_22QGraphicsItemPaintInfo12transformPtr',
        self._addressOf(value),
    )

  @effectTransform.SET
  def _setEffectTransform(self, value: QTransform) -> None:
    """
    Writes Qt's data member 'const QTransform *
    QGraphicsItemPaintInfo::effectTransform'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from ..QtGui import QTransform
    if not isinstance(value, (QTransform, NoneType)):
      raise TypeException('effectTransform', value, QTransform, NoneType)
    #  writes the data member const QTransform *
    #      QGraphicsItemPaintInfo::effectTransform
    self.uglySide.call(
        'ritual_set_22QGraphicsItemPaintInfo15effectTransform',
        self._addressOf(value),
    )

  @exposedRegion.SET
  def _setExposedRegion(self, value: QRegion) -> None:
    """
    Writes Qt's data member 'QRegion *
    QGraphicsItemPaintInfo::exposedRegion'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from ..QtGui import QRegion
    if not isinstance(value, (QRegion, NoneType)):
      raise TypeException('exposedRegion', value, QRegion, NoneType)
    #  writes the data member QRegion * QGraphicsItemPaintInfo::exposedRegion
    self.uglySide.call(
        'ritual_set_22QGraphicsItemPaintInfo13exposedRegion',
        self._addressOf(value),
    )

  @widget.SET
  def _setWidget(self, value: QWidget) -> None:
    """
    Writes Qt's data member 'QWidget * QGraphicsItemPaintInfo::widget'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from . import QWidget
    if not isinstance(value, (QWidget, NoneType)):
      raise TypeException('widget', value, QWidget, NoneType)
    #  writes the data member QWidget * QGraphicsItemPaintInfo::widget
    self.uglySide.call(
        'ritual_set_22QGraphicsItemPaintInfo6widget', self._addressOf(value),
    )

  @option.SET
  def _setOption(self, value: QStyleOptionGraphicsItem) -> None:
    """
    Writes Qt's data member 'QStyleOptionGraphicsItem *
    QGraphicsItemPaintInfo::option'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from . import QStyleOptionGraphicsItem
    if not isinstance(value, (QStyleOptionGraphicsItem, NoneType)):
      raise TypeException(
          'option', value, QStyleOptionGraphicsItem, NoneType)
    #  writes the data member QStyleOptionGraphicsItem *
    #      QGraphicsItemPaintInfo::option
    self.uglySide.call(
        'ritual_set_22QGraphicsItemPaintInfo6option', self._addressOf(value),
    )

  @painter.SET
  def _setPainter(self, value: QPainter) -> None:
    """
    Writes Qt's data member 'QPainter * QGraphicsItemPaintInfo::painter'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QPainter
    if not isinstance(value, (QPainter, NoneType)):
      raise TypeException('painter', value, QPainter, NoneType)
    #  writes the data member QPainter * QGraphicsItemPaintInfo::painter
    self.uglySide.call(
        'ritual_set_22QGraphicsItemPaintInfo7painter',
        self._addressOf(value),
    )

  @opacity.SET
  def _setOpacity(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal QGraphicsItemPaintInfo::opacity'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('opacity', value, int, float)
    #  writes the data member qreal QGraphicsItemPaintInfo::opacity
    self.uglySide.call('ritual_set_22QGraphicsItemPaintInfo7opacity', value)

  @wasDirtySceneTransform.SET
  def _setWasDirtySceneTransform(self, value: int) -> None:
    """
    Writes Qt's data member 'quint32
    QGraphicsItemPaintInfo::wasDirtySceneTransform'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('wasDirtySceneTransform', value, int)
    #  writes the data member quint32
    #      QGraphicsItemPaintInfo::wasDirtySceneTransform
    self.uglySide.call(
        'ritual_set_22QGraphicsItemPaintInfo22wasDirtySceneTransform', value,
    )

  @drawItem.SET
  def _setDrawItem(self, value: int) -> None:
    """
    Writes Qt's data member 'quint32 QGraphicsItemPaintInfo::drawItem'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('drawItem', value, int)
    #  writes the data member quint32 QGraphicsItemPaintInfo::drawItem
    self.uglySide.call('ritual_set_22QGraphicsItemPaintInfo8drawItem', value)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QGraphicsItemPaintInfo:
    """
    Gives a new QGraphicsItemPaintInfo made by Qt's copy constructor: a C++
    QGraphicsItemPaintInfo of its own, which Python owns, holding what this
    one holds.
    """
    return QGraphicsItemPaintInfo(self)

  def __deepcopy__(self, memo: dict) -> QGraphicsItemPaintInfo:
    """As '__copy__': C++ copies a QGraphicsItemPaintInfo whole."""
    return QGraphicsItemPaintInfo(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(THIS)
  def __init__(self, other: QGraphicsItemPaintInfo) -> None:
    """
    Notes what was given, for Qt's
    'QGraphicsItemPaintInfo::QGraphicsItemPaintInfo(const
    QGraphicsItemPaintInfo &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qgraphicsitempaintinfo.html#QGraphicsItemPaintInfo

    Parameters
    ----------

    other : QGraphicsItemPaintInfo
      Passed on as a value: Qt reads the C++ QGraphicsItemPaintInfo, which
      stays Python's own.
    """
    #  QGraphicsItemPaintInfo::QGraphicsItemPaintInfo(const
    #      QGraphicsItemPaintInfo &other)
    self._noteCreation(QGraphicsItemPaintInfo, lambda: Rituals.call(
        'ritual_ZN22QGraphicsItemPaintInfoC1ERKS_', self._valueOf(other),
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
