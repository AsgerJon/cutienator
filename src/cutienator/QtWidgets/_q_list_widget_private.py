"""
QListWidgetPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtWidgets/6.12.0/QtWidgets/private/qlistwidget_p.h, Qt 6.12.0. Changes
#  made here are lost.
#
#  Qt means QListWidgetPrivate to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

import ctypes
from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..occult import Rituals
from ..QtCore import Qt
from . import QListViewPrivate

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from . import QListWidget


class QListWidgetPrivate(QListViewPrivate):
  """
  The cute side of Qt's QListWidgetPrivate: a plain Python object standing in
  front of one C++ QListWidgetPrivate.

  It is built on the cute 'QListViewPrivate', as Qt's QListWidgetPrivate is
  built on Qt's QListViewPrivate, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QListWidgetPrivate that has a ritual and that Python
  can call so far, 3 names in all: 'q_func', 'clearConnections', 'sort'. It
  can be made from Python, in 1 way; see '__init__'. The data members of Qt's
  QListWidgetPrivate that Python can read are attributes, 3 in all:
  'sortOrder', 'sortingEnabled', 'supportedDragActions'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'const QListWidget *QListWidgetPrivate::q_func() const': takes in
    Python what 'QListWidget *QListWidgetPrivate::q_func()' takes.
  - Qt's 'writes the data member std::optional<Qt::DropActions>
    QListWidgetPrivate::supportedDragActions': a data member of a type Python
    has no way to hand over yet.

  What has no ritual
  ------------------

  10 of the 15 functions Qt declares: 10 leans on 'QListModel.

  What to expect
  --------------

  - The C++ QListWidgetPrivate is created at the first use, not by
    'QListWidgetPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QListWidgetPrivate.
  - Each name of Qt's QListWidgetPrivate that has no cute function yet,
    'dataChanged', 'emitCurrentItemChanged', 'emitItemActivated',
    'emitItemChanged', 'emitItemClicked', 'emitItemDoubleClicked',
    'emitItemEntered', 'emitItemPressed', 'listModel', 'setup', holds a
    function that raises 'NotImplementedError', and its docstring says why.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QListWidgetPrivate'

  #  A C++ QListWidgetPrivate Python makes is of a Cute++ class, in which
  #  Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QListWidgetPrivate'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QListWidgetPrivate, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  sortOrder = Field()
  sortingEnabled = Field()
  supportedDragActions = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @sortOrder.GET
  def _getSortOrder(self) -> Qt.SortOrder:
    """
    Reads Qt's data member 'Qt::SortOrder QListWidgetPrivate::sortOrder'.
    """
    #  reads the data member Qt::SortOrder QListWidgetPrivate::sortOrder
    return Qt.SortOrder(self.uglySide.call(
        'ritual_get_18QListWidgetPrivate9sortOrder',
    ))

  @sortingEnabled.GET
  def _getSortingEnabled(self) -> bool:
    """
    Reads Qt's data member 'bool QListWidgetPrivate::sortingEnabled'.
    """
    #  reads the data member bool QListWidgetPrivate::sortingEnabled
    return self.uglySide.call(
        'ritual_get_18QListWidgetPrivate14sortingEnabled',
    )

  @supportedDragActions.GET
  def _getSupportedDragActions(self) -> Optional[Qt.DropActions]:
    """
    Reads Qt's data member 'std::optional<Qt::DropActions>
    QListWidgetPrivate::supportedDragActions'.
    """
    #  reads the data member std::optional<Qt::DropActions>
    #      QListWidgetPrivate::supportedDragActions
    address = self.uglySide.call(
        'ritual_get_18QListWidgetPrivate20supportedDragActions',
    )
    if address is None:
      return None
    found = ctypes.c_longlong.from_address(address).value
    return Qt.DropActions(found)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @sortOrder.SET
  def _setSortOrder(self, value: Qt.SortOrder) -> None:
    """
    Writes Qt's data member 'Qt::SortOrder QListWidgetPrivate::sortOrder'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, Qt.SortOrder):
      raise TypeException('sortOrder', value, Qt.SortOrder)
    #  writes the data member Qt::SortOrder QListWidgetPrivate::sortOrder
    self.uglySide.call(
        'ritual_set_18QListWidgetPrivate9sortOrder', value.value,
    )

  @sortingEnabled.SET
  def _setSortingEnabled(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QListWidgetPrivate::sortingEnabled'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('sortingEnabled', value, bool)
    #  writes the data member bool QListWidgetPrivate::sortingEnabled
    self.uglySide.call(
        'ritual_set_18QListWidgetPrivate14sortingEnabled', value,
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
    'QListWidgetPrivate::QListWidgetPrivate()', which is called at the first
    use.

    Qt's own words:
    https://doc.qt.io/qt-6/qlistwidgetprivate.html#QListWidgetPrivate
    """
    #  QListWidgetPrivate::QListWidgetPrivate()
    self._noteCreation(QListWidgetPrivate, lambda: Rituals.callFrom(
        'QtWidgets', 'ritual_ZN18QListWidgetPrivateC1Ev',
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

  def q_func(self) -> Optional[QListWidget]:
    """
    Calls Qt's 'QListWidget *QListWidgetPrivate::q_func()'.

    Qt's own words: https://doc.qt.io/qt-6/qlistwidgetprivate.html#q_func

    Returns
    -------

    Optional[QListWidget]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QListWidget *QListWidgetPrivate::q_func()
    address = self.uglySide.call('ritual_ZN18QListWidgetPrivate6q_funcEv')
    from . import QListWidget
    return QListWidget._cuteAt(address)

  def clearConnections(self) -> None:
    """
    Calls Qt's 'void QListWidgetPrivate::clearConnections()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qlistwidgetprivate.html#clearConnections
    """
    #  void QListWidgetPrivate::clearConnections()
    self.uglySide.call('ritual_ZN18QListWidgetPrivate16clearConnectionsEv')

  def sort(self) -> None:
    """
    Calls Qt's 'void QListWidgetPrivate::sort()'.

    Qt's own words: https://doc.qt.io/qt-6/qlistwidgetprivate.html#sort
    """
    #  void QListWidgetPrivate::sort()
    self.uglySide.call('ritual_ZN18QListWidgetPrivate4sortEv')

  @staticmethod
  def dataChanged(*__, **_) -> Never:
    """
    Qt's 'void QListWidgetPrivate::dataChanged(const QModelIndex &topLeft,
    const QModelIndex &bottomRight)': leans on
    'QListModel::staticMetaObject', which Qt's source does not mark for use
    from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QListWidgetPrivate.dataChanged' has no cute function yet. Qt's "
        "'void QListWidgetPrivate::dataChanged(const QModelIndex &topLeft, "
        "const QModelIndex &bottomRight)': leans on "
        "'QListModel::staticMetaObject', which Qt's source does not mark "
        "for use from outside Qt and has no code for that could be taken.")

  @staticmethod
  def emitCurrentItemChanged(*__, **_) -> Never:
    """
    Qt's 'void QListWidgetPrivate::emitCurrentItemChanged(const QModelIndex
    &current, const QModelIndex &previous)': leans on
    'QListModel::staticMetaObject', which Qt's source does not mark for use
    from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QListWidgetPrivate.emitCurrentItemChanged' has no cute function "
        "yet. Qt's 'void QListWidgetPrivate::emitCurrentItemChanged(const "
        "QModelIndex &current, const QModelIndex &previous)': leans on "
        "'QListModel::staticMetaObject', which Qt's source does not mark "
        "for use from outside Qt and has no code for that could be taken.")

  @staticmethod
  def emitItemActivated(*__, **_) -> Never:
    """
    Qt's 'void QListWidgetPrivate::emitItemActivated(const QModelIndex
    &index)': leans on 'QListModel::staticMetaObject', which Qt's source does
    not mark for use from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QListWidgetPrivate.emitItemActivated' has no cute function yet. "
        "Qt's 'void QListWidgetPrivate::emitItemActivated(const QModelIndex "
        "&index)': leans on 'QListModel::staticMetaObject', which Qt's "
        "source does not mark for use from outside Qt and has no code for "
        "that could be taken.")

  @staticmethod
  def emitItemChanged(*__, **_) -> Never:
    """
    Qt's 'void QListWidgetPrivate::emitItemChanged(const QModelIndex
    &index)': leans on 'QListModel::staticMetaObject', which Qt's source does
    not mark for use from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QListWidgetPrivate.emitItemChanged' has no cute function yet. "
        "Qt's 'void QListWidgetPrivate::emitItemChanged(const QModelIndex "
        "&index)': leans on 'QListModel::staticMetaObject', which Qt's "
        "source does not mark for use from outside Qt and has no code for "
        "that could be taken.")

  @staticmethod
  def emitItemClicked(*__, **_) -> Never:
    """
    Qt's 'void QListWidgetPrivate::emitItemClicked(const QModelIndex
    &index)': leans on 'QListModel::staticMetaObject', which Qt's source does
    not mark for use from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QListWidgetPrivate.emitItemClicked' has no cute function yet. "
        "Qt's 'void QListWidgetPrivate::emitItemClicked(const QModelIndex "
        "&index)': leans on 'QListModel::staticMetaObject', which Qt's "
        "source does not mark for use from outside Qt and has no code for "
        "that could be taken.")

  @staticmethod
  def emitItemDoubleClicked(*__, **_) -> Never:
    """
    Qt's 'void QListWidgetPrivate::emitItemDoubleClicked(const QModelIndex
    &index)': leans on 'QListModel::staticMetaObject', which Qt's source does
    not mark for use from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QListWidgetPrivate.emitItemDoubleClicked' has no cute function "
        "yet. Qt's 'void QListWidgetPrivate::emitItemDoubleClicked(const "
        "QModelIndex &index)': leans on 'QListModel::staticMetaObject', "
        "which Qt's source does not mark for use from outside Qt and has no "
        "code for that could be taken.")

  @staticmethod
  def emitItemEntered(*__, **_) -> Never:
    """
    Qt's 'void QListWidgetPrivate::emitItemEntered(const QModelIndex
    &index)': leans on 'QListModel::staticMetaObject', which Qt's source does
    not mark for use from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QListWidgetPrivate.emitItemEntered' has no cute function yet. "
        "Qt's 'void QListWidgetPrivate::emitItemEntered(const QModelIndex "
        "&index)': leans on 'QListModel::staticMetaObject', which Qt's "
        "source does not mark for use from outside Qt and has no code for "
        "that could be taken.")

  @staticmethod
  def emitItemPressed(*__, **_) -> Never:
    """
    Qt's 'void QListWidgetPrivate::emitItemPressed(const QModelIndex
    &index)': leans on 'QListModel::staticMetaObject', which Qt's source does
    not mark for use from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QListWidgetPrivate.emitItemPressed' has no cute function yet. "
        "Qt's 'void QListWidgetPrivate::emitItemPressed(const QModelIndex "
        "&index)': leans on 'QListModel::staticMetaObject', which Qt's "
        "source does not mark for use from outside Qt and has no code for "
        "that could be taken.")

  @staticmethod
  def listModel(*__, **_) -> Never:
    """
    Qt's 'QListModel *QListWidgetPrivate::listModel() const': leans on
    'QListModel::staticMetaObject', which Qt's source does not mark for use
    from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QListWidgetPrivate.listModel' has no cute function yet. Qt's "
        "'QListModel *QListWidgetPrivate::listModel() const': leans on "
        "'QListModel::staticMetaObject', which Qt's source does not mark "
        "for use from outside Qt and has no code for that could be taken.")

  @staticmethod
  def setup(*__, **_) -> Never:
    """
    Qt's 'void QListWidgetPrivate::setup()': leans on
    'QListModel::staticMetaObject', which Qt's source does not mark for use
    from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QListWidgetPrivate.setup' has no cute function yet. Qt's 'void "
        "QListWidgetPrivate::setup()': leans on "
        "'QListModel::staticMetaObject', which Qt's source does not mark "
        "for use from outside Qt and has no code for that could be taken.")
