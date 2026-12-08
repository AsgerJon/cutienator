"""
QAbstractProxyModelPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCore/6.12.0/QtCore/private/qabstractproxymodel_p.h, Qt 6.12.0. Changes
#  made here are lost.
#
#  Qt means QAbstractProxyModelPrivate to be private: it declares the class
#  in a header it calls private. cutienator does not care. Qt hands objects
#  of the class out all the same, and a class we are handed is a class we
#  have.
from __future__ import annotations

import ctypes
from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import WAIT
from ..occult import Rituals
from . import Qt, QAbstractItemModelPrivate

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional, Tuple

  from . import QAbstractItemModel, QAbstractProxyModel, QModelIndex
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QAbstractItemModel = WAIT['QAbstractItemModel']
  QModelIndex = WAIT['QModelIndex']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QAbstractProxyModelPrivate(QAbstractItemModelPrivate):
  """
  The cute side of Qt's QAbstractProxyModelPrivate: a plain Python object
  standing in front of one C++ QAbstractProxyModelPrivate.

  It is built on the cute 'QAbstractItemModelPrivate', as Qt's
  QAbstractProxyModelPrivate is built on Qt's QAbstractItemModelPrivate, and
  has everything that class has.

  What exists
  -----------

  Every function of Qt's QAbstractProxyModelPrivate that has a ritual and
  that Python can call so far, 15 names in all: 'q_func',
  'setModelForwarder', 'modelChangedForwarder', 'getModelForwarder',
  '_qt_property_model_offset', '_q_sourceModelDestroyed',
  '_q_sourceModelRowsAboutToBeInserted', '_q_sourceModelRowsInserted',
  '_q_sourceModelRowsRemoved', '_q_sourceModelColumnsAboutToBeInserted',
  '_q_sourceModelColumnsInserted', '_q_sourceModelColumnsRemoved',
  'mapDropCoordinatesToSource', 'scheduleHeaderUpdate',
  'emitHeaderDataChanged'. It can be made from Python, in 1 way; see
  '__init__'. The data members of Qt's QAbstractProxyModelPrivate that Python
  can read are attributes, 4 in all: 'sourceHadZeroRows',
  'sourceHadZeroColumns', 'updateVerticalHeader', 'updateHorizontalHeader';
  see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'const QAbstractProxyModel *QAbstractProxyModelPrivate::q_func()
    const': takes in Python what 'QAbstractProxyModel
    *QAbstractProxyModelPrivate::q_func()' takes.
  - Qt's 'QAbstractProxyModelPrivate::~QAbstractProxyModelPrivate()': the
    destructor: Python never removes a C++ QAbstractProxyModelPrivate.

  What to expect
  --------------

  - The C++ QAbstractProxyModelPrivate is created at the first use, not by
    'QAbstractProxyModelPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QAbstractProxyModelPrivate.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  def _qt_property_model_offset() -> int:
    """
    Calls Qt's 'size_t
    QAbstractProxyModelPrivate::_qt_property_model_offset()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractproxymodelprivate.html
    """
    #  size_t QAbstractProxyModelPrivate::_qt_property_model_offset()
    return Rituals.callFrom(
        'QtCore',
        'ritual_ZN26QAbstractProxyModelPrivate25_qt_property_model_offsetEv',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QAbstractProxyModelPrivate'

  #  A C++ QAbstractProxyModelPrivate Python makes is of a Cute++ class, in
  #  which Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QAbstractProxyModelPrivate'

  #  The functions Qt calls itself that QAbstractProxyModelPrivate is the
  #  first to declare. A class of a program built on it can write one anew,
  #  and Qt then calls that. For each name: the key C++ knows the function
  #  by, what it gives, and what it takes.
  __virtual_functions__ = {
      '_q_sourceModelDestroyed': (
          ('_ZN26QAbstractProxyModelPrivate23_q_sourceModelDestroyedEv',
           ('nothing', 'nothing', ''),
           ()),
      ),
  }

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QAbstractProxyModelPrivate, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  sourceHadZeroRows = Field()
  sourceHadZeroColumns = Field()
  updateVerticalHeader = Field()
  updateHorizontalHeader = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @sourceHadZeroRows.GET
  def _getSourceHadZeroRows(self) -> int:
    """
    Reads Qt's data member 'unsigned int
    QAbstractProxyModelPrivate::sourceHadZeroRows'.
    """
    #  reads the data member unsigned int
    #      QAbstractProxyModelPrivate::sourceHadZeroRows
    return self.uglySide.call(
        'ritual_get_26QAbstractProxyModelPrivate17sourceHadZeroRows',
    )

  @sourceHadZeroColumns.GET
  def _getSourceHadZeroColumns(self) -> int:
    """
    Reads Qt's data member 'unsigned int
    QAbstractProxyModelPrivate::sourceHadZeroColumns'.
    """
    #  reads the data member unsigned int
    #      QAbstractProxyModelPrivate::sourceHadZeroColumns
    return self.uglySide.call(
        'ritual_get_26QAbstractProxyModelPrivate20sourceHadZeroColumns',
    )

  @updateVerticalHeader.GET
  def _getUpdateVerticalHeader(self) -> int:
    """
    Reads Qt's data member 'unsigned int
    QAbstractProxyModelPrivate::updateVerticalHeader'.
    """
    #  reads the data member unsigned int
    #      QAbstractProxyModelPrivate::updateVerticalHeader
    return self.uglySide.call(
        'ritual_get_26QAbstractProxyModelPrivate20updateVerticalHeader',
    )

  @updateHorizontalHeader.GET
  def _getUpdateHorizontalHeader(self) -> int:
    """
    Reads Qt's data member 'unsigned int
    QAbstractProxyModelPrivate::updateHorizontalHeader'.
    """
    #  reads the data member unsigned int
    #      QAbstractProxyModelPrivate::updateHorizontalHeader
    return self.uglySide.call(
        'ritual_get_26QAbstractProxyModelPrivate22updateHorizontalHeader',
    )

  def getModelForwarder(self) -> Optional[QAbstractItemModel]:
    """
    Calls Qt's 'QAbstractItemModel
    *QAbstractProxyModelPrivate::getModelForwarder() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractproxymodelprivate.html#getModelForwarder

    Returns
    -------

    Optional[QAbstractItemModel]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QAbstractItemModel *QAbstractProxyModelPrivate::getModelForwarder()
    #      const
    address = self.uglySide.call(
        'ritual_ZNK26QAbstractProxyModelPrivate17getModelForwarderEv',
    )
    from . import QAbstractItemModel
    return QAbstractItemModel._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @sourceHadZeroRows.SET
  def _setSourceHadZeroRows(self, value: int) -> None:
    """
    Writes Qt's data member 'unsigned int
    QAbstractProxyModelPrivate::sourceHadZeroRows'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('sourceHadZeroRows', value, int)
    #  writes the data member unsigned int
    #      QAbstractProxyModelPrivate::sourceHadZeroRows
    self.uglySide.call(
        'ritual_set_26QAbstractProxyModelPrivate17sourceHadZeroRows', value,
    )

  @sourceHadZeroColumns.SET
  def _setSourceHadZeroColumns(self, value: int) -> None:
    """
    Writes Qt's data member 'unsigned int
    QAbstractProxyModelPrivate::sourceHadZeroColumns'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('sourceHadZeroColumns', value, int)
    #  writes the data member unsigned int
    #      QAbstractProxyModelPrivate::sourceHadZeroColumns
    self.uglySide.call(
        'ritual_set_26QAbstractProxyModelPrivate20sourceHadZeroColumns',
        value,
    )

  @updateVerticalHeader.SET
  def _setUpdateVerticalHeader(self, value: int) -> None:
    """
    Writes Qt's data member 'unsigned int
    QAbstractProxyModelPrivate::updateVerticalHeader'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('updateVerticalHeader', value, int)
    #  writes the data member unsigned int
    #      QAbstractProxyModelPrivate::updateVerticalHeader
    self.uglySide.call(
        'ritual_set_26QAbstractProxyModelPrivate20updateVerticalHeader',
        value,
    )

  @updateHorizontalHeader.SET
  def _setUpdateHorizontalHeader(self, value: int) -> None:
    """
    Writes Qt's data member 'unsigned int
    QAbstractProxyModelPrivate::updateHorizontalHeader'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('updateHorizontalHeader', value, int)
    #  writes the data member unsigned int
    #      QAbstractProxyModelPrivate::updateHorizontalHeader
    self.uglySide.call(
        'ritual_set_26QAbstractProxyModelPrivate22updateHorizontalHeader',
        value,
    )

  @overload(QAbstractItemModel)
  @overload(NoneType)
  def setModelForwarder(
      self,
      sourceModel: Optional[QAbstractItemModel],
  ) -> None:
    """
    Calls Qt's 'void
    QAbstractProxyModelPrivate::setModelForwarder(QAbstractItemModel
    *sourceModel)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractproxymodelprivate.html#setModelForwarder

    Parameters
    ----------

    sourceModel : Optional[QAbstractItemModel]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QAbstractProxyModelPrivate::setModelForwarder(QAbstractItemModel
    #      *sourceModel)
    self.uglySide.call(
        'ritual_ZN26QAbstractProxyModelPrivate17setModelForwarderEP18QAbstr'
        'actItemModel',
        self._addressOf(sourceModel),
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
    'QAbstractProxyModelPrivate::QAbstractProxyModelPrivate()', which is
    called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractproxymodelprivate.html
    """
    #  QAbstractProxyModelPrivate::QAbstractProxyModelPrivate()
    self._noteCreation(QAbstractProxyModelPrivate, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN26QAbstractProxyModelPrivateC1Ev',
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

  def q_func(self) -> Optional[QAbstractProxyModel]:
    """
    Calls Qt's 'QAbstractProxyModel *QAbstractProxyModelPrivate::q_func()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractproxymodelprivate.html#q_func

    Returns
    -------

    Optional[QAbstractProxyModel]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QAbstractProxyModel *QAbstractProxyModelPrivate::q_func()
    address = self.uglySide.call(
        'ritual_ZN26QAbstractProxyModelPrivate6q_funcEv',
    )
    from . import QAbstractProxyModel
    return QAbstractProxyModel._cuteAt(address)

  def modelChangedForwarder(self) -> None:
    """
    Calls Qt's 'void QAbstractProxyModelPrivate::modelChangedForwarder()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractproxymodelprivate.html
    """
    #  void QAbstractProxyModelPrivate::modelChangedForwarder()
    self.uglySide.call(
        'ritual_ZN26QAbstractProxyModelPrivate21modelChangedForwarderEv',
    )

  def _q_sourceModelDestroyed(self) -> None:
    """
    Calls Qt's 'void QAbstractProxyModelPrivate::_q_sourceModelDestroyed()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractproxymodelprivate.html
    """
    #  void QAbstractProxyModelPrivate::_q_sourceModelDestroyed()
    ritual = (
        'ritual_ZN26QAbstractProxyModelPrivate23_q_sourceModelDestroyedEv')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN26QAbstractProxyModelPrivate23_q_sourceModelDestroy'
          'edEv')
    self.uglySide.call(ritual)

  @overload(QModelIndex, int, int)
  def _q_sourceModelRowsAboutToBeInserted(
      self,
      parent: QModelIndex,
      first: int,
      last: int,
  ) -> None:
    """
    Calls Qt's 'void
    QAbstractProxyModelPrivate::_q_sourceModelRowsAboutToBeInserted(const
    QModelIndex &parent, int first, int last)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractproxymodelprivate.html

    Parameters
    ----------

    parent : QModelIndex
      Passed on as a value: Qt reads the C++ QModelIndex, which stays
      Python's own.

    first : int
      Passed on as it is.

    last : int
      Passed on as it is.
    """
    #  void QAbstractProxyModelPrivate::_q_sourceModelRowsAboutToBeInserted(
    #      const QModelIndex &parent, int first, int last)
    self.uglySide.call(
        'ritual_ZN26QAbstractProxyModelPrivate35_q_sourceModelRowsAboutToBe'
        'InsertedERK11QModelIndexii',
        self._valueOf(parent), first, last,
    )

  @overload(QModelIndex, int, int)
  def _q_sourceModelRowsInserted(
      self,
      parent: QModelIndex,
      first: int,
      last: int,
  ) -> None:
    """
    Calls Qt's 'void
    QAbstractProxyModelPrivate::_q_sourceModelRowsInserted(const QModelIndex
    &parent, int first, int last)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractproxymodelprivate.html

    Parameters
    ----------

    parent : QModelIndex
      Passed on as a value: Qt reads the C++ QModelIndex, which stays
      Python's own.

    first : int
      Passed on as it is.

    last : int
      Passed on as it is.
    """
    #  void QAbstractProxyModelPrivate::_q_sourceModelRowsInserted(const
    #      QModelIndex &parent, int first, int last)
    self.uglySide.call(
        'ritual_ZN26QAbstractProxyModelPrivate26_q_sourceModelRowsInsertedE'
        'RK11QModelIndexii',
        self._valueOf(parent), first, last,
    )

  @overload(QModelIndex, int, int)
  def _q_sourceModelRowsRemoved(
      self,
      parent: QModelIndex,
      first: int,
      last: int,
  ) -> None:
    """
    Calls Qt's 'void
    QAbstractProxyModelPrivate::_q_sourceModelRowsRemoved(const QModelIndex
    &parent, int first, int last)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractproxymodelprivate.html

    Parameters
    ----------

    parent : QModelIndex
      Passed on as a value: Qt reads the C++ QModelIndex, which stays
      Python's own.

    first : int
      Passed on as it is.

    last : int
      Passed on as it is.
    """
    #  void QAbstractProxyModelPrivate::_q_sourceModelRowsRemoved(const
    #      QModelIndex &parent, int first, int last)
    self.uglySide.call(
        'ritual_ZN26QAbstractProxyModelPrivate25_q_sourceModelRowsRemovedER'
        'K11QModelIndexii',
        self._valueOf(parent), first, last,
    )

  @overload(QModelIndex, int, int)
  def _q_sourceModelColumnsAboutToBeInserted(
      self,
      parent: QModelIndex,
      first: int,
      last: int,
  ) -> None:
    """
    Calls Qt's 'void
    QAbstractProxyModelPrivate::_q_sourceModelColumnsAboutToBeInserted(const
    QModelIndex &parent, int first, int last)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractproxymodelprivate.html

    Parameters
    ----------

    parent : QModelIndex
      Passed on as a value: Qt reads the C++ QModelIndex, which stays
      Python's own.

    first : int
      Passed on as it is.

    last : int
      Passed on as it is.
    """
    #  void QAbstractProxyModelPrivate::
    #      _q_sourceModelColumnsAboutToBeInserted(const QModelIndex &parent,
    #      int first, int last)
    self.uglySide.call(
        'ritual_ZN26QAbstractProxyModelPrivate38_q_sourceModelColumnsAboutT'
        'oBeInsertedERK11QModelIndexii',
        self._valueOf(parent), first, last,
    )

  @overload(QModelIndex, int, int)
  def _q_sourceModelColumnsInserted(
      self,
      parent: QModelIndex,
      first: int,
      last: int,
  ) -> None:
    """
    Calls Qt's 'void
    QAbstractProxyModelPrivate::_q_sourceModelColumnsInserted(const
    QModelIndex &parent, int first, int last)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractproxymodelprivate.html

    Parameters
    ----------

    parent : QModelIndex
      Passed on as a value: Qt reads the C++ QModelIndex, which stays
      Python's own.

    first : int
      Passed on as it is.

    last : int
      Passed on as it is.
    """
    #  void QAbstractProxyModelPrivate::_q_sourceModelColumnsInserted(const
    #      QModelIndex &parent, int first, int last)
    self.uglySide.call(
        'ritual_ZN26QAbstractProxyModelPrivate29_q_sourceModelColumnsInsert'
        'edERK11QModelIndexii',
        self._valueOf(parent), first, last,
    )

  @overload(QModelIndex, int, int)
  def _q_sourceModelColumnsRemoved(
      self,
      parent: QModelIndex,
      first: int,
      last: int,
  ) -> None:
    """
    Calls Qt's 'void
    QAbstractProxyModelPrivate::_q_sourceModelColumnsRemoved(const
    QModelIndex &parent, int first, int last)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractproxymodelprivate.html

    Parameters
    ----------

    parent : QModelIndex
      Passed on as a value: Qt reads the C++ QModelIndex, which stays
      Python's own.

    first : int
      Passed on as it is.

    last : int
      Passed on as it is.
    """
    #  void QAbstractProxyModelPrivate::_q_sourceModelColumnsRemoved(const
    #      QModelIndex &parent, int first, int last)
    self.uglySide.call(
        'ritual_ZN26QAbstractProxyModelPrivate28_q_sourceModelColumnsRemove'
        'dERK11QModelIndexii',
        self._valueOf(parent), first, last,
    )

  @overload(int, int, QModelIndex, QModelIndex)
  @overload(int, int, QModelIndex, NoneType)
  def mapDropCoordinatesToSource(
      self,
      row: int,
      column: int,
      parent: QModelIndex,
      source_parent: Optional[QModelIndex],
  ) -> Tuple[int, int]:
    """
    Calls Qt's 'void
    QAbstractProxyModelPrivate::mapDropCoordinatesToSource(int row, int
    column, const QModelIndex &parent, int *source_row, int *source_column,
    QModelIndex *source_parent) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractproxymodelprivate.html

    Parameters
    ----------

    row : int
      Passed on as it is.

    column : int
      Passed on as it is.

    parent : QModelIndex
      Passed on as a value: Qt reads the C++ QModelIndex, which stays
      Python's own.

    source_parent : Optional[QModelIndex]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    Tuple[int, int]
      What Qt left in 'source_row' and 'source_column', in that order.
    """
    #  void QAbstractProxyModelPrivate::mapDropCoordinatesToSource(int row,
    #      int column, const QModelIndex &parent, int *source_row, int
    #      *source_column, QModelIndex *source_parent) const
    source_row = ctypes.c_int()
    source_column = ctypes.c_int()
    self.uglySide.call(
        'ritual_ZNK26QAbstractProxyModelPrivate26mapDropCoordinatesToSource'
        'EiiRK11QModelIndexPiS3_PS0_',
        row, column, self._valueOf(parent), ctypes.addressof(source_row),
        ctypes.addressof(source_column), self._addressOf(source_parent),
    )
    return source_row.value, source_column.value

  @overload(Qt.Orientation)
  def scheduleHeaderUpdate(self, orientation: Qt.Orientation) -> None:
    """
    Calls Qt's 'void
    QAbstractProxyModelPrivate::scheduleHeaderUpdate(Qt::Orientation
    orientation)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractproxymodelprivate.html

    Parameters
    ----------

    orientation : Qt.Orientation
      Passed on as its number.
    """
    #  void QAbstractProxyModelPrivate::scheduleHeaderUpdate(Qt::Orientation
    #      orientation)
    self.uglySide.call(
        'ritual_ZN26QAbstractProxyModelPrivate20scheduleHeaderUpdateEN2Qt11'
        'OrientationE',
        orientation.value,
    )

  def emitHeaderDataChanged(self) -> None:
    """
    Calls Qt's 'void QAbstractProxyModelPrivate::emitHeaderDataChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractproxymodelprivate.html
    """
    #  void QAbstractProxyModelPrivate::emitHeaderDataChanged()
    self.uglySide.call(
        'ritual_ZN26QAbstractProxyModelPrivate21emitHeaderDataChangedEv',
    )
