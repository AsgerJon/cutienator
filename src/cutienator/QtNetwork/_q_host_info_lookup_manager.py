"""
QHostInfoLookupManager binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtNetwork/6.12.0/QtNetwork/private/qhostinfo_p.h, Qt 6.12.0. Changes made
#  here are lost.
#
#  Qt means QHostInfoLookupManager to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals
from ..QtCore import QList

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from . import QHostInfoRunnable
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QHostInfoRunnable = WAIT['QHostInfoRunnable']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QHostInfoLookupManager(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QHostInfoLookupManager: a plain Python object
  standing in front of one C++ QHostInfoLookupManager.

  What exists
  -----------

  Every function of Qt's QHostInfoLookupManager that has a ritual and that
  Python can call so far, 5 names in all: 'clear', 'scheduleLookup',
  'abortLookup', 'lookupFinished', 'wasAborted'. It can be made from Python,
  in 1 way; see '__init__'. The data members of Qt's QHostInfoLookupManager
  that Python can read are attributes, 5 in all: 'currentLookups',
  'postponedLookups', 'finishedLookups', 'abortedLookups', 'wasDeleted'; see
  the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QHostInfoLookupManager::~QHostInfoLookupManager()': the destructor:
    Python never removes a C++ QHostInfoLookupManager.

  What has no ritual
  ------------------

  1 of the 8 functions Qt declares: 1 Qt's library has no name for it, and
  its code in Qt's source does not compile apart from its file.

  What to expect
  --------------

  - The C++ QHostInfoLookupManager is created at the first use, not by
    'QHostInfoLookupManager(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QHostInfoLookupManager.
  - Each name of Qt's QHostInfoLookupManager that has no cute function yet,
    'rescheduleWithMutexHeld', holds a function that raises
    'NotImplementedError', and its docstring says why.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QHostInfoLookupManager'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QHostInfoLookupManager, each read and written
  #  by rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  currentLookups = Field()
  postponedLookups = Field()
  finishedLookups = Field()
  abortedLookups = Field()
  wasDeleted = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @currentLookups.GET
  def _getCurrentLookups(self) -> QList[QHostInfoRunnable]:
    """
    Reads Qt's data member 'QList<QHostInfoRunnable *>
    QHostInfoLookupManager::currentLookups' in place: what it gives stands
    for the member itself, and a change made through it changes this
    QHostInfoLookupManager. It keeps this object alive while it is held.
    """
    #  reads the data member QList<QHostInfoRunnable *>
    #      QHostInfoLookupManager::currentLookups
    address = self.uglySide.call(
        'ritual_get_22QHostInfoLookupManager14currentLookups',
    )
    from . import QHostInfoRunnable
    return QList[QHostInfoRunnable]._cuteInside(address, self)

  @postponedLookups.GET
  def _getPostponedLookups(self) -> QList[QHostInfoRunnable]:
    """
    Reads Qt's data member 'QList<QHostInfoRunnable *>
    QHostInfoLookupManager::postponedLookups' in place: what it gives stands
    for the member itself, and a change made through it changes this
    QHostInfoLookupManager. It keeps this object alive while it is held.
    """
    #  reads the data member QList<QHostInfoRunnable *>
    #      QHostInfoLookupManager::postponedLookups
    address = self.uglySide.call(
        'ritual_get_22QHostInfoLookupManager16postponedLookups',
    )
    from . import QHostInfoRunnable
    return QList[QHostInfoRunnable]._cuteInside(address, self)

  @finishedLookups.GET
  def _getFinishedLookups(self) -> QList[QHostInfoRunnable]:
    """
    Reads Qt's data member 'QList<QHostInfoRunnable *>
    QHostInfoLookupManager::finishedLookups' in place: what it gives stands
    for the member itself, and a change made through it changes this
    QHostInfoLookupManager. It keeps this object alive while it is held.
    """
    #  reads the data member QList<QHostInfoRunnable *>
    #      QHostInfoLookupManager::finishedLookups
    address = self.uglySide.call(
        'ritual_get_22QHostInfoLookupManager15finishedLookups',
    )
    from . import QHostInfoRunnable
    return QList[QHostInfoRunnable]._cuteInside(address, self)

  @abortedLookups.GET
  def _getAbortedLookups(self) -> QList[int]:
    """
    Reads Qt's data member 'QList<int>
    QHostInfoLookupManager::abortedLookups' in place: what it gives stands
    for the member itself, and a change made through it changes this
    QHostInfoLookupManager. It keeps this object alive while it is held.
    """
    #  reads the data member QList<int>
    #      QHostInfoLookupManager::abortedLookups
    address = self.uglySide.call(
        'ritual_get_22QHostInfoLookupManager14abortedLookups',
    )
    return QList[int]._cuteInside(address, self)

  @wasDeleted.GET
  def _getWasDeleted(self) -> bool:
    """
    Reads Qt's data member 'bool QHostInfoLookupManager::wasDeleted'.
    """
    #  reads the data member bool QHostInfoLookupManager::wasDeleted
    return self.uglySide.call(
        'ritual_get_22QHostInfoLookupManager10wasDeleted',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @currentLookups.SET
  def _setCurrentLookups(self, value: QList[QHostInfoRunnable]) -> None:
    """
    Writes Qt's data member 'QList<QHostInfoRunnable *>
    QHostInfoLookupManager::currentLookups'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from . import QHostInfoRunnable
    if isinstance(value, (list, tuple)):
      value = QList[QHostInfoRunnable](value)
    if not isinstance(value, QList[QHostInfoRunnable]):
      raise TypeException('currentLookups', value, QList[QHostInfoRunnable])
    #  writes the data member QList<QHostInfoRunnable *>
    #      QHostInfoLookupManager::currentLookups
    self.uglySide.call(
        'ritual_set_22QHostInfoLookupManager14currentLookups',
        self._valueOf(value),
    )

  @postponedLookups.SET
  def _setPostponedLookups(self, value: QList[QHostInfoRunnable]) -> None:
    """
    Writes Qt's data member 'QList<QHostInfoRunnable *>
    QHostInfoLookupManager::postponedLookups'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from . import QHostInfoRunnable
    if isinstance(value, (list, tuple)):
      value = QList[QHostInfoRunnable](value)
    if not isinstance(value, QList[QHostInfoRunnable]):
      raise TypeException(
          'postponedLookups', value, QList[QHostInfoRunnable])
    #  writes the data member QList<QHostInfoRunnable *>
    #      QHostInfoLookupManager::postponedLookups
    self.uglySide.call(
        'ritual_set_22QHostInfoLookupManager16postponedLookups',
        self._valueOf(value),
    )

  @finishedLookups.SET
  def _setFinishedLookups(self, value: QList[QHostInfoRunnable]) -> None:
    """
    Writes Qt's data member 'QList<QHostInfoRunnable *>
    QHostInfoLookupManager::finishedLookups'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from . import QHostInfoRunnable
    if isinstance(value, (list, tuple)):
      value = QList[QHostInfoRunnable](value)
    if not isinstance(value, QList[QHostInfoRunnable]):
      raise TypeException('finishedLookups', value, QList[QHostInfoRunnable])
    #  writes the data member QList<QHostInfoRunnable *>
    #      QHostInfoLookupManager::finishedLookups
    self.uglySide.call(
        'ritual_set_22QHostInfoLookupManager15finishedLookups',
        self._valueOf(value),
    )

  @abortedLookups.SET
  def _setAbortedLookups(self, value: QList[int]) -> None:
    """
    Writes Qt's data member 'QList<int>
    QHostInfoLookupManager::abortedLookups'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList[int](value)
    if not isinstance(value, QList[int]):
      raise TypeException('abortedLookups', value, QList[int])
    #  writes the data member QList<int>
    #      QHostInfoLookupManager::abortedLookups
    self.uglySide.call(
        'ritual_set_22QHostInfoLookupManager14abortedLookups',
        self._valueOf(value),
    )

  @wasDeleted.SET
  def _setWasDeleted(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QHostInfoLookupManager::wasDeleted'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('wasDeleted', value, bool)
    #  writes the data member bool QHostInfoLookupManager::wasDeleted
    self.uglySide.call(
        'ritual_set_22QHostInfoLookupManager10wasDeleted', value,
    )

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
    'QHostInfoLookupManager::QHostInfoLookupManager()', which is called at
    the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qhostinfolookupmanager.html#QHostInfoLookupManager
    """
    #  QHostInfoLookupManager::QHostInfoLookupManager()
    self._noteCreation(QHostInfoLookupManager, lambda: Rituals.call(
        'ritual_ZN22QHostInfoLookupManagerC1Ev',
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
    Calls Qt's 'void QHostInfoLookupManager::clear()'.

    Qt's own words: https://doc.qt.io/qt-6/qhostinfolookupmanager.html#clear
    """
    #  void QHostInfoLookupManager::clear()
    self.uglySide.call('ritual_ZN22QHostInfoLookupManager5clearEv')

  @overload(QHostInfoRunnable)
  @overload(NoneType)
  def scheduleLookup(self, r: Optional[QHostInfoRunnable]) -> None:
    """
    Calls Qt's 'void QHostInfoLookupManager::scheduleLookup(QHostInfoRunnable
    *r)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qhostinfolookupmanager.html#scheduleLookup

    Parameters
    ----------

    r : Optional[QHostInfoRunnable]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QHostInfoLookupManager::scheduleLookup(QHostInfoRunnable *r)
    self.uglySide.call(
        'ritual_ZN22QHostInfoLookupManager14scheduleLookupEP17QHostInfoRunn'
        'able',
        self._addressOf(r),
    )

  @overload(int)
  def abortLookup(self, id: int) -> None:
    """
    Calls Qt's 'void QHostInfoLookupManager::abortLookup(int id)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qhostinfolookupmanager.html#abortLookup

    Parameters
    ----------

    id : int
      Passed on as it is.
    """
    #  void QHostInfoLookupManager::abortLookup(int id)
    self.uglySide.call(
        'ritual_ZN22QHostInfoLookupManager11abortLookupEi', id,
    )

  @overload(QHostInfoRunnable)
  @overload(NoneType)
  def lookupFinished(self, r: Optional[QHostInfoRunnable]) -> None:
    """
    Calls Qt's 'void QHostInfoLookupManager::lookupFinished(QHostInfoRunnable
    *r)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qhostinfolookupmanager.html#lookupFinished

    Parameters
    ----------

    r : Optional[QHostInfoRunnable]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QHostInfoLookupManager::lookupFinished(QHostInfoRunnable *r)
    self.uglySide.call(
        'ritual_ZN22QHostInfoLookupManager14lookupFinishedEP17QHostInfoRunn'
        'able',
        self._addressOf(r),
    )

  @overload(int)
  def wasAborted(self, id: int) -> bool:
    """
    Calls Qt's 'bool QHostInfoLookupManager::wasAborted(int id)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qhostinfolookupmanager.html#wasAborted

    Parameters
    ----------

    id : int
      Passed on as it is.
    """
    #  bool QHostInfoLookupManager::wasAborted(int id)
    return self.uglySide.call(
        'ritual_ZN22QHostInfoLookupManager10wasAbortedEi', id,
    )

  @staticmethod
  def rescheduleWithMutexHeld(*__, **_) -> Never:
    """
    Qt's 'void QHostInfoLookupManager::rescheduleWithMutexHeld()': Qt's
    library has no name for it, and its code in Qt's source does not compile
    apart from its file: use of undeclared identifier 'separate_if'.
    """
    raise NotImplementedError(
        "'QHostInfoLookupManager.rescheduleWithMutexHeld' has no cute "
        "function yet. Qt's 'void "
        "QHostInfoLookupManager::rescheduleWithMutexHeld()': Qt's library "
        "has no name for it, and its code in Qt's source does not compile "
        "apart from its file: use of undeclared identifier 'separate_if'.")
