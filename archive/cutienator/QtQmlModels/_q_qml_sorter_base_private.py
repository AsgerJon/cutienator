"""
QQmlSorterBasePrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQmlModels/6.12.0/QtQmlModels/private/qqmlsorterbase_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means QQmlSorterBasePrivate to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..occult import Rituals
from ..QtCore import Qt, QObjectPrivate

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from . import QQmlSorterBase


class QQmlSorterBasePrivate(QObjectPrivate):
  """
  The cute side of Qt's QQmlSorterBasePrivate: a plain Python object standing
  in front of one C++ QQmlSorterBasePrivate.

  It is built on the cute 'QObjectPrivate', as Qt's QQmlSorterBasePrivate is
  built on Qt's QObjectPrivate, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QQmlSorterBasePrivate that has a ritual and that
  Python can call so far, 1 name in all: 'q_func'. It can be made from
  Python, in 1 way; see '__init__'. The data members of Qt's
  QQmlSorterBasePrivate that Python can read are attributes, 4 in all:
  'm_enabled', 'm_sortOrder', 'm_sorterPriority', 'm_sortColumn'; see the
  section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'const QQmlSorterBase *QQmlSorterBasePrivate::q_func() const': takes
    in Python what 'QQmlSorterBase *QQmlSorterBasePrivate::q_func()' takes.
  - Qt's 'QQmlSorterBasePrivate::~QQmlSorterBasePrivate()': the destructor:
    Python never removes a C++ QQmlSorterBasePrivate.

  What to expect
  --------------

  - The C++ QQmlSorterBasePrivate is created at the first use, not by
    'QQmlSorterBasePrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QQmlSorterBasePrivate.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQmlSorterBasePrivate'

  #  A C++ QQmlSorterBasePrivate Python makes is of a Cute++ class, in which
  #  Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QQmlSorterBasePrivate'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQmlSorterBasePrivate, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  m_enabled = Field()
  m_sortOrder = Field()
  m_sorterPriority = Field()
  m_sortColumn = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_enabled.GET
  def _getM_enabled(self) -> bool:
    """
    Reads Qt's data member 'bool QQmlSorterBasePrivate::m_enabled'.
    """
    #  reads the data member bool QQmlSorterBasePrivate::m_enabled
    return self.uglySide.call('ritual_get_21QQmlSorterBasePrivate9m_enabled')

  @m_sortOrder.GET
  def _getM_sortOrder(self) -> Qt.SortOrder:
    """
    Reads Qt's data member 'Qt::SortOrder
    QQmlSorterBasePrivate::m_sortOrder'.
    """
    #  reads the data member Qt::SortOrder QQmlSorterBasePrivate::m_sortOrder
    return Qt.SortOrder(self.uglySide.call(
        'ritual_get_21QQmlSorterBasePrivate11m_sortOrder',
    ))

  @m_sorterPriority.GET
  def _getM_sorterPriority(self) -> int:
    """
    Reads Qt's data member 'int QQmlSorterBasePrivate::m_sorterPriority'.
    """
    #  reads the data member int QQmlSorterBasePrivate::m_sorterPriority
    return self.uglySide.call(
        'ritual_get_21QQmlSorterBasePrivate16m_sorterPriority',
    )

  @m_sortColumn.GET
  def _getM_sortColumn(self) -> int:
    """
    Reads Qt's data member 'int QQmlSorterBasePrivate::m_sortColumn'.
    """
    #  reads the data member int QQmlSorterBasePrivate::m_sortColumn
    return self.uglySide.call(
        'ritual_get_21QQmlSorterBasePrivate12m_sortColumn',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_enabled.SET
  def _setM_enabled(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQmlSorterBasePrivate::m_enabled'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_enabled', value, bool)
    #  writes the data member bool QQmlSorterBasePrivate::m_enabled
    self.uglySide.call('ritual_set_21QQmlSorterBasePrivate9m_enabled', value)

  @m_sortOrder.SET
  def _setM_sortOrder(self, value: Qt.SortOrder) -> None:
    """
    Writes Qt's data member 'Qt::SortOrder
    QQmlSorterBasePrivate::m_sortOrder'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    if not isinstance(value, Qt.SortOrder):
      raise TypeException('m_sortOrder', value, Qt.SortOrder)
    #  writes the data member Qt::SortOrder
    #      QQmlSorterBasePrivate::m_sortOrder
    self.uglySide.call(
        'ritual_set_21QQmlSorterBasePrivate11m_sortOrder', value.value,
    )

  @m_sorterPriority.SET
  def _setM_sorterPriority(self, value: int) -> None:
    """
    Writes Qt's data member 'int QQmlSorterBasePrivate::m_sorterPriority'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_sorterPriority', value, int)
    #  writes the data member int QQmlSorterBasePrivate::m_sorterPriority
    self.uglySide.call(
        'ritual_set_21QQmlSorterBasePrivate16m_sorterPriority', value,
    )

  @m_sortColumn.SET
  def _setM_sortColumn(self, value: int) -> None:
    """
    Writes Qt's data member 'int QQmlSorterBasePrivate::m_sortColumn'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_sortColumn', value, int)
    #  writes the data member int QQmlSorterBasePrivate::m_sortColumn
    self.uglySide.call(
        'ritual_set_21QQmlSorterBasePrivate12m_sortColumn', value,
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
    'QQmlSorterBasePrivate::QQmlSorterBasePrivate()', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlsorterbaseprivate.html#QQmlSorterBasePrivate
    """
    #  QQmlSorterBasePrivate::QQmlSorterBasePrivate()
    self._noteCreation(QQmlSorterBasePrivate, lambda: Rituals.callFrom(
        'QtQmlModels', 'ritual_ZN21QQmlSorterBasePrivateC1Ev',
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

  def q_func(self) -> Optional[QQmlSorterBase]:
    """
    Calls Qt's 'QQmlSorterBase *QQmlSorterBasePrivate::q_func()'.

    Qt's own words: https://doc.qt.io/qt-6/qqmlsorterbaseprivate.html#q_func

    Returns
    -------

    Optional[QQmlSorterBase]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QQmlSorterBase *QQmlSorterBasePrivate::q_func()
    address = self.uglySide.call('ritual_ZN21QQmlSorterBasePrivate6q_funcEv')
    from . import QQmlSorterBase
    return QQmlSorterBase._cuteAt(address)
