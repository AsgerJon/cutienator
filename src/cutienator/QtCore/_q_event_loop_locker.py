"""
QEventLoopLocker binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCore/qeventloop.h, Qt 6.12.0. Changes made here are lost, save
#  '__init__', written by hand on 2026-12-19, and '__init__', written by hand
#  on 2026-12-24, and kept by hand; see bin/dev_tooling/by_hand.txt.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from . import QEventLoop, QThread
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QEventLoop = WAIT['QEventLoop']
  QThread = WAIT['QThread']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QEventLoopLocker(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QEventLoopLocker: a plain Python object standing in
  front of one C++ QEventLoopLocker.

  Nothing of Qt takes a QEventLoopLocker over once a program made it, so the
  C++ QEventLoopLocker behind a cute one a program made is Python's own: it
  is removed, by the ritual named in '__delete_ritual__', when the cute
  object goes, and its destructor runs then, as it does in C++ at the end of
  a block. One handed to Qt by its address is Python's no more, and is never
  removed by Python.

  What exists
  -----------

  Every function of Qt's QEventLoopLocker that has a ritual and that Python
  can call so far, 1 name in all: 'swap'. It can be made from Python, in 3
  ways; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QEventLoopLocker::~QEventLoopLocker()': the destructor: Python
    removes its C++ QEventLoopLocker by it, and has no other use for it.
  - Qt's 'QEventLoopLocker::QEventLoopLocker(QEventLoopLocker &&other)':
    takes a type Python has no way to hand over yet.
  - Qt's 'QEventLoopLocker &QEventLoopLocker::operator=(QEventLoopLocker
    &&other)': assignment: Python binds a name and has no operator for it.

  What has no ritual
  ------------------

  6 of the 13 functions Qt declares: 4 not a gap; 2 forbidden.

  What to expect
  --------------

  - The C++ QEventLoopLocker is created by 'QEventLoopLocker(...)' at once
    where it is handed a cute object, a list, a map or memory, which Qt reads
    as it is then, as C++ does; else at the first use.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python removes the C++ QEventLoopLocker a program made when its cute
    object goes, unless Qt was handed its address. One Qt made and handed out
    is Qt's, and stays.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QEventLoopLocker'

  #  Qt's '~QEventLoopLocker()'. C++ cannot copy the class, and nothing of Qt
  #  takes one over, so Python owns the C++ QEventLoopLocker behind a cute
  #  one a program made, and removes it by this ritual when the cute object
  #  goes.
  __delete_ritual__ = 'ritual_ZN16QEventLoopLockerD1Ev'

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

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'QEventLoopLocker::QEventLoopLocker()',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qeventlooplocker.html#QEventLoopLocker
    """
    #  QEventLoopLocker::QEventLoopLocker()
    self._noteCreation(QEventLoopLocker, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN16QEventLoopLockerC1Ev',
    ))

  @overload(QEventLoop)
  @overload(NoneType)
  def __init__(self, loop: Optional[QEventLoop]) -> None:
    """
    Calls Qt's 'QEventLoopLocker::QEventLoopLocker(QEventLoop *loop)' at
    once, as C++ does: Qt reads what it is handed as it is now.

    Qt's own words:
    https://doc.qt.io/qt-6/qeventlooplocker.html#QEventLoopLocker

    Parameters
    ----------

    loop : Optional[QEventLoop]
      Passed on as the address of its C++ object. None is passed on as no
      object. Qt goes on reading it, so the object made holds it for as long
      as it lives itself; the program may let go of it.
    """
    #  QEventLoopLocker::QEventLoopLocker(QEventLoop *loop)
    self._noteCreation(QEventLoopLocker, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN16QEventLoopLockerC1EP10QEventLoop',
        self._madeOnAddress(loop),
    ))
    self._getUglySide()
    #  It tells the loop of its own end, and is not to where that has gone;
    #  by hand on 2026-12-24 (the ledger's P272).
    if loop is not None:
      self.uglySide.readDevices(loop.uglySide)

  @overload(QThread)
  def __init__(self, thread: Optional[QThread]) -> None:
    """
    Calls Qt's 'QEventLoopLocker::QEventLoopLocker(QThread *thread)' at once,
    as C++ does: Qt reads what it is handed as it is now.

    Qt's own words:
    https://doc.qt.io/qt-6/qeventlooplocker.html#QEventLoopLocker

    Parameters
    ----------

    thread : Optional[QThread]
      Passed on as the address of its C++ object. None is passed on as no
      object. Qt goes on reading it, so the object made holds it for as long
      as it lives itself; the program may let go of it.
    """
    #  QEventLoopLocker::QEventLoopLocker(QThread *thread)
    self._noteCreation(QEventLoopLocker, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN16QEventLoopLockerC1EP7QThread',
        self._madeOnAddress(thread),
    ))
    self._getUglySide()
    #  It tells the thread of its own end, and is not to where that has gone;
    #  by hand on 2026-12-24 (the ledger's P272).
    if thread is not None:
      self.uglySide.readDevices(thread.uglySide)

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
  def swap(self, other: QEventLoopLocker) -> None:
    """
    Calls Qt's 'void QEventLoopLocker::swap(QEventLoopLocker &other)'.

    Qt's own words: https://doc.qt.io/qt-6/qeventlooplocker.html#swap

    Parameters
    ----------

    other : QEventLoopLocker
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.
    """
    #  void QEventLoopLocker::swap(QEventLoopLocker &other)
    self.uglySide.call(
        'ritual_ZN16QEventLoopLocker4swapERS_', self._valueOf(other),
    )
