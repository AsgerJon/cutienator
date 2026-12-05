"""
QQC2::QStyleHintReturnMask binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuickNativeStyle/6.12.0/QtQuickNativeStyle/private/qqc2qstyleoption_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means QQC2::QStyleHintReturnMask to be private: it declares the class
#  in a header it calls private. cutienator does not care. Qt hands objects
#  of the class out all the same, and a class we are handed is a class we
#  have.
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


class QStyleHintReturnMask(QQC2.QStyleHintReturn):
  """
  The cute side of Qt's QQC2::QStyleHintReturnMask: a plain Python object
  standing in front of one C++ QQC2::QStyleHintReturnMask.

  It is built on the cute 'QQC2::QStyleHintReturn', as Qt's
  QQC2::QStyleHintReturnMask is built on Qt's QQC2::QStyleHintReturn, and has
  everything that class has.

  C++ hands a QQC2::QStyleHintReturnMask around as a copy, so every C++
  QQC2::QStyleHintReturnMask behind a cute one is Python's own: it is
  removed, by the ritual named in '__delete_ritual__', when the cute object
  goes.

  What exists
  -----------

  No function of Qt's QQC2::QStyleHintReturnMask yet. It can be made from
  Python, in 2 ways; see '__init__'. The data members of Qt's
  QQC2::QStyleHintReturnMask that Python can read are attributes, 1 in all:
  'region'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QQC2::QStyleHintReturnMask::~QStyleHintReturnMask()': the
    destructor: Python removes its C++ QQC2::QStyleHintReturnMask by it, and
    has no other use for it.

  What to expect
  --------------

  - The C++ QQC2::QStyleHintReturnMask is created at the first use, not by
    'QQC2::QStyleHintReturnMask(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QQC2::QStyleHintReturnMask back gives a copy the
    ritual made for Python, in a new cute QQC2::QStyleHintReturnMask.
  """

  #  The enums Qt writes inside QQC2::QStyleHintReturnMask, each a class in
  #  here as in C++, and the names Qt has for the combinations of its flags
  #  enums.

  class StyleOptionType(CuteNum):
    """
    The enum 'QQC2::QStyleHintReturnMask::StyleOptionType' of Qt, with the 1
    names Qt gives in it.
    """

    Type = Kee[int](61441)

  class StyleOptionVersion(CuteNum):
    """
    The enum 'QQC2::QStyleHintReturnMask::StyleOptionVersion' of Qt, with the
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
  __qt_class__ = 'QQC2::QStyleHintReturnMask'

  #  Qt's '~QQC2::QStyleHintReturnMask()'. Naming it makes this a value
  #  class: Python owns every C++ QQC2::QStyleHintReturnMask behind a cute
  #  one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN4QQC220QStyleHintReturnMaskD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQC2::QStyleHintReturnMask, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  region = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @region.GET
  def _getRegion(self) -> QRegion:
    """
    Reads Qt's data member 'QRegion QQC2::QStyleHintReturnMask::region' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QQC2::QStyleHintReturnMask. It keeps this object
    alive while it is held.
    """
    #  reads the data member QRegion QQC2::QStyleHintReturnMask::region
    address = self.uglySide.call(
        'ritual_get_4QQC220QStyleHintReturnMask6region',
    )
    from ..QtGui import QRegion
    return QRegion._cuteInside(address, self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @region.SET
  def _setRegion(self, value: QRegion) -> None:
    """
    Writes Qt's data member 'QRegion QQC2::QStyleHintReturnMask::region'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QRegion
    if not isinstance(value, QRegion):
      raise TypeException('region', value, QRegion)
    #  writes the data member QRegion QQC2::QStyleHintReturnMask::region
    self.uglySide.call(
        'ritual_set_4QQC220QStyleHintReturnMask6region',
        self._valueOf(value),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QStyleHintReturnMask:
    """
    Gives a new QQC2::QStyleHintReturnMask made by Qt's copy constructor: a
    C++ QQC2::QStyleHintReturnMask of its own, which Python owns, holding
    what this one holds.
    """
    return QStyleHintReturnMask(self)

  def __deepcopy__(self, memo: dict) -> QStyleHintReturnMask:
    """As '__copy__': C++ copies a QQC2::QStyleHintReturnMask whole."""
    return QStyleHintReturnMask(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QQC2::QStyleHintReturnMask::QStyleHintReturnMask()', which is called at
    the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qqc2-qstylehintreturnmask.html
    """
    #  QQC2::QStyleHintReturnMask::QStyleHintReturnMask()
    self._noteCreation(QStyleHintReturnMask, lambda: Rituals.callFrom(
        'QtQuickNativeStyle', 'ritual_ZN4QQC220QStyleHintReturnMaskC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QStyleHintReturnMask) -> None:
    """
    Notes what was given, for Qt's
    'QQC2::QStyleHintReturnMask::QStyleHintReturnMask(const
    QQC2::QStyleHintReturnMask &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qqc2-qstylehintreturnmask.html

    Parameters
    ----------

    other : QStyleHintReturnMask
      Passed on as a value: Qt reads the C++ QQC2::QStyleHintReturnMask,
      which stays Python's own.
    """
    #  QQC2::QStyleHintReturnMask::QStyleHintReturnMask(const
    #      QQC2::QStyleHintReturnMask &other)
    self._noteCreation(QStyleHintReturnMask, lambda: Rituals.callFrom(
        'QtQuickNativeStyle', 'ritual_ZN4QQC220QStyleHintReturnMaskC1ERKS0_',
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
