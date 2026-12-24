"""
QAccessibleTableInterface binding of the Qt C++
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

from ..cute import AbstractCute, CuteMixin, MetaCute, WAIT
from ..occult import Rituals, SoughtUgly
from ..QtCore import QList

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from . import QAccessibleInterface, QAccessibleTableModelChangeEvent
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QAccessibleTableModelChangeEvent = WAIT['QAccessibleTableModelChangeEvent']


class QAccessibleTableInterface(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QAccessibleTableInterface: a plain Python object
  standing in front of one C++ QAccessibleTableInterface.

  What exists
  -----------

  Every function of Qt's QAccessibleTableInterface that has a ritual and that
  Python can call so far, 20 names in all: 'caption', 'summary', 'cellAt',
  'selectedCellCount', 'selectedCells', 'columnDescription',
  'rowDescription', 'selectedColumnCount', 'selectedRowCount', 'columnCount',
  'rowCount', 'selectedColumns', 'selectedRows', 'isColumnSelected',
  'isRowSelected', 'selectRow', 'selectColumn', 'unselectRow',
  'unselectColumn', 'modelChange'. It can be made from Python, in 1 way; see
  '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QAccessibleTableInterface::~QAccessibleTableInterface()': the
    destructor: Python never removes a C++ QAccessibleTableInterface.

  What has no ritual
  ------------------

  4 of the 26 functions Qt declares: 4 forbidden.

  What to expect
  --------------

  - The C++ QAccessibleTableInterface is created at the first use, not by
    'QAccessibleTableInterface(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken where Qt takes an object by its address, or text as C has
    it, and is passed on as nothing. Whether Qt can do with nothing there is
    as in C++; where it is known to end the program, as for an event, None is
    refused.
  - Python never removes the C++ QAccessibleTableInterface.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QAccessibleTableInterface'
  #  It goes with the QAccessibleInterface that gave it (2026-12-24, the
  #  ledger's P269).
  __ugly_class__ = SoughtUgly

  #  A C++ QAccessibleTableInterface Python makes is of a Cute++ class, in
  #  which Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QAccessibleTableInterface'

  #  The functions Qt calls itself that QAccessibleTableInterface is the
  #  first to declare. A class of a program built on it can write one anew,
  #  and Qt then calls that. For each name: the key C++ knows the function
  #  by, what it gives, and what it takes.
  __virtual_functions__ = {
      'caption': (
          ('_ZNK25QAccessibleTableInterface7captionEv',
           ('address', 'address', 'QtGui:QAccessibleInterface'),
           ()),
      ),
      'summary': (
          ('_ZNK25QAccessibleTableInterface7summaryEv',
           ('address', 'address', 'QtGui:QAccessibleInterface'),
           ()),
      ),
      'cellAt': (
          ('_ZNK25QAccessibleTableInterface6cellAtEii',
           ('address', 'address', 'QtGui:QAccessibleInterface'),
           (
               ('int', 'number', ''),
               ('int', 'number', ''),
           )),
      ),
      'selectedCellCount': (
          ('_ZNK25QAccessibleTableInterface17selectedCellCountEv',
           ('int', 'number', ''),
           ()),
      ),
      'selectedCells': (
          ('_ZNK25QAccessibleTableInterface13selectedCellsEv',
           ('address', 'list', 'QList|QtGui:QAccessibleInterface'),
           ()),
      ),
      'columnDescription': (
          ('_ZNK25QAccessibleTableInterface17columnDescriptionEi',
           ('address', 'text', ''),
           (
               ('int', 'number', ''),
           )),
      ),
      'rowDescription': (
          ('_ZNK25QAccessibleTableInterface14rowDescriptionEi',
           ('address', 'text', ''),
           (
               ('int', 'number', ''),
           )),
      ),
      'selectedColumnCount': (
          ('_ZNK25QAccessibleTableInterface19selectedColumnCountEv',
           ('int', 'number', ''),
           ()),
      ),
      'selectedRowCount': (
          ('_ZNK25QAccessibleTableInterface16selectedRowCountEv',
           ('int', 'number', ''),
           ()),
      ),
      'columnCount': (
          ('_ZNK25QAccessibleTableInterface11columnCountEv',
           ('int', 'number', ''),
           ()),
      ),
      'rowCount': (
          ('_ZNK25QAccessibleTableInterface8rowCountEv',
           ('int', 'number', ''),
           ()),
      ),
      'selectedColumns': (
          ('_ZNK25QAccessibleTableInterface15selectedColumnsEv',
           ('address', 'list', 'QList|number:int'),
           ()),
      ),
      'selectedRows': (
          ('_ZNK25QAccessibleTableInterface12selectedRowsEv',
           ('address', 'list', 'QList|number:int'),
           ()),
      ),
      'isColumnSelected': (
          ('_ZNK25QAccessibleTableInterface16isColumnSelectedEi',
           ('bool', 'number', ''),
           (
               ('int', 'number', ''),
           )),
      ),
      'isRowSelected': (
          ('_ZNK25QAccessibleTableInterface13isRowSelectedEi',
           ('bool', 'number', ''),
           (
               ('int', 'number', ''),
           )),
      ),
      'selectRow': (
          ('_ZN25QAccessibleTableInterface9selectRowEi',
           ('bool', 'number', ''),
           (
               ('int', 'number', ''),
           )),
      ),
      'selectColumn': (
          ('_ZN25QAccessibleTableInterface12selectColumnEi',
           ('bool', 'number', ''),
           (
               ('int', 'number', ''),
           )),
      ),
      'unselectRow': (
          ('_ZN25QAccessibleTableInterface11unselectRowEi',
           ('bool', 'number', ''),
           (
               ('int', 'number', ''),
           )),
      ),
      'unselectColumn': (
          ('_ZN25QAccessibleTableInterface14unselectColumnEi',
           ('bool', 'number', ''),
           (
               ('int', 'number', ''),
           )),
      ),
      'modelChange': (
          ('_ZN25QAccessibleTableInterface11modelChangeEP32QAccessibleTable'
           'ModelChangeEvent',
           ('nothing', 'nothing', ''),
           (
               ('address', 'address',
                'QtGui:QAccessibleTableModelChangeEvent'),
           )),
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
  def caption(self) -> Optional[QAccessibleInterface]:
    """
    Qt's 'QAccessibleInterface *QAccessibleTableInterface::caption() const',
    an abstract method: a class built on QAccessibleTableInterface writes it,
    and Qt calls what it wrote. No object is made of a class that leaves it
    unwritten; see 'AbstractCute'. Called on an eldritch object, one Qt made
    of a class of its own that writes the method in C++, it calls Qt.

    Qt's own words:
    https://doc.qt.io/qt-6/qaccessibletableinterface.html#caption

    Returns
    -------

    Optional[QAccessibleInterface]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program built on
      QAccessibleTableInterface, as 'super().caption()': Qt has no 'caption'
      of its own to run.
    """
    #  QAccessibleInterface *QAccessibleTableInterface::caption() const
    if self.uglySide.isOurs():
      infoSpec = """Qt's QAccessibleTableInterface has no 'caption' of its
      own: it is an abstract method, which '%s' writes itself."""
      info = infoSpec % type(self).__name__
      raise NotImplementedError(' '.join(info.split()))
    address = self.uglySide.call(
        'ritual_ZNK25QAccessibleTableInterface7captionEv',
    )
    from . import QAccessibleInterface
    return QAccessibleInterface._cuteAt(address)

  @AbstractCute
  def summary(self) -> Optional[QAccessibleInterface]:
    """
    Qt's 'QAccessibleInterface *QAccessibleTableInterface::summary() const',
    an abstract method: a class built on QAccessibleTableInterface writes it,
    and Qt calls what it wrote. No object is made of a class that leaves it
    unwritten; see 'AbstractCute'. Called on an eldritch object, one Qt made
    of a class of its own that writes the method in C++, it calls Qt.

    Qt's own words:
    https://doc.qt.io/qt-6/qaccessibletableinterface.html#summary

    Returns
    -------

    Optional[QAccessibleInterface]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program built on
      QAccessibleTableInterface, as 'super().summary()': Qt has no 'summary'
      of its own to run.
    """
    #  QAccessibleInterface *QAccessibleTableInterface::summary() const
    if self.uglySide.isOurs():
      infoSpec = """Qt's QAccessibleTableInterface has no 'summary' of its
      own: it is an abstract method, which '%s' writes itself."""
      info = infoSpec % type(self).__name__
      raise NotImplementedError(' '.join(info.split()))
    address = self.uglySide.call(
        'ritual_ZNK25QAccessibleTableInterface7summaryEv',
    )
    from . import QAccessibleInterface
    return QAccessibleInterface._cuteAt(address)

  @overload(int, int)
  @AbstractCute
  def cellAt(self, row: int, column: int) -> Optional[QAccessibleInterface]:
    """
    Qt's 'QAccessibleInterface *QAccessibleTableInterface::cellAt(int row,
    int column) const', an abstract method: a class built on
    QAccessibleTableInterface writes it, and Qt calls what it wrote. No
    object is made of a class that leaves it unwritten; see 'AbstractCute'.
    Called on an eldritch object, one Qt made of a class of its own that
    writes the method in C++, it calls Qt.

    Qt's own words:
    https://doc.qt.io/qt-6/qaccessibletableinterface.html#cellAt

    Parameters
    ----------

    row : int
      Passed on as it is.

    column : int
      Passed on as it is.

    Returns
    -------

    Optional[QAccessibleInterface]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program built on
      QAccessibleTableInterface, as 'super().cellAt(row, column)': Qt has no
      'cellAt' of its own to run.
    """
    #  QAccessibleInterface *QAccessibleTableInterface::cellAt(int row, int
    #      column) const
    if self.uglySide.isOurs():
      infoSpec = """Qt's QAccessibleTableInterface has no 'cellAt' of its
      own: it is an abstract method, which '%s' writes itself."""
      info = infoSpec % type(self).__name__
      raise NotImplementedError(' '.join(info.split()))
    address = self.uglySide.call(
        'ritual_ZNK25QAccessibleTableInterface6cellAtEii', row, column,
    )
    from . import QAccessibleInterface
    return QAccessibleInterface._cuteAt(address)

  @AbstractCute
  def selectedCellCount(self) -> int:
    """
    Qt's 'int QAccessibleTableInterface::selectedCellCount() const', an
    abstract method: a class built on QAccessibleTableInterface writes it,
    and Qt calls what it wrote. No object is made of a class that leaves it
    unwritten; see 'AbstractCute'. Called on an eldritch object, one Qt made
    of a class of its own that writes the method in C++, it calls Qt.

    Qt's own words:
    https://doc.qt.io/qt-6/qaccessibletableinterface.html#selectedCellCount

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program built on
      QAccessibleTableInterface, as 'super().selectedCellCount()': Qt has no
      'selectedCellCount' of its own to run.
    """
    #  int QAccessibleTableInterface::selectedCellCount() const
    if self.uglySide.isOurs():
      infoSpec = """Qt's QAccessibleTableInterface has no
      'selectedCellCount' of its own: it is an abstract method, which '%s'
      writes itself."""
      info = infoSpec % type(self).__name__
      raise NotImplementedError(' '.join(info.split()))
    return self.uglySide.call(
        'ritual_ZNK25QAccessibleTableInterface17selectedCellCountEv',
    )

  @AbstractCute
  def selectedCells(self) -> QList[QAccessibleInterface]:
    """
    Qt's 'QList<QAccessibleInterface *>
    QAccessibleTableInterface::selectedCells() const', an abstract method: a
    class built on QAccessibleTableInterface writes it, and Qt calls what it
    wrote. No object is made of a class that leaves it unwritten; see
    'AbstractCute'. Called on an eldritch object, one Qt made of a class of
    its own that writes the method in C++, it calls Qt.

    Qt's own words:
    https://doc.qt.io/qt-6/qaccessibletableinterface.html#selectedCells

    Returns
    -------

    QList[QAccessibleInterface]
      A new cute list around the copy Qt gave back. Python owns it.

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program built on
      QAccessibleTableInterface, as 'super().selectedCells()': Qt has no
      'selectedCells' of its own to run.
    """
    #  QList<QAccessibleInterface *>
    #      QAccessibleTableInterface::selectedCells() const
    if self.uglySide.isOurs():
      infoSpec = """Qt's QAccessibleTableInterface has no 'selectedCells'
      of its own: it is an abstract method, which '%s' writes itself."""
      info = infoSpec % type(self).__name__
      raise NotImplementedError(' '.join(info.split()))
    address = self.uglySide.call(
        'ritual_ZNK25QAccessibleTableInterface13selectedCellsEv',
    )
    from . import QAccessibleInterface
    return QList[QAccessibleInterface]._cuteOwning(address)

  @overload(int)
  @AbstractCute
  def columnDescription(self, column: int) -> str:
    """
    Qt's 'QString QAccessibleTableInterface::columnDescription(int column)
    const', an abstract method: a class built on QAccessibleTableInterface
    writes it, and Qt calls what it wrote. No object is made of a class that
    leaves it unwritten; see 'AbstractCute'. Called on an eldritch object,
    one Qt made of a class of its own that writes the method in C++, it calls
    Qt.

    Qt's own words:
    https://doc.qt.io/qt-6/qaccessibletableinterface.html#columnDescription

    Parameters
    ----------

    column : int
      Passed on as it is.

    Returns
    -------

    str
      The text Qt gave back.

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program built on
      QAccessibleTableInterface, as 'super().columnDescription(column)': Qt
      has no 'columnDescription' of its own to run.
    """
    #  QString QAccessibleTableInterface::columnDescription(int column) const
    if self.uglySide.isOurs():
      infoSpec = """Qt's QAccessibleTableInterface has no
      'columnDescription' of its own: it is an abstract method, which '%s'
      writes itself."""
      info = infoSpec % type(self).__name__
      raise NotImplementedError(' '.join(info.split()))
    return self.uglySide.call(
        'ritual_ZNK25QAccessibleTableInterface17columnDescriptionEi', column,
    )

  @overload(int)
  @AbstractCute
  def rowDescription(self, row: int) -> str:
    """
    Qt's 'QString QAccessibleTableInterface::rowDescription(int row) const',
    an abstract method: a class built on QAccessibleTableInterface writes it,
    and Qt calls what it wrote. No object is made of a class that leaves it
    unwritten; see 'AbstractCute'. Called on an eldritch object, one Qt made
    of a class of its own that writes the method in C++, it calls Qt.

    Qt's own words:
    https://doc.qt.io/qt-6/qaccessibletableinterface.html#rowDescription

    Parameters
    ----------

    row : int
      Passed on as it is.

    Returns
    -------

    str
      The text Qt gave back.

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program built on
      QAccessibleTableInterface, as 'super().rowDescription(row)': Qt has no
      'rowDescription' of its own to run.
    """
    #  QString QAccessibleTableInterface::rowDescription(int row) const
    if self.uglySide.isOurs():
      infoSpec = """Qt's QAccessibleTableInterface has no 'rowDescription'
      of its own: it is an abstract method, which '%s' writes itself."""
      info = infoSpec % type(self).__name__
      raise NotImplementedError(' '.join(info.split()))
    return self.uglySide.call(
        'ritual_ZNK25QAccessibleTableInterface14rowDescriptionEi', row,
    )

  @AbstractCute
  def selectedColumnCount(self) -> int:
    """
    Qt's 'int QAccessibleTableInterface::selectedColumnCount() const', an
    abstract method: a class built on QAccessibleTableInterface writes it,
    and Qt calls what it wrote. No object is made of a class that leaves it
    unwritten; see 'AbstractCute'. Called on an eldritch object, one Qt made
    of a class of its own that writes the method in C++, it calls Qt.

    Qt's own words:
    https://doc.qt.io/qt-6/qaccessibletableinterface.html#selectedColumnCount

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program built on
      QAccessibleTableInterface, as 'super().selectedColumnCount()': Qt has
      no 'selectedColumnCount' of its own to run.
    """
    #  int QAccessibleTableInterface::selectedColumnCount() const
    if self.uglySide.isOurs():
      infoSpec = """Qt's QAccessibleTableInterface has no
      'selectedColumnCount' of its own: it is an abstract method, which
      '%s' writes itself."""
      info = infoSpec % type(self).__name__
      raise NotImplementedError(' '.join(info.split()))
    return self.uglySide.call(
        'ritual_ZNK25QAccessibleTableInterface19selectedColumnCountEv',
    )

  @AbstractCute
  def selectedRowCount(self) -> int:
    """
    Qt's 'int QAccessibleTableInterface::selectedRowCount() const', an
    abstract method: a class built on QAccessibleTableInterface writes it,
    and Qt calls what it wrote. No object is made of a class that leaves it
    unwritten; see 'AbstractCute'. Called on an eldritch object, one Qt made
    of a class of its own that writes the method in C++, it calls Qt.

    Qt's own words:
    https://doc.qt.io/qt-6/qaccessibletableinterface.html#selectedRowCount

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program built on
      QAccessibleTableInterface, as 'super().selectedRowCount()': Qt has no
      'selectedRowCount' of its own to run.
    """
    #  int QAccessibleTableInterface::selectedRowCount() const
    if self.uglySide.isOurs():
      infoSpec = """Qt's QAccessibleTableInterface has no
      'selectedRowCount' of its own: it is an abstract method, which '%s'
      writes itself."""
      info = infoSpec % type(self).__name__
      raise NotImplementedError(' '.join(info.split()))
    return self.uglySide.call(
        'ritual_ZNK25QAccessibleTableInterface16selectedRowCountEv',
    )

  @AbstractCute
  def columnCount(self) -> int:
    """
    Qt's 'int QAccessibleTableInterface::columnCount() const', an abstract
    method: a class built on QAccessibleTableInterface writes it, and Qt
    calls what it wrote. No object is made of a class that leaves it
    unwritten; see 'AbstractCute'. Called on an eldritch object, one Qt made
    of a class of its own that writes the method in C++, it calls Qt.

    Qt's own words:
    https://doc.qt.io/qt-6/qaccessibletableinterface.html#columnCount

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program built on
      QAccessibleTableInterface, as 'super().columnCount()': Qt has no
      'columnCount' of its own to run.
    """
    #  int QAccessibleTableInterface::columnCount() const
    if self.uglySide.isOurs():
      infoSpec = """Qt's QAccessibleTableInterface has no 'columnCount' of
      its own: it is an abstract method, which '%s' writes itself."""
      info = infoSpec % type(self).__name__
      raise NotImplementedError(' '.join(info.split()))
    return self.uglySide.call(
        'ritual_ZNK25QAccessibleTableInterface11columnCountEv',
    )

  @AbstractCute
  def rowCount(self) -> int:
    """
    Qt's 'int QAccessibleTableInterface::rowCount() const', an abstract
    method: a class built on QAccessibleTableInterface writes it, and Qt
    calls what it wrote. No object is made of a class that leaves it
    unwritten; see 'AbstractCute'. Called on an eldritch object, one Qt made
    of a class of its own that writes the method in C++, it calls Qt.

    Qt's own words:
    https://doc.qt.io/qt-6/qaccessibletableinterface.html#rowCount

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program built on
      QAccessibleTableInterface, as 'super().rowCount()': Qt has no
      'rowCount' of its own to run.
    """
    #  int QAccessibleTableInterface::rowCount() const
    if self.uglySide.isOurs():
      infoSpec = """Qt's QAccessibleTableInterface has no 'rowCount' of
      its own: it is an abstract method, which '%s' writes itself."""
      info = infoSpec % type(self).__name__
      raise NotImplementedError(' '.join(info.split()))
    return self.uglySide.call(
        'ritual_ZNK25QAccessibleTableInterface8rowCountEv',
    )

  @AbstractCute
  def selectedColumns(self) -> QList[int]:
    """
    Qt's 'QList<int> QAccessibleTableInterface::selectedColumns() const', an
    abstract method: a class built on QAccessibleTableInterface writes it,
    and Qt calls what it wrote. No object is made of a class that leaves it
    unwritten; see 'AbstractCute'. Called on an eldritch object, one Qt made
    of a class of its own that writes the method in C++, it calls Qt.

    Qt's own words:
    https://doc.qt.io/qt-6/qaccessibletableinterface.html#selectedColumns

    Returns
    -------

    QList[int]
      A new cute list around the copy Qt gave back. Python owns it.

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program built on
      QAccessibleTableInterface, as 'super().selectedColumns()': Qt has no
      'selectedColumns' of its own to run.
    """
    #  QList<int> QAccessibleTableInterface::selectedColumns() const
    if self.uglySide.isOurs():
      infoSpec = """Qt's QAccessibleTableInterface has no
      'selectedColumns' of its own: it is an abstract method, which '%s'
      writes itself."""
      info = infoSpec % type(self).__name__
      raise NotImplementedError(' '.join(info.split()))
    address = self.uglySide.call(
        'ritual_ZNK25QAccessibleTableInterface15selectedColumnsEv',
    )
    return QList[int]._cuteOwning(address)

  @AbstractCute
  def selectedRows(self) -> QList[int]:
    """
    Qt's 'QList<int> QAccessibleTableInterface::selectedRows() const', an
    abstract method: a class built on QAccessibleTableInterface writes it,
    and Qt calls what it wrote. No object is made of a class that leaves it
    unwritten; see 'AbstractCute'. Called on an eldritch object, one Qt made
    of a class of its own that writes the method in C++, it calls Qt.

    Qt's own words:
    https://doc.qt.io/qt-6/qaccessibletableinterface.html#selectedRows

    Returns
    -------

    QList[int]
      A new cute list around the copy Qt gave back. Python owns it.

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program built on
      QAccessibleTableInterface, as 'super().selectedRows()': Qt has no
      'selectedRows' of its own to run.
    """
    #  QList<int> QAccessibleTableInterface::selectedRows() const
    if self.uglySide.isOurs():
      infoSpec = """Qt's QAccessibleTableInterface has no 'selectedRows'
      of its own: it is an abstract method, which '%s' writes itself."""
      info = infoSpec % type(self).__name__
      raise NotImplementedError(' '.join(info.split()))
    address = self.uglySide.call(
        'ritual_ZNK25QAccessibleTableInterface12selectedRowsEv',
    )
    return QList[int]._cuteOwning(address)

  @overload(int)
  @AbstractCute
  def isColumnSelected(self, column: int) -> bool:
    """
    Qt's 'bool QAccessibleTableInterface::isColumnSelected(int column)
    const', an abstract method: a class built on QAccessibleTableInterface
    writes it, and Qt calls what it wrote. No object is made of a class that
    leaves it unwritten; see 'AbstractCute'. Called on an eldritch object,
    one Qt made of a class of its own that writes the method in C++, it calls
    Qt.

    Qt's own words:
    https://doc.qt.io/qt-6/qaccessibletableinterface.html#isColumnSelected

    Parameters
    ----------

    column : int
      Passed on as it is.

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program built on
      QAccessibleTableInterface, as 'super().isColumnSelected(column)': Qt
      has no 'isColumnSelected' of its own to run.
    """
    #  bool QAccessibleTableInterface::isColumnSelected(int column) const
    if self.uglySide.isOurs():
      infoSpec = """Qt's QAccessibleTableInterface has no
      'isColumnSelected' of its own: it is an abstract method, which '%s'
      writes itself."""
      info = infoSpec % type(self).__name__
      raise NotImplementedError(' '.join(info.split()))
    return self.uglySide.call(
        'ritual_ZNK25QAccessibleTableInterface16isColumnSelectedEi', column,
    )

  @overload(int)
  @AbstractCute
  def isRowSelected(self, row: int) -> bool:
    """
    Qt's 'bool QAccessibleTableInterface::isRowSelected(int row) const', an
    abstract method: a class built on QAccessibleTableInterface writes it,
    and Qt calls what it wrote. No object is made of a class that leaves it
    unwritten; see 'AbstractCute'. Called on an eldritch object, one Qt made
    of a class of its own that writes the method in C++, it calls Qt.

    Qt's own words:
    https://doc.qt.io/qt-6/qaccessibletableinterface.html#isRowSelected

    Parameters
    ----------

    row : int
      Passed on as it is.

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program built on
      QAccessibleTableInterface, as 'super().isRowSelected(row)': Qt has no
      'isRowSelected' of its own to run.
    """
    #  bool QAccessibleTableInterface::isRowSelected(int row) const
    if self.uglySide.isOurs():
      infoSpec = """Qt's QAccessibleTableInterface has no 'isRowSelected'
      of its own: it is an abstract method, which '%s' writes itself."""
      info = infoSpec % type(self).__name__
      raise NotImplementedError(' '.join(info.split()))
    return self.uglySide.call(
        'ritual_ZNK25QAccessibleTableInterface13isRowSelectedEi', row,
    )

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
    'QAccessibleTableInterface::QAccessibleTableInterface()', which is called
    at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qaccessibletableinterface.html
    """
    #  QAccessibleTableInterface::QAccessibleTableInterface()
    self._noteCreation(QAccessibleTableInterface, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN25QAccessibleTableInterfaceC1Ev',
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

  @overload(int)
  @AbstractCute
  def selectRow(self, row: int) -> bool:
    """
    Qt's 'bool QAccessibleTableInterface::selectRow(int row)', an abstract
    method: a class built on QAccessibleTableInterface writes it, and Qt
    calls what it wrote. No object is made of a class that leaves it
    unwritten; see 'AbstractCute'. Called on an eldritch object, one Qt made
    of a class of its own that writes the method in C++, it calls Qt.

    Qt's own words:
    https://doc.qt.io/qt-6/qaccessibletableinterface.html#selectRow

    Parameters
    ----------

    row : int
      Passed on as it is.

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program built on
      QAccessibleTableInterface, as 'super().selectRow(row)': Qt has no
      'selectRow' of its own to run.
    """
    #  bool QAccessibleTableInterface::selectRow(int row)
    if self.uglySide.isOurs():
      infoSpec = """Qt's QAccessibleTableInterface has no 'selectRow' of
      its own: it is an abstract method, which '%s' writes itself."""
      info = infoSpec % type(self).__name__
      raise NotImplementedError(' '.join(info.split()))
    return self.uglySide.call(
        'ritual_ZN25QAccessibleTableInterface9selectRowEi', row,
    )

  @overload(int)
  @AbstractCute
  def selectColumn(self, column: int) -> bool:
    """
    Qt's 'bool QAccessibleTableInterface::selectColumn(int column)', an
    abstract method: a class built on QAccessibleTableInterface writes it,
    and Qt calls what it wrote. No object is made of a class that leaves it
    unwritten; see 'AbstractCute'. Called on an eldritch object, one Qt made
    of a class of its own that writes the method in C++, it calls Qt.

    Qt's own words:
    https://doc.qt.io/qt-6/qaccessibletableinterface.html#selectColumn

    Parameters
    ----------

    column : int
      Passed on as it is.

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program built on
      QAccessibleTableInterface, as 'super().selectColumn(column)': Qt has no
      'selectColumn' of its own to run.
    """
    #  bool QAccessibleTableInterface::selectColumn(int column)
    if self.uglySide.isOurs():
      infoSpec = """Qt's QAccessibleTableInterface has no 'selectColumn'
      of its own: it is an abstract method, which '%s' writes itself."""
      info = infoSpec % type(self).__name__
      raise NotImplementedError(' '.join(info.split()))
    return self.uglySide.call(
        'ritual_ZN25QAccessibleTableInterface12selectColumnEi', column,
    )

  @overload(int)
  @AbstractCute
  def unselectRow(self, row: int) -> bool:
    """
    Qt's 'bool QAccessibleTableInterface::unselectRow(int row)', an abstract
    method: a class built on QAccessibleTableInterface writes it, and Qt
    calls what it wrote. No object is made of a class that leaves it
    unwritten; see 'AbstractCute'. Called on an eldritch object, one Qt made
    of a class of its own that writes the method in C++, it calls Qt.

    Qt's own words:
    https://doc.qt.io/qt-6/qaccessibletableinterface.html#unselectRow

    Parameters
    ----------

    row : int
      Passed on as it is.

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program built on
      QAccessibleTableInterface, as 'super().unselectRow(row)': Qt has no
      'unselectRow' of its own to run.
    """
    #  bool QAccessibleTableInterface::unselectRow(int row)
    if self.uglySide.isOurs():
      infoSpec = """Qt's QAccessibleTableInterface has no 'unselectRow' of
      its own: it is an abstract method, which '%s' writes itself."""
      info = infoSpec % type(self).__name__
      raise NotImplementedError(' '.join(info.split()))
    return self.uglySide.call(
        'ritual_ZN25QAccessibleTableInterface11unselectRowEi', row,
    )

  @overload(int)
  @AbstractCute
  def unselectColumn(self, column: int) -> bool:
    """
    Qt's 'bool QAccessibleTableInterface::unselectColumn(int column)', an
    abstract method: a class built on QAccessibleTableInterface writes it,
    and Qt calls what it wrote. No object is made of a class that leaves it
    unwritten; see 'AbstractCute'. Called on an eldritch object, one Qt made
    of a class of its own that writes the method in C++, it calls Qt.

    Qt's own words:
    https://doc.qt.io/qt-6/qaccessibletableinterface.html#unselectColumn

    Parameters
    ----------

    column : int
      Passed on as it is.

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program built on
      QAccessibleTableInterface, as 'super().unselectColumn(column)': Qt has
      no 'unselectColumn' of its own to run.
    """
    #  bool QAccessibleTableInterface::unselectColumn(int column)
    if self.uglySide.isOurs():
      infoSpec = """Qt's QAccessibleTableInterface has no 'unselectColumn'
      of its own: it is an abstract method, which '%s' writes itself."""
      info = infoSpec % type(self).__name__
      raise NotImplementedError(' '.join(info.split()))
    return self.uglySide.call(
        'ritual_ZN25QAccessibleTableInterface14unselectColumnEi', column,
    )

  @overload(QAccessibleTableModelChangeEvent)
  @AbstractCute
  def modelChange(
      self,
      event: QAccessibleTableModelChangeEvent,
  ) -> None:
    """
    Qt's 'void
    QAccessibleTableInterface::modelChange(QAccessibleTableModelChangeEvent
    *event)', an abstract method: a class built on QAccessibleTableInterface
    writes it, and Qt calls what it wrote. No object is made of a class that
    leaves it unwritten; see 'AbstractCute'. Called on an eldritch object,
    one Qt made of a class of its own that writes the method in C++, it calls
    Qt.

    Qt's own words:
    https://doc.qt.io/qt-6/qaccessibletableinterface.html#modelChange

    Parameters
    ----------

    event : QAccessibleTableModelChangeEvent
      Passed on as the address of its C++ object.

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program built on
      QAccessibleTableInterface, as 'super().modelChange(event)': Qt has no
      'modelChange' of its own to run.
    """
    #  void QAccessibleTableInterface::modelChange(
    #      QAccessibleTableModelChangeEvent *event)
    if self.uglySide.isOurs():
      infoSpec = """Qt's QAccessibleTableInterface has no 'modelChange' of
      its own: it is an abstract method, which '%s' writes itself."""
      info = infoSpec % type(self).__name__
      raise NotImplementedError(' '.join(info.split()))
    self.uglySide.call(
        'ritual_ZN25QAccessibleTableInterface11modelChangeEP32QAccessibleTa'
        'bleModelChangeEvent',
        self._addressOf(event),
    )
