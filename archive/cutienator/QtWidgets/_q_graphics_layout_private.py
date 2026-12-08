"""
QGraphicsLayoutPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtWidgets/6.12.0/QtWidgets/private/qgraphicslayout_p.h, Qt 6.12.0. Changes
#  made here are lost.
#
#  Qt means QGraphicsLayoutPrivate to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

import ctypes
from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import WAIT
from ..occult import Rituals
from ..QtCore import Qt
from . import QGraphicsLayoutItemPrivate, QStyle

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from . import QGraphicsItem, QGraphicsLayout, QGraphicsLayoutItem
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QGraphicsItem = WAIT['QGraphicsItem']
  QGraphicsLayoutItem = WAIT['QGraphicsLayoutItem']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QGraphicsLayoutPrivate(QGraphicsLayoutItemPrivate):
  """
  The cute side of Qt's QGraphicsLayoutPrivate: a plain Python object
  standing in front of one C++ QGraphicsLayoutPrivate.

  It is built on the cute 'QGraphicsLayoutItemPrivate', as Qt's
  QGraphicsLayoutPrivate is built on Qt's QGraphicsLayoutItemPrivate, and has
  everything that class has.

  C++ hands a QGraphicsLayoutPrivate around as a copy, so every C++
  QGraphicsLayoutPrivate behind a cute one is Python's own: it is removed, by
  the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QGraphicsLayoutPrivate that has a ritual and that
  Python can call so far, 6 names in all: 'q_func', 'reparentChildItems',
  'getMargin', 'visualDirection', 'addChildLayoutItem', 'activateRecursive'.
  It can be made from Python, in 2 ways; see '__init__'. The data members of
  Qt's QGraphicsLayoutPrivate that Python can read are attributes, 5 in all:
  'left', 'top', 'right', 'bottom', 'activated'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'const QGraphicsLayout *QGraphicsLayoutPrivate::q_func() const':
    takes in Python what 'QGraphicsLayout *QGraphicsLayoutPrivate::q_func()'
    takes.
  - Qt's 'QGraphicsLayoutPrivate::~QGraphicsLayoutPrivate()': the destructor:
    Python removes its C++ QGraphicsLayoutPrivate by it, and has no other use
    for it.

  What to expect
  --------------

  - The C++ QGraphicsLayoutPrivate is created at the first use, not by
    'QGraphicsLayoutPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QGraphicsLayoutPrivate back gives a copy the ritual
    made for Python, in a new cute QGraphicsLayoutPrivate.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QGraphicsLayoutPrivate'

  #  Qt's '~QGraphicsLayoutPrivate()'. Naming it makes this a value class:
  #  Python owns every C++ QGraphicsLayoutPrivate behind a cute one, and
  #  removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN22QGraphicsLayoutPrivateD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QGraphicsLayoutPrivate, each read and written
  #  by rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  left = Field()
  top = Field()
  right = Field()
  bottom = Field()
  activated = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @left.GET
  def _getLeft(self) -> float:
    """
    Reads Qt's data member 'qreal QGraphicsLayoutPrivate::left'.
    """
    #  reads the data member qreal QGraphicsLayoutPrivate::left
    return self.uglySide.call('ritual_get_22QGraphicsLayoutPrivate4left')

  @top.GET
  def _getTop(self) -> float:
    """
    Reads Qt's data member 'qreal QGraphicsLayoutPrivate::top'.
    """
    #  reads the data member qreal QGraphicsLayoutPrivate::top
    return self.uglySide.call('ritual_get_22QGraphicsLayoutPrivate3top')

  @right.GET
  def _getRight(self) -> float:
    """
    Reads Qt's data member 'qreal QGraphicsLayoutPrivate::right'.
    """
    #  reads the data member qreal QGraphicsLayoutPrivate::right
    return self.uglySide.call('ritual_get_22QGraphicsLayoutPrivate5right')

  @bottom.GET
  def _getBottom(self) -> float:
    """
    Reads Qt's data member 'qreal QGraphicsLayoutPrivate::bottom'.
    """
    #  reads the data member qreal QGraphicsLayoutPrivate::bottom
    return self.uglySide.call('ritual_get_22QGraphicsLayoutPrivate6bottom')

  @activated.GET
  def _getActivated(self) -> bool:
    """
    Reads Qt's data member 'bool QGraphicsLayoutPrivate::activated'.
    """
    #  reads the data member bool QGraphicsLayoutPrivate::activated
    return self.uglySide.call(
        'ritual_get_22QGraphicsLayoutPrivate9activated',
    )

  def visualDirection(self) -> Qt.LayoutDirection:
    """
    Calls Qt's 'Qt::LayoutDirection QGraphicsLayoutPrivate::visualDirection()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgraphicslayoutprivate.html#visualDirection

    Returns
    -------

    Qt.LayoutDirection
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that
      'Qt.LayoutDirection(number)' gives.
    """
    #  Qt::LayoutDirection QGraphicsLayoutPrivate::visualDirection() const
    return Qt.LayoutDirection(self.uglySide.call(
        'ritual_ZNK22QGraphicsLayoutPrivate15visualDirectionEv',
    ))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @left.SET
  def _setLeft(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal QGraphicsLayoutPrivate::left'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('left', value, int, float)
    #  writes the data member qreal QGraphicsLayoutPrivate::left
    self.uglySide.call('ritual_set_22QGraphicsLayoutPrivate4left', value)

  @top.SET
  def _setTop(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal QGraphicsLayoutPrivate::top'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('top', value, int, float)
    #  writes the data member qreal QGraphicsLayoutPrivate::top
    self.uglySide.call('ritual_set_22QGraphicsLayoutPrivate3top', value)

  @right.SET
  def _setRight(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal QGraphicsLayoutPrivate::right'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('right', value, int, float)
    #  writes the data member qreal QGraphicsLayoutPrivate::right
    self.uglySide.call('ritual_set_22QGraphicsLayoutPrivate5right', value)

  @bottom.SET
  def _setBottom(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal QGraphicsLayoutPrivate::bottom'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('bottom', value, int, float)
    #  writes the data member qreal QGraphicsLayoutPrivate::bottom
    self.uglySide.call('ritual_set_22QGraphicsLayoutPrivate6bottom', value)

  @activated.SET
  def _setActivated(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QGraphicsLayoutPrivate::activated'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('activated', value, bool)
    #  writes the data member bool QGraphicsLayoutPrivate::activated
    self.uglySide.call(
        'ritual_set_22QGraphicsLayoutPrivate9activated', value,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QGraphicsLayoutPrivate:
    """
    Gives a new QGraphicsLayoutPrivate made by Qt's copy constructor: a C++
    QGraphicsLayoutPrivate of its own, which Python owns, holding what this
    one holds.
    """
    return QGraphicsLayoutPrivate(self)

  def __deepcopy__(self, memo: dict) -> QGraphicsLayoutPrivate:
    """As '__copy__': C++ copies a QGraphicsLayoutPrivate whole."""
    return QGraphicsLayoutPrivate(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QGraphicsLayoutPrivate::QGraphicsLayoutPrivate()', which is called at
    the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qgraphicslayoutprivate.html#QGraphicsLayoutPrivate
    """
    #  QGraphicsLayoutPrivate::QGraphicsLayoutPrivate()
    self._noteCreation(QGraphicsLayoutPrivate, lambda: Rituals.callFrom(
        'QtWidgets', 'ritual_ZN22QGraphicsLayoutPrivateC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QGraphicsLayoutPrivate) -> None:
    """
    Notes what was given, for Qt's
    'QGraphicsLayoutPrivate::QGraphicsLayoutPrivate(const
    QGraphicsLayoutPrivate &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qgraphicslayoutprivate.html#QGraphicsLayoutPrivate

    Parameters
    ----------

    other : QGraphicsLayoutPrivate
      Passed on as a value: Qt reads the C++ QGraphicsLayoutPrivate, which
      stays Python's own.
    """
    #  QGraphicsLayoutPrivate::QGraphicsLayoutPrivate(const
    #      QGraphicsLayoutPrivate &other)
    self._noteCreation(QGraphicsLayoutPrivate, lambda: Rituals.callFrom(
        'QtWidgets', 'ritual_ZN22QGraphicsLayoutPrivateC1ERKS_',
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

  def q_func(self) -> Optional[QGraphicsLayout]:
    """
    Calls Qt's 'QGraphicsLayout *QGraphicsLayoutPrivate::q_func()'.

    Qt's own words: https://doc.qt.io/qt-6/qgraphicslayoutprivate.html#q_func

    Returns
    -------

    Optional[QGraphicsLayout]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QGraphicsLayout *QGraphicsLayoutPrivate::q_func()
    address = self.uglySide.call(
        'ritual_ZN22QGraphicsLayoutPrivate6q_funcEv',
    )
    from . import QGraphicsLayout
    return QGraphicsLayout._cuteAt(address)

  @overload(QGraphicsItem)
  @overload(NoneType)
  def reparentChildItems(self, newParent: Optional[QGraphicsItem]) -> None:
    """
    Calls Qt's 'void QGraphicsLayoutPrivate::reparentChildItems(QGraphicsItem
    *newParent)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgraphicslayoutprivate.html#reparentChildItems

    Parameters
    ----------

    newParent : Optional[QGraphicsItem]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QGraphicsLayoutPrivate::reparentChildItems(QGraphicsItem
    #      *newParent)
    self.uglySide.call(
        'ritual_ZN22QGraphicsLayoutPrivate18reparentChildItemsEP13QGraphics'
        'Item',
        self._addressOf(newParent, 'QGraphicsItem'),
    )

  @overload(float, QStyle.PixelMetric)
  def getMargin(self, userMargin: float, pm: QStyle.PixelMetric) -> float:
    """
    Calls Qt's 'void QGraphicsLayoutPrivate::getMargin(qreal *result, qreal
    userMargin, QStyle::PixelMetric pm) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgraphicslayoutprivate.html#getMargin

    Parameters
    ----------

    userMargin : float
      Passed on as it is.

    pm : QStyle.PixelMetric
      Passed on as its number.

    Returns
    -------

    float
      What Qt left in 'result', in that order.
    """
    #  void QGraphicsLayoutPrivate::getMargin(qreal *result, qreal
    #      userMargin, QStyle::PixelMetric pm) const
    result = ctypes.c_double()
    self.uglySide.call(
        'ritual_ZNK22QGraphicsLayoutPrivate9getMarginEPddN6QStyle11PixelMet'
        'ricE',
        ctypes.addressof(result), userMargin, pm.value,
    )
    return result.value

  @overload(QGraphicsLayoutItem)
  @overload(NoneType)
  def addChildLayoutItem(self, item: Optional[QGraphicsLayoutItem]) -> None:
    """
    Calls Qt's 'void
    QGraphicsLayoutPrivate::addChildLayoutItem(QGraphicsLayoutItem *item)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgraphicslayoutprivate.html#addChildLayoutItem

    Parameters
    ----------

    item : Optional[QGraphicsLayoutItem]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QGraphicsLayoutPrivate::addChildLayoutItem(QGraphicsLayoutItem
    #      *item)
    self.uglySide.call(
        'ritual_ZN22QGraphicsLayoutPrivate18addChildLayoutItemEP19QGraphics'
        'LayoutItem',
        self._addressOf(item, 'QGraphicsLayoutItem'),
    )

  @overload(QGraphicsLayoutItem)
  @overload(NoneType)
  def activateRecursive(self, item: Optional[QGraphicsLayoutItem]) -> None:
    """
    Calls Qt's 'void
    QGraphicsLayoutPrivate::activateRecursive(QGraphicsLayoutItem *item)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgraphicslayoutprivate.html#activateRecursive

    Parameters
    ----------

    item : Optional[QGraphicsLayoutItem]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QGraphicsLayoutPrivate::activateRecursive(QGraphicsLayoutItem
    #      *item)
    self.uglySide.call(
        'ritual_ZN22QGraphicsLayoutPrivate17activateRecursiveEP19QGraphicsL'
        'ayoutItem',
        self._addressOf(item, 'QGraphicsLayoutItem'),
    )
