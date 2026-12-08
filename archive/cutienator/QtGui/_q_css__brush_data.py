"""
QCss::BrushData binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtGui/6.12.0/QtGui/private/qcssparser_p.h, Qt 6.12.0. Changes made here
#  are lost.
#
#  Qt means QCss::BrushData to be private: it declares the class in a header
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
  from . import QBrush
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QBrush = WAIT['QBrush']


class BrushData(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QCss::BrushData: a plain Python object standing in
  front of one C++ QCss::BrushData.

  C++ hands a QCss::BrushData around as a copy, so every C++ QCss::BrushData
  behind a cute one is Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's QCss::BrushData yet. It can be made from Python, in 4
  ways; see '__init__'. The data members of Qt's QCss::BrushData that Python
  can read are attributes, 2 in all: 'brush', 'role'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QCss::BrushData::~BrushData()': the destructor: Python removes its
    C++ QCss::BrushData by it, and has no other use for it.

  What to expect
  --------------

  - The C++ QCss::BrushData is created at the first use, not by
    'QCss::BrushData(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QCss::BrushData back gives a copy the ritual made for
    Python, in a new cute QCss::BrushData.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QCss::BrushData'

  #  What C++ makes a QCss::BrushData of, unasked, where a QCss::BrushData is
  #  taken: the one argument of each constructor Qt does not declare
  #  'explicit'. A call given one of these where a QCss::BrushData is taken
  #  makes one of it; see 'CuteSpace'.
  __implicit_from__ = ('QBrush', 'QPalette.ColorRole',)

  #  Qt's '~QCss::BrushData()'. Naming it makes this a value class: Python
  #  owns every C++ QCss::BrushData behind a cute one, and removes it by this
  #  ritual.
  __delete_ritual__ = 'ritual_ZN4QCss9BrushDataD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QCss::BrushData, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  brush = Field()
  role = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @brush.GET
  def _getBrush(self) -> QBrush:
    """
    Reads Qt's data member 'QBrush QCss::BrushData::brush' in place: what it
    gives stands for the member itself, and a change made through it changes
    this QCss::BrushData. It keeps this object alive while it is held.
    """
    #  reads the data member QBrush QCss::BrushData::brush
    address = self.uglySide.call('ritual_get_4QCss9BrushData5brush')
    from . import QBrush
    return QBrush._cuteInside(address, self)

  @role.GET
  def _getRole(self) -> QPalette.ColorRole:
    """
    Reads Qt's data member 'QPalette::ColorRole QCss::BrushData::role'.
    """
    #  reads the data member QPalette::ColorRole QCss::BrushData::role
    return QPalette.ColorRole(self.uglySide.call(
        'ritual_get_4QCss9BrushData4role',
    ))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @brush.SET
  def _setBrush(self, value: QBrush) -> None:
    """
    Writes Qt's data member 'QBrush QCss::BrushData::brush'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    from . import QBrush
    if not isinstance(value, QBrush):
      raise TypeException('brush', value, QBrush)
    #  writes the data member QBrush QCss::BrushData::brush
    self.uglySide.call(
        'ritual_set_4QCss9BrushData5brush', self._valueOf(value),
    )

  @role.SET
  def _setRole(self, value: QPalette.ColorRole) -> None:
    """
    Writes Qt's data member 'QPalette::ColorRole QCss::BrushData::role'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, QPalette.ColorRole):
      raise TypeException('role', value, QPalette.ColorRole)
    #  writes the data member QPalette::ColorRole QCss::BrushData::role
    self.uglySide.call('ritual_set_4QCss9BrushData4role', value.value)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> BrushData:
    """
    Gives a new QCss::BrushData made by Qt's copy constructor: a C++
    QCss::BrushData of its own, which Python owns, holding what this one
    holds.
    """
    return BrushData(self)

  def __deepcopy__(self, memo: dict) -> BrushData:
    """As '__copy__': C++ copies a QCss::BrushData whole."""
    return BrushData(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'QCss::BrushData::BrushData()', which is
    called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qcss-brushdata.html#BrushData
    """
    #  QCss::BrushData::BrushData()
    self._noteCreation(BrushData, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN4QCss9BrushDataC1Ev',
    ))

  @overload(QBrush)
  def __init__(self, br: QBrush) -> None:
    """
    Notes what was given, for Qt's 'QCss::BrushData::BrushData(const QBrush
    &br)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qcss-brushdata.html#BrushData

    Parameters
    ----------

    br : QBrush
      Passed on as a value: Qt reads the C++ QBrush, which stays Python's
      own.
    """
    #  QCss::BrushData::BrushData(const QBrush &br)
    self._noteCreation(BrushData, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN4QCss9BrushDataC1ERK6QBrush', self._valueOf(br),
    ))

  @overload(QPalette.ColorRole)
  def __init__(self, r: QPalette.ColorRole) -> None:
    """
    Notes what was given, for Qt's
    'QCss::BrushData::BrushData(QPalette::ColorRole r)', which is called at
    the first use.

    Qt's own words: https://doc.qt.io/qt-6/qcss-brushdata.html#BrushData

    Parameters
    ----------

    r : QPalette.ColorRole
      Passed on as its number.
    """
    #  QCss::BrushData::BrushData(QPalette::ColorRole r)
    self._noteCreation(BrushData, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN4QCss9BrushDataC1EN8QPalette9ColorRoleE', r.value,
    ))

  @overload(THIS)
  def __init__(self, other: BrushData) -> None:
    """
    Notes what was given, for Qt's 'QCss::BrushData::BrushData(const
    QCss::BrushData &other)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qcss-brushdata.html#BrushData

    Parameters
    ----------

    other : BrushData
      Passed on as a value: Qt reads the C++ QCss::BrushData, which stays
      Python's own.
    """
    #  QCss::BrushData::BrushData(const QCss::BrushData &other)
    self._noteCreation(BrushData, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN4QCss9BrushDataC1ERKS0_', self._valueOf(other),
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
