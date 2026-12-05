"""
VerticalAxis binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCharts/6.12.0/QtCharts/private/verticalaxis_p.h, Qt 6.12.0. Changes made
#  here are lost.
#
#  Qt means VerticalAxis to be private: it declares the class in a header it
#  calls private. cutienator does not care. Qt hands objects of the class out
#  all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload

from ..cute import WAIT
from ..occult import Rituals
from ..QtCore import Qt
from ..QtWidgets import QGraphicsItem
from . import CartesianChartAxis

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QSizeF
  from . import QAbstractAxis
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QAbstractAxis = WAIT['QtCharts:QAbstractAxis']
  QSizeF = WAIT['QSizeF']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class VerticalAxis(CartesianChartAxis):
  """
  The cute side of Qt's VerticalAxis: a plain Python object standing in front
  of one C++ VerticalAxis.

  It is built on the cute 'CartesianChartAxis', as Qt's VerticalAxis is built
  on Qt's CartesianChartAxis, and has everything that class has.

  What exists
  -----------

  Every function of Qt's VerticalAxis that has a ritual and that Python can
  call so far, 3 names in all: 'sizeHint', 'updateGeometry',
  'updateMinorTickGeometry'. It can be made from Python, in 1 way; see
  '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'VerticalAxis::~VerticalAxis()': the destructor: Python never
    removes a C++ VerticalAxis.

  What to expect
  --------------

  - The C++ VerticalAxis is created at the first use, not by
    'VerticalAxis(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ VerticalAxis.
  - Qt tells when it has removed the C++ VerticalAxis. Every call on the cute
    object, and every use of it as an argument, then raises 'RuntimeError',
    and nothing reaches C++.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'VerticalAxis'

  #  What C++ makes a VerticalAxis of, unasked, where a VerticalAxis is
  #  taken: the one argument of each constructor Qt does not declare
  #  'explicit'. A call given one of these where a VerticalAxis is taken
  #  makes one of it; see 'CuteSpace'.
  __implicit_from__ = ('QAbstractAxis',)

  #  A C++ VerticalAxis Python makes is of a Cute++ class, in which Python
  #  can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_VerticalAxis'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(Qt.SizeHint)
  @overload(Qt.SizeHint, QSizeF)
  def sizeHint(
      self,
      which: Qt.SizeHint,
      constraint: Optional[QSizeF] = None,
  ) -> QSizeF:
    """
    Calls Qt's 'QSizeF VerticalAxis::sizeHint(Qt::SizeHint which, const
    QSizeF &constraint) const'.

    Qt's own words: https://doc.qt.io/qt-6/verticalaxis.html#sizeHint

    Parameters
    ----------

    which : Qt.SizeHint
      Passed on as its number.

    constraint : Optional[QSizeF]
      Passed on as a value: Qt reads the C++ QSizeF, which stays Python's
      own. May be left out, as in Qt: a new 'QSizeF()' is then passed on.

    Returns
    -------

    QSizeF
      A new cute QSizeF around the copy Qt gave back. Python owns it.
    """
    #  QSizeF VerticalAxis::sizeHint(Qt::SizeHint which, const QSizeF
    #      &constraint) const
    if constraint is None:
      from ..QtCore import QSizeF
      constraint = QSizeF()
    ritual = 'ritual_ZNK12VerticalAxis8sizeHintEN2Qt8SizeHintERK6QSizeF'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZNK12VerticalAxis8sizeHintEN2Qt8SizeHintERK6QSizeF')
    address = self.uglySide.call(
        ritual, which.value, self._valueOf(constraint),
    )
    from ..QtCore import QSizeF
    return QSizeF._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(QAbstractAxis)
  @overload(NoneType)
  @overload(QAbstractAxis, QGraphicsItem)
  @overload(QAbstractAxis, NoneType)
  @overload(NoneType, QGraphicsItem)
  @overload(NoneType, NoneType)
  @overload(QAbstractAxis, QGraphicsItem, bool)
  @overload(QAbstractAxis, NoneType, bool)
  @overload(NoneType, QGraphicsItem, bool)
  @overload(NoneType, NoneType, bool)
  def __init__(
      self,
      axis: Optional[QAbstractAxis],
      item: Optional[QGraphicsItem] = None,
      intervalAxis: bool = False,
  ) -> None:
    """
    Notes what was given, for Qt's 'VerticalAxis::VerticalAxis(QAbstractAxis
    *axis, QGraphicsItem *item, bool intervalAxis)', which is called at the
    first use.

    Qt's own words: https://doc.qt.io/qt-6/verticalaxis.html#VerticalAxis

    Parameters
    ----------

    axis : Optional[QAbstractAxis]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    item : Optional[QGraphicsItem]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.

    intervalAxis : bool
      Passed on as it is. May be left out, as in Qt: it is then False.
    """
    #  VerticalAxis::VerticalAxis(QAbstractAxis *axis, QGraphicsItem *item,
    #      bool intervalAxis)
    self._noteCreation(VerticalAxis, lambda: Rituals.callFrom(
        'QtCharts',
        'ritual_ZN12VerticalAxisC1EP13QAbstractAxisP13QGraphicsItemb',
        self._addressOf(axis), self._addressOf(item, 'QGraphicsItem'),
        intervalAxis,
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

  def updateGeometry(self) -> None:
    """
    Calls Qt's 'void VerticalAxis::updateGeometry()'.

    Qt's own words: https://doc.qt.io/qt-6/verticalaxis.html#updateGeometry
    """
    #  void VerticalAxis::updateGeometry()
    ritual = 'ritual_ZN12VerticalAxis14updateGeometryEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN12VerticalAxis14updateGeometryEv'
    self.uglySide.call(ritual)

  def updateMinorTickGeometry(self) -> None:
    """
    Calls Qt's 'void VerticalAxis::updateMinorTickGeometry()'.

    Qt's own words:
    https://doc.qt.io/qt-6/verticalaxis.html#updateMinorTickGeometry
    """
    #  void VerticalAxis::updateMinorTickGeometry()
    self.uglySide.call('ritual_ZN12VerticalAxis23updateMinorTickGeometryEv')
