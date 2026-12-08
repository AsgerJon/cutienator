"""
QCss::ColorData binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtGui/6.12.0/QtGui/private/qcssparser_p.h, Qt 6.12.0. Changes made here
#  are lost.
#
#  Qt means QCss::ColorData to be private: it declares the class in a header
#  it calls private. cutienator does not care. Qt hands objects of the class
#  out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals
from . import QPalette

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from . import QColor
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QColor = WAIT['QColor']


class ColorData(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QCss::ColorData: a plain Python object standing in
  front of one C++ QCss::ColorData.

  C++ hands a QCss::ColorData around as a copy, so every C++ QCss::ColorData
  behind a cute one is Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's QCss::ColorData yet. It can be made from Python, in 4
  ways; see '__init__'. The data members of Qt's QCss::ColorData that Python
  can read are attributes, 2 in all: 'color', 'role'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QCss::ColorData::~ColorData()': the destructor: Python removes its
    C++ QCss::ColorData by it, and has no other use for it.

  What to expect
  --------------

  - The C++ QCss::ColorData is created at the first use, not by
    'QCss::ColorData(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QCss::ColorData back gives a copy the ritual made for
    Python, in a new cute QCss::ColorData.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QCss::ColorData'

  #  What C++ makes a QCss::ColorData of, unasked, where a QCss::ColorData is
  #  taken: the one argument of each constructor Qt does not declare
  #  'explicit'. A call given one of these where a QCss::ColorData is taken
  #  makes one of it; see 'CuteSpace'.
  __implicit_from__ = ('QColor', 'QPalette.ColorRole',)

  #  Qt's '~QCss::ColorData()'. Naming it makes this a value class: Python
  #  owns every C++ QCss::ColorData behind a cute one, and removes it by this
  #  ritual.
  __delete_ritual__ = 'ritual_ZN4QCss9ColorDataD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QCss::ColorData, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  color = Field()
  role = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @color.GET
  def _getColor(self) -> QColor:
    """
    Reads Qt's data member 'QColor QCss::ColorData::color' in place: what it
    gives stands for the member itself, and a change made through it changes
    this QCss::ColorData. It keeps this object alive while it is held.
    """
    #  reads the data member QColor QCss::ColorData::color
    address = self.uglySide.call('ritual_get_4QCss9ColorData5color')
    from . import QColor
    return QColor._cuteInside(address, self)

  @role.GET
  def _getRole(self) -> QPalette.ColorRole:
    """
    Reads Qt's data member 'QPalette::ColorRole QCss::ColorData::role'.
    """
    #  reads the data member QPalette::ColorRole QCss::ColorData::role
    return QPalette.ColorRole(self.uglySide.call(
        'ritual_get_4QCss9ColorData4role',
    ))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @color.SET
  def _setColor(self, value: QColor) -> None:
    """
    Writes Qt's data member 'QColor QCss::ColorData::color'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    from . import QColor
    if not isinstance(value, QColor):
      raise TypeException('color', value, QColor)
    #  writes the data member QColor QCss::ColorData::color
    self.uglySide.call(
        'ritual_set_4QCss9ColorData5color', self._valueOf(value),
    )

  @role.SET
  def _setRole(self, value: QPalette.ColorRole) -> None:
    """
    Writes Qt's data member 'QPalette::ColorRole QCss::ColorData::role'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, QPalette.ColorRole):
      raise TypeException('role', value, QPalette.ColorRole)
    #  writes the data member QPalette::ColorRole QCss::ColorData::role
    self.uglySide.call('ritual_set_4QCss9ColorData4role', value.value)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> ColorData:
    """
    Gives a new QCss::ColorData made by Qt's copy constructor: a C++
    QCss::ColorData of its own, which Python owns, holding what this one
    holds.
    """
    return ColorData(self)

  def __deepcopy__(self, memo: dict) -> ColorData:
    """As '__copy__': C++ copies a QCss::ColorData whole."""
    return ColorData(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'QCss::ColorData::ColorData()', which is
    called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qcss-colordata.html#ColorData
    """
    #  QCss::ColorData::ColorData()
    self._noteCreation(ColorData, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN4QCss9ColorDataC1Ev',
    ))

  @overload(QColor)
  def __init__(self, col: QColor) -> None:
    """
    Notes what was given, for Qt's 'QCss::ColorData::ColorData(const QColor
    &col)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qcss-colordata.html#ColorData

    Parameters
    ----------

    col : QColor
      Passed on as a value: Qt reads the C++ QColor, which stays Python's
      own.
    """
    #  QCss::ColorData::ColorData(const QColor &col)
    self._noteCreation(ColorData, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN4QCss9ColorDataC1ERK6QColor', self._valueOf(col),
    ))

  @overload(QPalette.ColorRole)
  def __init__(self, r: QPalette.ColorRole) -> None:
    """
    Notes what was given, for Qt's
    'QCss::ColorData::ColorData(QPalette::ColorRole r)', which is called at
    the first use.

    Qt's own words: https://doc.qt.io/qt-6/qcss-colordata.html#ColorData

    Parameters
    ----------

    r : QPalette.ColorRole
      Passed on as its number.
    """
    #  QCss::ColorData::ColorData(QPalette::ColorRole r)
    self._noteCreation(ColorData, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN4QCss9ColorDataC1EN8QPalette9ColorRoleE', r.value,
    ))

  @overload(THIS)
  def __init__(self, other: ColorData) -> None:
    """
    Notes what was given, for Qt's 'QCss::ColorData::ColorData(const
    QCss::ColorData &other)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qcss-colordata.html#ColorData

    Parameters
    ----------

    other : ColorData
      Passed on as a value: Qt reads the C++ QCss::ColorData, which stays
      Python's own.
    """
    #  QCss::ColorData::ColorData(const QCss::ColorData &other)
    self._noteCreation(ColorData, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN4QCss9ColorDataC1ERKS0_', self._valueOf(other),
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
