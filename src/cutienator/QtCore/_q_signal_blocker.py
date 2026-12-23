"""
QSignalBlocker binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCore/qobject.h, Qt 6.12.0. Changes made here are lost, save '__init__',
#  written by hand on 2026-12-19, and '__enter__', '__exit__', written by
#  hand on 2026-12-22, and '__init__', written by hand on 2026-12-23, and
#  kept by hand; see bin/dev_tooling/by_hand.txt.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals, ViewUgly

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, Optional

  from . import QObject
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QObject = WAIT['QObject']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QSignalBlocker(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QSignalBlocker: a plain Python object standing in
  front of one C++ QSignalBlocker.

  Nothing of Qt takes a QSignalBlocker over once a program made it, so the
  C++ QSignalBlocker behind a cute one a program made is Python's own: it is
  removed, by the ritual named in '__delete_ritual__', when the cute object
  goes, and its destructor runs then, as it does in C++ at the end of a
  block. One handed to Qt by its address is Python's no more, and is never
  removed by Python.

  What exists
  -----------

  Every function of Qt's QSignalBlocker that has a ritual and that Python can
  call so far, 3 names in all: 'reblock', 'unblock', 'dismiss'. It can be
  made from Python, in 1 way; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QSignalBlocker::QSignalBlocker(QObject &o)': takes in Python what
    'QSignalBlocker::QSignalBlocker(QObject *o)' takes.
  - Qt's 'QSignalBlocker::~QSignalBlocker()': the destructor: Python removes
    its C++ QSignalBlocker by it, and has no other use for it.
  - Qt's 'QSignalBlocker::QSignalBlocker(QSignalBlocker &&other)': takes a
    type Python has no way to hand over yet.
  - Qt's 'QSignalBlocker &QSignalBlocker::operator=(QSignalBlocker &&other)':
    assignment: Python binds a name and has no operator for it.

  What has no ritual
  ------------------

  2 of the 10 functions Qt declares: 2 forbidden.

  What to expect
  --------------

  - The C++ QSignalBlocker is created by 'QSignalBlocker(...)' at once, as
    C++ creates it: Qt reads what it is handed as it is then.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python removes the C++ QSignalBlocker a program made when its cute object
    goes, unless Qt was handed its address. One Qt made and handed out is
    Qt's, and stays.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QSignalBlocker'

  #  Qt's '~QSignalBlocker()'. C++ cannot copy the class, and nothing of Qt
  #  takes one over, so Python owns the C++ QSignalBlocker behind a cute one
  #  a program made, and removes it by this ritual when the cute object goes.
  __delete_ritual__ = 'ritual_ZN14QSignalBlockerD1Ev'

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

  def __enter__(self) -> QSignalBlocker:
    """
    Begins a 'with' block: gives this object.
    It blocked the signals as it was made.

    Raises
    ------

    RuntimeError
      The block of this object ended before.
    """
    _ = self.uglySide.getAddress()
    return self

  def __exit__(self, *_: Any) -> None:
    """
    Ends the 'with' block: removes the C++ object now, whose destructor has
    the signals be as they were before, as the end of a block of C++ does. An
    exception of the block goes on.
    """
    self.uglySide.removeNow(
        "its 'with' block ended, and the signals are as they were")

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(QObject)
  @overload(NoneType)
  def __init__(self, o: Optional[QObject]) -> None:
    """
    Calls Qt's 'QSignalBlocker::QSignalBlocker(QObject *o)' at once, as C++
    does: Qt reads what it is handed as it is now.

    Qt's own words: https://doc.qt.io/qt-6/qsignalblocker.html#QSignalBlocker

    Parameters
    ----------

    o : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object. Qt goes on reading it, so the object made holds it for as long
      as it lives itself; the program may let go of it.
    """
    #  QSignalBlocker::QSignalBlocker(QObject *o)
    #  Rows may go in silence now: by hand on 2026-12-23 (the ledger's P248).
    ViewUgly.learnCounts()
    self._noteCreation(QSignalBlocker, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN14QSignalBlockerC1EP7QObject',
        self._madeOnAddress(o),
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

  def reblock(self) -> None:
    """
    Calls Qt's 'void QSignalBlocker::reblock()'.

    Qt's own words: https://doc.qt.io/qt-6/qsignalblocker.html#reblock
    """
    #  void QSignalBlocker::reblock()
    self.uglySide.call('ritual_ZN14QSignalBlocker7reblockEv')

  def unblock(self) -> None:
    """
    Calls Qt's 'void QSignalBlocker::unblock()'.

    Qt's own words: https://doc.qt.io/qt-6/qsignalblocker.html#unblock
    """
    #  void QSignalBlocker::unblock()
    self.uglySide.call('ritual_ZN14QSignalBlocker7unblockEv')

  def dismiss(self) -> None:
    """
    Calls Qt's 'void QSignalBlocker::dismiss()'.

    Qt's own words: https://doc.qt.io/qt-6/qsignalblocker.html#dismiss
    """
    #  void QSignalBlocker::dismiss()
    self.uglySide.call('ritual_ZN14QSignalBlocker7dismissEv')
