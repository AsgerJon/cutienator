"""
QListModelLessThan binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtWidgets/6.12.0/QtWidgets/private/qlistwidget_p.h, Qt 6.12.0. Changes
#  made here are lost.
#
#  Qt means QListModelLessThan to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from . import QListWidgetItem
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QListWidgetItem = WAIT['QListWidgetItem']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QListModelLessThan(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QListModelLessThan: a plain Python object standing in
  front of one C++ QListModelLessThan.

  C++ hands a QListModelLessThan around as a copy, so every C++
  QListModelLessThan behind a cute one is Python's own: it is removed, by the
  ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QListModelLessThan that has a ritual and that Python
  can call so far, 1 name in all: '__call__'. It can be made from Python, in
  2 ways; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QListModelLessThan::~QListModelLessThan()': the destructor: Python
    removes its C++ QListModelLessThan by it, and has no other use for it.

  What to expect
  --------------

  - The C++ QListModelLessThan is created at the first use, not by
    'QListModelLessThan(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QListModelLessThan back gives a copy the ritual made
    for Python, in a new cute QListModelLessThan.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QListModelLessThan'

  #  Qt's '~QListModelLessThan()'. Naming it makes this a value class: Python
  #  owns every C++ QListModelLessThan behind a cute one, and removes it by
  #  this ritual.
  __delete_ritual__ = 'ritual_ZN18QListModelLessThanD1Ev'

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

  def __copy__(self) -> QListModelLessThan:
    """
    Gives a new QListModelLessThan made by Qt's copy constructor: a C++
    QListModelLessThan of its own, which Python owns, holding what this one
    holds.
    """
    return QListModelLessThan(self)

  def __deepcopy__(self, memo: dict) -> QListModelLessThan:
    """As '__copy__': C++ copies a QListModelLessThan whole."""
    return QListModelLessThan(self)

  @overload(QListWidgetItem, QListWidgetItem)
  @overload(QListWidgetItem, NoneType)
  @overload(NoneType, QListWidgetItem)
  @overload(NoneType, NoneType)
  def __call__(
      self,
      i1: Optional[QListWidgetItem],
      i2: Optional[QListWidgetItem],
  ) -> bool:
    """
    Calls Qt's 'bool QListModelLessThan::operator()(QListWidgetItem *i1,
    QListWidgetItem *i2) const'.

    Qt's own words: https://doc.qt.io/qt-6/qlistmodellessthan.html#operator()

    Parameters
    ----------

    i1 : Optional[QListWidgetItem]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    i2 : Optional[QListWidgetItem]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  bool QListModelLessThan::operator()(QListWidgetItem *i1,
    #      QListWidgetItem *i2) const
    return self.uglySide.call(
        'ritual_ZNK18QListModelLessThanclEP15QListWidgetItemS1_',
        self._addressOf(i1), self._addressOf(i2),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QListModelLessThan::QListModelLessThan()', which is called at the first
    use.

    Qt's own words:
    https://doc.qt.io/qt-6/qlistmodellessthan.html#QListModelLessThan
    """
    #  QListModelLessThan::QListModelLessThan()
    self._noteCreation(QListModelLessThan, lambda: Rituals.callFrom(
        'QtWidgets', 'ritual_ZN18QListModelLessThanC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QListModelLessThan) -> None:
    """
    Notes what was given, for Qt's
    'QListModelLessThan::QListModelLessThan(const QListModelLessThan
    &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qlistmodellessthan.html#QListModelLessThan

    Parameters
    ----------

    other : QListModelLessThan
      Passed on as a value: Qt reads the C++ QListModelLessThan, which stays
      Python's own.
    """
    #  QListModelLessThan::QListModelLessThan(const QListModelLessThan
    #      &other)
    self._noteCreation(QListModelLessThan, lambda: Rituals.callFrom(
        'QtWidgets', 'ritual_ZN18QListModelLessThanC1ERKS_',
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
