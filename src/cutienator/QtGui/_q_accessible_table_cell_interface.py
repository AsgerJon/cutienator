"""
QAccessibleTableCellInterface binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtGui/qaccessible.h, Qt 6.12.0. Changes made here are lost, save
#  '__ugly_class__', written by hand on 2026-12-24, and kept by hand; see
#  bin/dev_tooling/by_hand.txt.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload

from ..cute import AbstractCute, CuteMixin, MetaCute
from ..occult import Rituals, SoughtUgly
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
  #  It goes with the QAccessibleInterface that gave it (2026-12-24, the
  #  ledger's P269).
  __ugly_class__ = SoughtUgly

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

  @AbstractCute
  def isSelected(self) -> bool:
    """
    Qt's 'bool QAccessibleTableCellInterface::isSelected() const', an
    abstract method: a class built on QAccessibleTableCellInterface writes
    it, and Qt calls what it wrote. No object is made of a class that leaves
    it unwritten; see 'AbstractCute'. Called on an eldritch object, one Qt
    made of a class of its own that writes the method in C++, it calls Qt.

    Qt's own words:
    https://doc.qt.io/qt-6/qaccessibletablecellinterface.html#isSelected

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program built on
      QAccessibleTableCellInterface, as 'super().isSelected()': Qt has no
      'isSelected' of its own to run.
    """
    #  bool QAccessibleTableCellInterface::isSelected() const
    if self.uglySide.isOurs():
      infoSpec = """Qt's QAccessibleTableCellInterface has no 'isSelected'
      of its own: it is an abstract method, which '%s' writes itself."""
      info = infoSpec % type(self).__name__
      raise NotImplementedError(' '.join(info.split()))
    return self.uglySide.call(
        'ritual_ZNK29QAccessibleTableCellInterface10isSelectedEv',
    )

  @AbstractCute
  def columnHeaderCells(self) -> QList[QAccessibleInterface]:
    """
    Qt's 'QList<QAccessibleInterface *>
    QAccessibleTableCellInterface::columnHeaderCells() const', an abstract
    method: a class built on QAccessibleTableCellInterface writes it, and Qt
    calls what it wrote. No object is made of a class that leaves it
    unwritten; see 'AbstractCute'. Called on an eldritch object, one Qt made
    of a class of its own that writes the method in C++, it calls Qt.

    Qt's own words:
    https://doc.qt.io/qt-6/qaccessibletablecellinterface.html

    Returns
    -------

    QList[QAccessibleInterface]
      A new cute list around the copy Qt gave back. Python owns it.

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program built on
      QAccessibleTableCellInterface, as 'super().columnHeaderCells()': Qt has
      no 'columnHeaderCells' of its own to run.
    """
    #  QList<QAccessibleInterface *>
    #      QAccessibleTableCellInterface::columnHeaderCells() const
    if self.uglySide.isOurs():
      infoSpec = """Qt's QAccessibleTableCellInterface has no
      'columnHeaderCells' of its own: it is an abstract method, which '%s'
      writes itself."""
      info = infoSpec % type(self).__name__
      raise NotImplementedError(' '.join(info.split()))
    address = self.uglySide.call(
        'ritual_ZNK29QAccessibleTableCellInterface17columnHeaderCellsEv',
    )
    from . import QAccessibleInterface
    return QList[QAccessibleInterface]._cuteOwning(address)

  @AbstractCute
  def rowHeaderCells(self) -> QList[QAccessibleInterface]:
    """
    Qt's 'QList<QAccessibleInterface *>
    QAccessibleTableCellInterface::rowHeaderCells() const', an abstract
    method: a class built on QAccessibleTableCellInterface writes it, and Qt
    calls what it wrote. No object is made of a class that leaves it
    unwritten; see 'AbstractCute'. Called on an eldritch object, one Qt made
    of a class of its own that writes the method in C++, it calls Qt.

    Qt's own words:
    https://doc.qt.io/qt-6/qaccessibletablecellinterface.html#rowHeaderCells

    Returns
    -------

    QList[QAccessibleInterface]
      A new cute list around the copy Qt gave back. Python owns it.

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program built on
      QAccessibleTableCellInterface, as 'super().rowHeaderCells()': Qt has no
      'rowHeaderCells' of its own to run.
    """
    #  QList<QAccessibleInterface *>
    #      QAccessibleTableCellInterface::rowHeaderCells() const
    if self.uglySide.isOurs():
      infoSpec = """Qt's QAccessibleTableCellInterface has no
      'rowHeaderCells' of its own: it is an abstract method, which '%s'
      writes itself."""
      info = infoSpec % type(self).__name__
      raise NotImplementedError(' '.join(info.split()))
    address = self.uglySide.call(
        'ritual_ZNK29QAccessibleTableCellInterface14rowHeaderCellsEv',
    )
    from . import QAccessibleInterface
    return QList[QAccessibleInterface]._cuteOwning(address)

  @AbstractCute
  def columnIndex(self) -> int:
    """
    Qt's 'int QAccessibleTableCellInterface::columnIndex() const', an
    abstract method: a class built on QAccessibleTableCellInterface writes
    it, and Qt calls what it wrote. No object is made of a class that leaves
    it unwritten; see 'AbstractCute'. Called on an eldritch object, one Qt
    made of a class of its own that writes the method in C++, it calls Qt.

    Qt's own words:
    https://doc.qt.io/qt-6/qaccessibletablecellinterface.html#columnIndex

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program built on
      QAccessibleTableCellInterface, as 'super().columnIndex()': Qt has no
      'columnIndex' of its own to run.
    """
    #  int QAccessibleTableCellInterface::columnIndex() const
    if self.uglySide.isOurs():
      infoSpec = """Qt's QAccessibleTableCellInterface has no
      'columnIndex' of its own: it is an abstract method, which '%s'
      writes itself."""
      info = infoSpec % type(self).__name__
      raise NotImplementedError(' '.join(info.split()))
    return self.uglySide.call(
        'ritual_ZNK29QAccessibleTableCellInterface11columnIndexEv',
    )

  @AbstractCute
  def rowIndex(self) -> int:
    """
    Qt's 'int QAccessibleTableCellInterface::rowIndex() const', an abstract
    method: a class built on QAccessibleTableCellInterface writes it, and Qt
    calls what it wrote. No object is made of a class that leaves it
    unwritten; see 'AbstractCute'. Called on an eldritch object, one Qt made
    of a class of its own that writes the method in C++, it calls Qt.

    Qt's own words:
    https://doc.qt.io/qt-6/qaccessibletablecellinterface.html#rowIndex

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program built on
      QAccessibleTableCellInterface, as 'super().rowIndex()': Qt has no
      'rowIndex' of its own to run.
    """
    #  int QAccessibleTableCellInterface::rowIndex() const
    if self.uglySide.isOurs():
      infoSpec = """Qt's QAccessibleTableCellInterface has no 'rowIndex'
      of its own: it is an abstract method, which '%s' writes itself."""
      info = infoSpec % type(self).__name__
      raise NotImplementedError(' '.join(info.split()))
    return self.uglySide.call(
        'ritual_ZNK29QAccessibleTableCellInterface8rowIndexEv',
    )

  @AbstractCute
  def columnExtent(self) -> int:
    """
    Qt's 'int QAccessibleTableCellInterface::columnExtent() const', an
    abstract method: a class built on QAccessibleTableCellInterface writes
    it, and Qt calls what it wrote. No object is made of a class that leaves
    it unwritten; see 'AbstractCute'. Called on an eldritch object, one Qt
    made of a class of its own that writes the method in C++, it calls Qt.

    Qt's own words:
    https://doc.qt.io/qt-6/qaccessibletablecellinterface.html#columnExtent

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program built on
      QAccessibleTableCellInterface, as 'super().columnExtent()': Qt has no
      'columnExtent' of its own to run.
    """
    #  int QAccessibleTableCellInterface::columnExtent() const
    if self.uglySide.isOurs():
      infoSpec = """Qt's QAccessibleTableCellInterface has no
      'columnExtent' of its own: it is an abstract method, which '%s'
      writes itself."""
      info = infoSpec % type(self).__name__
      raise NotImplementedError(' '.join(info.split()))
    return self.uglySide.call(
        'ritual_ZNK29QAccessibleTableCellInterface12columnExtentEv',
    )

  @AbstractCute
  def rowExtent(self) -> int:
    """
    Qt's 'int QAccessibleTableCellInterface::rowExtent() const', an abstract
    method: a class built on QAccessibleTableCellInterface writes it, and Qt
    calls what it wrote. No object is made of a class that leaves it
    unwritten; see 'AbstractCute'. Called on an eldritch object, one Qt made
    of a class of its own that writes the method in C++, it calls Qt.

    Qt's own words:
    https://doc.qt.io/qt-6/qaccessibletablecellinterface.html#rowExtent

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program built on
      QAccessibleTableCellInterface, as 'super().rowExtent()': Qt has no
      'rowExtent' of its own to run.
    """
    #  int QAccessibleTableCellInterface::rowExtent() const
    if self.uglySide.isOurs():
      infoSpec = """Qt's QAccessibleTableCellInterface has no 'rowExtent'
      of its own: it is an abstract method, which '%s' writes itself."""
      info = infoSpec % type(self).__name__
      raise NotImplementedError(' '.join(info.split()))
    return self.uglySide.call(
        'ritual_ZNK29QAccessibleTableCellInterface9rowExtentEv',
    )

  @AbstractCute
  def table(self) -> Optional[QAccessibleInterface]:
    """
    Qt's 'QAccessibleInterface *QAccessibleTableCellInterface::table()
    const', an abstract method: a class built on
    QAccessibleTableCellInterface writes it, and Qt calls what it wrote. No
    object is made of a class that leaves it unwritten; see 'AbstractCute'.
    Called on an eldritch object, one Qt made of a class of its own that
    writes the method in C++, it calls Qt.

    Qt's own words:
    https://doc.qt.io/qt-6/qaccessibletablecellinterface.html#table

    Returns
    -------

    Optional[QAccessibleInterface]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program built on
      QAccessibleTableCellInterface, as 'super().table()': Qt has no 'table'
      of its own to run.
    """
    #  QAccessibleInterface *QAccessibleTableCellInterface::table() const
    if self.uglySide.isOurs():
      infoSpec = """Qt's QAccessibleTableCellInterface has no 'table' of
      its own: it is an abstract method, which '%s' writes itself."""
      info = infoSpec % type(self).__name__
      raise NotImplementedError(' '.join(info.split()))
    address = self.uglySide.call(
        'ritual_ZNK29QAccessibleTableCellInterface5tableEv',
    )
    from . import QAccessibleInterface
    return QAccessibleInterface._cuteAt(address)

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
