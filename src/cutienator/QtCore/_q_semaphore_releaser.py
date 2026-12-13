"""
QSemaphoreReleaser binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCore/qsemaphore.h, Qt 6.12.0. Changes made here are lost.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from . import QSemaphore
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QSemaphore = WAIT['QSemaphore']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QSemaphoreReleaser(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QSemaphoreReleaser: a plain Python object standing in
  front of one C++ QSemaphoreReleaser.

  Nothing of Qt takes a QSemaphoreReleaser over once a program made it, so
  the C++ QSemaphoreReleaser behind a cute one a program made is Python's
  own: it is removed, by the ritual named in '__delete_ritual__', when the
  cute object goes, and its destructor runs then, as it does in C++ at the
  end of a block. One handed to Qt by its address is Python's no more, and is
  never removed by Python.

  What exists
  -----------

  Every function of Qt's QSemaphoreReleaser that has a ritual and that Python
  can call so far, 3 names in all: 'swap', 'semaphore', 'cancel'. It can be
  made from Python, in 3 ways; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QSemaphoreReleaser::QSemaphoreReleaser(QSemaphoreReleaser
    &&other)': takes a type Python has no way to hand over yet.
  - Qt's 'QSemaphoreReleaser
    &QSemaphoreReleaser::operator=(QSemaphoreReleaser &&other)': assignment:
    Python binds a name and has no operator for it.
  - Qt's 'QSemaphoreReleaser::~QSemaphoreReleaser()': the destructor: Python
    removes its C++ QSemaphoreReleaser by it, and has no other use for it.

  What to expect
  --------------

  - The C++ QSemaphoreReleaser is created by 'QSemaphoreReleaser(...)' at
    once where it is handed a cute object, a list, a map or memory, which Qt
    reads as it is then, as C++ does; else at the first use.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python removes the C++ QSemaphoreReleaser a program made when its cute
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
  __qt_class__ = 'QSemaphoreReleaser'

  #  Qt's '~QSemaphoreReleaser()'. C++ cannot copy the class, and nothing of
  #  Qt takes one over, so Python owns the C++ QSemaphoreReleaser behind a
  #  cute one a program made, and removes it by this ritual when the cute
  #  object goes.
  __delete_ritual__ = 'ritual_ZN18QSemaphoreReleaserD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def semaphore(self) -> Optional[QSemaphore]:
    """
    Calls Qt's 'QSemaphore *QSemaphoreReleaser::semaphore() const'.

    Qt's own words: https://doc.qt.io/qt-6/qsemaphorereleaser.html#semaphore

    Returns
    -------

    Optional[QSemaphore]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QSemaphore *QSemaphoreReleaser::semaphore() const
    address = self.uglySide.call(
        'ritual_ZNK18QSemaphoreReleaser9semaphoreEv',
    )
    from . import QSemaphore
    return QSemaphore._cuteAt(address)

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
    Notes what was given, for Qt's
    'QSemaphoreReleaser::QSemaphoreReleaser()', which is called at the first
    use.

    Qt's own words:
    https://doc.qt.io/qt-6/qsemaphorereleaser.html#QSemaphoreReleaser
    """
    #  QSemaphoreReleaser::QSemaphoreReleaser()
    self._noteCreation(QSemaphoreReleaser, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN18QSemaphoreReleaserC1Ev',
    ))

  @overload(QSemaphore)
  @overload(QSemaphore, int)
  def __init__(self, sem: QSemaphore, n: int = 1) -> None:
    """
    Calls Qt's 'QSemaphoreReleaser::QSemaphoreReleaser(QSemaphore &sem, int
    n)' at once, as C++ does: Qt reads what it is handed as it is now.

    Qt's own words:
    https://doc.qt.io/qt-6/qsemaphorereleaser.html#QSemaphoreReleaser

    Parameters
    ----------

    sem : QSemaphore
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    n : int
      Passed on as it is. May be left out, as in Qt: it is then 1.
    """
    #  QSemaphoreReleaser::QSemaphoreReleaser(QSemaphore &sem, int n)
    self._noteCreation(QSemaphoreReleaser, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN18QSemaphoreReleaserC1ER10QSemaphorei',
        self._addressOf(sem), n,
    ))
    self._getUglySide()

  @overload(NoneType)
  @overload(NoneType, int)
  def __init__(self, sem: Optional[QSemaphore], n: int = 1) -> None:
    """
    Calls Qt's 'QSemaphoreReleaser::QSemaphoreReleaser(QSemaphore *sem, int
    n)' at once, as C++ does: Qt reads what it is handed as it is now.

    Qt's own words:
    https://doc.qt.io/qt-6/qsemaphorereleaser.html#QSemaphoreReleaser

    Parameters
    ----------

    sem : Optional[QSemaphore]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    n : int
      Passed on as it is. May be left out, as in Qt: it is then 1.
    """
    #  QSemaphoreReleaser::QSemaphoreReleaser(QSemaphore *sem, int n)
    self._noteCreation(QSemaphoreReleaser, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN18QSemaphoreReleaserC1EP10QSemaphorei',
        self._addressOf(sem), n,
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
  def swap(self, other: QSemaphoreReleaser) -> None:
    """
    Calls Qt's 'void QSemaphoreReleaser::swap(QSemaphoreReleaser &other)'.

    Qt's own words: https://doc.qt.io/qt-6/qsemaphorereleaser.html#swap

    Parameters
    ----------

    other : QSemaphoreReleaser
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.
    """
    #  void QSemaphoreReleaser::swap(QSemaphoreReleaser &other)
    self.uglySide.call(
        'ritual_ZN18QSemaphoreReleaser4swapERS_', self._addressOf(other),
    )

  def cancel(self) -> Optional[QSemaphore]:
    """
    Calls Qt's 'QSemaphore *QSemaphoreReleaser::cancel()'.

    Qt's own words: https://doc.qt.io/qt-6/qsemaphorereleaser.html#cancel

    Returns
    -------

    Optional[QSemaphore]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QSemaphore *QSemaphoreReleaser::cancel()
    address = self.uglySide.call('ritual_ZN18QSemaphoreReleaser6cancelEv')
    from . import QSemaphore
    return QSemaphore._cuteAt(address)
