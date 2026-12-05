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
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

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

  What exists
  -----------

  Every function of Qt's QSemaphoreReleaser that has a ritual and that Python
  can call so far, 3 names in all: 'swap', 'semaphore', 'cancel'. It can be
  made from Python, in 3 ways; see '__init__'. The data members of Qt's
  QSemaphoreReleaser that Python can read are attributes, 2 in all: 'm_sem',
  'm_n'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QSemaphoreReleaser::QSemaphoreReleaser(QSemaphoreReleaser
    &&other)': takes a type Python has no way to hand over yet.
  - Qt's 'QSemaphoreReleaser
    &QSemaphoreReleaser::operator=(QSemaphoreReleaser &&other)': assignment:
    Python binds a name and has no operator for it.
  - Qt's 'QSemaphoreReleaser::~QSemaphoreReleaser()': the destructor: Python
    never removes a C++ QSemaphoreReleaser.

  What to expect
  --------------

  - The C++ QSemaphoreReleaser is created at the first use, not by
    'QSemaphoreReleaser(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QSemaphoreReleaser.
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

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QSemaphoreReleaser, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  m_sem = Field()
  m_n = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_sem.GET
  def _getM_sem(self) -> Optional[QSemaphore]:
    """
    Reads Qt's data member 'QSemaphore * QSemaphoreReleaser::m_sem'.
    """
    #  reads the data member QSemaphore * QSemaphoreReleaser::m_sem
    address = self.uglySide.call('ritual_get_18QSemaphoreReleaser5m_sem')
    from . import QSemaphore
    return QSemaphore._cuteAt(address)

  @m_n.GET
  def _getM_n(self) -> int:
    """
    Reads Qt's data member 'int QSemaphoreReleaser::m_n'.
    """
    #  reads the data member int QSemaphoreReleaser::m_n
    return self.uglySide.call('ritual_get_18QSemaphoreReleaser3m_n')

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

  @m_sem.SET
  def _setM_sem(self, value: QSemaphore) -> None:
    """
    Writes Qt's data member 'QSemaphore * QSemaphoreReleaser::m_sem'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from . import QSemaphore
    if not isinstance(value, (QSemaphore, NoneType)):
      raise TypeException('m_sem', value, QSemaphore, NoneType)
    #  writes the data member QSemaphore * QSemaphoreReleaser::m_sem
    self.uglySide.call(
        'ritual_set_18QSemaphoreReleaser5m_sem', self._addressOf(value),
    )

  @m_n.SET
  def _setM_n(self, value: int) -> None:
    """
    Writes Qt's data member 'int QSemaphoreReleaser::m_n'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_n', value, int)
    #  writes the data member int QSemaphoreReleaser::m_n
    self.uglySide.call('ritual_set_18QSemaphoreReleaser3m_n', value)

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
    Notes what was given, for Qt's
    'QSemaphoreReleaser::QSemaphoreReleaser(QSemaphore &sem, int n)', which
    is called at the first use.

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

  @overload(NoneType)
  @overload(NoneType, int)
  def __init__(self, sem: Optional[QSemaphore], n: int = 1) -> None:
    """
    Notes what was given, for Qt's
    'QSemaphoreReleaser::QSemaphoreReleaser(QSemaphore *sem, int n)', which
    is called at the first use.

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
