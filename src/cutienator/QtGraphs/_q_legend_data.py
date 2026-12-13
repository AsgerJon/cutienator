"""
QLegendData binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtGraphs/qabstractseries.h, Qt 6.12.0. Changes made here are lost.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals
from ..QtCore import QList


class QLegendData(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QLegendData: a plain Python object standing in front
  of one C++ QLegendData.

  C++ hands a QLegendData around as a copy, so every C++ QLegendData behind a
  cute one is Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's QLegendData yet. It can be made from Python, in 2 ways;
  see '__init__'. The data members of Qt's QLegendData that Python can read
  are attributes, 3 in all: 'color', 'borderColor', 'label'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QLegendData::~QLegendData()': the destructor: Python removes its
    C++ QLegendData by it, and has no other use for it.

  What has no ritual
  ------------------

  3 of the 6 functions Qt declares: 3 not a gap.

  What to expect
  --------------

  - The C++ QLegendData is created by 'QLegendData(...)' at once where it is
    handed a cute object, a list, a map or memory, which Qt reads as it is
    then, as C++ does; else at the first use.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QLegendData back gives a copy the ritual made for
    Python, in a new cute QLegendData.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QLegendData'

  #  Qt's '~QLegendData()'. Naming it makes this a value class: Python owns
  #  every C++ QLegendData behind a cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN11QLegendDataD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QLegendData, each read and written by rituals
  #  of its own. A member that is a value of a class is read in place: what
  #  reading it gives stands for the member itself, so a change made through
  #  it changes this object, as in C++. One that cannot be changed has no
  #  function writing it, and writing it is refused.
  color = Field()
  borderColor = Field()
  label = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @color.GET
  def _getColor(self) -> QColor:
    """
    Reads Qt's data member 'QColor QLegendData::color' in place: what it
    gives stands for the member itself, and a change made through it changes
    this QLegendData. It keeps this object alive while it is held.
    """
    #  reads the data member QColor QLegendData::color
    address = self.uglySide.call('ritual_get_11QLegendData5color')
    from ..QtGui import QColor
    return QColor._cuteInside(address, self)

  @borderColor.GET
  def _getBorderColor(self) -> QColor:
    """
    Reads Qt's data member 'QColor QLegendData::borderColor' in place: what
    it gives stands for the member itself, and a change made through it
    changes this QLegendData. It keeps this object alive while it is held.
    """
    #  reads the data member QColor QLegendData::borderColor
    address = self.uglySide.call('ritual_get_11QLegendData11borderColor')
    from ..QtGui import QColor
    return QColor._cuteInside(address, self)

  @label.GET
  def _getLabel(self) -> str:
    """
    Reads Qt's data member 'QString QLegendData::label'.
    """
    #  reads the data member QString QLegendData::label
    return self.uglySide.call('ritual_get_11QLegendData5label')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @color.SET
  def _setColor(self, value: QColor) -> None:
    """
    Writes Qt's data member 'QColor QLegendData::color'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QColor
    if not isinstance(value, QColor):
      raise TypeException('color', value, QColor)
    #  writes the data member QColor QLegendData::color
    self.uglySide.call(
        'ritual_set_11QLegendData5color', self._valueOf(value),
    )

  @borderColor.SET
  def _setBorderColor(self, value: QColor) -> None:
    """
    Writes Qt's data member 'QColor QLegendData::borderColor'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QColor
    if not isinstance(value, QColor):
      raise TypeException('borderColor', value, QColor)
    #  writes the data member QColor QLegendData::borderColor
    self.uglySide.call(
        'ritual_set_11QLegendData11borderColor', self._valueOf(value),
    )

  @label.SET
  def _setLabel(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QLegendData::label'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('label', value, str)
    #  writes the data member QString QLegendData::label
    self.uglySide.call('ritual_set_11QLegendData5label', value)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QLegendData:
    """
    Gives a new QLegendData made by Qt's copy constructor: a C++ QLegendData
    of its own, which Python owns, holding what this one holds.
    """
    return QLegendData(self)

  def __deepcopy__(self, memo: dict) -> QLegendData:
    """As '__copy__': C++ copies a QLegendData whole."""
    return QLegendData(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'QLegendData::QLegendData()', which is
    called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qlegenddata.html#QLegendData
    """
    #  QLegendData::QLegendData()
    self._noteCreation(QLegendData, lambda: Rituals.callFrom(
        'QtGraphs', 'ritual_ZN11QLegendDataC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QLegendData) -> None:
    """
    Calls Qt's 'QLegendData::QLegendData(const QLegendData &other)' at once,
    as C++ does: Qt reads what it is handed as it is now.

    Qt's own words: https://doc.qt.io/qt-6/qlegenddata.html#QLegendData

    Parameters
    ----------

    other : QLegendData
      Passed on as a value: Qt reads the C++ QLegendData, which stays
      Python's own.
    """
    #  QLegendData::QLegendData(const QLegendData &other)
    self._noteCreation(QLegendData, lambda: Rituals.callFrom(
        'QtGraphs', 'ritual_ZN11QLegendDataC1ERKS_', self._valueOf(other),
    ))
    self._getUglySide()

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


#  Qt's 'QList<QLegendData>': the list of QLegendData, which
#  'QList[QLegendData]' gives. It is made here, so that there is one as soon
#  as there can be a QLegendData.
QList.createSpecialization(
    QLegendData, 'value',
    make='ritual_list_make_QLegendData',
    add='ritual_list_add_QLegendData',
    size='ritual_list_size_QLegendData',
    at='ritual_list_at_QLegendData',
    drop='ritual_list_drop_QLegendData',
)
