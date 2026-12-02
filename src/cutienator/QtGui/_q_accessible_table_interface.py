"""
QAccessibleTableInterface binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtGui/qaccessible.h, Qt 6.12.0. Changes made here are lost.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import abstract, overload

from ..cute import CuteMixin, MetaCute, WAIT
from ..QtCore import QList

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from . import QAccessibleInterface, QAccessibleTableModelChangeEvent
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QAccessibleTableModelChangeEvent = WAIT['QAccessibleTableModelChangeEvent']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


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
  'unselectColumn', 'modelChange'. None can be made from Python: one comes
  out of a function of another class that gives one back.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QAccessibleTableInterface::~QAccessibleTableInterface()': the
    destructor: Python never removes a C++ QAccessibleTableInterface.

  What has no ritual
  ------------------

  5 of the 26 functions Qt declares: 4 forbidden; 1 the class is abstract, so
  C++ cannot make one, and the C++ class of ours does not fill in every
  function it leaves open.

  What to expect
  --------------

  - The C++ QAccessibleTableInterface is created at the first use, not by
    'QAccessibleTableInterface(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QAccessibleTableInterface.
  - Each name of Qt's QAccessibleTableInterface that has no cute function
    yet, '__init__', holds a function that raises 'NotImplementedError', and
    its docstring says why.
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

  #  A C++ QAccessibleTableInterface Python makes is of a C++ class of ours,
  #  in which Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QAccessibleTableInterface'

  #  The functions Qt calls itself that QAccessibleTableInterface is the
  #  first to declare and that cannot be handed to Python yet, each as Qt
  #  declares it. A class of a program that writes one of them anew is
  #  refused, since Qt would never call what it wrote; see
  #  'CuteMixin._refuseLeftOut'.
  __virtual_left_out__ = {
      'selectedCells': (
          'QList<QAccessibleInterface *> '
          'QAccessibleTableInterface::selectedCells() const',
      ),
      'selectedColumns': (
          'QList<int> QAccessibleTableInterface::selectedColumns() const',
      ),
      'selectedRows': (
          'QList<int> QAccessibleTableInterface::selectedRows() const',
      ),
  }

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

  @abstract
  def caption(self) -> Optional[QAccessibleInterface]:
    """
    Qt's 'QAccessibleInterface *QAccessibleTableInterface::caption() const',
    an abstract method: a class built on QAccessibleTableInterface writes it,
    and Qt calls what it wrote. worktoy's '@abstract' makes no object of a
    class that leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qaccessibletableinterface.html#caption

    Returns
    -------

    Optional[QAccessibleInterface]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """

  @abstract
  def summary(self) -> Optional[QAccessibleInterface]:
    """
    Qt's 'QAccessibleInterface *QAccessibleTableInterface::summary() const',
    an abstract method: a class built on QAccessibleTableInterface writes it,
    and Qt calls what it wrote. worktoy's '@abstract' makes no object of a
    class that leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qaccessibletableinterface.html#summary

    Returns
    -------

    Optional[QAccessibleInterface]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """

  @overload(int, int)
  @abstract
  def cellAt(self, row: int, column: int) -> Optional[QAccessibleInterface]:
    """
    Qt's 'QAccessibleInterface *QAccessibleTableInterface::cellAt(int row,
    int column) const', an abstract method: a class built on
    QAccessibleTableInterface writes it, and Qt calls what it wrote.
    worktoy's '@abstract' makes no object of a class that leaves it
    unwritten.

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
    """

  @abstract
  def selectedCellCount(self) -> int:
    """
    Qt's 'int QAccessibleTableInterface::selectedCellCount() const', an
    abstract method: a class built on QAccessibleTableInterface writes it,
    and Qt calls what it wrote. worktoy's '@abstract' makes no object of a
    class that leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qaccessibletableinterface.html#selectedCellCount
    """

  def selectedCells(self) -> QList[QAccessibleInterface]:
    """
    Calls Qt's 'QList<QAccessibleInterface *>
    QAccessibleTableInterface::selectedCells() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qaccessibletableinterface.html#selectedCells

    Returns
    -------

    QList[QAccessibleInterface]
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QList<QAccessibleInterface *>
    #      QAccessibleTableInterface::selectedCells() const
    address = self.uglySide.call(
        'ritual_ZNK25QAccessibleTableInterface13selectedCellsEv',
    )
    from . import QAccessibleInterface
    return QList[QAccessibleInterface]._cuteOwning(address)

  @overload(int)
  @abstract
  def columnDescription(self, column: int) -> str:
    """
    Qt's 'QString QAccessibleTableInterface::columnDescription(int column)
    const', an abstract method: a class built on QAccessibleTableInterface
    writes it, and Qt calls what it wrote. worktoy's '@abstract' makes no
    object of a class that leaves it unwritten.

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
    """

  @overload(int)
  @abstract
  def rowDescription(self, row: int) -> str:
    """
    Qt's 'QString QAccessibleTableInterface::rowDescription(int row) const',
    an abstract method: a class built on QAccessibleTableInterface writes it,
    and Qt calls what it wrote. worktoy's '@abstract' makes no object of a
    class that leaves it unwritten.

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
    """

  @abstract
  def selectedColumnCount(self) -> int:
    """
    Qt's 'int QAccessibleTableInterface::selectedColumnCount() const', an
    abstract method: a class built on QAccessibleTableInterface writes it,
    and Qt calls what it wrote. worktoy's '@abstract' makes no object of a
    class that leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qaccessibletableinterface.html#selectedColumnCount
    """

  @abstract
  def selectedRowCount(self) -> int:
    """
    Qt's 'int QAccessibleTableInterface::selectedRowCount() const', an
    abstract method: a class built on QAccessibleTableInterface writes it,
    and Qt calls what it wrote. worktoy's '@abstract' makes no object of a
    class that leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qaccessibletableinterface.html#selectedRowCount
    """

  @abstract
  def columnCount(self) -> int:
    """
    Qt's 'int QAccessibleTableInterface::columnCount() const', an abstract
    method: a class built on QAccessibleTableInterface writes it, and Qt
    calls what it wrote. worktoy's '@abstract' makes no object of a class
    that leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qaccessibletableinterface.html#columnCount
    """

  @abstract
  def rowCount(self) -> int:
    """
    Qt's 'int QAccessibleTableInterface::rowCount() const', an abstract
    method: a class built on QAccessibleTableInterface writes it, and Qt
    calls what it wrote. worktoy's '@abstract' makes no object of a class
    that leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qaccessibletableinterface.html#rowCount
    """

  def selectedColumns(self) -> QList[int]:
    """
    Calls Qt's 'QList<int> QAccessibleTableInterface::selectedColumns()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qaccessibletableinterface.html#selectedColumns

    Returns
    -------

    QList[int]
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QList<int> QAccessibleTableInterface::selectedColumns() const
    address = self.uglySide.call(
        'ritual_ZNK25QAccessibleTableInterface15selectedColumnsEv',
    )
    return QList[int]._cuteOwning(address)

  def selectedRows(self) -> QList[int]:
    """
    Calls Qt's 'QList<int> QAccessibleTableInterface::selectedRows() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qaccessibletableinterface.html#selectedRows

    Returns
    -------

    QList[int]
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QList<int> QAccessibleTableInterface::selectedRows() const
    address = self.uglySide.call(
        'ritual_ZNK25QAccessibleTableInterface12selectedRowsEv',
    )
    return QList[int]._cuteOwning(address)

  @overload(int)
  @abstract
  def isColumnSelected(self, column: int) -> bool:
    """
    Qt's 'bool QAccessibleTableInterface::isColumnSelected(int column)
    const', an abstract method: a class built on QAccessibleTableInterface
    writes it, and Qt calls what it wrote. worktoy's '@abstract' makes no
    object of a class that leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qaccessibletableinterface.html#isColumnSelected

    Parameters
    ----------

    column : int
      Passed on as it is.
    """

  @overload(int)
  @abstract
  def isRowSelected(self, row: int) -> bool:
    """
    Qt's 'bool QAccessibleTableInterface::isRowSelected(int row) const', an
    abstract method: a class built on QAccessibleTableInterface writes it,
    and Qt calls what it wrote. worktoy's '@abstract' makes no object of a
    class that leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qaccessibletableinterface.html#isRowSelected

    Parameters
    ----------

    row : int
      Passed on as it is.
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

  @staticmethod
  def __init__(*__, **_) -> Never:
    """
    Qt's 'QAccessibleTableInterface::QAccessibleTableInterface()': the class
    is abstract, so C++ cannot make one, and the C++ class of ours does not
    fill in every function it leaves open.
    """
    raise NotImplementedError(
        "'QAccessibleTableInterface.__init__' has no cute function yet. "
        "Qt's 'QAccessibleTableInterface::QAccessibleTableInterface()': the "
        "class is abstract, so C++ cannot make one, and the C++ class of "
        "ours does not fill in every function it leaves open.")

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
  @abstract
  def selectRow(self, row: int) -> bool:
    """
    Qt's 'bool QAccessibleTableInterface::selectRow(int row)', an abstract
    method: a class built on QAccessibleTableInterface writes it, and Qt
    calls what it wrote. worktoy's '@abstract' makes no object of a class
    that leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qaccessibletableinterface.html#selectRow

    Parameters
    ----------

    row : int
      Passed on as it is.
    """

  @overload(int)
  @abstract
  def selectColumn(self, column: int) -> bool:
    """
    Qt's 'bool QAccessibleTableInterface::selectColumn(int column)', an
    abstract method: a class built on QAccessibleTableInterface writes it,
    and Qt calls what it wrote. worktoy's '@abstract' makes no object of a
    class that leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qaccessibletableinterface.html#selectColumn

    Parameters
    ----------

    column : int
      Passed on as it is.
    """

  @overload(int)
  @abstract
  def unselectRow(self, row: int) -> bool:
    """
    Qt's 'bool QAccessibleTableInterface::unselectRow(int row)', an abstract
    method: a class built on QAccessibleTableInterface writes it, and Qt
    calls what it wrote. worktoy's '@abstract' makes no object of a class
    that leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qaccessibletableinterface.html#unselectRow

    Parameters
    ----------

    row : int
      Passed on as it is.
    """

  @overload(int)
  @abstract
  def unselectColumn(self, column: int) -> bool:
    """
    Qt's 'bool QAccessibleTableInterface::unselectColumn(int column)', an
    abstract method: a class built on QAccessibleTableInterface writes it,
    and Qt calls what it wrote. worktoy's '@abstract' makes no object of a
    class that leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qaccessibletableinterface.html#unselectColumn

    Parameters
    ----------

    column : int
      Passed on as it is.
    """

  @overload(QAccessibleTableModelChangeEvent)
  @overload(NoneType)
  @abstract
  def modelChange(
      self,
      event: Optional[QAccessibleTableModelChangeEvent],
  ) -> None:
    """
    Qt's 'void
    QAccessibleTableInterface::modelChange(QAccessibleTableModelChangeEvent
    *event)', an abstract method: a class built on QAccessibleTableInterface
    writes it, and Qt calls what it wrote. worktoy's '@abstract' makes no
    object of a class that leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qaccessibletableinterface.html#modelChange

    Parameters
    ----------

    event : Optional[QAccessibleTableModelChangeEvent]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
