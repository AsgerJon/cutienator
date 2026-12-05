"""
QTreeModelPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtWidgets/6.12.0/QtWidgets/private/qtreewidget_p.h, Qt 6.12.0. Changes
#  made here are lost.
#
#  Qt means QTreeModelPrivate to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload

from ..occult import Rituals
from ..QtCore import QAbstractItemModelPrivate

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from . import QTreeModel


class QTreeModelPrivate(QAbstractItemModelPrivate):
  """
  The cute side of Qt's QTreeModelPrivate: a plain Python object standing in
  front of one C++ QTreeModelPrivate.

  It is built on the cute 'QAbstractItemModelPrivate', as Qt's
  QTreeModelPrivate is built on Qt's QAbstractItemModelPrivate, and has
  everything that class has.

  What exists
  -----------

  Every function of Qt's QTreeModelPrivate that has a ritual and that Python
  can call so far, 2 names in all: 'q_func', 'executePendingOperations'. It
  can be made from Python, in 1 way; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'const QTreeModel *QTreeModelPrivate::q_func() const': takes in
    Python what 'QTreeModel *QTreeModelPrivate::q_func()' takes.

  What to expect
  --------------

  - The C++ QTreeModelPrivate is created at the first use, not by
    'QTreeModelPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QTreeModelPrivate.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QTreeModelPrivate'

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
    Notes what was given, for Qt's 'QTreeModelPrivate::QTreeModelPrivate()',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qtreemodelprivate.html#QTreeModelPrivate
    """
    #  QTreeModelPrivate::QTreeModelPrivate()
    self._noteCreation(QTreeModelPrivate, lambda: Rituals.callFrom(
        'QtWidgets', 'ritual_ZN17QTreeModelPrivateC1Ev',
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

  def q_func(self) -> Optional[QTreeModel]:
    """
    Calls Qt's 'QTreeModel *QTreeModelPrivate::q_func()'.

    Qt's own words: https://doc.qt.io/qt-6/qtreemodelprivate.html#q_func

    Returns
    -------

    Optional[QTreeModel]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QTreeModel *QTreeModelPrivate::q_func()
    address = self.uglySide.call('ritual_ZN17QTreeModelPrivate6q_funcEv')
    from . import QTreeModel
    return QTreeModel._cuteAt(address)

  def executePendingOperations(self) -> None:
    """
    Calls Qt's 'void QTreeModelPrivate::executePendingOperations() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtreemodelprivate.html#executePendingOperations
    """
    #  void QTreeModelPrivate::executePendingOperations() const
    ritual = 'ritual_ZNK17QTreeModelPrivate24executePendingOperationsEv'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZNK17QTreeModelPrivate24executePendingOperationsEv')
    self.uglySide.call(ritual)
