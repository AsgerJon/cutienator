"""
QQC2::QStyleOptionSpinBox binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuickNativeStyle/6.12.0/QtQuickNativeStyle/private/qqc2qstyleoption_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means QQC2::QStyleOptionSpinBox to be private: it declares the class in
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
from . import QQC2


class QStyleOptionSpinBox(QQC2.QStyleOptionComplex):
  """
  The cute side of Qt's QQC2::QStyleOptionSpinBox: a plain Python object
  standing in front of one C++ QQC2::QStyleOptionSpinBox.

  It is built on the cute 'QQC2::QStyleOptionComplex', as Qt's
  QQC2::QStyleOptionSpinBox is built on Qt's QQC2::QStyleOptionComplex, and
  has everything that class has.

  C++ hands a QQC2::QStyleOptionSpinBox around as a copy, so every C++
  QQC2::QStyleOptionSpinBox behind a cute one is Python's own: it is removed,
  by the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's QQC2::QStyleOptionSpinBox yet. It can be made from
  Python, in 3 ways; see '__init__'. The data members of Qt's
  QQC2::QStyleOptionSpinBox that Python can read are attributes, 3 in all:
  'buttonSymbols', 'stepEnabled', 'frame'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QStyleOptionSpinBox &QQC2::QStyleOptionSpinBox::operator=(const
    QStyleOptionSpinBox &a0)': assignment: Python binds a name and has no
    operator for it.
  - Qt's 'QQC2::QStyleOptionSpinBox::~QStyleOptionSpinBox()': the destructor:
    Python removes its C++ QQC2::QStyleOptionSpinBox by it, and has no other
    use for it.

  What to expect
  --------------

  - The C++ QQC2::QStyleOptionSpinBox is created at the first use, not by
    'QQC2::QStyleOptionSpinBox(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QQC2::QStyleOptionSpinBox back gives a copy the
    ritual made for Python, in a new cute QQC2::QStyleOptionSpinBox.
  """

  #  The enums Qt writes inside QQC2::QStyleOptionSpinBox, each a class in
  #  here as in C++, and the names Qt has for the combinations of its flags
  #  enums.

  class ButtonSymbols(CuteNum):
    """
    The enum 'QQC2::QStyleOptionSpinBox::ButtonSymbols' of Qt, with the 3
    names Qt gives in it.
    """

    UpDownArrows = Kee[int](0)
    PlusMinus = Kee[int](1)
    NoButtons = Kee[int](2)

  class StepEnabledFlag(CuteNum):
    """
    The enum 'QQC2::QStyleOptionSpinBox::StepEnabledFlag' of Qt, with the 4
    names Qt gives in it.
    """

    StepNone = Kee[int](0)
    StepUpEnabled = Kee[int](1)
    StepDownEnabled = Kee[int](2)
    StepEnabled = Kee[int](255)

  class StyleOptionType(CuteNum):
    """
    The enum 'QQC2::QStyleOptionSpinBox::StyleOptionType' of Qt, with the 1
    names Qt gives in it.
    """

    Type = Kee[int](983042)

  class StyleOptionVersion(CuteNum):
    """
    The enum 'QQC2::QStyleOptionSpinBox::StyleOptionVersion' of Qt, with the
    1 names Qt gives in it.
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
  __qt_class__ = 'QQC2::QStyleOptionSpinBox'

  #  What C++ makes a QQC2::QStyleOptionSpinBox of, unasked, where a
  #  QQC2::QStyleOptionSpinBox is taken: the one argument of each constructor
  #  Qt does not declare 'explicit'. A call given one of these where a
  #  QQC2::QStyleOptionSpinBox is taken makes one of it; see 'CuteSpace'.
  __implicit_from__ = ('int',)

  #  Qt's '~QQC2::QStyleOptionSpinBox()'. Naming it makes this a value class:
  #  Python owns every C++ QQC2::QStyleOptionSpinBox behind a cute one, and
  #  removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN4QQC219QStyleOptionSpinBoxD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQC2::QStyleOptionSpinBox, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  buttonSymbols = Field()
  stepEnabled = Field()
  frame = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @buttonSymbols.GET
  def _getButtonSymbols(self) -> ButtonSymbols:
    """
    Reads Qt's data member 'QQC2::QStyleOptionSpinBox::ButtonSymbols
    QQC2::QStyleOptionSpinBox::buttonSymbols'.
    """
    #  reads the data member ButtonSymbols
    #      QQC2::QStyleOptionSpinBox::buttonSymbols
    return QStyleOptionSpinBox.ButtonSymbols(self.uglySide.call(
        'ritual_get_4QQC219QStyleOptionSpinBox13buttonSymbols',
    ))

  @stepEnabled.GET
  def _getStepEnabled(self) -> StepEnabledFlag:
    """
    Reads Qt's data member 'QQC2::QStyleOptionSpinBox::StepEnabledFlag
    QQC2::QStyleOptionSpinBox::stepEnabled'.
    """
    #  reads the data member StepEnabledFlag
    #      QQC2::QStyleOptionSpinBox::stepEnabled
    return QStyleOptionSpinBox.StepEnabledFlag(self.uglySide.call(
        'ritual_get_4QQC219QStyleOptionSpinBox11stepEnabled',
    ))

  @frame.GET
  def _getFrame(self) -> bool:
    """
    Reads Qt's data member 'bool QQC2::QStyleOptionSpinBox::frame'.
    """
    #  reads the data member bool QQC2::QStyleOptionSpinBox::frame
    return self.uglySide.call('ritual_get_4QQC219QStyleOptionSpinBox5frame')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @buttonSymbols.SET
  def _setButtonSymbols(self, value: ButtonSymbols) -> None:
    """
    Writes Qt's data member 'QQC2::QStyleOptionSpinBox::ButtonSymbols
    QQC2::QStyleOptionSpinBox::buttonSymbols'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, QStyleOptionSpinBox.ButtonSymbols):
      raise TypeException(
          'buttonSymbols', value, QStyleOptionSpinBox.ButtonSymbols)
    #  writes the data member ButtonSymbols
    #      QQC2::QStyleOptionSpinBox::buttonSymbols
    self.uglySide.call(
        'ritual_set_4QQC219QStyleOptionSpinBox13buttonSymbols', value.value,
    )

  @stepEnabled.SET
  def _setStepEnabled(self, value: StepEnabledFlag) -> None:
    """
    Writes Qt's data member 'QQC2::QStyleOptionSpinBox::StepEnabledFlag
    QQC2::QStyleOptionSpinBox::stepEnabled'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, QStyleOptionSpinBox.StepEnabledFlag):
      raise TypeException(
          'stepEnabled', value, QStyleOptionSpinBox.StepEnabledFlag)
    #  writes the data member StepEnabledFlag
    #      QQC2::QStyleOptionSpinBox::stepEnabled
    self.uglySide.call(
        'ritual_set_4QQC219QStyleOptionSpinBox11stepEnabled', value.value,
    )

  @frame.SET
  def _setFrame(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQC2::QStyleOptionSpinBox::frame'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('frame', value, bool)
    #  writes the data member bool QQC2::QStyleOptionSpinBox::frame
    self.uglySide.call('ritual_set_4QQC219QStyleOptionSpinBox5frame', value)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QStyleOptionSpinBox:
    """
    Gives a new QQC2::QStyleOptionSpinBox made by Qt's copy constructor: a
    C++ QQC2::QStyleOptionSpinBox of its own, which Python owns, holding what
    this one holds.
    """
    return QStyleOptionSpinBox(self)

  def __deepcopy__(self, memo: dict) -> QStyleOptionSpinBox:
    """As '__copy__': C++ copies a QQC2::QStyleOptionSpinBox whole."""
    return QStyleOptionSpinBox(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QQC2::QStyleOptionSpinBox::QStyleOptionSpinBox()', which is called at
    the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qqc2-qstyleoptionspinbox.html#QStyleOptionSpinBox
    """
    #  QQC2::QStyleOptionSpinBox::QStyleOptionSpinBox()
    self._noteCreation(QStyleOptionSpinBox, lambda: Rituals.callFrom(
        'QtQuickNativeStyle', 'ritual_ZN4QQC219QStyleOptionSpinBoxC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QStyleOptionSpinBox) -> None:
    """
    Notes what was given, for Qt's
    'QQC2::QStyleOptionSpinBox::QStyleOptionSpinBox(const QStyleOptionSpinBox
    &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qqc2-qstyleoptionspinbox.html#QStyleOptionSpinBox

    Parameters
    ----------

    other : QStyleOptionSpinBox
      Passed on as a value: Qt reads the C++ QQC2::QStyleOptionSpinBox, which
      stays Python's own.
    """
    #  QQC2::QStyleOptionSpinBox::QStyleOptionSpinBox(const
    #      QStyleOptionSpinBox &other)
    self._noteCreation(QStyleOptionSpinBox, lambda: Rituals.callFrom(
        'QtQuickNativeStyle', 'ritual_ZN4QQC219QStyleOptionSpinBoxC1ERKS0_',
        self._valueOf(other),
    ))

  @overload(int)
  def __init__(self, version: int) -> None:
    """
    Notes what was given, for Qt's
    'QQC2::QStyleOptionSpinBox::QStyleOptionSpinBox(int version)', which is
    called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qqc2-qstyleoptionspinbox.html#QStyleOptionSpinBox

    Parameters
    ----------

    version : int
      Passed on as it is.
    """
    #  QQC2::QStyleOptionSpinBox::QStyleOptionSpinBox(int version)
    self._noteCreation(QStyleOptionSpinBox, lambda: Rituals.callFrom(
        'QtQuickNativeStyle', 'ritual_ZN4QQC219QStyleOptionSpinBoxC1Ei',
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
