"""
QQC2::QStyleOptionSlider binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuickNativeStyle/6.12.0/QtQuickNativeStyle/private/qqc2qstyleoption_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means QQC2::QStyleOptionSlider to be private: it declares the class in
#  a header it calls private. cutienator does not care. Qt hands objects of
#  the class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.keenum import Kee
from worktoy.waitaminute import TypeException

from ..cute import CuteNum
from ..occult import Rituals
from ..QtCore import Qt
from . import QQC2


class QStyleOptionSlider(QQC2.QStyleOptionComplex):
  """
  The cute side of Qt's QQC2::QStyleOptionSlider: a plain Python object
  standing in front of one C++ QQC2::QStyleOptionSlider.

  It is built on the cute 'QQC2::QStyleOptionComplex', as Qt's
  QQC2::QStyleOptionSlider is built on Qt's QQC2::QStyleOptionComplex, and
  has everything that class has.

  C++ hands a QQC2::QStyleOptionSlider around as a copy, so every C++
  QQC2::QStyleOptionSlider behind a cute one is Python's own: it is removed,
  by the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's QQC2::QStyleOptionSlider yet. It can be made from
  Python, in 3 ways; see '__init__'. The data members of Qt's
  QQC2::QStyleOptionSlider that Python can read are attributes, 14 in all:
  'orientation', 'minimum', 'maximum', 'tickPosition', 'tickInterval',
  'upsideDown', 'sliderPosition', 'sliderValue', 'singleStep', 'pageStep',
  'notchTarget', 'dialWrapping', 'startAngle', 'endAngle'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QStyleOptionSlider &QQC2::QStyleOptionSlider::operator=(const
    QStyleOptionSlider &a0)': assignment: Python binds a name and has no
    operator for it.
  - Qt's 'QQC2::QStyleOptionSlider::~QStyleOptionSlider()': the destructor:
    Python removes its C++ QQC2::QStyleOptionSlider by it, and has no other
    use for it.

  What to expect
  --------------

  - The C++ QQC2::QStyleOptionSlider is created at the first use, not by
    'QQC2::QStyleOptionSlider(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QQC2::QStyleOptionSlider back gives a copy the ritual
    made for Python, in a new cute QQC2::QStyleOptionSlider.
  """

  #  The enums Qt writes inside QQC2::QStyleOptionSlider, each a class in
  #  here as in C++, and the names Qt has for the combinations of its flags
  #  enums.

  class StyleOptionType(CuteNum):
    """
    The enum 'QQC2::QStyleOptionSlider::StyleOptionType' of Qt, with the 1
    names Qt gives in it.
    """

    Type = Kee[int](983041)

  class StyleOptionVersion(CuteNum):
    """
    The enum 'QQC2::QStyleOptionSlider::StyleOptionVersion' of Qt, with the 1
    names Qt gives in it.
    """

    Version = Kee[int](1)

  class TickPosition(CuteNum):
    """
    The enum 'QQC2::QStyleOptionSlider::TickPosition' of Qt, with the 6 names
    Qt gives in it.
    """

    NoTicks = Kee[int](0)
    TicksAbove = Kee[int](1)
    TicksLeft = Kee[int](1)
    TicksBelow = Kee[int](2)
    TicksRight = Kee[int](2)
    TicksBothSides = Kee[int](3)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQC2::QStyleOptionSlider'

  #  What C++ makes a QQC2::QStyleOptionSlider of, unasked, where a
  #  QQC2::QStyleOptionSlider is taken: the one argument of each constructor
  #  Qt does not declare 'explicit'. A call given one of these where a
  #  QQC2::QStyleOptionSlider is taken makes one of it; see 'CuteSpace'.
  __implicit_from__ = ('int',)

  #  Qt's '~QQC2::QStyleOptionSlider()'. Naming it makes this a value class:
  #  Python owns every C++ QQC2::QStyleOptionSlider behind a cute one, and
  #  removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN4QQC218QStyleOptionSliderD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQC2::QStyleOptionSlider, each read and written
  #  by rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  orientation = Field()
  minimum = Field()
  maximum = Field()
  tickPosition = Field()
  tickInterval = Field()
  upsideDown = Field()
  sliderPosition = Field()
  sliderValue = Field()
  singleStep = Field()
  pageStep = Field()
  notchTarget = Field()
  dialWrapping = Field()
  startAngle = Field()
  endAngle = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @orientation.GET
  def _getOrientation(self) -> Qt.Orientation:
    """
    Reads Qt's data member 'Qt::Orientation
    QQC2::QStyleOptionSlider::orientation'.
    """
    #  reads the data member Qt::Orientation
    #      QQC2::QStyleOptionSlider::orientation
    return Qt.Orientation(self.uglySide.call(
        'ritual_get_4QQC218QStyleOptionSlider11orientation',
    ))

  @minimum.GET
  def _getMinimum(self) -> int:
    """
    Reads Qt's data member 'int QQC2::QStyleOptionSlider::minimum'.
    """
    #  reads the data member int QQC2::QStyleOptionSlider::minimum
    return self.uglySide.call('ritual_get_4QQC218QStyleOptionSlider7minimum')

  @maximum.GET
  def _getMaximum(self) -> int:
    """
    Reads Qt's data member 'int QQC2::QStyleOptionSlider::maximum'.
    """
    #  reads the data member int QQC2::QStyleOptionSlider::maximum
    return self.uglySide.call('ritual_get_4QQC218QStyleOptionSlider7maximum')

  @tickPosition.GET
  def _getTickPosition(self) -> TickPosition:
    """
    Reads Qt's data member 'QQC2::QStyleOptionSlider::TickPosition
    QQC2::QStyleOptionSlider::tickPosition'.
    """
    #  reads the data member TickPosition
    #      QQC2::QStyleOptionSlider::tickPosition
    return QStyleOptionSlider.TickPosition(self.uglySide.call(
        'ritual_get_4QQC218QStyleOptionSlider12tickPosition',
    ))

  @tickInterval.GET
  def _getTickInterval(self) -> int:
    """
    Reads Qt's data member 'int QQC2::QStyleOptionSlider::tickInterval'.
    """
    #  reads the data member int QQC2::QStyleOptionSlider::tickInterval
    return self.uglySide.call(
        'ritual_get_4QQC218QStyleOptionSlider12tickInterval',
    )

  @upsideDown.GET
  def _getUpsideDown(self) -> bool:
    """
    Reads Qt's data member 'bool QQC2::QStyleOptionSlider::upsideDown'.
    """
    #  reads the data member bool QQC2::QStyleOptionSlider::upsideDown
    return self.uglySide.call(
        'ritual_get_4QQC218QStyleOptionSlider10upsideDown',
    )

  @sliderPosition.GET
  def _getSliderPosition(self) -> int:
    """
    Reads Qt's data member 'int QQC2::QStyleOptionSlider::sliderPosition'.
    """
    #  reads the data member int QQC2::QStyleOptionSlider::sliderPosition
    return self.uglySide.call(
        'ritual_get_4QQC218QStyleOptionSlider14sliderPosition',
    )

  @sliderValue.GET
  def _getSliderValue(self) -> int:
    """
    Reads Qt's data member 'int QQC2::QStyleOptionSlider::sliderValue'.
    """
    #  reads the data member int QQC2::QStyleOptionSlider::sliderValue
    return self.uglySide.call(
        'ritual_get_4QQC218QStyleOptionSlider11sliderValue',
    )

  @singleStep.GET
  def _getSingleStep(self) -> int:
    """
    Reads Qt's data member 'int QQC2::QStyleOptionSlider::singleStep'.
    """
    #  reads the data member int QQC2::QStyleOptionSlider::singleStep
    return self.uglySide.call(
        'ritual_get_4QQC218QStyleOptionSlider10singleStep',
    )

  @pageStep.GET
  def _getPageStep(self) -> int:
    """
    Reads Qt's data member 'int QQC2::QStyleOptionSlider::pageStep'.
    """
    #  reads the data member int QQC2::QStyleOptionSlider::pageStep
    return self.uglySide.call(
        'ritual_get_4QQC218QStyleOptionSlider8pageStep',
    )

  @notchTarget.GET
  def _getNotchTarget(self) -> float:
    """
    Reads Qt's data member 'qreal QQC2::QStyleOptionSlider::notchTarget'.
    """
    #  reads the data member qreal QQC2::QStyleOptionSlider::notchTarget
    return self.uglySide.call(
        'ritual_get_4QQC218QStyleOptionSlider11notchTarget',
    )

  @dialWrapping.GET
  def _getDialWrapping(self) -> bool:
    """
    Reads Qt's data member 'bool QQC2::QStyleOptionSlider::dialWrapping'.
    """
    #  reads the data member bool QQC2::QStyleOptionSlider::dialWrapping
    return self.uglySide.call(
        'ritual_get_4QQC218QStyleOptionSlider12dialWrapping',
    )

  @startAngle.GET
  def _getStartAngle(self) -> float:
    """
    Reads Qt's data member 'qreal QQC2::QStyleOptionSlider::startAngle'.
    """
    #  reads the data member qreal QQC2::QStyleOptionSlider::startAngle
    return self.uglySide.call(
        'ritual_get_4QQC218QStyleOptionSlider10startAngle',
    )

  @endAngle.GET
  def _getEndAngle(self) -> float:
    """
    Reads Qt's data member 'qreal QQC2::QStyleOptionSlider::endAngle'.
    """
    #  reads the data member qreal QQC2::QStyleOptionSlider::endAngle
    return self.uglySide.call(
        'ritual_get_4QQC218QStyleOptionSlider8endAngle',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @orientation.SET
  def _setOrientation(self, value: Qt.Orientation) -> None:
    """
    Writes Qt's data member 'Qt::Orientation
    QQC2::QStyleOptionSlider::orientation'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, Qt.Orientation):
      raise TypeException('orientation', value, Qt.Orientation)
    #  writes the data member Qt::Orientation
    #      QQC2::QStyleOptionSlider::orientation
    self.uglySide.call(
        'ritual_set_4QQC218QStyleOptionSlider11orientation', value.value,
    )

  @minimum.SET
  def _setMinimum(self, value: int) -> None:
    """
    Writes Qt's data member 'int QQC2::QStyleOptionSlider::minimum'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('minimum', value, int)
    #  writes the data member int QQC2::QStyleOptionSlider::minimum
    self.uglySide.call('ritual_set_4QQC218QStyleOptionSlider7minimum', value)

  @maximum.SET
  def _setMaximum(self, value: int) -> None:
    """
    Writes Qt's data member 'int QQC2::QStyleOptionSlider::maximum'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('maximum', value, int)
    #  writes the data member int QQC2::QStyleOptionSlider::maximum
    self.uglySide.call('ritual_set_4QQC218QStyleOptionSlider7maximum', value)

  @tickPosition.SET
  def _setTickPosition(self, value: TickPosition) -> None:
    """
    Writes Qt's data member 'QQC2::QStyleOptionSlider::TickPosition
    QQC2::QStyleOptionSlider::tickPosition'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, QStyleOptionSlider.TickPosition):
      raise TypeException(
          'tickPosition', value, QStyleOptionSlider.TickPosition)
    #  writes the data member TickPosition
    #      QQC2::QStyleOptionSlider::tickPosition
    self.uglySide.call(
        'ritual_set_4QQC218QStyleOptionSlider12tickPosition', value.value,
    )

  @tickInterval.SET
  def _setTickInterval(self, value: int) -> None:
    """
    Writes Qt's data member 'int QQC2::QStyleOptionSlider::tickInterval'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('tickInterval', value, int)
    #  writes the data member int QQC2::QStyleOptionSlider::tickInterval
    self.uglySide.call(
        'ritual_set_4QQC218QStyleOptionSlider12tickInterval', value,
    )

  @upsideDown.SET
  def _setUpsideDown(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQC2::QStyleOptionSlider::upsideDown'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('upsideDown', value, bool)
    #  writes the data member bool QQC2::QStyleOptionSlider::upsideDown
    self.uglySide.call(
        'ritual_set_4QQC218QStyleOptionSlider10upsideDown', value,
    )

  @sliderPosition.SET
  def _setSliderPosition(self, value: int) -> None:
    """
    Writes Qt's data member 'int QQC2::QStyleOptionSlider::sliderPosition'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('sliderPosition', value, int)
    #  writes the data member int QQC2::QStyleOptionSlider::sliderPosition
    self.uglySide.call(
        'ritual_set_4QQC218QStyleOptionSlider14sliderPosition', value,
    )

  @sliderValue.SET
  def _setSliderValue(self, value: int) -> None:
    """
    Writes Qt's data member 'int QQC2::QStyleOptionSlider::sliderValue'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('sliderValue', value, int)
    #  writes the data member int QQC2::QStyleOptionSlider::sliderValue
    self.uglySide.call(
        'ritual_set_4QQC218QStyleOptionSlider11sliderValue', value,
    )

  @singleStep.SET
  def _setSingleStep(self, value: int) -> None:
    """
    Writes Qt's data member 'int QQC2::QStyleOptionSlider::singleStep'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('singleStep', value, int)
    #  writes the data member int QQC2::QStyleOptionSlider::singleStep
    self.uglySide.call(
        'ritual_set_4QQC218QStyleOptionSlider10singleStep', value,
    )

  @pageStep.SET
  def _setPageStep(self, value: int) -> None:
    """
    Writes Qt's data member 'int QQC2::QStyleOptionSlider::pageStep'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('pageStep', value, int)
    #  writes the data member int QQC2::QStyleOptionSlider::pageStep
    self.uglySide.call(
        'ritual_set_4QQC218QStyleOptionSlider8pageStep', value,
    )

  @notchTarget.SET
  def _setNotchTarget(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal QQC2::QStyleOptionSlider::notchTarget'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('notchTarget', value, int, float)
    #  writes the data member qreal QQC2::QStyleOptionSlider::notchTarget
    self.uglySide.call(
        'ritual_set_4QQC218QStyleOptionSlider11notchTarget', value,
    )

  @dialWrapping.SET
  def _setDialWrapping(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQC2::QStyleOptionSlider::dialWrapping'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('dialWrapping', value, bool)
    #  writes the data member bool QQC2::QStyleOptionSlider::dialWrapping
    self.uglySide.call(
        'ritual_set_4QQC218QStyleOptionSlider12dialWrapping', value,
    )

  @startAngle.SET
  def _setStartAngle(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal QQC2::QStyleOptionSlider::startAngle'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('startAngle', value, int, float)
    #  writes the data member qreal QQC2::QStyleOptionSlider::startAngle
    self.uglySide.call(
        'ritual_set_4QQC218QStyleOptionSlider10startAngle', value,
    )

  @endAngle.SET
  def _setEndAngle(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal QQC2::QStyleOptionSlider::endAngle'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('endAngle', value, int, float)
    #  writes the data member qreal QQC2::QStyleOptionSlider::endAngle
    self.uglySide.call(
        'ritual_set_4QQC218QStyleOptionSlider8endAngle', value,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QStyleOptionSlider:
    """
    Gives a new QQC2::QStyleOptionSlider made by Qt's copy constructor: a C++
    QQC2::QStyleOptionSlider of its own, which Python owns, holding what this
    one holds.
    """
    return QStyleOptionSlider(self)

  def __deepcopy__(self, memo: dict) -> QStyleOptionSlider:
    """As '__copy__': C++ copies a QQC2::QStyleOptionSlider whole."""
    return QStyleOptionSlider(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QQC2::QStyleOptionSlider::QStyleOptionSlider()', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qqc2-qstyleoptionslider.html#QStyleOptionSlider
    """
    #  QQC2::QStyleOptionSlider::QStyleOptionSlider()
    self._noteCreation(QStyleOptionSlider, lambda: Rituals.callFrom(
        'QtQuickNativeStyle', 'ritual_ZN4QQC218QStyleOptionSliderC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QStyleOptionSlider) -> None:
    """
    Notes what was given, for Qt's
    'QQC2::QStyleOptionSlider::QStyleOptionSlider(const QStyleOptionSlider
    &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qqc2-qstyleoptionslider.html#QStyleOptionSlider

    Parameters
    ----------

    other : QStyleOptionSlider
      Passed on as a value: Qt reads the C++ QQC2::QStyleOptionSlider, which
      stays Python's own.
    """
    #  QQC2::QStyleOptionSlider::QStyleOptionSlider(const QStyleOptionSlider
    #      &other)
    self._noteCreation(QStyleOptionSlider, lambda: Rituals.callFrom(
        'QtQuickNativeStyle', 'ritual_ZN4QQC218QStyleOptionSliderC1ERKS0_',
        self._valueOf(other),
    ))

  @overload(int)
  def __init__(self, version: int) -> None:
    """
    Notes what was given, for Qt's
    'QQC2::QStyleOptionSlider::QStyleOptionSlider(int version)', which is
    called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qqc2-qstyleoptionslider.html#QStyleOptionSlider

    Parameters
    ----------

    version : int
      Passed on as it is.
    """
    #  QQC2::QStyleOptionSlider::QStyleOptionSlider(int version)
    self._noteCreation(QStyleOptionSlider, lambda: Rituals.callFrom(
        'QtQuickNativeStyle', 'ritual_ZN4QQC218QStyleOptionSliderC1Ei',
        version,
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
