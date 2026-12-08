"""
Qt3DInput::Input::AxisIdFilter binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  Qt3DInput/6.12.0/Qt3DInput/private/qabstractphysicaldevicebackendnode_p_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means Qt3DInput::Input::AxisIdFilter to be private: it declares the
#  class in a header it calls private. cutienator does not care. Qt hands
#  objects of the class out all the same, and a class we are handed is a
#  class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals
from ..QtCore import QList


class AxisIdFilter(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's Qt3DInput::Input::AxisIdFilter: a plain Python object
  standing in front of one C++ Qt3DInput::Input::AxisIdFilter.

  C++ hands a Qt3DInput::Input::AxisIdFilter around as a copy, so every C++
  Qt3DInput::Input::AxisIdFilter behind a cute one is Python's own: it is
  removed, by the ritual named in '__delete_ritual__', when the cute object
  goes.

  What exists
  -----------

  No function of Qt's Qt3DInput::Input::AxisIdFilter yet. It can be made from
  Python, in 2 ways; see '__init__'. The data members of Qt's
  Qt3DInput::Input::AxisIdFilter that Python can read are attributes, 2 in
  all: 'm_axisIdentifier', 'm_filter'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'Qt3DInput::Input::AxisIdFilter::~AxisIdFilter()': the destructor:
    Python removes its C++ Qt3DInput::Input::AxisIdFilter by it, and has no
    other use for it.

  What to expect
  --------------

  - The C++ Qt3DInput::Input::AxisIdFilter is created at the first use, not
    by 'Qt3DInput::Input::AxisIdFilter(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a Qt3DInput::Input::AxisIdFilter back gives a copy the
    ritual made for Python, in a new cute Qt3DInput::Input::AxisIdFilter.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'Qt3DInput::Input::AxisIdFilter'

  #  Qt's '~Qt3DInput::Input::AxisIdFilter()'. Naming it makes this a value
  #  class: Python owns every C++ Qt3DInput::Input::AxisIdFilter behind a
  #  cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN9Qt3DInput5Input12AxisIdFilterD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's Qt3DInput::Input::AxisIdFilter, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  m_axisIdentifier = Field()
  m_filter = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_axisIdentifier.GET
  def _getM_axisIdentifier(self) -> int:
    """
    Reads Qt's data member 'int
    Qt3DInput::Input::AxisIdFilter::m_axisIdentifier'.
    """
    #  reads the data member int
    #      Qt3DInput::Input::AxisIdFilter::m_axisIdentifier
    return self.uglySide.call(
        'ritual_get_9Qt3DInput5Input12AxisIdFilter16m_axisIdentifier',
    )

  @m_filter.GET
  def _getM_filter(self) -> Qt3DInput.Input.MovingAverage:
    """
    Reads Qt's data member 'Qt3DInput::Input::MovingAverage
    Qt3DInput::Input::AxisIdFilter::m_filter' in place: what it gives stands
    for the member itself, and a change made through it changes this
    Qt3DInput::Input::AxisIdFilter. It keeps this object alive while it is
    held.
    """
    #  reads the data member MovingAverage
    #      Qt3DInput::Input::AxisIdFilter::m_filter
    address = self.uglySide.call(
        'ritual_get_9Qt3DInput5Input12AxisIdFilter8m_filter',
    )
    return Qt3DInput.Input.MovingAverage._cuteInside(address, self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_axisIdentifier.SET
  def _setM_axisIdentifier(self, value: int) -> None:
    """
    Writes Qt's data member 'int
    Qt3DInput::Input::AxisIdFilter::m_axisIdentifier'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_axisIdentifier', value, int)
    #  writes the data member int
    #      Qt3DInput::Input::AxisIdFilter::m_axisIdentifier
    self.uglySide.call(
        'ritual_set_9Qt3DInput5Input12AxisIdFilter16m_axisIdentifier', value,
    )

  @m_filter.SET
  def _setM_filter(self, value: Qt3DInput.Input.MovingAverage) -> None:
    """
    Writes Qt's data member 'Qt3DInput::Input::MovingAverage
    Qt3DInput::Input::AxisIdFilter::m_filter'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, Qt3DInput.Input.MovingAverage):
      raise TypeException('m_filter', value, Qt3DInput.Input.MovingAverage)
    #  writes the data member MovingAverage
    #      Qt3DInput::Input::AxisIdFilter::m_filter
    self.uglySide.call(
        'ritual_set_9Qt3DInput5Input12AxisIdFilter8m_filter',
        self._valueOf(value),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> AxisIdFilter:
    """
    Gives a new Qt3DInput::Input::AxisIdFilter made by Qt's copy constructor:
    a C++ Qt3DInput::Input::AxisIdFilter of its own, which Python owns,
    holding what this one holds.
    """
    return AxisIdFilter(self)

  def __deepcopy__(self, memo: dict) -> AxisIdFilter:
    """As '__copy__': C++ copies a Qt3DInput::Input::AxisIdFilter whole."""
    return AxisIdFilter(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'Qt3DInput::Input::AxisIdFilter::AxisIdFilter()', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dinput-input-axisidfilter.html#AxisIdFilter
    """
    #  Qt3DInput::Input::AxisIdFilter::AxisIdFilter()
    self._noteCreation(AxisIdFilter, lambda: Rituals.callFrom(
        'Qt3DInput', 'ritual_ZN9Qt3DInput5Input12AxisIdFilterC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: AxisIdFilter) -> None:
    """
    Notes what was given, for Qt's
    'Qt3DInput::Input::AxisIdFilter::AxisIdFilter(const
    Qt3DInput::Input::AxisIdFilter &other)', which is called at the first
    use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dinput-input-axisidfilter.html#AxisIdFilter

    Parameters
    ----------

    other : AxisIdFilter
      Passed on as a value: Qt reads the C++ Qt3DInput::Input::AxisIdFilter,
      which stays Python's own.
    """
    #  Qt3DInput::Input::AxisIdFilter::AxisIdFilter(const
    #      Qt3DInput::Input::AxisIdFilter &other)
    self._noteCreation(AxisIdFilter, lambda: Rituals.callFrom(
        'Qt3DInput', 'ritual_ZN9Qt3DInput5Input12AxisIdFilterC1ERKS1_',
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


#  Qt's 'QList<Qt3DInput::Input::AxisIdFilter>': the list of
#  Qt3DInput::Input::AxisIdFilter, which 'QList[AxisIdFilter]' gives. It is
#  made here, so that there is one as soon as there can be a
#  Qt3DInput::Input::AxisIdFilter.
QList.createSpecialization(
    AxisIdFilter, 'value',
    make='ritual_list_make_Qt3DInput__Input__AxisIdFilter',
    add='ritual_list_add_Qt3DInput__Input__AxisIdFilter',
    size='ritual_list_size_Qt3DInput__Input__AxisIdFilter',
    at='ritual_list_at_Qt3DInput__Input__AxisIdFilter',
    drop='ritual_list_drop_Qt3DInput__Input__AxisIdFilter',
)
