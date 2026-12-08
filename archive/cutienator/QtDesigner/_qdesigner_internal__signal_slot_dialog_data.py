"""
qdesigner_internal::SignalSlotDialogData binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtDesigner/6.12.0/QtDesigner/private/signalslotdialog_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means qdesigner_internal::SignalSlotDialogData to be private: it
#  declares the class in a header it calls private. cutienator does not care.
#  Qt hands objects of the class out all the same, and a class we are handed
#  is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals
from ..QtCore import QStringList


class SignalSlotDialogData(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's qdesigner_internal::SignalSlotDialogData: a plain
  Python object standing in front of one C++
  qdesigner_internal::SignalSlotDialogData.

  C++ hands a qdesigner_internal::SignalSlotDialogData around as a copy, so
  every C++ qdesigner_internal::SignalSlotDialogData behind a cute one is
  Python's own: it is removed, by the ritual named in '__delete_ritual__',
  when the cute object goes.

  What exists
  -----------

  Every function of Qt's qdesigner_internal::SignalSlotDialogData that has a
  ritual and that Python can call so far, 1 name in all: 'clear'. It can be
  made from Python, in 2 ways; see '__init__'. The data members of Qt's
  qdesigner_internal::SignalSlotDialogData that Python can read are
  attributes, 2 in all: 'm_existingMethods', 'm_fakeMethods'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'qdesigner_internal::SignalSlotDialogData::~SignalSlotDialogData()':
    the destructor: Python removes its C++
    qdesigner_internal::SignalSlotDialogData by it, and has no other use for
    it.

  What to expect
  --------------

  - The C++ qdesigner_internal::SignalSlotDialogData is created at the first
    use, not by 'qdesigner_internal::SignalSlotDialogData(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a qdesigner_internal::SignalSlotDialogData back gives a
    copy the ritual made for Python, in a new cute
    qdesigner_internal::SignalSlotDialogData.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'qdesigner_internal::SignalSlotDialogData'

  #  Qt's '~qdesigner_internal::SignalSlotDialogData()'. Naming it makes this
  #  a value class: Python owns every C++
  #  qdesigner_internal::SignalSlotDialogData behind a cute one, and removes
  #  it by this ritual.
  __delete_ritual__ = (
      'ritual_ZN18qdesigner_internal20SignalSlotDialogDataD1Ev')

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's qdesigner_internal::SignalSlotDialogData, each
  #  read and written by rituals of its own. A member that is a value of a
  #  class is read in place: what reading it gives stands for the member
  #  itself, so a change made through it changes this object, as in C++. One
  #  that cannot be changed has no function writing it, and writing it is
  #  refused.
  m_existingMethods = Field()
  m_fakeMethods = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_existingMethods.GET
  def _getM_existingMethods(self) -> QStringList:
    """
    Reads Qt's data member 'QStringList
    qdesigner_internal::SignalSlotDialogData::m_existingMethods' in place:
    what it gives stands for the member itself, and a change made through it
    changes this qdesigner_internal::SignalSlotDialogData. It keeps this
    object alive while it is held.
    """
    #  reads the data member QStringList
    #      qdesigner_internal::SignalSlotDialogData::m_existingMethods
    address = self.uglySide.call(
        'ritual_get_18qdesigner_internal20SignalSlotDialogData17m_existingM'
        'ethods',
    )
    return QStringList._cuteInside(address, self)

  @m_fakeMethods.GET
  def _getM_fakeMethods(self) -> QStringList:
    """
    Reads Qt's data member 'QStringList
    qdesigner_internal::SignalSlotDialogData::m_fakeMethods' in place: what
    it gives stands for the member itself, and a change made through it
    changes this qdesigner_internal::SignalSlotDialogData. It keeps this
    object alive while it is held.
    """
    #  reads the data member QStringList
    #      qdesigner_internal::SignalSlotDialogData::m_fakeMethods
    address = self.uglySide.call(
        'ritual_get_18qdesigner_internal20SignalSlotDialogData13m_fakeMetho'
        'ds',
    )
    return QStringList._cuteInside(address, self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_existingMethods.SET
  def _setM_existingMethods(self, value: QStringList) -> None:
    """
    Writes Qt's data member 'QStringList
    qdesigner_internal::SignalSlotDialogData::m_existingMethods'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QStringList(value)
    if not isinstance(value, QStringList):
      raise TypeException('m_existingMethods', value, QStringList)
    #  writes the data member QStringList
    #      qdesigner_internal::SignalSlotDialogData::m_existingMethods
    self.uglySide.call(
        'ritual_set_18qdesigner_internal20SignalSlotDialogData17m_existingM'
        'ethods',
        self._valueOf(value),
    )

  @m_fakeMethods.SET
  def _setM_fakeMethods(self, value: QStringList) -> None:
    """
    Writes Qt's data member 'QStringList
    qdesigner_internal::SignalSlotDialogData::m_fakeMethods'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QStringList(value)
    if not isinstance(value, QStringList):
      raise TypeException('m_fakeMethods', value, QStringList)
    #  writes the data member QStringList
    #      qdesigner_internal::SignalSlotDialogData::m_fakeMethods
    self.uglySide.call(
        'ritual_set_18qdesigner_internal20SignalSlotDialogData13m_fakeMetho'
        'ds',
        self._valueOf(value),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> SignalSlotDialogData:
    """
    Gives a new qdesigner_internal::SignalSlotDialogData made by Qt's copy
    constructor: a C++ qdesigner_internal::SignalSlotDialogData of its own,
    which Python owns, holding what this one holds.
    """
    return SignalSlotDialogData(self)

  def __deepcopy__(self, memo: dict) -> SignalSlotDialogData:
    """As '__copy__': C++ copies a qdesigner_internal::SignalSlotDialogData whole."""
    return SignalSlotDialogData(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'qdesigner_internal::SignalSlotDialogData::SignalSlotDialogData()', which
    is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesigner_internal-signalslotdialogdata.html
    """
    #  qdesigner_internal::SignalSlotDialogData::SignalSlotDialogData()
    self._noteCreation(SignalSlotDialogData, lambda: Rituals.callFrom(
        'QtDesigner',
        'ritual_ZN18qdesigner_internal20SignalSlotDialogDataC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: SignalSlotDialogData) -> None:
    """
    Notes what was given, for Qt's
    'qdesigner_internal::SignalSlotDialogData::SignalSlotDialogData(const
    qdesigner_internal::SignalSlotDialogData &other)', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesigner_internal-signalslotdialogdata.html

    Parameters
    ----------

    other : SignalSlotDialogData
      Passed on as a value: Qt reads the C++
      qdesigner_internal::SignalSlotDialogData, which stays Python's own.
    """
    #  qdesigner_internal::SignalSlotDialogData::SignalSlotDialogData(const
    #      qdesigner_internal::SignalSlotDialogData &other)
    self._noteCreation(SignalSlotDialogData, lambda: Rituals.callFrom(
        'QtDesigner',
        'ritual_ZN18qdesigner_internal20SignalSlotDialogDataC1ERKS0_',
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

  def clear(self) -> None:
    """
    Calls Qt's 'void qdesigner_internal::SignalSlotDialogData::clear()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesigner_internal-signalslotdialogdata.html#clear
    """
    #  void qdesigner_internal::SignalSlotDialogData::clear()
    self.uglySide.call(
        'ritual_ZN18qdesigner_internal20SignalSlotDialogData5clearEv',
    )
