"""
QQC2::QStyleOptionSizeGrip binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuickNativeStyle/6.12.0/QtQuickNativeStyle/private/qqc2qstyleoption_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means QQC2::QStyleOptionSizeGrip to be private: it declares the class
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
from ..QtCore import Qt
from . import QQC2


class QStyleOptionSizeGrip(QQC2.QStyleOptionComplex):
  """
  The cute side of Qt's QQC2::QStyleOptionSizeGrip: a plain Python object
  standing in front of one C++ QQC2::QStyleOptionSizeGrip.

  It is built on the cute 'QQC2::QStyleOptionComplex', as Qt's
  QQC2::QStyleOptionSizeGrip is built on Qt's QQC2::QStyleOptionComplex, and
  has everything that class has.

  C++ hands a QQC2::QStyleOptionSizeGrip around as a copy, so every C++
  QQC2::QStyleOptionSizeGrip behind a cute one is Python's own: it is
  removed, by the ritual named in '__delete_ritual__', when the cute object
  goes.

  What exists
  -----------

  No function of Qt's QQC2::QStyleOptionSizeGrip yet. It can be made from
  Python, in 3 ways; see '__init__'. The data members of Qt's
  QQC2::QStyleOptionSizeGrip that Python can read are attributes, 1 in all:
  'corner'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QStyleOptionSizeGrip &QQC2::QStyleOptionSizeGrip::operator=(const
    QStyleOptionSizeGrip &a0)': assignment: Python binds a name and has no
    operator for it.
  - Qt's 'QQC2::QStyleOptionSizeGrip::~QStyleOptionSizeGrip()': the
    destructor: Python removes its C++ QQC2::QStyleOptionSizeGrip by it, and
    has no other use for it.

  What to expect
  --------------

  - The C++ QQC2::QStyleOptionSizeGrip is created at the first use, not by
    'QQC2::QStyleOptionSizeGrip(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QQC2::QStyleOptionSizeGrip back gives a copy the
    ritual made for Python, in a new cute QQC2::QStyleOptionSizeGrip.
  """

  #  The enums Qt writes inside QQC2::QStyleOptionSizeGrip, each a class in
  #  here as in C++, and the names Qt has for the combinations of its flags
  #  enums.

  class StyleOptionType(CuteNum):
    """
    The enum 'QQC2::QStyleOptionSizeGrip::StyleOptionType' of Qt, with the 1
    names Qt gives in it.
    """

    Type = Kee[int](983047)

  class StyleOptionVersion(CuteNum):
    """
    The enum 'QQC2::QStyleOptionSizeGrip::StyleOptionVersion' of Qt, with the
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
  __qt_class__ = 'QQC2::QStyleOptionSizeGrip'

  #  What C++ makes a QQC2::QStyleOptionSizeGrip of, unasked, where a
  #  QQC2::QStyleOptionSizeGrip is taken: the one argument of each
  #  constructor Qt does not declare 'explicit'. A call given one of these
  #  where a QQC2::QStyleOptionSizeGrip is taken makes one of it; see
  #  'CuteSpace'.
  __implicit_from__ = ('int',)

  #  Qt's '~QQC2::QStyleOptionSizeGrip()'. Naming it makes this a value
  #  class: Python owns every C++ QQC2::QStyleOptionSizeGrip behind a cute
  #  one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN4QQC220QStyleOptionSizeGripD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQC2::QStyleOptionSizeGrip, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  corner = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @corner.GET
  def _getCorner(self) -> Qt.Corner:
    """
    Reads Qt's data member 'Qt::Corner QQC2::QStyleOptionSizeGrip::corner'.
    """
    #  reads the data member Qt::Corner QQC2::QStyleOptionSizeGrip::corner
    return Qt.Corner(self.uglySide.call(
        'ritual_get_4QQC220QStyleOptionSizeGrip6corner',
    ))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @corner.SET
  def _setCorner(self, value: Qt.Corner) -> None:
    """
    Writes Qt's data member 'Qt::Corner QQC2::QStyleOptionSizeGrip::corner'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, Qt.Corner):
      raise TypeException('corner', value, Qt.Corner)
    #  writes the data member Qt::Corner QQC2::QStyleOptionSizeGrip::corner
    self.uglySide.call(
        'ritual_set_4QQC220QStyleOptionSizeGrip6corner', value.value,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QStyleOptionSizeGrip:
    """
    Gives a new QQC2::QStyleOptionSizeGrip made by Qt's copy constructor: a
    C++ QQC2::QStyleOptionSizeGrip of its own, which Python owns, holding
    what this one holds.
    """
    return QStyleOptionSizeGrip(self)

  def __deepcopy__(self, memo: dict) -> QStyleOptionSizeGrip:
    """As '__copy__': C++ copies a QQC2::QStyleOptionSizeGrip whole."""
    return QStyleOptionSizeGrip(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QQC2::QStyleOptionSizeGrip::QStyleOptionSizeGrip()', which is called at
    the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qqc2-qstyleoptionsizegrip.html
    """
    #  QQC2::QStyleOptionSizeGrip::QStyleOptionSizeGrip()
    self._noteCreation(QStyleOptionSizeGrip, lambda: Rituals.callFrom(
        'QtQuickNativeStyle', 'ritual_ZN4QQC220QStyleOptionSizeGripC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QStyleOptionSizeGrip) -> None:
    """
    Notes what was given, for Qt's
    'QQC2::QStyleOptionSizeGrip::QStyleOptionSizeGrip(const
    QStyleOptionSizeGrip &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qqc2-qstyleoptionsizegrip.html

    Parameters
    ----------

    other : QStyleOptionSizeGrip
      Passed on as a value: Qt reads the C++ QQC2::QStyleOptionSizeGrip,
      which stays Python's own.
    """
    #  QQC2::QStyleOptionSizeGrip::QStyleOptionSizeGrip(const
    #      QStyleOptionSizeGrip &other)
    self._noteCreation(QStyleOptionSizeGrip, lambda: Rituals.callFrom(
        'QtQuickNativeStyle', 'ritual_ZN4QQC220QStyleOptionSizeGripC1ERKS0_',
        self._valueOf(other),
    ))

  @overload(int)
  def __init__(self, version: int) -> None:
    """
    Notes what was given, for Qt's
    'QQC2::QStyleOptionSizeGrip::QStyleOptionSizeGrip(int version)', which is
    called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qqc2-qstyleoptionsizegrip.html

    Parameters
    ----------

    version : int
      Passed on as it is.
    """
    #  QQC2::QStyleOptionSizeGrip::QStyleOptionSizeGrip(int version)
    self._noteCreation(QStyleOptionSizeGrip, lambda: Rituals.callFrom(
        'QtQuickNativeStyle', 'ritual_ZN4QQC220QStyleOptionSizeGripC1Ei',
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
