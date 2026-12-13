"""
QScopedPointerPodDeleter binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCore/qscopedpointer.h, Qt 6.12.0. Changes made here are lost.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals


class QScopedPointerPodDeleter(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QScopedPointerPodDeleter: a plain Python object
  standing in front of one C++ QScopedPointerPodDeleter.

  C++ hands a QScopedPointerPodDeleter around as a copy, so every C++
  QScopedPointerPodDeleter behind a cute one is Python's own: it is removed,
  by the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QScopedPointerPodDeleter that has a ritual and that
  Python can call so far, 2 names in all: 'cleanup', '__call__'. It can be
  made from Python, in 2 ways; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QScopedPointerPodDeleter::~QScopedPointerPodDeleter()': the
    destructor: Python removes its C++ QScopedPointerPodDeleter by it, and
    has no other use for it.

  What to expect
  --------------

  - The C++ QScopedPointerPodDeleter is created by
    'QScopedPointerPodDeleter(...)' at once where it is handed a cute object,
    a list, a map or memory, which Qt reads as it is then, as C++ does; else
    at the first use.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QScopedPointerPodDeleter back gives a copy the ritual
    made for Python, in a new cute QScopedPointerPodDeleter.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(object)
  def cleanup(pointer: object) -> None:
    """
    Calls Qt's 'void QScopedPointerPodDeleter::cleanup(void *pointer)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qscopedpointerpoddeleter.html#cleanup

    Parameters
    ----------

    pointer : object
      Memory Qt writes: a writable object with the buffer protocol, as a
      bytearray, a writable memoryview or an array.array, as large as Qt
      needs: Python cannot know how much Qt writes there. Qt is handed where
      it begins. An int is taken as an address and passed on as it is, and
      None as no address.
    """
    #  void QScopedPointerPodDeleter::cleanup(void *pointer)
    pointer = CuteMixin._memoryOf(pointer, None, True)
    Rituals.callFrom(
        'QtCore', 'ritual_ZN24QScopedPointerPodDeleter7cleanupEPv',
        pointer[0],
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QScopedPointerPodDeleter'

  #  Qt's '~QScopedPointerPodDeleter()'. Naming it makes this a value class:
  #  Python owns every C++ QScopedPointerPodDeleter behind a cute one, and
  #  removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN24QScopedPointerPodDeleterD1Ev'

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

  def __copy__(self) -> QScopedPointerPodDeleter:
    """
    Gives a new QScopedPointerPodDeleter made by Qt's copy constructor: a C++
    QScopedPointerPodDeleter of its own, which Python owns, holding what this
    one holds.
    """
    return QScopedPointerPodDeleter(self)

  def __deepcopy__(self, memo: dict) -> QScopedPointerPodDeleter:
    """As '__copy__': C++ copies a QScopedPointerPodDeleter whole."""
    return QScopedPointerPodDeleter(self)

  @overload(object)
  def __call__(self, pointer: object) -> None:
    """
    Calls Qt's 'void QScopedPointerPodDeleter::operator()(void *pointer)
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qscopedpointerpoddeleter.html#operator()

    Parameters
    ----------

    pointer : object
      Memory Qt writes: a writable object with the buffer protocol, as a
      bytearray, a writable memoryview or an array.array, as large as Qt
      needs: Python cannot know how much Qt writes there. Qt is handed where
      it begins. An int is taken as an address and passed on as it is, and
      None as no address.
    """
    #  void QScopedPointerPodDeleter::operator()(void *pointer) const
    pointer = self._memoryOf(pointer, None, True)
    self.uglySide.call(
        'ritual_ZNK24QScopedPointerPodDeleterclEPv', pointer[0],
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QScopedPointerPodDeleter::QScopedPointerPodDeleter()', which is called
    at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qscopedpointerpoddeleter.html
    """
    #  QScopedPointerPodDeleter::QScopedPointerPodDeleter()
    self._noteCreation(QScopedPointerPodDeleter, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN24QScopedPointerPodDeleterC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QScopedPointerPodDeleter) -> None:
    """
    Calls Qt's 'QScopedPointerPodDeleter::QScopedPointerPodDeleter(const
    QScopedPointerPodDeleter &other)' at once, as C++ does: Qt reads what it
    is handed as it is now.

    Qt's own words:
    https://doc.qt.io/qt-6/qscopedpointerpoddeleter.html

    Parameters
    ----------

    other : QScopedPointerPodDeleter
      Passed on as a value: Qt reads the C++ QScopedPointerPodDeleter, which
      stays Python's own.
    """
    #  QScopedPointerPodDeleter::QScopedPointerPodDeleter(const
    #      QScopedPointerPodDeleter &other)
    self._noteCreation(QScopedPointerPodDeleter, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN24QScopedPointerPodDeleterC1ERKS_',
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
