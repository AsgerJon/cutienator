"""
QIdentityProxyModelPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCore/6.12.0/QtCore/private/qidentityproxymodel_p.h, Qt 6.12.0. Changes
#  made here are lost.
#
#  Qt means QIdentityProxyModelPrivate to be private: it declares the class
#  in a header it calls private. cutienator does not care. Qt hands objects
#  of the class out all the same, and a class we are handed is a class we
#  have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import WAIT
from ..occult import Rituals
from . import Qt, QAbstractItemModel, QAbstractProxyModelPrivate, QList

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from . import QIdentityProxyModel, QModelIndex, QPersistentModelIndex
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QModelIndex = WAIT['QModelIndex']
  QPersistentModelIndex = WAIT['QPersistentModelIndex']


class QIdentityProxyModelPrivate(QAbstractProxyModelPrivate):
  """
  The cute side of Qt's QIdentityProxyModelPrivate: a plain Python object
  standing in front of one C++ QIdentityProxyModelPrivate.

  It is built on the cute 'QAbstractProxyModelPrivate', as Qt's
  QIdentityProxyModelPrivate is built on Qt's QAbstractProxyModelPrivate, and
  has everything that class has.

  What exists
  -----------

  Every function of Qt's QIdentityProxyModelPrivate that has a ritual and
  that Python can call so far, 19 names in all: 'q_func',
  'sourceRowsAboutToBeInserted', 'sourceRowsInserted',
  'sourceRowsAboutToBeRemoved', 'sourceRowsRemoved',
  'sourceRowsAboutToBeMoved', 'sourceRowsMoved',
  'sourceColumnsAboutToBeInserted', 'sourceColumnsInserted',
  'sourceColumnsAboutToBeRemoved', 'sourceColumnsRemoved',
  'sourceColumnsAboutToBeMoved', 'sourceColumnsMoved', 'sourceDataChanged',
  'sourceHeaderDataChanged', 'sourceLayoutAboutToBeChanged',
  'sourceLayoutChanged', 'sourceModelAboutToBeReset', 'sourceModelReset'. It
  can be made from Python, in 1 way; see '__init__'. The data members of Qt's
  QIdentityProxyModelPrivate that Python can read are attributes, 4 in all:
  'layoutChangePersistentIndexes', 'proxyIndexes', 'm_handleLayoutChanges',
  'm_handleDataChanges'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'const QIdentityProxyModel *QIdentityProxyModelPrivate::q_func()
    const': takes in Python what 'QIdentityProxyModel
    *QIdentityProxyModelPrivate::q_func()' takes.
  - Qt's 'QIdentityProxyModelPrivate::~QIdentityProxyModelPrivate()': the
    destructor: Python never removes a C++ QIdentityProxyModelPrivate.

  What to expect
  --------------

  - The C++ QIdentityProxyModelPrivate is created at the first use, not by
    'QIdentityProxyModelPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QIdentityProxyModelPrivate.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QIdentityProxyModelPrivate'

  #  A C++ QIdentityProxyModelPrivate Python makes is of a Cute++ class, in
  #  which Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QIdentityProxyModelPrivate'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QIdentityProxyModelPrivate, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  layoutChangePersistentIndexes = Field()
  proxyIndexes = Field()
  m_handleLayoutChanges = Field()
  m_handleDataChanges = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @layoutChangePersistentIndexes.GET
  def _getLayoutChangePersistentIndexes(
      self,
  ) -> QList[QPersistentModelIndex]:
    """
    Reads Qt's data member 'QList<QPersistentModelIndex>
    QIdentityProxyModelPrivate::layoutChangePersistentIndexes' in place: what
    it gives stands for the member itself, and a change made through it
    changes this QIdentityProxyModelPrivate. It keeps this object alive while
    it is held.
    """
    #  reads the data member QList<QPersistentModelIndex>
    #      QIdentityProxyModelPrivate::layoutChangePersistentIndexes
    address = self.uglySide.call(
        'ritual_get_26QIdentityProxyModelPrivate29layoutChangePersistentInd'
        'exes',
    )
    from . import QPersistentModelIndex
    return QList[QPersistentModelIndex]._cuteInside(address, self)

  @proxyIndexes.GET
  def _getProxyIndexes(self) -> QList[QModelIndex]:
    """
    Reads Qt's data member 'QModelIndexList
    QIdentityProxyModelPrivate::proxyIndexes' in place: what it gives stands
    for the member itself, and a change made through it changes this
    QIdentityProxyModelPrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QModelIndexList
    #      QIdentityProxyModelPrivate::proxyIndexes
    address = self.uglySide.call(
        'ritual_get_26QIdentityProxyModelPrivate12proxyIndexes',
    )
    from . import QModelIndex
    return QList[QModelIndex]._cuteInside(address, self)

  @m_handleLayoutChanges.GET
  def _getM_handleLayoutChanges(self) -> bool:
    """
    Reads Qt's data member 'bool
    QIdentityProxyModelPrivate::m_handleLayoutChanges'.
    """
    #  reads the data member bool
    #      QIdentityProxyModelPrivate::m_handleLayoutChanges
    return self.uglySide.call(
        'ritual_get_26QIdentityProxyModelPrivate21m_handleLayoutChanges',
    )

  @m_handleDataChanges.GET
  def _getM_handleDataChanges(self) -> bool:
    """
    Reads Qt's data member 'bool
    QIdentityProxyModelPrivate::m_handleDataChanges'.
    """
    #  reads the data member bool
    #      QIdentityProxyModelPrivate::m_handleDataChanges
    return self.uglySide.call(
        'ritual_get_26QIdentityProxyModelPrivate19m_handleDataChanges',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @layoutChangePersistentIndexes.SET
  def _setLayoutChangePersistentIndexes(
      self,
      value: QList[QPersistentModelIndex],
  ) -> None:
    """
    Writes Qt's data member 'QList<QPersistentModelIndex>
    QIdentityProxyModelPrivate::layoutChangePersistentIndexes'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    from . import QPersistentModelIndex
    if isinstance(value, (list, tuple)):
      value = QList[QPersistentModelIndex](value)
    if not isinstance(value, QList[QPersistentModelIndex]):
      raise TypeException(
          'layoutChangePersistentIndexes', value, QList[QPersistentModelIndex])
    #  writes the data member QList<QPersistentModelIndex>
    #      QIdentityProxyModelPrivate::layoutChangePersistentIndexes
    self.uglySide.call(
        'ritual_set_26QIdentityProxyModelPrivate29layoutChangePersistentInd'
        'exes',
        self._valueOf(value),
    )

  @proxyIndexes.SET
  def _setProxyIndexes(self, value: QList[QModelIndex]) -> None:
    """
    Writes Qt's data member 'QModelIndexList
    QIdentityProxyModelPrivate::proxyIndexes'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from . import QModelIndex
    if isinstance(value, (list, tuple)):
      value = QList[QModelIndex](value)
    if not isinstance(value, QList[QModelIndex]):
      raise TypeException('proxyIndexes', value, QList[QModelIndex])
    #  writes the data member QModelIndexList
    #      QIdentityProxyModelPrivate::proxyIndexes
    self.uglySide.call(
        'ritual_set_26QIdentityProxyModelPrivate12proxyIndexes',
        self._valueOf(value),
    )

  @m_handleLayoutChanges.SET
  def _setM_handleLayoutChanges(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QIdentityProxyModelPrivate::m_handleLayoutChanges'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_handleLayoutChanges', value, bool)
    #  writes the data member bool
    #      QIdentityProxyModelPrivate::m_handleLayoutChanges
    self.uglySide.call(
        'ritual_set_26QIdentityProxyModelPrivate21m_handleLayoutChanges',
        value,
    )

  @m_handleDataChanges.SET
  def _setM_handleDataChanges(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QIdentityProxyModelPrivate::m_handleDataChanges'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_handleDataChanges', value, bool)
    #  writes the data member bool
    #      QIdentityProxyModelPrivate::m_handleDataChanges
    self.uglySide.call(
        'ritual_set_26QIdentityProxyModelPrivate19m_handleDataChanges',
        value,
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
    'QIdentityProxyModelPrivate::QIdentityProxyModelPrivate()', which is
    called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qidentityproxymodelprivate.html
    """
    #  QIdentityProxyModelPrivate::QIdentityProxyModelPrivate()
    self._noteCreation(QIdentityProxyModelPrivate, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN26QIdentityProxyModelPrivateC1Ev',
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

  def q_func(self) -> Optional[QIdentityProxyModel]:
    """
    Calls Qt's 'QIdentityProxyModel *QIdentityProxyModelPrivate::q_func()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qidentityproxymodelprivate.html#q_func

    Returns
    -------

    Optional[QIdentityProxyModel]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QIdentityProxyModel *QIdentityProxyModelPrivate::q_func()
    address = self.uglySide.call(
        'ritual_ZN26QIdentityProxyModelPrivate6q_funcEv',
    )
    from . import QIdentityProxyModel
    return QIdentityProxyModel._cuteAt(address)

  @overload(QModelIndex, int, int)
  def sourceRowsAboutToBeInserted(
      self,
      parent: QModelIndex,
      start: int,
      end: int,
  ) -> None:
    """
    Calls Qt's 'void
    QIdentityProxyModelPrivate::sourceRowsAboutToBeInserted(const QModelIndex
    &parent, int start, int end)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qidentityproxymodelprivate.html

    Parameters
    ----------

    parent : QModelIndex
      Passed on as a value: Qt reads the C++ QModelIndex, which stays
      Python's own.

    start : int
      Passed on as it is.

    end : int
      Passed on as it is.
    """
    #  void QIdentityProxyModelPrivate::sourceRowsAboutToBeInserted(const
    #      QModelIndex &parent, int start, int end)
    self.uglySide.call(
        'ritual_ZN26QIdentityProxyModelPrivate27sourceRowsAboutToBeInserted'
        'ERK11QModelIndexii',
        self._valueOf(parent), start, end,
    )

  @overload(QModelIndex, int, int)
  def sourceRowsInserted(
      self,
      parent: QModelIndex,
      start: int,
      end: int,
  ) -> None:
    """
    Calls Qt's 'void QIdentityProxyModelPrivate::sourceRowsInserted(const
    QModelIndex &parent, int start, int end)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qidentityproxymodelprivate.html#sourceRowsInserted

    Parameters
    ----------

    parent : QModelIndex
      Passed on as a value: Qt reads the C++ QModelIndex, which stays
      Python's own.

    start : int
      Passed on as it is.

    end : int
      Passed on as it is.
    """
    #  void QIdentityProxyModelPrivate::sourceRowsInserted(const QModelIndex
    #      &parent, int start, int end)
    self.uglySide.call(
        'ritual_ZN26QIdentityProxyModelPrivate18sourceRowsInsertedERK11QMod'
        'elIndexii',
        self._valueOf(parent), start, end,
    )

  @overload(QModelIndex, int, int)
  def sourceRowsAboutToBeRemoved(
      self,
      parent: QModelIndex,
      start: int,
      end: int,
  ) -> None:
    """
    Calls Qt's 'void
    QIdentityProxyModelPrivate::sourceRowsAboutToBeRemoved(const QModelIndex
    &parent, int start, int end)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qidentityproxymodelprivate.html

    Parameters
    ----------

    parent : QModelIndex
      Passed on as a value: Qt reads the C++ QModelIndex, which stays
      Python's own.

    start : int
      Passed on as it is.

    end : int
      Passed on as it is.
    """
    #  void QIdentityProxyModelPrivate::sourceRowsAboutToBeRemoved(const
    #      QModelIndex &parent, int start, int end)
    self.uglySide.call(
        'ritual_ZN26QIdentityProxyModelPrivate26sourceRowsAboutToBeRemovedE'
        'RK11QModelIndexii',
        self._valueOf(parent), start, end,
    )

  @overload(QModelIndex, int, int)
  def sourceRowsRemoved(
      self,
      parent: QModelIndex,
      start: int,
      end: int,
  ) -> None:
    """
    Calls Qt's 'void QIdentityProxyModelPrivate::sourceRowsRemoved(const
    QModelIndex &parent, int start, int end)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qidentityproxymodelprivate.html#sourceRowsRemoved

    Parameters
    ----------

    parent : QModelIndex
      Passed on as a value: Qt reads the C++ QModelIndex, which stays
      Python's own.

    start : int
      Passed on as it is.

    end : int
      Passed on as it is.
    """
    #  void QIdentityProxyModelPrivate::sourceRowsRemoved(const QModelIndex
    #      &parent, int start, int end)
    self.uglySide.call(
        'ritual_ZN26QIdentityProxyModelPrivate17sourceRowsRemovedERK11QMode'
        'lIndexii',
        self._valueOf(parent), start, end,
    )

  @overload(QModelIndex, int, int, QModelIndex, int)
  def sourceRowsAboutToBeMoved(
      self,
      sourceParent: QModelIndex,
      sourceStart: int,
      sourceEnd: int,
      destParent: QModelIndex,
      dest: int,
  ) -> None:
    """
    Calls Qt's 'void
    QIdentityProxyModelPrivate::sourceRowsAboutToBeMoved(const QModelIndex
    &sourceParent, int sourceStart, int sourceEnd, const QModelIndex
    &destParent, int dest)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qidentityproxymodelprivate.html

    Parameters
    ----------

    sourceParent : QModelIndex
      Passed on as a value: Qt reads the C++ QModelIndex, which stays
      Python's own.

    sourceStart : int
      Passed on as it is.

    sourceEnd : int
      Passed on as it is.

    destParent : QModelIndex
      Passed on as a value: Qt reads the C++ QModelIndex, which stays
      Python's own.

    dest : int
      Passed on as it is.
    """
    #  void QIdentityProxyModelPrivate::sourceRowsAboutToBeMoved(const
    #      QModelIndex &sourceParent, int sourceStart, int sourceEnd, const
    #      QModelIndex &destParent, int dest)
    self.uglySide.call(
        'ritual_ZN26QIdentityProxyModelPrivate24sourceRowsAboutToBeMovedERK'
        '11QModelIndexiiS2_i',
        self._valueOf(sourceParent), sourceStart, sourceEnd,
        self._valueOf(destParent), dest,
    )

  @overload(QModelIndex, int, int, QModelIndex, int)
  def sourceRowsMoved(
      self,
      sourceParent: QModelIndex,
      sourceStart: int,
      sourceEnd: int,
      destParent: QModelIndex,
      dest: int,
  ) -> None:
    """
    Calls Qt's 'void QIdentityProxyModelPrivate::sourceRowsMoved(const
    QModelIndex &sourceParent, int sourceStart, int sourceEnd, const
    QModelIndex &destParent, int dest)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qidentityproxymodelprivate.html#sourceRowsMoved

    Parameters
    ----------

    sourceParent : QModelIndex
      Passed on as a value: Qt reads the C++ QModelIndex, which stays
      Python's own.

    sourceStart : int
      Passed on as it is.

    sourceEnd : int
      Passed on as it is.

    destParent : QModelIndex
      Passed on as a value: Qt reads the C++ QModelIndex, which stays
      Python's own.

    dest : int
      Passed on as it is.
    """
    #  void QIdentityProxyModelPrivate::sourceRowsMoved(const QModelIndex
    #      &sourceParent, int sourceStart, int sourceEnd, const QModelIndex
    #      &destParent, int dest)
    self.uglySide.call(
        'ritual_ZN26QIdentityProxyModelPrivate15sourceRowsMovedERK11QModelI'
        'ndexiiS2_i',
        self._valueOf(sourceParent), sourceStart, sourceEnd,
        self._valueOf(destParent), dest,
    )

  @overload(QModelIndex, int, int)
  def sourceColumnsAboutToBeInserted(
      self,
      parent: QModelIndex,
      start: int,
      end: int,
  ) -> None:
    """
    Calls Qt's 'void
    QIdentityProxyModelPrivate::sourceColumnsAboutToBeInserted(const
    QModelIndex &parent, int start, int end)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qidentityproxymodelprivate.html

    Parameters
    ----------

    parent : QModelIndex
      Passed on as a value: Qt reads the C++ QModelIndex, which stays
      Python's own.

    start : int
      Passed on as it is.

    end : int
      Passed on as it is.
    """
    #  void QIdentityProxyModelPrivate::sourceColumnsAboutToBeInserted(const
    #      QModelIndex &parent, int start, int end)
    self.uglySide.call(
        'ritual_ZN26QIdentityProxyModelPrivate30sourceColumnsAboutToBeInser'
        'tedERK11QModelIndexii',
        self._valueOf(parent), start, end,
    )

  @overload(QModelIndex, int, int)
  def sourceColumnsInserted(
      self,
      parent: QModelIndex,
      start: int,
      end: int,
  ) -> None:
    """
    Calls Qt's 'void QIdentityProxyModelPrivate::sourceColumnsInserted(const
    QModelIndex &parent, int start, int end)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qidentityproxymodelprivate.html

    Parameters
    ----------

    parent : QModelIndex
      Passed on as a value: Qt reads the C++ QModelIndex, which stays
      Python's own.

    start : int
      Passed on as it is.

    end : int
      Passed on as it is.
    """
    #  void QIdentityProxyModelPrivate::sourceColumnsInserted(const
    #      QModelIndex &parent, int start, int end)
    self.uglySide.call(
        'ritual_ZN26QIdentityProxyModelPrivate21sourceColumnsInsertedERK11Q'
        'ModelIndexii',
        self._valueOf(parent), start, end,
    )

  @overload(QModelIndex, int, int)
  def sourceColumnsAboutToBeRemoved(
      self,
      parent: QModelIndex,
      start: int,
      end: int,
  ) -> None:
    """
    Calls Qt's 'void
    QIdentityProxyModelPrivate::sourceColumnsAboutToBeRemoved(const
    QModelIndex &parent, int start, int end)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qidentityproxymodelprivate.html

    Parameters
    ----------

    parent : QModelIndex
      Passed on as a value: Qt reads the C++ QModelIndex, which stays
      Python's own.

    start : int
      Passed on as it is.

    end : int
      Passed on as it is.
    """
    #  void QIdentityProxyModelPrivate::sourceColumnsAboutToBeRemoved(const
    #      QModelIndex &parent, int start, int end)
    self.uglySide.call(
        'ritual_ZN26QIdentityProxyModelPrivate29sourceColumnsAboutToBeRemov'
        'edERK11QModelIndexii',
        self._valueOf(parent), start, end,
    )

  @overload(QModelIndex, int, int)
  def sourceColumnsRemoved(
      self,
      parent: QModelIndex,
      start: int,
      end: int,
  ) -> None:
    """
    Calls Qt's 'void QIdentityProxyModelPrivate::sourceColumnsRemoved(const
    QModelIndex &parent, int start, int end)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qidentityproxymodelprivate.html

    Parameters
    ----------

    parent : QModelIndex
      Passed on as a value: Qt reads the C++ QModelIndex, which stays
      Python's own.

    start : int
      Passed on as it is.

    end : int
      Passed on as it is.
    """
    #  void QIdentityProxyModelPrivate::sourceColumnsRemoved(const
    #      QModelIndex &parent, int start, int end)
    self.uglySide.call(
        'ritual_ZN26QIdentityProxyModelPrivate20sourceColumnsRemovedERK11QM'
        'odelIndexii',
        self._valueOf(parent), start, end,
    )

  @overload(QModelIndex, int, int, QModelIndex, int)
  def sourceColumnsAboutToBeMoved(
      self,
      sourceParent: QModelIndex,
      sourceStart: int,
      sourceEnd: int,
      destParent: QModelIndex,
      dest: int,
  ) -> None:
    """
    Calls Qt's 'void
    QIdentityProxyModelPrivate::sourceColumnsAboutToBeMoved(const QModelIndex
    &sourceParent, int sourceStart, int sourceEnd, const QModelIndex
    &destParent, int dest)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qidentityproxymodelprivate.html

    Parameters
    ----------

    sourceParent : QModelIndex
      Passed on as a value: Qt reads the C++ QModelIndex, which stays
      Python's own.

    sourceStart : int
      Passed on as it is.

    sourceEnd : int
      Passed on as it is.

    destParent : QModelIndex
      Passed on as a value: Qt reads the C++ QModelIndex, which stays
      Python's own.

    dest : int
      Passed on as it is.
    """
    #  void QIdentityProxyModelPrivate::sourceColumnsAboutToBeMoved(const
    #      QModelIndex &sourceParent, int sourceStart, int sourceEnd, const
    #      QModelIndex &destParent, int dest)
    self.uglySide.call(
        'ritual_ZN26QIdentityProxyModelPrivate27sourceColumnsAboutToBeMoved'
        'ERK11QModelIndexiiS2_i',
        self._valueOf(sourceParent), sourceStart, sourceEnd,
        self._valueOf(destParent), dest,
    )

  @overload(QModelIndex, int, int, QModelIndex, int)
  def sourceColumnsMoved(
      self,
      sourceParent: QModelIndex,
      sourceStart: int,
      sourceEnd: int,
      destParent: QModelIndex,
      dest: int,
  ) -> None:
    """
    Calls Qt's 'void QIdentityProxyModelPrivate::sourceColumnsMoved(const
    QModelIndex &sourceParent, int sourceStart, int sourceEnd, const
    QModelIndex &destParent, int dest)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qidentityproxymodelprivate.html#sourceColumnsMoved

    Parameters
    ----------

    sourceParent : QModelIndex
      Passed on as a value: Qt reads the C++ QModelIndex, which stays
      Python's own.

    sourceStart : int
      Passed on as it is.

    sourceEnd : int
      Passed on as it is.

    destParent : QModelIndex
      Passed on as a value: Qt reads the C++ QModelIndex, which stays
      Python's own.

    dest : int
      Passed on as it is.
    """
    #  void QIdentityProxyModelPrivate::sourceColumnsMoved(const QModelIndex
    #      &sourceParent, int sourceStart, int sourceEnd, const QModelIndex
    #      &destParent, int dest)
    self.uglySide.call(
        'ritual_ZN26QIdentityProxyModelPrivate18sourceColumnsMovedERK11QMod'
        'elIndexiiS2_i',
        self._valueOf(sourceParent), sourceStart, sourceEnd,
        self._valueOf(destParent), dest,
    )

  @overload(QModelIndex, QModelIndex, QList[int])
  def sourceDataChanged(
      self,
      topLeft: QModelIndex,
      bottomRight: QModelIndex,
      roles: QList[int],
  ) -> None:
    """
    Calls Qt's 'void QIdentityProxyModelPrivate::sourceDataChanged(const
    QModelIndex &topLeft, const QModelIndex &bottomRight, const QList<int>
    &roles)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qidentityproxymodelprivate.html#sourceDataChanged

    Parameters
    ----------

    topLeft : QModelIndex
      Passed on as a value: Qt reads the C++ QModelIndex, which stays
      Python's own.

    bottomRight : QModelIndex
      Passed on as a value: Qt reads the C++ QModelIndex, which stays
      Python's own.

    roles : QList[int]
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.
    """
    #  void QIdentityProxyModelPrivate::sourceDataChanged(const QModelIndex
    #      &topLeft, const QModelIndex &bottomRight, const QList<int> &roles)
    self.uglySide.call(
        'ritual_ZN26QIdentityProxyModelPrivate17sourceDataChangedERK11QMode'
        'lIndexS2_RK5QListIiE',
        self._valueOf(topLeft), self._valueOf(bottomRight),
        self._valueOf(roles),
    )

  @overload(Qt.Orientation, int, int)
  def sourceHeaderDataChanged(
      self,
      orientation: Qt.Orientation,
      first: int,
      last: int,
  ) -> None:
    """
    Calls Qt's 'void
    QIdentityProxyModelPrivate::sourceHeaderDataChanged(Qt::Orientation
    orientation, int first, int last)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qidentityproxymodelprivate.html

    Parameters
    ----------

    orientation : Qt.Orientation
      Passed on as its number.

    first : int
      Passed on as it is.

    last : int
      Passed on as it is.
    """
    #  void QIdentityProxyModelPrivate::sourceHeaderDataChanged(Qt::
    #      Orientation orientation, int first, int last)
    self.uglySide.call(
        'ritual_ZN26QIdentityProxyModelPrivate23sourceHeaderDataChangedEN2Q'
        't11OrientationEii',
        orientation.value, first, last,
    )

  @overload(
      QList[QPersistentModelIndex], QAbstractItemModel.LayoutChangeHint,
  )
  def sourceLayoutAboutToBeChanged(
      self,
      sourceParents: QList[QPersistentModelIndex],
      hint: QAbstractItemModel.LayoutChangeHint,
  ) -> None:
    """
    Calls Qt's 'void
    QIdentityProxyModelPrivate::sourceLayoutAboutToBeChanged(const
    QList<QPersistentModelIndex> &sourceParents,
    QAbstractItemModel::LayoutChangeHint hint)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qidentityproxymodelprivate.html

    Parameters
    ----------

    sourceParents : QList[QPersistentModelIndex]
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.

    hint : QAbstractItemModel.LayoutChangeHint
      Passed on as its number.
    """
    #  void QIdentityProxyModelPrivate::sourceLayoutAboutToBeChanged(const
    #      QList<QPersistentModelIndex> &sourceParents,
    #      QAbstractItemModel::LayoutChangeHint hint)
    self.uglySide.call(
        'ritual_ZN26QIdentityProxyModelPrivate28sourceLayoutAboutToBeChange'
        'dERK5QListI21QPersistentModelIndexEN18QAbstractItemModel16LayoutCh'
        'angeHintE',
        self._valueOf(sourceParents), hint.value,
    )

  @overload(
      QList[QPersistentModelIndex], QAbstractItemModel.LayoutChangeHint,
  )
  def sourceLayoutChanged(
      self,
      sourceParents: QList[QPersistentModelIndex],
      hint: QAbstractItemModel.LayoutChangeHint,
  ) -> None:
    """
    Calls Qt's 'void QIdentityProxyModelPrivate::sourceLayoutChanged(const
    QList<QPersistentModelIndex> &sourceParents,
    QAbstractItemModel::LayoutChangeHint hint)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qidentityproxymodelprivate.html

    Parameters
    ----------

    sourceParents : QList[QPersistentModelIndex]
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.

    hint : QAbstractItemModel.LayoutChangeHint
      Passed on as its number.
    """
    #  void QIdentityProxyModelPrivate::sourceLayoutChanged(const
    #      QList<QPersistentModelIndex> &sourceParents,
    #      QAbstractItemModel::LayoutChangeHint hint)
    self.uglySide.call(
        'ritual_ZN26QIdentityProxyModelPrivate19sourceLayoutChangedERK5QLis'
        'tI21QPersistentModelIndexEN18QAbstractItemModel16LayoutChangeHintE',
        self._valueOf(sourceParents), hint.value,
    )

  def sourceModelAboutToBeReset(self) -> None:
    """
    Calls Qt's 'void
    QIdentityProxyModelPrivate::sourceModelAboutToBeReset()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qidentityproxymodelprivate.html
    """
    #  void QIdentityProxyModelPrivate::sourceModelAboutToBeReset()
    self.uglySide.call(
        'ritual_ZN26QIdentityProxyModelPrivate25sourceModelAboutToBeResetEv',
    )

  def sourceModelReset(self) -> None:
    """
    Calls Qt's 'void QIdentityProxyModelPrivate::sourceModelReset()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qidentityproxymodelprivate.html#sourceModelReset
    """
    #  void QIdentityProxyModelPrivate::sourceModelReset()
    self.uglySide.call(
        'ritual_ZN26QIdentityProxyModelPrivate16sourceModelResetEv',
    )
