"""
QQuickItemViewChangeSet binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick/6.12.0/QtQuick/private/qquickitemview_p_p.h, Qt 6.12.0. Changes
#  made here are lost.
#
#  Qt means QQuickItemViewChangeSet to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from ..QtQmlModels import QQmlChangeSet
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QQmlChangeSet = WAIT['QQmlChangeSet']


class QQuickItemViewChangeSet(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QQuickItemViewChangeSet: a plain Python object
  standing in front of one C++ QQuickItemViewChangeSet.

  C++ hands a QQuickItemViewChangeSet around as a copy, so every C++
  QQuickItemViewChangeSet behind a cute one is Python's own: it is removed,
  by the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QQuickItemViewChangeSet that has a ritual and that
  Python can call so far, 5 names in all: 'hasPendingChanges', 'prepare',
  'reset', 'applyChanges', 'applyBufferedChanges'. It can be made from
  Python, in 2 ways; see '__init__'. The data members of Qt's
  QQuickItemViewChangeSet that Python can read are attributes, 6 in all:
  'itemCount', 'newCurrentIndex', 'pendingChanges', 'active',
  'currentChanged', 'currentRemoved'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QQuickItemViewChangeSet::~QQuickItemViewChangeSet()': the
    destructor: Python removes its C++ QQuickItemViewChangeSet by it, and has
    no other use for it.

  What to expect
  --------------

  - The C++ QQuickItemViewChangeSet is created at the first use, not by
    'QQuickItemViewChangeSet(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QQuickItemViewChangeSet back gives a copy the ritual
    made for Python, in a new cute QQuickItemViewChangeSet.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQuickItemViewChangeSet'

  #  Qt's '~QQuickItemViewChangeSet()'. Naming it makes this a value class:
  #  Python owns every C++ QQuickItemViewChangeSet behind a cute one, and
  #  removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN23QQuickItemViewChangeSetD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQuickItemViewChangeSet, each read and written
  #  by rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  itemCount = Field()
  newCurrentIndex = Field()
  pendingChanges = Field()
  active = Field()
  currentChanged = Field()
  currentRemoved = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @itemCount.GET
  def _getItemCount(self) -> int:
    """
    Reads Qt's data member 'int QQuickItemViewChangeSet::itemCount'.
    """
    #  reads the data member int QQuickItemViewChangeSet::itemCount
    return self.uglySide.call(
        'ritual_get_23QQuickItemViewChangeSet9itemCount',
    )

  @newCurrentIndex.GET
  def _getNewCurrentIndex(self) -> int:
    """
    Reads Qt's data member 'int QQuickItemViewChangeSet::newCurrentIndex'.
    """
    #  reads the data member int QQuickItemViewChangeSet::newCurrentIndex
    return self.uglySide.call(
        'ritual_get_23QQuickItemViewChangeSet15newCurrentIndex',
    )

  @pendingChanges.GET
  def _getPendingChanges(self) -> QQmlChangeSet:
    """
    Reads Qt's data member 'QQmlChangeSet
    QQuickItemViewChangeSet::pendingChanges' in place: what it gives stands
    for the member itself, and a change made through it changes this
    QQuickItemViewChangeSet. It keeps this object alive while it is held.
    """
    #  reads the data member QQmlChangeSet
    #      QQuickItemViewChangeSet::pendingChanges
    address = self.uglySide.call(
        'ritual_get_23QQuickItemViewChangeSet14pendingChanges',
    )
    from ..QtQmlModels import QQmlChangeSet
    return QQmlChangeSet._cuteInside(address, self)

  @active.GET
  def _getActive(self) -> bool:
    """
    Reads Qt's data member 'bool QQuickItemViewChangeSet::active'.
    """
    #  reads the data member bool QQuickItemViewChangeSet::active
    return self.uglySide.call('ritual_get_23QQuickItemViewChangeSet6active')

  @currentChanged.GET
  def _getCurrentChanged(self) -> bool:
    """
    Reads Qt's data member 'bool QQuickItemViewChangeSet::currentChanged'.
    """
    #  reads the data member bool QQuickItemViewChangeSet::currentChanged
    return self.uglySide.call(
        'ritual_get_23QQuickItemViewChangeSet14currentChanged',
    )

  @currentRemoved.GET
  def _getCurrentRemoved(self) -> bool:
    """
    Reads Qt's data member 'bool QQuickItemViewChangeSet::currentRemoved'.
    """
    #  reads the data member bool QQuickItemViewChangeSet::currentRemoved
    return self.uglySide.call(
        'ritual_get_23QQuickItemViewChangeSet14currentRemoved',
    )

  def hasPendingChanges(self) -> bool:
    """
    Calls Qt's 'bool QQuickItemViewChangeSet::hasPendingChanges() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickitemviewchangeset.html#hasPendingChanges
    """
    #  bool QQuickItemViewChangeSet::hasPendingChanges() const
    return self.uglySide.call(
        'ritual_ZNK23QQuickItemViewChangeSet17hasPendingChangesEv',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @itemCount.SET
  def _setItemCount(self, value: int) -> None:
    """
    Writes Qt's data member 'int QQuickItemViewChangeSet::itemCount'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('itemCount', value, int)
    #  writes the data member int QQuickItemViewChangeSet::itemCount
    self.uglySide.call(
        'ritual_set_23QQuickItemViewChangeSet9itemCount', value,
    )

  @newCurrentIndex.SET
  def _setNewCurrentIndex(self, value: int) -> None:
    """
    Writes Qt's data member 'int QQuickItemViewChangeSet::newCurrentIndex'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('newCurrentIndex', value, int)
    #  writes the data member int QQuickItemViewChangeSet::newCurrentIndex
    self.uglySide.call(
        'ritual_set_23QQuickItemViewChangeSet15newCurrentIndex', value,
    )

  @pendingChanges.SET
  def _setPendingChanges(self, value: QQmlChangeSet) -> None:
    """
    Writes Qt's data member 'QQmlChangeSet
    QQuickItemViewChangeSet::pendingChanges'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from ..QtQmlModels import QQmlChangeSet
    if not isinstance(value, QQmlChangeSet):
      raise TypeException('pendingChanges', value, QQmlChangeSet)
    #  writes the data member QQmlChangeSet
    #      QQuickItemViewChangeSet::pendingChanges
    self.uglySide.call(
        'ritual_set_23QQuickItemViewChangeSet14pendingChanges',
        self._valueOf(value),
    )

  @active.SET
  def _setActive(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQuickItemViewChangeSet::active'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('active', value, bool)
    #  writes the data member bool QQuickItemViewChangeSet::active
    self.uglySide.call('ritual_set_23QQuickItemViewChangeSet6active', value)

  @currentChanged.SET
  def _setCurrentChanged(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQuickItemViewChangeSet::currentChanged'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('currentChanged', value, bool)
    #  writes the data member bool QQuickItemViewChangeSet::currentChanged
    self.uglySide.call(
        'ritual_set_23QQuickItemViewChangeSet14currentChanged', value,
    )

  @currentRemoved.SET
  def _setCurrentRemoved(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQuickItemViewChangeSet::currentRemoved'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('currentRemoved', value, bool)
    #  writes the data member bool QQuickItemViewChangeSet::currentRemoved
    self.uglySide.call(
        'ritual_set_23QQuickItemViewChangeSet14currentRemoved', value,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QQuickItemViewChangeSet:
    """
    Gives a new QQuickItemViewChangeSet made by Qt's copy constructor: a C++
    QQuickItemViewChangeSet of its own, which Python owns, holding what this
    one holds.
    """
    return QQuickItemViewChangeSet(self)

  def __deepcopy__(self, memo: dict) -> QQuickItemViewChangeSet:
    """As '__copy__': C++ copies a QQuickItemViewChangeSet whole."""
    return QQuickItemViewChangeSet(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QQuickItemViewChangeSet::QQuickItemViewChangeSet()', which is called at
    the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickitemviewchangeset.html
    """
    #  QQuickItemViewChangeSet::QQuickItemViewChangeSet()
    self._noteCreation(QQuickItemViewChangeSet, lambda: Rituals.callFrom(
        'QtQuick', 'ritual_ZN23QQuickItemViewChangeSetC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QQuickItemViewChangeSet) -> None:
    """
    Notes what was given, for Qt's
    'QQuickItemViewChangeSet::QQuickItemViewChangeSet(const
    QQuickItemViewChangeSet &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickitemviewchangeset.html

    Parameters
    ----------

    other : QQuickItemViewChangeSet
      Passed on as a value: Qt reads the C++ QQuickItemViewChangeSet, which
      stays Python's own.
    """
    #  QQuickItemViewChangeSet::QQuickItemViewChangeSet(const
    #      QQuickItemViewChangeSet &other)
    self._noteCreation(QQuickItemViewChangeSet, lambda: Rituals.callFrom(
        'QtQuick', 'ritual_ZN23QQuickItemViewChangeSetC1ERKS_',
        self._valueOf(other),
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

  @overload(int, int)
  def prepare(self, currentIndex: int, count: int) -> None:
    """
    Calls Qt's 'void QQuickItemViewChangeSet::prepare(int currentIndex, int
    count)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickitemviewchangeset.html#prepare

    Parameters
    ----------

    currentIndex : int
      Passed on as it is.

    count : int
      Passed on as it is.
    """
    #  void QQuickItemViewChangeSet::prepare(int currentIndex, int count)
    self.uglySide.call(
        'ritual_ZN23QQuickItemViewChangeSet7prepareEii', currentIndex, count,
    )

  def reset(self) -> None:
    """
    Calls Qt's 'void QQuickItemViewChangeSet::reset()'.

    Qt's own words: https://doc.qt.io/qt-6/qquickitemviewchangeset.html#reset
    """
    #  void QQuickItemViewChangeSet::reset()
    self.uglySide.call('ritual_ZN23QQuickItemViewChangeSet5resetEv')

  @overload(QQmlChangeSet)
  def applyChanges(self, changeSet: QQmlChangeSet) -> None:
    """
    Calls Qt's 'void QQuickItemViewChangeSet::applyChanges(const
    QQmlChangeSet &changeSet)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickitemviewchangeset.html#applyChanges

    Parameters
    ----------

    changeSet : QQmlChangeSet
      Passed on as a value: Qt reads the C++ QQmlChangeSet, which stays
      Python's own.
    """
    #  void QQuickItemViewChangeSet::applyChanges(const QQmlChangeSet
    #      &changeSet)
    self.uglySide.call(
        'ritual_ZN23QQuickItemViewChangeSet12applyChangesERK13QQmlChangeSet',
        self._valueOf(changeSet),
    )

  @overload(THIS)
  def applyBufferedChanges(self, other: QQuickItemViewChangeSet) -> None:
    """
    Calls Qt's 'void QQuickItemViewChangeSet::applyBufferedChanges(const
    QQuickItemViewChangeSet &other)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickitemviewchangeset.html#applyBufferedChanges

    Parameters
    ----------

    other : QQuickItemViewChangeSet
      Passed on as a value: Qt reads the C++ QQuickItemViewChangeSet, which
      stays Python's own.
    """
    #  void QQuickItemViewChangeSet::applyBufferedChanges(const
    #      QQuickItemViewChangeSet &other)
    self.uglySide.call(
        'ritual_ZN23QQuickItemViewChangeSet20applyBufferedChangesERKS_',
        self._valueOf(other),
    )
