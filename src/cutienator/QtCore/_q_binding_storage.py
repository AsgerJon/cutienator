"""
QBindingStorage binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCore/qbindingstorage.h, Qt 6.12.0. Changes made here are lost.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals


class QBindingStorage(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QBindingStorage: a plain Python object standing in
  front of one C++ QBindingStorage.

  C++ hands a QBindingStorage around as a copy, so every C++ QBindingStorage
  behind a cute one is Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QBindingStorage that has a ritual and that Python
  can call so far, 2 names in all: 'isEmpty', 'isValid'. It can be made from
  Python, in 2 ways; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QBindingStorage::~QBindingStorage()': the destructor: Python
    removes its C++ QBindingStorage by it, and has no other use for it.

  What has no ritual
  ------------------

  9 of the 14 functions Qt declares: 9 not a gap.

  What to expect
  --------------

  - The C++ QBindingStorage is created by 'QBindingStorage(...)' at once
    where it is handed a cute object, a list, a map or memory, which Qt reads
    as it is then, as C++ does; else at the first use.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QBindingStorage back gives a copy the ritual made for
    Python, in a new cute QBindingStorage.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QBindingStorage'

  #  Qt's '~QBindingStorage()'. Naming it makes this a value class: Python
  #  owns every C++ QBindingStorage behind a cute one, and removes it by this
  #  ritual.
  __delete_ritual__ = 'ritual_ZN15QBindingStorageD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def isValid(self) -> bool:
    """
    Calls Qt's 'bool QBindingStorage::isValid() const'.

    Qt's own words: https://doc.qt.io/qt-6/qbindingstorage.html#isValid
    """
    #  bool QBindingStorage::isValid() const
    return self.uglySide.call('ritual_ZNK15QBindingStorage7isValidEv')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QBindingStorage:
    """
    Gives a new QBindingStorage made by Qt's copy constructor: a C++
    QBindingStorage of its own, which Python owns, holding what this one
    holds.
    """
    return QBindingStorage(self)

  def __deepcopy__(self, memo: dict) -> QBindingStorage:
    """As '__copy__': C++ copies a QBindingStorage whole."""
    return QBindingStorage(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'QBindingStorage::QBindingStorage()',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qbindingstorage.html#QBindingStorage
    """
    #  QBindingStorage::QBindingStorage()
    self._noteCreation(QBindingStorage, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN15QBindingStorageC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QBindingStorage) -> None:
    """
    Calls Qt's 'QBindingStorage::QBindingStorage(const QBindingStorage
    &other)' at once, as C++ does: Qt reads what it is handed as it is now.

    Qt's own words:
    https://doc.qt.io/qt-6/qbindingstorage.html#QBindingStorage

    Parameters
    ----------

    other : QBindingStorage
      Passed on as a value: Qt reads the C++ QBindingStorage, which stays
      Python's own.
    """
    #  QBindingStorage::QBindingStorage(const QBindingStorage &other)
    self._noteCreation(QBindingStorage, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN15QBindingStorageC1ERKS_', self._valueOf(other),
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

  def isEmpty(self) -> bool:
    """
    Calls Qt's 'bool QBindingStorage::isEmpty()'.

    Qt's own words: https://doc.qt.io/qt-6/qbindingstorage.html#isEmpty
    """
    #  bool QBindingStorage::isEmpty()
    return self.uglySide.call('ritual_ZN15QBindingStorage7isEmptyEv')
