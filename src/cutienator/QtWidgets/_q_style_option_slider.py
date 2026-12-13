"""
QStyleOptionSlider binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtWidgets/qstyleoption.h, Qt 6.12.0. Changes made here are lost.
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
from . import QSlider, QStyleOptionComplex


class QStyleOptionSlider(QStyleOptionComplex):
  """
  The cute side of Qt's QStyleOptionSlider: a plain Python object standing in
  front of one C++ QStyleOptionSlider.

  It is built on the cute 'QStyleOptionComplex', as Qt's QStyleOptionSlider
  is built on Qt's QStyleOptionComplex, and has everything that class has.

  C++ hands a QStyleOptionSlider around as a copy, so every C++
  QStyleOptionSlider behind a cute one is Python's own: it is removed, by the
  ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's QStyleOptionSlider yet. It can be made from Python, in
  3 ways; see '__init__'. The data members of Qt's QStyleOptionSlider that
  Python can read are attributes, 13 in all: 'orientation', 'minimum',
  'maximum', 'tickPosition', 'tickInterval', 'upsideDown', 'sliderPosition',
  'sliderValue', 'singleStep', 'pageStep', 'notchTarget', 'dialWrapping',
  'keyboardModifiers'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QStyleOptionSlider &QStyleOptionSlider::operator=(const
    QStyleOptionSlider &a0)': assignment: Python binds a name and has no
    operator for it.
  - Qt's 'QStyleOptionSlider::~QStyleOptionSlider()': the destructor: Python
    removes its C++ QStyleOptionSlider by it, and has no other use for it.

  What to expect
  --------------

  - The C++ QStyleOptionSlider is created by 'QStyleOptionSlider(...)' at
    once where it is handed a cute object, a list, a map or memory, which Qt
    reads as it is then, as C++ does; else at the first use.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QStyleOptionSlider back gives a copy the ritual made
    for Python, in a new cute QStyleOptionSlider.
  """

  #  The enums Qt writes inside QStyleOptionSlider, each a class in here as
  #  in C++, and the names Qt has for the combinations of its flags enums.

  class StyleOptionType(CuteNum):
    """
    The enum 'QStyleOptionSlider::StyleOptionType' of Qt, with the 1 names Qt
    gives in it.
    """

    Type = Kee[int](983041)

  class StyleOptionVersion(CuteNum):
    """
    The enum 'QStyleOptionSlider::StyleOptionVersion' of Qt, with the 1 names
    Qt gives in it.
    """

    Version = Kee[int](1)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QStyleOptionSlider'

  #  What C++ makes a QStyleOptionSlider of, unasked, where a
  #  QStyleOptionSlider is taken: the one argument of each constructor Qt
  #  does not declare 'explicit'. A call given one of these where a
  #  QStyleOptionSlider is taken makes one of it; see 'CuteSpace'.
  __implicit_from__ = ('int',)

  #  Qt's '~QStyleOptionSlider()'. Naming it makes this a value class: Python
  #  owns every C++ QStyleOptionSlider behind a cute one, and removes it by
  #  this ritual.
  __delete_ritual__ = 'ritual_ZN18QStyleOptionSliderD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QStyleOptionSlider, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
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
  keyboardModifiers = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @orientation.GET
  def _getOrientation(self) -> Qt.Orientation:
    """
    Reads Qt's data member 'Qt::Orientation QStyleOptionSlider::orientation'.
    """
    #  reads the data member Qt::Orientation QStyleOptionSlider::orientation
    return Qt.Orientation(self.uglySide.call(
        'ritual_get_18QStyleOptionSlider11orientation',
    ))

  @minimum.GET
  def _getMinimum(self) -> int:
    """
    Reads Qt's data member 'int QStyleOptionSlider::minimum'.
    """
    #  reads the data member int QStyleOptionSlider::minimum
    return self.uglySide.call('ritual_get_18QStyleOptionSlider7minimum')

  @maximum.GET
  def _getMaximum(self) -> int:
    """
    Reads Qt's data member 'int QStyleOptionSlider::maximum'.
    """
    #  reads the data member int QStyleOptionSlider::maximum
    return self.uglySide.call('ritual_get_18QStyleOptionSlider7maximum')

  @tickPosition.GET
  def _getTickPosition(self) -> QSlider.TickPosition:
    """
    Reads Qt's data member 'QSlider::TickPosition
    QStyleOptionSlider::tickPosition'.
    """
    #  reads the data member QSlider::TickPosition
    #      QStyleOptionSlider::tickPosition
    return QSlider.TickPosition(self.uglySide.call(
        'ritual_get_18QStyleOptionSlider12tickPosition',
    ))

  @tickInterval.GET
  def _getTickInterval(self) -> int:
    """
    Reads Qt's data member 'int QStyleOptionSlider::tickInterval'.
    """
    #  reads the data member int QStyleOptionSlider::tickInterval
    return self.uglySide.call(
        'ritual_get_18QStyleOptionSlider12tickInterval',
    )

  @upsideDown.GET
  def _getUpsideDown(self) -> bool:
    """
    Reads Qt's data member 'bool QStyleOptionSlider::upsideDown'.
    """
    #  reads the data member bool QStyleOptionSlider::upsideDown
    return self.uglySide.call('ritual_get_18QStyleOptionSlider10upsideDown')

  @sliderPosition.GET
  def _getSliderPosition(self) -> int:
    """
    Reads Qt's data member 'int QStyleOptionSlider::sliderPosition'.
    """
    #  reads the data member int QStyleOptionSlider::sliderPosition
    return self.uglySide.call(
        'ritual_get_18QStyleOptionSlider14sliderPosition',
    )

  @sliderValue.GET
  def _getSliderValue(self) -> int:
    """
    Reads Qt's data member 'int QStyleOptionSlider::sliderValue'.
    """
    #  reads the data member int QStyleOptionSlider::sliderValue
    return self.uglySide.call('ritual_get_18QStyleOptionSlider11sliderValue')

  @singleStep.GET
  def _getSingleStep(self) -> int:
    """
    Reads Qt's data member 'int QStyleOptionSlider::singleStep'.
    """
    #  reads the data member int QStyleOptionSlider::singleStep
    return self.uglySide.call('ritual_get_18QStyleOptionSlider10singleStep')

  @pageStep.GET
  def _getPageStep(self) -> int:
    """
    Reads Qt's data member 'int QStyleOptionSlider::pageStep'.
    """
    #  reads the data member int QStyleOptionSlider::pageStep
    return self.uglySide.call('ritual_get_18QStyleOptionSlider8pageStep')

  @notchTarget.GET
  def _getNotchTarget(self) -> float:
    """
    Reads Qt's data member 'qreal QStyleOptionSlider::notchTarget'.
    """
    #  reads the data member qreal QStyleOptionSlider::notchTarget
    return self.uglySide.call('ritual_get_18QStyleOptionSlider11notchTarget')

  @dialWrapping.GET
  def _getDialWrapping(self) -> bool:
    """
    Reads Qt's data member 'bool QStyleOptionSlider::dialWrapping'.
    """
    #  reads the data member bool QStyleOptionSlider::dialWrapping
    return self.uglySide.call(
        'ritual_get_18QStyleOptionSlider12dialWrapping',
    )

  @keyboardModifiers.GET
  def _getKeyboardModifiers(self) -> Qt.KeyboardModifiers:
    """
    Reads Qt's data member 'Qt::KeyboardModifiers
    QStyleOptionSlider::keyboardModifiers'.
    """
    #  reads the data member Qt::KeyboardModifiers
    #      QStyleOptionSlider::keyboardModifiers
    return Qt.KeyboardModifiers(self.uglySide.call(
        'ritual_get_18QStyleOptionSlider17keyboardModifiers',
    ))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @orientation.SET
  def _setOrientation(self, value: Qt.Orientation) -> None:
    """
    Writes Qt's data member 'Qt::Orientation
    QStyleOptionSlider::orientation'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, Qt.Orientation):
      raise TypeException('orientation', value, Qt.Orientation)
    #  writes the data member Qt::Orientation QStyleOptionSlider::orientation
    self.uglySide.call(
        'ritual_set_18QStyleOptionSlider11orientation', value.value,
    )

  @minimum.SET
  def _setMinimum(self, value: int) -> None:
    """
    Writes Qt's data member 'int QStyleOptionSlider::minimum'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('minimum', value, int)
    #  writes the data member int QStyleOptionSlider::minimum
    self.uglySide.call('ritual_set_18QStyleOptionSlider7minimum', value)

  @maximum.SET
  def _setMaximum(self, value: int) -> None:
    """
    Writes Qt's data member 'int QStyleOptionSlider::maximum'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('maximum', value, int)
    #  writes the data member int QStyleOptionSlider::maximum
    self.uglySide.call('ritual_set_18QStyleOptionSlider7maximum', value)

  @tickPosition.SET
  def _setTickPosition(self, value: QSlider.TickPosition) -> None:
    """
    Writes Qt's data member 'QSlider::TickPosition
    QStyleOptionSlider::tickPosition'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, QSlider.TickPosition):
      raise TypeException('tickPosition', value, QSlider.TickPosition)
    #  writes the data member QSlider::TickPosition
    #      QStyleOptionSlider::tickPosition
    self.uglySide.call(
        'ritual_set_18QStyleOptionSlider12tickPosition', value.value,
    )

  @tickInterval.SET
  def _setTickInterval(self, value: int) -> None:
    """
    Writes Qt's data member 'int QStyleOptionSlider::tickInterval'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('tickInterval', value, int)
    #  writes the data member int QStyleOptionSlider::tickInterval
    self.uglySide.call(
        'ritual_set_18QStyleOptionSlider12tickInterval', value,
    )

  @upsideDown.SET
  def _setUpsideDown(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QStyleOptionSlider::upsideDown'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('upsideDown', value, bool)
    #  writes the data member bool QStyleOptionSlider::upsideDown
    self.uglySide.call('ritual_set_18QStyleOptionSlider10upsideDown', value)

  @sliderPosition.SET
  def _setSliderPosition(self, value: int) -> None:
    """
    Writes Qt's data member 'int QStyleOptionSlider::sliderPosition'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('sliderPosition', value, int)
    #  writes the data member int QStyleOptionSlider::sliderPosition
    self.uglySide.call(
        'ritual_set_18QStyleOptionSlider14sliderPosition', value,
    )

  @sliderValue.SET
  def _setSliderValue(self, value: int) -> None:
    """
    Writes Qt's data member 'int QStyleOptionSlider::sliderValue'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('sliderValue', value, int)
    #  writes the data member int QStyleOptionSlider::sliderValue
    self.uglySide.call('ritual_set_18QStyleOptionSlider11sliderValue', value)

  @singleStep.SET
  def _setSingleStep(self, value: int) -> None:
    """
    Writes Qt's data member 'int QStyleOptionSlider::singleStep'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('singleStep', value, int)
    #  writes the data member int QStyleOptionSlider::singleStep
    self.uglySide.call('ritual_set_18QStyleOptionSlider10singleStep', value)

  @pageStep.SET
  def _setPageStep(self, value: int) -> None:
    """
    Writes Qt's data member 'int QStyleOptionSlider::pageStep'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('pageStep', value, int)
    #  writes the data member int QStyleOptionSlider::pageStep
    self.uglySide.call('ritual_set_18QStyleOptionSlider8pageStep', value)

  @notchTarget.SET
  def _setNotchTarget(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal QStyleOptionSlider::notchTarget'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('notchTarget', value, int, float)
    #  writes the data member qreal QStyleOptionSlider::notchTarget
    self.uglySide.call('ritual_set_18QStyleOptionSlider11notchTarget', value)

  @dialWrapping.SET
  def _setDialWrapping(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QStyleOptionSlider::dialWrapping'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('dialWrapping', value, bool)
    #  writes the data member bool QStyleOptionSlider::dialWrapping
    self.uglySide.call(
        'ritual_set_18QStyleOptionSlider12dialWrapping', value,
    )

  @keyboardModifiers.SET
  def _setKeyboardModifiers(self, value: Qt.KeyboardModifiers) -> None:
    """
    Writes Qt's data member 'Qt::KeyboardModifiers
    QStyleOptionSlider::keyboardModifiers'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, Qt.KeyboardModifiers):
      raise TypeException('keyboardModifiers', value, Qt.KeyboardModifiers)
    #  writes the data member Qt::KeyboardModifiers
    #      QStyleOptionSlider::keyboardModifiers
    self.uglySide.call(
        'ritual_set_18QStyleOptionSlider17keyboardModifiers', value.value,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QStyleOptionSlider:
    """
    Gives a new QStyleOptionSlider made by Qt's copy constructor: a C++
    QStyleOptionSlider of its own, which Python owns, holding what this one
    holds.
    """
    return QStyleOptionSlider(self)

  def __deepcopy__(self, memo: dict) -> QStyleOptionSlider:
    """As '__copy__': C++ copies a QStyleOptionSlider whole."""
    return QStyleOptionSlider(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QStyleOptionSlider::QStyleOptionSlider()', which is called at the first
    use.

    Qt's own words:
    https://doc.qt.io/qt-6/qstyleoptionslider.html#QStyleOptionSlider
    """
    #  QStyleOptionSlider::QStyleOptionSlider()
    self._noteCreation(QStyleOptionSlider, lambda: Rituals.callFrom(
        'QtWidgets', 'ritual_ZN18QStyleOptionSliderC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QStyleOptionSlider) -> None:
    """
    Calls Qt's 'QStyleOptionSlider::QStyleOptionSlider(const
    QStyleOptionSlider &other)' at once, as C++ does: Qt reads what it is
    handed as it is now.

    Qt's own words:
    https://doc.qt.io/qt-6/qstyleoptionslider.html#QStyleOptionSlider

    Parameters
    ----------

    other : QStyleOptionSlider
      Passed on as a value: Qt reads the C++ QStyleOptionSlider, which stays
      Python's own.
    """
    #  QStyleOptionSlider::QStyleOptionSlider(const QStyleOptionSlider
    #      &other)
    self._noteCreation(QStyleOptionSlider, lambda: Rituals.callFrom(
        'QtWidgets', 'ritual_ZN18QStyleOptionSliderC1ERKS_',
        self._valueOf(other),
    ))
    self._getUglySide()

  @overload(int)
  def __init__(self, version: int) -> None:
    """
    Notes what was given, for Qt's
    'QStyleOptionSlider::QStyleOptionSlider(int version)', which is called at
    the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qstyleoptionslider.html#QStyleOptionSlider

    Parameters
    ----------

    version : int
      Passed on as it is.
    """
    #  QStyleOptionSlider::QStyleOptionSlider(int version)
    self._noteCreation(QStyleOptionSlider, lambda: Rituals.callFrom(
        'QtWidgets', 'ritual_ZN18QStyleOptionSliderC1Ei', version,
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
