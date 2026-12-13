"""
QStyleOptionSpinBox binding of the Qt C++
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
from . import QAbstractSpinBox, QStyleOptionComplex


class QStyleOptionSpinBox(QStyleOptionComplex):
  """
  The cute side of Qt's QStyleOptionSpinBox: a plain Python object standing
  in front of one C++ QStyleOptionSpinBox.

  It is built on the cute 'QStyleOptionComplex', as Qt's QStyleOptionSpinBox
  is built on Qt's QStyleOptionComplex, and has everything that class has.

  C++ hands a QStyleOptionSpinBox around as a copy, so every C++
  QStyleOptionSpinBox behind a cute one is Python's own: it is removed, by
  the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's QStyleOptionSpinBox yet. It can be made from Python, in
  3 ways; see '__init__'. The data members of Qt's QStyleOptionSpinBox that
  Python can read are attributes, 3 in all: 'buttonSymbols', 'stepEnabled',
  'frame'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QStyleOptionSpinBox &QStyleOptionSpinBox::operator=(const
    QStyleOptionSpinBox &a0)': assignment: Python binds a name and has no
    operator for it.
  - Qt's 'QStyleOptionSpinBox::~QStyleOptionSpinBox()': the destructor:
    Python removes its C++ QStyleOptionSpinBox by it, and has no other use
    for it.

  What to expect
  --------------

  - The C++ QStyleOptionSpinBox is created by 'QStyleOptionSpinBox(...)' at
    once where it is handed a cute object, a list, a map or memory, which Qt
    reads as it is then, as C++ does; else at the first use.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QStyleOptionSpinBox back gives a copy the ritual made
    for Python, in a new cute QStyleOptionSpinBox.
  """

  #  The enums Qt writes inside QStyleOptionSpinBox, each a class in here as
  #  in C++, and the names Qt has for the combinations of its flags enums.

  class StyleOptionType(CuteNum):
    """
    The enum 'QStyleOptionSpinBox::StyleOptionType' of Qt, with the 1 names
    Qt gives in it.
    """

    Type = Kee[int](983042)

  class StyleOptionVersion(CuteNum):
    """
    The enum 'QStyleOptionSpinBox::StyleOptionVersion' of Qt, with the 1
    names Qt gives in it.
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
  __qt_class__ = 'QStyleOptionSpinBox'

  #  What C++ makes a QStyleOptionSpinBox of, unasked, where a
  #  QStyleOptionSpinBox is taken: the one argument of each constructor Qt
  #  does not declare 'explicit'. A call given one of these where a
  #  QStyleOptionSpinBox is taken makes one of it; see 'CuteSpace'.
  __implicit_from__ = ('int',)

  #  Qt's '~QStyleOptionSpinBox()'. Naming it makes this a value class:
  #  Python owns every C++ QStyleOptionSpinBox behind a cute one, and removes
  #  it by this ritual.
  __delete_ritual__ = 'ritual_ZN19QStyleOptionSpinBoxD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QStyleOptionSpinBox, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  buttonSymbols = Field()
  stepEnabled = Field()
  frame = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @buttonSymbols.GET
  def _getButtonSymbols(self) -> QAbstractSpinBox.ButtonSymbols:
    """
    Reads Qt's data member 'QAbstractSpinBox::ButtonSymbols
    QStyleOptionSpinBox::buttonSymbols'.
    """
    #  reads the data member QAbstractSpinBox::ButtonSymbols
    #      QStyleOptionSpinBox::buttonSymbols
    return QAbstractSpinBox.ButtonSymbols(self.uglySide.call(
        'ritual_get_19QStyleOptionSpinBox13buttonSymbols',
    ))

  @stepEnabled.GET
  def _getStepEnabled(self) -> QAbstractSpinBox.StepEnabled:
    """
    Reads Qt's data member 'QAbstractSpinBox::StepEnabled
    QStyleOptionSpinBox::stepEnabled'.
    """
    #  reads the data member QAbstractSpinBox::StepEnabled
    #      QStyleOptionSpinBox::stepEnabled
    return QAbstractSpinBox.StepEnabled(self.uglySide.call(
        'ritual_get_19QStyleOptionSpinBox11stepEnabled',
    ))

  @frame.GET
  def _getFrame(self) -> bool:
    """
    Reads Qt's data member 'bool QStyleOptionSpinBox::frame'.
    """
    #  reads the data member bool QStyleOptionSpinBox::frame
    return self.uglySide.call('ritual_get_19QStyleOptionSpinBox5frame')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @buttonSymbols.SET
  def _setButtonSymbols(self, value: QAbstractSpinBox.ButtonSymbols) -> None:
    """
    Writes Qt's data member 'QAbstractSpinBox::ButtonSymbols
    QStyleOptionSpinBox::buttonSymbols'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    if not isinstance(value, QAbstractSpinBox.ButtonSymbols):
      raise TypeException(
          'buttonSymbols', value, QAbstractSpinBox.ButtonSymbols)
    #  writes the data member QAbstractSpinBox::ButtonSymbols
    #      QStyleOptionSpinBox::buttonSymbols
    self.uglySide.call(
        'ritual_set_19QStyleOptionSpinBox13buttonSymbols', value.value,
    )

  @stepEnabled.SET
  def _setStepEnabled(self, value: QAbstractSpinBox.StepEnabled) -> None:
    """
    Writes Qt's data member 'QAbstractSpinBox::StepEnabled
    QStyleOptionSpinBox::stepEnabled'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, QAbstractSpinBox.StepEnabled):
      raise TypeException('stepEnabled', value, QAbstractSpinBox.StepEnabled)
    #  writes the data member QAbstractSpinBox::StepEnabled
    #      QStyleOptionSpinBox::stepEnabled
    self.uglySide.call(
        'ritual_set_19QStyleOptionSpinBox11stepEnabled', value.value,
    )

  @frame.SET
  def _setFrame(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QStyleOptionSpinBox::frame'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('frame', value, bool)
    #  writes the data member bool QStyleOptionSpinBox::frame
    self.uglySide.call('ritual_set_19QStyleOptionSpinBox5frame', value)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QStyleOptionSpinBox:
    """
    Gives a new QStyleOptionSpinBox made by Qt's copy constructor: a C++
    QStyleOptionSpinBox of its own, which Python owns, holding what this one
    holds.
    """
    return QStyleOptionSpinBox(self)

  def __deepcopy__(self, memo: dict) -> QStyleOptionSpinBox:
    """As '__copy__': C++ copies a QStyleOptionSpinBox whole."""
    return QStyleOptionSpinBox(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QStyleOptionSpinBox::QStyleOptionSpinBox()', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qstyleoptionspinbox.html#QStyleOptionSpinBox
    """
    #  QStyleOptionSpinBox::QStyleOptionSpinBox()
    self._noteCreation(QStyleOptionSpinBox, lambda: Rituals.callFrom(
        'QtWidgets', 'ritual_ZN19QStyleOptionSpinBoxC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QStyleOptionSpinBox) -> None:
    """
    Calls Qt's 'QStyleOptionSpinBox::QStyleOptionSpinBox(const
    QStyleOptionSpinBox &other)' at once, as C++ does: Qt reads what it is
    handed as it is now.

    Qt's own words:
    https://doc.qt.io/qt-6/qstyleoptionspinbox.html#QStyleOptionSpinBox

    Parameters
    ----------

    other : QStyleOptionSpinBox
      Passed on as a value: Qt reads the C++ QStyleOptionSpinBox, which stays
      Python's own.
    """
    #  QStyleOptionSpinBox::QStyleOptionSpinBox(const QStyleOptionSpinBox
    #      &other)
    self._noteCreation(QStyleOptionSpinBox, lambda: Rituals.callFrom(
        'QtWidgets', 'ritual_ZN19QStyleOptionSpinBoxC1ERKS_',
        self._valueOf(other),
    ))
    self._getUglySide()

  @overload(int)
  def __init__(self, version: int) -> None:
    """
    Notes what was given, for Qt's
    'QStyleOptionSpinBox::QStyleOptionSpinBox(int version)', which is called
    at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qstyleoptionspinbox.html#QStyleOptionSpinBox

    Parameters
    ----------

    version : int
      Passed on as it is.
    """
    #  QStyleOptionSpinBox::QStyleOptionSpinBox(int version)
    self._noteCreation(QStyleOptionSpinBox, lambda: Rituals.callFrom(
        'QtWidgets', 'ritual_ZN19QStyleOptionSpinBoxC1Ei', version,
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
