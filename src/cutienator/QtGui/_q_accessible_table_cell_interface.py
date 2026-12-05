"""
QAccessibleTableCellInterface binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtGui/qaccessible.h, Qt 6.12.0. Changes made here are lost.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import abstract, overload

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals
from ..QtCore import QList

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from . import QAccessibleInterface


class QAccessibleTableCellInterface(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QAccessibleTableCellInterface: a plain Python object
  standing in front of one C++ QAccessibleTableCellInterface.

  What exists
  -----------

  Every function of Qt's QAccessibleTableCellInterface that has a ritual and
  that Python can call so far, 8 names in all: 'isSelected',
  'columnHeaderCells', 'rowHeaderCells', 'columnIndex', 'rowIndex',
  'columnExtent', 'rowExtent', 'table'. It can be made from Python, in 1 way;
  see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QAccessibleTableCellInterface::~QAccessibleTableCellInterface()':
    the destructor: Python never removes a C++ QAccessibleTableCellInterface.

  What has no ritual
  ------------------

  4 of the 14 functions Qt declares: 4 forbidden.

  What to expect
  --------------

  - The C++ QAccessibleTableCellInterface is created at the first use, not by
    'QAccessibleTableCellInterface(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QAccessibleTableCellInterface.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QAccessibleTableCellInterface'

  #  A C++ QAccessibleTableCellInterface Python makes is of a Cute++ class,
  #  in which Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QAccessibleTableCellInterface'

  #  The functions Qt calls itself that QAccessibleTableCellInterface is the
  #  first to declare. A class of a program built on it can write one anew,
  #  and Qt then calls that. For each name: the key C++ knows the function
  #  by, what it gives, and what it takes.
  __virtual_functions__ = {
      'isSelected': (
          ('_ZNK29QAccessibleTableCellInterface10isSelectedEv',
           ('bool', 'number', ''),
           ()),
      ),
      'columnHeaderCells': (
          ('_ZNK29QAccessibleTableCellInterface17columnHeaderCellsEv',
           ('address', 'list', 'QList|QtGui:QAccessibleInterface'),
           ()),
      ),
      'rowHeaderCells': (
          ('_ZNK29QAccessibleTableCellInterface14rowHeaderCellsEv',
           ('address', 'list', 'QList|QtGui:QAccessibleInterface'),
           ()),
      ),
      'columnIndex': (
          ('_ZNK29QAccessibleTableCellInterface11columnIndexEv',
           ('int', 'number', ''),
           ()),
      ),
      'rowIndex': (
          ('_ZNK29QAccessibleTableCellInterface8rowIndexEv',
           ('int', 'number', ''),
           ()),
      ),
      'columnExtent': (
          ('_ZNK29QAccessibleTableCellInterface12columnExtentEv',
           ('int', 'number', ''),
           ()),
      ),
      'rowExtent': (
          ('_ZNK29QAccessibleTableCellInterface9rowExtentEv',
           ('int', 'number', ''),
           ()),
      ),
      'table': (
          ('_ZNK29QAccessibleTableCellInterface5tableEv',
           ('address', 'address', 'QtGui:QAccessibleInterface'),
           ()),
      ),
  }

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @abstract
  def isSelected(self) -> bool:
    """
    Qt's 'bool QAccessibleTableCellInterface::isSelected() const', an
    abstract method: a class built on QAccessibleTableCellInterface writes
    it, and Qt calls what it wrote. worktoy's '@abstract' makes no object of
    a class that leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qaccessibletablecellinterface.html#isSelected
    """

  @abstract
  def columnHeaderCells(self) -> QList[QAccessibleInterface]:
    """
    Qt's 'QList<QAccessibleInterface *>
    QAccessibleTableCellInterface::columnHeaderCells() const', an abstract
    method: a class built on QAccessibleTableCellInterface writes it, and Qt
    calls what it wrote. worktoy's '@abstract' makes no object of a class
    that leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qaccessibletablecellinterface.html

    Returns
    -------

    QList[QAccessibleInterface]
      A new cute list around the copy Qt gave back. Python owns it.
    """

  @abstract
  def rowHeaderCells(self) -> QList[QAccessibleInterface]:
    """
    Qt's 'QList<QAccessibleInterface *>
    QAccessibleTableCellInterface::rowHeaderCells() const', an abstract
    method: a class built on QAccessibleTableCellInterface writes it, and Qt
    calls what it wrote. worktoy's '@abstract' makes no object of a class
    that leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qaccessibletablecellinterface.html#rowHeaderCells

    Returns
    -------

    QList[QAccessibleInterface]
      A new cute list around the copy Qt gave back. Python owns it.
    """

  @abstract
  def columnIndex(self) -> int:
    """
    Qt's 'int QAccessibleTableCellInterface::columnIndex() const', an
    abstract method: a class built on QAccessibleTableCellInterface writes
    it, and Qt calls what it wrote. worktoy's '@abstract' makes no object of
    a class that leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qaccessibletablecellinterface.html#columnIndex
    """

  @abstract
  def rowIndex(self) -> int:
    """
    Qt's 'int QAccessibleTableCellInterface::rowIndex() const', an abstract
    method: a class built on QAccessibleTableCellInterface writes it, and Qt
    calls what it wrote. worktoy's '@abstract' makes no object of a class
    that leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qaccessibletablecellinterface.html#rowIndex
    """

  @abstract
  def columnExtent(self) -> int:
    """
    Qt's 'int QAccessibleTableCellInterface::columnExtent() const', an
    abstract method: a class built on QAccessibleTableCellInterface writes
    it, and Qt calls what it wrote. worktoy's '@abstract' makes no object of
    a class that leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qaccessibletablecellinterface.html#columnExtent
    """

  @abstract
  def rowExtent(self) -> int:
    """
    Qt's 'int QAccessibleTableCellInterface::rowExtent() const', an abstract
    method: a class built on QAccessibleTableCellInterface writes it, and Qt
    calls what it wrote. worktoy's '@abstract' makes no object of a class
    that leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qaccessibletablecellinterface.html#rowExtent
    """

  @abstract
  def table(self) -> Optional[QAccessibleInterface]:
    """
    Qt's 'QAccessibleInterface *QAccessibleTableCellInterface::table()
    const', an abstract method: a class built on
    QAccessibleTableCellInterface writes it, and Qt calls what it wrote.
    worktoy's '@abstract' makes no object of a class that leaves it
    unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qaccessibletablecellinterface.html#table

    Returns
    -------

    Optional[QAccessibleInterface]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """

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
    'QAccessibleTableCellInterface::QAccessibleTableCellInterface()', which
    is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qaccessibletablecellinterface.html
    """
    #  QAccessibleTableCellInterface::QAccessibleTableCellInterface()
    self._noteCreation(
        QAccessibleTableCellInterface, lambda: Rituals.callFrom(
            'QtGui', 'ritual_ZN29QAccessibleTableCellInterfaceC1Ev',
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
