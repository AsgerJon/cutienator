"""
QSvgCssCubicBezierEasing binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtSvg/6.12.0/QtSvg/private/qsvgcsseasing_p.h, Qt 6.12.0. Changes made here
#  are lost.
#
#  Qt means QSvgCssCubicBezierEasing to be private: it declares the class in
#  a header it calls private. cutienator does not care. Qt hands objects of
#  the class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import WAIT
from ..occult import Rituals
from . import QSvgCssValues, QSvgCssEasing

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from ..QtCore import QPointF
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QPointF = WAIT['QPointF']


class QSvgCssCubicBezierEasing(QSvgCssEasing):
  """
  The cute side of Qt's QSvgCssCubicBezierEasing: a plain Python object
  standing in front of one C++ QSvgCssCubicBezierEasing.

  It is built on the cute 'QSvgCssEasing', as Qt's QSvgCssCubicBezierEasing
  is built on Qt's QSvgCssEasing, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QSvgCssCubicBezierEasing that has a ritual and that
  Python can call so far, 3 names in all: 'progress', 'c1', 'c2'. It can be
  made from Python, in 1 way; see '__init__'. The data members of Qt's
  QSvgCssCubicBezierEasing that Python can read are attributes, 3 in all:
  'm_easingCurve', 'm_c1', 'm_c2'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QSvgCssCubicBezierEasing::~QSvgCssCubicBezierEasing()': the
    destructor: Python never removes a C++ QSvgCssCubicBezierEasing.

  What to expect
  --------------

  - The C++ QSvgCssCubicBezierEasing is created at the first use, not by
    'QSvgCssCubicBezierEasing(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QSvgCssCubicBezierEasing.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QSvgCssCubicBezierEasing'

  #  A C++ QSvgCssCubicBezierEasing Python makes is of a Cute++ class, in
  #  which Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QSvgCssCubicBezierEasing'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QSvgCssCubicBezierEasing, each read and written
  #  by rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  m_easingCurve = Field()
  m_c1 = Field()
  m_c2 = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_easingCurve.GET
  def _getM_easingCurve(self) -> QEasingCurve:
    """
    Reads Qt's data member 'QEasingCurve
    QSvgCssCubicBezierEasing::m_easingCurve' in place: what it gives stands
    for the member itself, and a change made through it changes this
    QSvgCssCubicBezierEasing. It keeps this object alive while it is held.
    """
    #  reads the data member QEasingCurve
    #      QSvgCssCubicBezierEasing::m_easingCurve
    address = self.uglySide.call(
        'ritual_get_24QSvgCssCubicBezierEasing13m_easingCurve',
    )
    from ..QtCore import QEasingCurve
    return QEasingCurve._cuteInside(address, self)

  @m_c1.GET
  def _getM_c1(self) -> QPointF:
    """
    Reads Qt's data member 'QPointF QSvgCssCubicBezierEasing::m_c1' in place:
    what it gives stands for the member itself, and a change made through it
    changes this QSvgCssCubicBezierEasing. It keeps this object alive while
    it is held.
    """
    #  reads the data member QPointF QSvgCssCubicBezierEasing::m_c1
    address = self.uglySide.call(
        'ritual_get_24QSvgCssCubicBezierEasing4m_c1',
    )
    from ..QtCore import QPointF
    return QPointF._cuteInside(address, self)

  @m_c2.GET
  def _getM_c2(self) -> QPointF:
    """
    Reads Qt's data member 'QPointF QSvgCssCubicBezierEasing::m_c2' in place:
    what it gives stands for the member itself, and a change made through it
    changes this QSvgCssCubicBezierEasing. It keeps this object alive while
    it is held.
    """
    #  reads the data member QPointF QSvgCssCubicBezierEasing::m_c2
    address = self.uglySide.call(
        'ritual_get_24QSvgCssCubicBezierEasing4m_c2',
    )
    from ..QtCore import QPointF
    return QPointF._cuteInside(address, self)

  @overload(float)
  def progress(self, t: float) -> float:
    """
    Calls Qt's 'qreal QSvgCssCubicBezierEasing::progress(qreal t) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsvgcsscubicbeziereasing.html#progress

    Parameters
    ----------

    t : float
      Passed on as it is.
    """
    #  qreal QSvgCssCubicBezierEasing::progress(qreal t) const
    ritual = 'ritual_ZNK24QSvgCssCubicBezierEasing8progressEd'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK24QSvgCssCubicBezierEasing8progressEd'
    return self.uglySide.call(ritual, t)

  def c1(self) -> QPointF:
    """
    Calls Qt's 'QPointF QSvgCssCubicBezierEasing::c1() const'.

    Qt's own words: https://doc.qt.io/qt-6/qsvgcsscubicbeziereasing.html#c1

    Returns
    -------

    QPointF
      A new cute QPointF around the copy Qt gave back. Python owns it.
    """
    #  QPointF QSvgCssCubicBezierEasing::c1() const
    address = self.uglySide.call('ritual_ZNK24QSvgCssCubicBezierEasing2c1Ev')
    from ..QtCore import QPointF
    return QPointF._cuteOwning(address)

  def c2(self) -> QPointF:
    """
    Calls Qt's 'QPointF QSvgCssCubicBezierEasing::c2() const'.

    Qt's own words: https://doc.qt.io/qt-6/qsvgcsscubicbeziereasing.html#c2

    Returns
    -------

    QPointF
      A new cute QPointF around the copy Qt gave back. Python owns it.
    """
    #  QPointF QSvgCssCubicBezierEasing::c2() const
    address = self.uglySide.call('ritual_ZNK24QSvgCssCubicBezierEasing2c2Ev')
    from ..QtCore import QPointF
    return QPointF._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_easingCurve.SET
  def _setM_easingCurve(self, value: QEasingCurve) -> None:
    """
    Writes Qt's data member 'QEasingCurve
    QSvgCssCubicBezierEasing::m_easingCurve'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from ..QtCore import QEasingCurve
    if not isinstance(value, QEasingCurve):
      raise TypeException('m_easingCurve', value, QEasingCurve)
    #  writes the data member QEasingCurve
    #      QSvgCssCubicBezierEasing::m_easingCurve
    self.uglySide.call(
        'ritual_set_24QSvgCssCubicBezierEasing13m_easingCurve',
        self._valueOf(value),
    )

  @m_c1.SET
  def _setM_c1(self, value: QPointF) -> None:
    """
    Writes Qt's data member 'QPointF QSvgCssCubicBezierEasing::m_c1'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QPointF
    if not isinstance(value, QPointF):
      raise TypeException('m_c1', value, QPointF)
    #  writes the data member QPointF QSvgCssCubicBezierEasing::m_c1
    self.uglySide.call(
        'ritual_set_24QSvgCssCubicBezierEasing4m_c1',
        self._valueOf(value, 'QPointF'),
    )

  @m_c2.SET
  def _setM_c2(self, value: QPointF) -> None:
    """
    Writes Qt's data member 'QPointF QSvgCssCubicBezierEasing::m_c2'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QPointF
    if not isinstance(value, QPointF):
      raise TypeException('m_c2', value, QPointF)
    #  writes the data member QPointF QSvgCssCubicBezierEasing::m_c2
    self.uglySide.call(
        'ritual_set_24QSvgCssCubicBezierEasing4m_c2',
        self._valueOf(value, 'QPointF'),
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

  @overload(QSvgCssValues.EasingFunction, QPointF, QPointF)
  def __init__(
      self,
      easingFunction: QSvgCssValues.EasingFunction,
      c1: QPointF,
      c2: QPointF,
  ) -> None:
    """
    Notes what was given, for Qt's
    'QSvgCssCubicBezierEasing::QSvgCssCubicBezierEasing(QSvgCssValues::
    EasingFunction easingFunction, QPointF c1, QPointF c2)', which is called
    at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qsvgcsscubicbeziereasing.html

    Parameters
    ----------

    easingFunction : QSvgCssValues.EasingFunction
      Passed on as its number.

    c1 : QPointF
      Passed on as a value: Qt reads the C++ QPointF, which stays Python's
      own.

    c2 : QPointF
      Passed on as a value: Qt reads the C++ QPointF, which stays Python's
      own.
    """
    #  QSvgCssCubicBezierEasing::QSvgCssCubicBezierEasing(
    #      QSvgCssValues::EasingFunction easingFunction, QPointF c1, QPointF
    #      c2)
    self._noteCreation(QSvgCssCubicBezierEasing, lambda: Rituals.callFrom(
        'QtSvg',
        'ritual_ZN24QSvgCssCubicBezierEasingC1EN13QSvgCssValues14EasingFunc'
        'tionE7QPointFS2_',
        easingFunction.value, self._valueOf(c1, 'QPointF'), self._valueOf(c2,
        'QPointF'),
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
