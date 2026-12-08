"""
Qt3DInput::QInputSettingsData binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  Qt3DInput/6.12.0/Qt3DInput/private/qinputsettings_p.h, Qt 6.12.0. Changes
#  made here are lost.
#
#  Qt means Qt3DInput::QInputSettingsData to be private: it declares the
#  class in a header it calls private. cutienator does not care. Qt hands
#  objects of the class out all the same, and a class we are handed is a
#  class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional


class QInputSettingsData(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's Qt3DInput::QInputSettingsData: a plain Python object
  standing in front of one C++ Qt3DInput::QInputSettingsData.

  C++ hands a Qt3DInput::QInputSettingsData around as a copy, so every C++
  Qt3DInput::QInputSettingsData behind a cute one is Python's own: it is
  removed, by the ritual named in '__delete_ritual__', when the cute object
  goes.

  What exists
  -----------

  No function of Qt's Qt3DInput::QInputSettingsData yet. It can be made from
  Python, in 2 ways; see '__init__'. The data members of Qt's
  Qt3DInput::QInputSettingsData that Python can read are attributes, 1 in
  all: 'eventSource'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'Qt3DInput::QInputSettingsData::~QInputSettingsData()': the
    destructor: Python removes its C++ Qt3DInput::QInputSettingsData by it,
    and has no other use for it.
  - Qt's 'writes the data member QPointer<QObject>
    Qt3DInput::QInputSettingsData::eventSource': a data member of a type
    Python has no way to hand over yet.

  What to expect
  --------------

  - The C++ Qt3DInput::QInputSettingsData is created at the first use, not by
    'Qt3DInput::QInputSettingsData(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a Qt3DInput::QInputSettingsData back gives a copy the
    ritual made for Python, in a new cute Qt3DInput::QInputSettingsData.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'Qt3DInput::QInputSettingsData'

  #  Qt's '~Qt3DInput::QInputSettingsData()'. Naming it makes this a value
  #  class: Python owns every C++ Qt3DInput::QInputSettingsData behind a cute
  #  one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN9Qt3DInput18QInputSettingsDataD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's Qt3DInput::QInputSettingsData, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  eventSource = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @eventSource.GET
  def _getEventSource(self) -> Optional[QObject]:
    """
    Reads Qt's data member 'QPointer<QObject>
    Qt3DInput::QInputSettingsData::eventSource'.
    """
    #  reads the data member QPointer<QObject>
    #      Qt3DInput::QInputSettingsData::eventSource
    address = self.uglySide.call(
        'ritual_get_9Qt3DInput18QInputSettingsData11eventSource',
    )
    from ..QtCore import QObject
    return QObject._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QInputSettingsData:
    """
    Gives a new Qt3DInput::QInputSettingsData made by Qt's copy constructor:
    a C++ Qt3DInput::QInputSettingsData of its own, which Python owns,
    holding what this one holds.
    """
    return QInputSettingsData(self)

  def __deepcopy__(self, memo: dict) -> QInputSettingsData:
    """As '__copy__': C++ copies a Qt3DInput::QInputSettingsData whole."""
    return QInputSettingsData(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'Qt3DInput::QInputSettingsData::QInputSettingsData()', which is called at
    the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dinput-qinputsettingsdata.html
    """
    #  Qt3DInput::QInputSettingsData::QInputSettingsData()
    self._noteCreation(QInputSettingsData, lambda: Rituals.callFrom(
        'Qt3DInput', 'ritual_ZN9Qt3DInput18QInputSettingsDataC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QInputSettingsData) -> None:
    """
    Notes what was given, for Qt's
    'Qt3DInput::QInputSettingsData::QInputSettingsData(const
    Qt3DInput::QInputSettingsData &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dinput-qinputsettingsdata.html

    Parameters
    ----------

    other : QInputSettingsData
      Passed on as a value: Qt reads the C++ Qt3DInput::QInputSettingsData,
      which stays Python's own.
    """
    #  Qt3DInput::QInputSettingsData::QInputSettingsData(const
    #      Qt3DInput::QInputSettingsData &other)
    self._noteCreation(QInputSettingsData, lambda: Rituals.callFrom(
        'Qt3DInput', 'ritual_ZN9Qt3DInput18QInputSettingsDataC1ERKS0_',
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
