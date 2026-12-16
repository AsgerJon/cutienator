"""
QtTaskTree::QProcessTaskDeleter binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtTaskTree/qprocesstask.h, Qt 6.12.0. Changes made here are lost, save
#  '__call__', written by hand on 2026-12-16 and kept by hand; see
#  bin/dev_tooling/by_hand.txt.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QProcess
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QProcess = WAIT['QProcess']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QProcessTaskDeleter(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QtTaskTree::QProcessTaskDeleter: a plain Python
  object standing in front of one C++ QtTaskTree::QProcessTaskDeleter.

  C++ hands a QtTaskTree::QProcessTaskDeleter around as a copy, so every C++
  QtTaskTree::QProcessTaskDeleter behind a cute one is Python's own: it is
  removed, by the ritual named in '__delete_ritual__', when the cute object
  goes.

  What exists
  -----------

  Every function of Qt's QtTaskTree::QProcessTaskDeleter that has a ritual
  and that Python can call so far, 2 names in all: 'syncAll', '__call__'. It
  can be made from Python, in 2 ways; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QtTaskTree::QProcessTaskDeleter::~QProcessTaskDeleter()': the
    destructor: Python removes its C++ QtTaskTree::QProcessTaskDeleter by it,
    and has no other use for it.

  What to expect
  --------------

  - The C++ QtTaskTree::QProcessTaskDeleter is created by
    'QtTaskTree::QProcessTaskDeleter(...)' at once where it is handed a cute
    object, a list, a map or memory, which Qt reads as it is then, as C++
    does; else at the first use.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QtTaskTree::QProcessTaskDeleter back gives a copy the
    ritual made for Python, in a new cute QtTaskTree::QProcessTaskDeleter.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  def syncAll() -> None:
    """
    Calls Qt's 'void QtTaskTree::QProcessTaskDeleter::syncAll()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qttasktree-qprocesstaskdeleter.html#syncAll
    """
    #  void QtTaskTree::QProcessTaskDeleter::syncAll()
    Rituals.callFrom(
        'QtTaskTree', 'ritual_ZN10QtTaskTree19QProcessTaskDeleter7syncAllEv',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QtTaskTree::QProcessTaskDeleter'

  #  Qt's '~QtTaskTree::QProcessTaskDeleter()'. Naming it makes this a value
  #  class: Python owns every C++ QtTaskTree::QProcessTaskDeleter behind a
  #  cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN10QtTaskTree19QProcessTaskDeleterD1Ev'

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

  def __copy__(self) -> QProcessTaskDeleter:
    """
    Gives a new QtTaskTree::QProcessTaskDeleter made by Qt's copy
    constructor: a C++ QtTaskTree::QProcessTaskDeleter of its own, which
    Python owns, holding what this one holds.
    """
    return QProcessTaskDeleter(self)

  def __deepcopy__(self, memo: dict) -> QProcessTaskDeleter:
    """As '__copy__': C++ copies a QtTaskTree::QProcessTaskDeleter whole."""
    return QProcessTaskDeleter(self)

  @overload(QProcess)
  @overload(NoneType)
  def __call__(self, process: Optional[QProcess]) -> None:
    """
    Calls Qt's 'void QtTaskTree::QProcessTaskDeleter::operator()(QProcess
    *process) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qttasktree-qprocesstaskdeleter.html#operator()

    Parameters
    ----------

    process : Optional[QProcess]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QtTaskTree::QProcessTaskDeleter::operator()(QProcess *process)
    #      const
    self.uglySide.call(
        'ritual_ZNK10QtTaskTree19QProcessTaskDeleterclEP8QProcess',
        self._giveAddress(process),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QtTaskTree::QProcessTaskDeleter::QProcessTaskDeleter()', which is called
    at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qttasktree-qprocesstaskdeleter.html
    """
    #  QtTaskTree::QProcessTaskDeleter::QProcessTaskDeleter()
    self._noteCreation(QProcessTaskDeleter, lambda: Rituals.callFrom(
        'QtTaskTree', 'ritual_ZN10QtTaskTree19QProcessTaskDeleterC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QProcessTaskDeleter) -> None:
    """
    Calls Qt's 'QtTaskTree::QProcessTaskDeleter::QProcessTaskDeleter(const
    QtTaskTree::QProcessTaskDeleter &other)' at once, as C++ does: Qt reads
    what it is handed as it is now.

    Qt's own words:
    https://doc.qt.io/qt-6/qttasktree-qprocesstaskdeleter.html

    Parameters
    ----------

    other : QProcessTaskDeleter
      Passed on as a value: Qt reads the C++ QtTaskTree::QProcessTaskDeleter,
      which stays Python's own.
    """
    #  QtTaskTree::QProcessTaskDeleter::QProcessTaskDeleter(const
    #      QtTaskTree::QProcessTaskDeleter &other)
    self._noteCreation(QProcessTaskDeleter, lambda: Rituals.callFrom(
        'QtTaskTree', 'ritual_ZN10QtTaskTree19QProcessTaskDeleterC1ERKS0_',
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
