"""
QCameraPermission binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCore/qpermissions.h, Qt 6.12.0. Changes made here are lost.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals


class QCameraPermission(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QCameraPermission: a plain Python object standing in
  front of one C++ QCameraPermission.

  C++ hands a QCameraPermission around as a copy, so every C++
  QCameraPermission behind a cute one is Python's own: it is removed, by the
  ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QCameraPermission that has a ritual and that Python
  can call so far, 1 name in all: 'swap'. It can be made from Python, in 2
  ways; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QCameraPermission::QCameraPermission(QCameraPermission &&other)':
    takes a type Python has no way to hand over yet.
  - Qt's 'QCameraPermission::~QCameraPermission()': the destructor: Python
    removes its C++ QCameraPermission by it, and has no other use for it.
  - Qt's 'QCameraPermission &QCameraPermission::operator=(const
    QCameraPermission &other)': assignment: Python binds a name and has no
    operator for it.
  - Qt's 'QCameraPermission &QCameraPermission::operator=(QCameraPermission
    &&other)': assignment: Python binds a name and has no operator for it.

  What to expect
  --------------

  - The C++ QCameraPermission is created by 'QCameraPermission(...)' at once
    where it is handed a cute object, a list, a map or memory, which Qt reads
    as it is then, as C++ does; else at the first use.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QCameraPermission back gives a copy the ritual made
    for Python, in a new cute QCameraPermission.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QCameraPermission'

  #  Qt's '~QCameraPermission()'. Naming it makes this a value class: Python
  #  owns every C++ QCameraPermission behind a cute one, and removes it by
  #  this ritual.
  __delete_ritual__ = 'ritual_ZN17QCameraPermissionD1Ev'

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

  def __copy__(self) -> QCameraPermission:
    """
    Gives a new QCameraPermission made by Qt's copy constructor: a C++
    QCameraPermission of its own, which Python owns, holding what this one
    holds.
    """
    return QCameraPermission(self)

  def __deepcopy__(self, memo: dict) -> QCameraPermission:
    """As '__copy__': C++ copies a QCameraPermission whole."""
    return QCameraPermission(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'QCameraPermission::QCameraPermission()',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qcamerapermission.html#QCameraPermission
    """
    #  QCameraPermission::QCameraPermission()
    self._noteCreation(QCameraPermission, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN17QCameraPermissionC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QCameraPermission) -> None:
    """
    Calls Qt's 'QCameraPermission::QCameraPermission(const QCameraPermission
    &other)' at once, as C++ does: Qt reads what it is handed as it is now.

    Qt's own words:
    https://doc.qt.io/qt-6/qcamerapermission.html#QCameraPermission

    Parameters
    ----------

    other : QCameraPermission
      Passed on as a value: Qt reads the C++ QCameraPermission, which stays
      Python's own.
    """
    #  QCameraPermission::QCameraPermission(const QCameraPermission &other)
    self._noteCreation(QCameraPermission, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN17QCameraPermissionC1ERKS_',
        self._valueOf(other),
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

  @overload(THIS)
  def swap(self, other: QCameraPermission) -> None:
    """
    Calls Qt's 'void QCameraPermission::swap(QCameraPermission &other)'.

    Qt's own words: https://doc.qt.io/qt-6/qcamerapermission.html#swap

    Parameters
    ----------

    other : QCameraPermission
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.
    """
    #  void QCameraPermission::swap(QCameraPermission &other)
    self.uglySide.call(
        'ritual_ZN17QCameraPermission4swapERS_', self._addressOf(other),
    )
