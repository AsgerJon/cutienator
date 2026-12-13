"""
QIODeviceBase binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCore/qiodevicebase.h, Qt 6.12.0. Changes made here are lost.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload

from ..cute import CuteMixin, CuteFlags, MetaCute
from ..occult import Rituals


class QIODeviceBase(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QIODeviceBase: a plain Python object standing in
  front of one C++ QIODeviceBase.

  C++ hands a QIODeviceBase around as a copy, so every C++ QIODeviceBase
  behind a cute one is Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's QIODeviceBase yet. It can be made from Python, in 2
  ways; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QIODeviceBase::~QIODeviceBase()': the destructor: Python removes
    its C++ QIODeviceBase by it, and has no other use for it.

  What to expect
  --------------

  - The C++ QIODeviceBase is created by 'QIODeviceBase(...)' at once where it
    is handed a cute object, a list, a map or memory, which Qt reads as it is
    then, as C++ does; else at the first use.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QIODeviceBase back gives a copy the ritual made for
    Python, in a new cute QIODeviceBase.
  """

  #  The enums Qt writes inside QIODeviceBase, each a class in here as in
  #  C++, and the names Qt has for the combinations of its flags enums.

  class OpenModeFlag(CuteFlags):
    """
    The flags enum 'QIODeviceBase::OpenModeFlag' of Qt, with the 10 names Qt
    gives in it. Qt names the type of its combinations
    'QIODeviceBase::OpenMode'.
    """

    NotOpen = 0x0
    ReadOnly = 0x1
    WriteOnly = 0x2
    ReadWrite = 0x3
    Append = 0x4
    Truncate = 0x8
    Text = 0x10
    Unbuffered = 0x20
    NewOnly = 0x40
    ExistingOnly = 0x80

  OpenMode = OpenModeFlag

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QIODeviceBase'

  #  Qt's '~QIODeviceBase()'. Naming it makes this a value class: Python owns
  #  every C++ QIODeviceBase behind a cute one, and removes it by this
  #  ritual.
  __delete_ritual__ = 'ritual_ZN13QIODeviceBaseD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QIODeviceBase:
    """
    Gives a new QIODeviceBase made by Qt's copy constructor: a C++
    QIODeviceBase of its own, which Python owns, holding what this one holds.
    """
    return QIODeviceBase(self)

  def __deepcopy__(self, memo: dict) -> QIODeviceBase:
    """As '__copy__': C++ copies a QIODeviceBase whole."""
    return QIODeviceBase(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'QIODeviceBase::QIODeviceBase()', which is
    called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qiodevicebase.html#QIODeviceBase
    """
    #  QIODeviceBase::QIODeviceBase()
    self._noteCreation(QIODeviceBase, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN13QIODeviceBaseC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QIODeviceBase) -> None:
    """
    Calls Qt's 'QIODeviceBase::QIODeviceBase(const QIODeviceBase &other)' at
    once, as C++ does: Qt reads what it is handed as it is now.

    Qt's own words: https://doc.qt.io/qt-6/qiodevicebase.html#QIODeviceBase

    Parameters
    ----------

    other : QIODeviceBase
      Passed on as a value: Qt reads the C++ QIODeviceBase, which stays
      Python's own.
    """
    #  QIODeviceBase::QIODeviceBase(const QIODeviceBase &other)
    self._noteCreation(QIODeviceBase, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN13QIODeviceBaseC1ERKS_',
        self._valueOf(other, 'QIODeviceBase'),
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
