"""
QSvgAnimatedPropertyFloat binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtSvg/6.12.0/QtSvg/private/qsvganimatedproperty_p.h, Qt 6.12.0. Changes
#  made here are lost.
#
#  Qt means QSvgAnimatedPropertyFloat to be private: it declares the class in
#  a header it calls private. cutienator does not care. Qt hands objects of
#  the class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..occult import Rituals
from ..QtCore import QList
from . import QSvgAbstractAnimatedProperty


class QSvgAnimatedPropertyFloat(QSvgAbstractAnimatedProperty):
  """
  The cute side of Qt's QSvgAnimatedPropertyFloat: a plain Python object
  standing in front of one C++ QSvgAnimatedPropertyFloat.

  It is built on the cute 'QSvgAbstractAnimatedProperty', as Qt's
  QSvgAnimatedPropertyFloat is built on Qt's QSvgAbstractAnimatedProperty,
  and has everything that class has.

  What exists
  -----------

  Every function of Qt's QSvgAnimatedPropertyFloat that has a ritual and that
  Python can call so far, 4 names in all: 'setValues', 'appendValue',
  'values', 'interpolate'. It can be made from Python, in 1 way; see
  '__init__'. The data members of Qt's QSvgAnimatedPropertyFloat that Python
  can read are attributes, 1 in all: 'm_values'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QSvgAnimatedPropertyFloat::~QSvgAnimatedPropertyFloat()': the
    destructor: Python never removes a C++ QSvgAnimatedPropertyFloat.

  What to expect
  --------------

  - The C++ QSvgAnimatedPropertyFloat is created at the first use, not by
    'QSvgAnimatedPropertyFloat(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QSvgAnimatedPropertyFloat.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QSvgAnimatedPropertyFloat'

  #  What C++ makes a QSvgAnimatedPropertyFloat of, unasked, where a
  #  QSvgAnimatedPropertyFloat is taken: the one argument of each constructor
  #  Qt does not declare 'explicit'. A call given one of these where a
  #  QSvgAnimatedPropertyFloat is taken makes one of it; see 'CuteSpace'.
  __implicit_from__ = ('str',)

  #  A C++ QSvgAnimatedPropertyFloat Python makes is of a Cute++ class, in
  #  which Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QSvgAnimatedPropertyFloat'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QSvgAnimatedPropertyFloat, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  m_values = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_values.GET
  def _getM_values(self) -> QList[float]:
    """
    Reads Qt's data member 'QList<qreal> QSvgAnimatedPropertyFloat::m_values'
    in place: what it gives stands for the member itself, and a change made
    through it changes this QSvgAnimatedPropertyFloat. It keeps this object
    alive while it is held.
    """
    #  reads the data member QList<qreal> QSvgAnimatedPropertyFloat::m_values
    address = self.uglySide.call(
        'ritual_get_25QSvgAnimatedPropertyFloat8m_values',
    )
    return QList[float]._cuteInside(address, self)

  def values(self) -> QList[float]:
    """
    Calls Qt's 'QList<qreal> QSvgAnimatedPropertyFloat::values() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsvganimatedpropertyfloat.html#values

    Returns
    -------

    QList[float]
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QList<qreal> QSvgAnimatedPropertyFloat::values() const
    address = self.uglySide.call(
        'ritual_ZNK25QSvgAnimatedPropertyFloat6valuesEv',
    )
    return QList[float]._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_values.SET
  def _setM_values(self, value: QList[float]) -> None:
    """
    Writes Qt's data member 'QList<qreal>
    QSvgAnimatedPropertyFloat::m_values'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList[float](value)
    if not isinstance(value, QList[float]):
      raise TypeException('m_values', value, QList[float])
    #  writes the data member QList<qreal>
    #      QSvgAnimatedPropertyFloat::m_values
    self.uglySide.call(
        'ritual_set_25QSvgAnimatedPropertyFloat8m_values',
        self._valueOf(value),
    )

  @overload(QList[float])
  def setValues(self, values: QList[float]) -> None:
    """
    Calls Qt's 'void QSvgAnimatedPropertyFloat::setValues(const QList<qreal>
    &values)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsvganimatedpropertyfloat.html#setValues

    Parameters
    ----------

    values : QList[float]
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.
    """
    #  void QSvgAnimatedPropertyFloat::setValues(const QList<qreal> &values)
    self.uglySide.call(
        'ritual_ZN25QSvgAnimatedPropertyFloat9setValuesERK5QListIdE',
        self._valueOf(values),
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

  @overload(str)
  def __init__(self, name: str) -> None:
    """
    Notes what was given, for Qt's
    'QSvgAnimatedPropertyFloat::QSvgAnimatedPropertyFloat(const QString
    &name)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qsvganimatedpropertyfloat.html

    Parameters
    ----------

    name : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  QSvgAnimatedPropertyFloat::QSvgAnimatedPropertyFloat(const QString
    #      &name)
    self._noteCreation(QSvgAnimatedPropertyFloat, lambda: Rituals.callFrom(
        'QtSvg', 'ritual_ZN25QSvgAnimatedPropertyFloatC1ERK7QString', name,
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

  @overload(float)
  def appendValue(self, value: float) -> None:
    """
    Calls Qt's 'void QSvgAnimatedPropertyFloat::appendValue(const qreal
    value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsvganimatedpropertyfloat.html#appendValue

    Parameters
    ----------

    value : float
      Passed on as it is.
    """
    #  void QSvgAnimatedPropertyFloat::appendValue(const qreal value)
    self.uglySide.call(
        'ritual_ZN25QSvgAnimatedPropertyFloat11appendValueEd', value,
    )

  @overload(int, float)
  def interpolate(self, index: int, t: float) -> None:
    """
    Calls Qt's 'void QSvgAnimatedPropertyFloat::interpolate(uint index, qreal
    t) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsvganimatedpropertyfloat.html#interpolate

    Parameters
    ----------

    index : int
      Passed on as it is.

    t : float
      Passed on as it is.
    """
    #  void QSvgAnimatedPropertyFloat::interpolate(uint index, qreal t) const
    ritual = 'ritual_ZNK25QSvgAnimatedPropertyFloat11interpolateEjd'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK25QSvgAnimatedPropertyFloat11interpolateEjd'
    self.uglySide.call(ritual, index, t)
