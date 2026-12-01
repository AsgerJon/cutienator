"""
QWellArray binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtWidgets/6.12.0/QtWidgets/private/qcolorwell_p.h, Qt 6.12.0. Changes made
#  here are lost.
#
#  Qt means QWellArray to be private: it declares the class in a header it
#  calls private. cutienator does not care. Qt hands objects of the class out
#  all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import WAIT
from . import QWidget

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from ..QtCore import QMetaObject, QRect, QSize
  from ..QtGui import QFocusEvent, QKeyEvent, QMouseEvent, QPaintEvent
  from ..QtGui import QPainter
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QFocusEvent = WAIT['QFocusEvent']
  QKeyEvent = WAIT['QKeyEvent']
  QMouseEvent = WAIT['QMouseEvent']
  QPaintEvent = WAIT['QPaintEvent']
  QPainter = WAIT['QPainter']
  QRect = WAIT['QRect']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QWellArray(QWidget):
  """
  The cute side of Qt's QWellArray: a plain Python object standing in front
  of one C++ QWellArray.

  It is built on the cute 'QWidget', as Qt's QWellArray is built on Qt's
  QWidget, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QWellArray that has a ritual and that Python can
  call so far, 32 names in all: 'metaObject', 'currentColumn', 'currentRow',
  'selectedColumn', 'selectedRow', 'setCurrent', 'setSelected', 'sizeHint',
  'cellWidth', 'cellHeight', 'rowAt', 'columnAt', 'rowY', 'columnX',
  'numRows', 'numCols', 'index', 'cellRect', 'gridSize', 'cellGeometry',
  'updateCell', 'selected', 'currentChanged', 'paintCell',
  'paintCellContents', 'mousePressEvent', 'mouseReleaseEvent',
  'keyPressEvent', 'focusInEvent', 'focusOutEvent', 'paintEvent',
  'sendAccessibleChildFocusEvent'. None can be made from Python: one comes
  out of a function of another class that gives one back. The data members of
  Qt's QWellArray that Python can read are attributes, 8 in all: 'nrows',
  'ncols', 'cellw', 'cellh', 'curRow', 'curCol', 'selRow', 'selCol'; see the
  section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *QWellArray::qt_metacast(const char *a0)': one of Qt's own
    inner workings.
  - Qt's 'int QWellArray::qt_metacall(QMetaObject::Call a0, int a1, void
    **a2)': one of Qt's own inner workings.
  - Qt's 'QWellArray::~QWellArray()': the destructor: Python never removes a
    C++ QWellArray.

  What has no ritual
  ------------------

  7 of the 42 functions Qt declares: 2 not a gap; 2 forbidden; 2 leans on
  'QWellArray; 1 the compiler refuses its ritual as it would be written here.

  What to expect
  --------------

  - The C++ QWellArray is created at the first use, not by 'QWellArray(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QWellArray.
  - Qt tells when it has removed the C++ QWellArray. Every call on the cute
    object, and every use of it as an argument, then raises 'RuntimeError',
    and nothing reaches C++.
  - Each name of Qt's QWellArray that has no cute function yet, '__init__',
    'colorChanged', holds a function that raises 'NotImplementedError', and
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
  __qt_class__ = 'QWellArray'
  #  The signals Qt declares in QWellArray, by name; 'MetaCute' makes each a
  #  'Signal'.
  __qt_signals__ = ('selected', 'currentChanged', 'colorChanged')

  #  A C++ QWellArray Python makes is of a C++ class of ours, in which Python
  #  can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QWellArray'

  #  The functions Qt calls itself that QWellArray is the first to declare. A
  #  class of a program built on it can write one anew, and Qt then calls
  #  that. For each name: the key C++ knows the function by, what it gives,
  #  and what it takes.
  __virtual_functions__ = {
      'setCurrent': (
          ('_ZN10QWellArray10setCurrentEii',
           ('nothing', 'nothing', ''),
           (
               ('int', 'number', ''),
               ('int', 'number', ''),
           )),
      ),
      'setSelected': (
          ('_ZN10QWellArray11setSelectedEii',
           ('nothing', 'nothing', ''),
           (
               ('int', 'number', ''),
               ('int', 'number', ''),
           )),
      ),
      'paintCell': (
          ('_ZN10QWellArray9paintCellEP8QPainteriiRK5QRect',
           ('nothing', 'nothing', ''),
           (
               ('address', 'address', 'QtGui:QPainter'),
               ('int', 'number', ''),
               ('int', 'number', ''),
               ('address', 'value', 'QtCore:QRect'),
           )),
      ),
      'paintCellContents': (
          ('_ZN10QWellArray17paintCellContentsEP8QPainteriiRK5QRect',
           ('nothing', 'nothing', ''),
           (
               ('address', 'address', 'QtGui:QPainter'),
               ('int', 'number', ''),
               ('int', 'number', ''),
               ('address', 'value', 'QtCore:QRect'),
           )),
      ),
  }

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QWellArray, each read and written by rituals of
  #  its own. A member that is a value of a class is read in place: what
  #  reading it gives stands for the member itself, so a change made through
  #  it changes this object, as in C++. One that cannot be changed has no
  #  function writing it, and writing it is refused.
  nrows = Field()
  ncols = Field()
  cellw = Field()
  cellh = Field()
  curRow = Field()
  curCol = Field()
  selRow = Field()
  selCol = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @nrows.GET
  def _getNrows(self) -> int:
    """
    Reads Qt's data member 'int QWellArray::nrows'.
    """
    #  reads the data member int QWellArray::nrows
    return self.uglySide.call('ritual_get_10QWellArray5nrows')

  @ncols.GET
  def _getNcols(self) -> int:
    """
    Reads Qt's data member 'int QWellArray::ncols'.
    """
    #  reads the data member int QWellArray::ncols
    return self.uglySide.call('ritual_get_10QWellArray5ncols')

  @cellw.GET
  def _getCellw(self) -> int:
    """
    Reads Qt's data member 'int QWellArray::cellw'.
    """
    #  reads the data member int QWellArray::cellw
    return self.uglySide.call('ritual_get_10QWellArray5cellw')

  @cellh.GET
  def _getCellh(self) -> int:
    """
    Reads Qt's data member 'int QWellArray::cellh'.
    """
    #  reads the data member int QWellArray::cellh
    return self.uglySide.call('ritual_get_10QWellArray5cellh')

  @curRow.GET
  def _getCurRow(self) -> int:
    """
    Reads Qt's data member 'int QWellArray::curRow'.
    """
    #  reads the data member int QWellArray::curRow
    return self.uglySide.call('ritual_get_10QWellArray6curRow')

  @curCol.GET
  def _getCurCol(self) -> int:
    """
    Reads Qt's data member 'int QWellArray::curCol'.
    """
    #  reads the data member int QWellArray::curCol
    return self.uglySide.call('ritual_get_10QWellArray6curCol')

  @selRow.GET
  def _getSelRow(self) -> int:
    """
    Reads Qt's data member 'int QWellArray::selRow'.
    """
    #  reads the data member int QWellArray::selRow
    return self.uglySide.call('ritual_get_10QWellArray6selRow')

  @selCol.GET
  def _getSelCol(self) -> int:
    """
    Reads Qt's data member 'int QWellArray::selCol'.
    """
    #  reads the data member int QWellArray::selCol
    return self.uglySide.call('ritual_get_10QWellArray6selCol')

  def metaObject(self) -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject *QWellArray::metaObject() const'.

    Qt's own words: https://doc.qt.io/qt-6/qwellarray.html#metaObject

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *QWellArray::metaObject() const
    address = self.uglySide.call('ritual_ZNK10QWellArray10metaObjectEv')
    from ..QtCore import QMetaObject
    return QMetaObject._cuteAt(address)

  def currentColumn(self) -> int:
    """
    Calls Qt's 'int QWellArray::currentColumn() const'.

    Qt's own words: https://doc.qt.io/qt-6/qwellarray.html#currentColumn
    """
    #  int QWellArray::currentColumn() const
    return self.uglySide.call('ritual_ZNK10QWellArray13currentColumnEv')

  def currentRow(self) -> int:
    """
    Calls Qt's 'int QWellArray::currentRow() const'.

    Qt's own words: https://doc.qt.io/qt-6/qwellarray.html#currentRow
    """
    #  int QWellArray::currentRow() const
    return self.uglySide.call('ritual_ZNK10QWellArray10currentRowEv')

  def selectedColumn(self) -> int:
    """
    Calls Qt's 'int QWellArray::selectedColumn() const'.

    Qt's own words: https://doc.qt.io/qt-6/qwellarray.html#selectedColumn
    """
    #  int QWellArray::selectedColumn() const
    return self.uglySide.call('ritual_ZNK10QWellArray14selectedColumnEv')

  def selectedRow(self) -> int:
    """
    Calls Qt's 'int QWellArray::selectedRow() const'.

    Qt's own words: https://doc.qt.io/qt-6/qwellarray.html#selectedRow
    """
    #  int QWellArray::selectedRow() const
    return self.uglySide.call('ritual_ZNK10QWellArray11selectedRowEv')

  def sizeHint(self) -> QSize:
    """
    Calls Qt's 'QSize QWellArray::sizeHint() const'.

    Qt's own words: https://doc.qt.io/qt-6/qwellarray.html#sizeHint

    Returns
    -------

    QSize
      A new cute QSize around the copy Qt gave back. Python owns it.
    """
    #  QSize QWellArray::sizeHint() const
    ritual = 'ritual_ZNK10QWellArray8sizeHintEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK10QWellArray8sizeHintEv'
    address = self.uglySide.call(ritual)
    from ..QtCore import QSize
    return QSize._cuteOwning(address)

  def cellWidth(self) -> int:
    """
    Calls Qt's 'int QWellArray::cellWidth() const'.

    Qt's own words: https://doc.qt.io/qt-6/qwellarray.html#cellWidth
    """
    #  int QWellArray::cellWidth() const
    return self.uglySide.call('ritual_ZNK10QWellArray9cellWidthEv')

  def cellHeight(self) -> int:
    """
    Calls Qt's 'int QWellArray::cellHeight() const'.

    Qt's own words: https://doc.qt.io/qt-6/qwellarray.html#cellHeight
    """
    #  int QWellArray::cellHeight() const
    return self.uglySide.call('ritual_ZNK10QWellArray10cellHeightEv')

  @overload(int)
  def rowAt(self, y: int) -> int:
    """
    Calls Qt's 'int QWellArray::rowAt(int y) const'.

    Qt's own words: https://doc.qt.io/qt-6/qwellarray.html#rowAt

    Parameters
    ----------

    y : int
      Passed on as it is.
    """
    #  int QWellArray::rowAt(int y) const
    return self.uglySide.call('ritual_ZNK10QWellArray5rowAtEi', y)

  @overload(int)
  def columnAt(self, x: int) -> int:
    """
    Calls Qt's 'int QWellArray::columnAt(int x) const'.

    Qt's own words: https://doc.qt.io/qt-6/qwellarray.html#columnAt

    Parameters
    ----------

    x : int
      Passed on as it is.
    """
    #  int QWellArray::columnAt(int x) const
    return self.uglySide.call('ritual_ZNK10QWellArray8columnAtEi', x)

  @overload(int)
  def rowY(self, row: int) -> int:
    """
    Calls Qt's 'int QWellArray::rowY(int row) const'.

    Qt's own words: https://doc.qt.io/qt-6/qwellarray.html#rowY

    Parameters
    ----------

    row : int
      Passed on as it is.
    """
    #  int QWellArray::rowY(int row) const
    return self.uglySide.call('ritual_ZNK10QWellArray4rowYEi', row)

  @overload(int)
  def columnX(self, column: int) -> int:
    """
    Calls Qt's 'int QWellArray::columnX(int column) const'.

    Qt's own words: https://doc.qt.io/qt-6/qwellarray.html#columnX

    Parameters
    ----------

    column : int
      Passed on as it is.
    """
    #  int QWellArray::columnX(int column) const
    return self.uglySide.call('ritual_ZNK10QWellArray7columnXEi', column)

  def numRows(self) -> int:
    """
    Calls Qt's 'int QWellArray::numRows() const'.

    Qt's own words: https://doc.qt.io/qt-6/qwellarray.html#numRows
    """
    #  int QWellArray::numRows() const
    return self.uglySide.call('ritual_ZNK10QWellArray7numRowsEv')

  def numCols(self) -> int:
    """
    Calls Qt's 'int QWellArray::numCols() const'.

    Qt's own words: https://doc.qt.io/qt-6/qwellarray.html#numCols
    """
    #  int QWellArray::numCols() const
    return self.uglySide.call('ritual_ZNK10QWellArray7numColsEv')

  def cellRect(self) -> QRect:
    """
    Calls Qt's 'QRect QWellArray::cellRect() const'.

    Qt's own words: https://doc.qt.io/qt-6/qwellarray.html#cellRect

    Returns
    -------

    QRect
      A new cute QRect around the copy Qt gave back. Python owns it.
    """
    #  QRect QWellArray::cellRect() const
    address = self.uglySide.call('ritual_ZNK10QWellArray8cellRectEv')
    from ..QtCore import QRect
    return QRect._cuteOwning(address)

  def gridSize(self) -> QSize:
    """
    Calls Qt's 'QSize QWellArray::gridSize() const'.

    Qt's own words: https://doc.qt.io/qt-6/qwellarray.html#gridSize

    Returns
    -------

    QSize
      A new cute QSize around the copy Qt gave back. Python owns it.
    """
    #  QSize QWellArray::gridSize() const
    address = self.uglySide.call('ritual_ZNK10QWellArray8gridSizeEv')
    from ..QtCore import QSize
    return QSize._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @nrows.SET
  def _setNrows(self, value: int) -> None:
    """
    Writes Qt's data member 'int QWellArray::nrows'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('nrows', value, int)
    #  writes the data member int QWellArray::nrows
    self.uglySide.call('ritual_set_10QWellArray5nrows', value)

  @ncols.SET
  def _setNcols(self, value: int) -> None:
    """
    Writes Qt's data member 'int QWellArray::ncols'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('ncols', value, int)
    #  writes the data member int QWellArray::ncols
    self.uglySide.call('ritual_set_10QWellArray5ncols', value)

  @cellw.SET
  def _setCellw(self, value: int) -> None:
    """
    Writes Qt's data member 'int QWellArray::cellw'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('cellw', value, int)
    #  writes the data member int QWellArray::cellw
    self.uglySide.call('ritual_set_10QWellArray5cellw', value)

  @cellh.SET
  def _setCellh(self, value: int) -> None:
    """
    Writes Qt's data member 'int QWellArray::cellh'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('cellh', value, int)
    #  writes the data member int QWellArray::cellh
    self.uglySide.call('ritual_set_10QWellArray5cellh', value)

  @curRow.SET
  def _setCurRow(self, value: int) -> None:
    """
    Writes Qt's data member 'int QWellArray::curRow'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('curRow', value, int)
    #  writes the data member int QWellArray::curRow
    self.uglySide.call('ritual_set_10QWellArray6curRow', value)

  @curCol.SET
  def _setCurCol(self, value: int) -> None:
    """
    Writes Qt's data member 'int QWellArray::curCol'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('curCol', value, int)
    #  writes the data member int QWellArray::curCol
    self.uglySide.call('ritual_set_10QWellArray6curCol', value)

  @selRow.SET
  def _setSelRow(self, value: int) -> None:
    """
    Writes Qt's data member 'int QWellArray::selRow'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('selRow', value, int)
    #  writes the data member int QWellArray::selRow
    self.uglySide.call('ritual_set_10QWellArray6selRow', value)

  @selCol.SET
  def _setSelCol(self, value: int) -> None:
    """
    Writes Qt's data member 'int QWellArray::selCol'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('selCol', value, int)
    #  writes the data member int QWellArray::selCol
    self.uglySide.call('ritual_set_10QWellArray6selCol', value)

  @overload(int, int)
  def setCurrent(self, row: int, col: int) -> None:
    """
    Calls Qt's 'void QWellArray::setCurrent(int row, int col)'.

    Qt's own words: https://doc.qt.io/qt-6/qwellarray.html#setCurrent

    Parameters
    ----------

    row : int
      Passed on as it is.

    col : int
      Passed on as it is.
    """
    #  void QWellArray::setCurrent(int row, int col)
    self.uglySide.call('ritual_ZN10QWellArray10setCurrentEii', row, col)

  @overload(int, int)
  def setSelected(self, row: int, col: int) -> None:
    """
    Calls Qt's 'void QWellArray::setSelected(int row, int col)'.

    Qt's own words: https://doc.qt.io/qt-6/qwellarray.html#setSelected

    Parameters
    ----------

    row : int
      Passed on as it is.

    col : int
      Passed on as it is.
    """
    #  void QWellArray::setSelected(int row, int col)
    self.uglySide.call('ritual_ZN10QWellArray11setSelectedEii', row, col)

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
    Qt's 'QWellArray::QWellArray(int rows, int cols, QWidget *parent)': leans
    on 'QWellArray::qt_metacall(QMetaObject::Call, int, void**)', which Qt's
    source does not mark for use from outside Qt and has no code for that
    could be taken.
    """
    raise NotImplementedError(
        "'QWellArray.__init__' has no cute function yet. Qt's "
        "'QWellArray::QWellArray(int rows, int cols, QWidget *parent)': "
        "leans on 'QWellArray::qt_metacall(QMetaObject::Call, int, "
        "void**)', which Qt's source does not mark for use from outside Qt "
        "and has no code for that could be taken.")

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

  @overload(int, int)
  def index(self, row: int, col: int) -> int:
    """
    Calls Qt's 'int QWellArray::index(int row, int col)'.

    Qt's own words: https://doc.qt.io/qt-6/qwellarray.html#index

    Parameters
    ----------

    row : int
      Passed on as it is.

    col : int
      Passed on as it is.
    """
    #  int QWellArray::index(int row, int col)
    return self.uglySide.call('ritual_ZN10QWellArray5indexEii', row, col)

  @overload(int, int)
  def cellGeometry(self, row: int, column: int) -> QRect:
    """
    Calls Qt's 'QRect QWellArray::cellGeometry(int row, int column)'.

    Qt's own words: https://doc.qt.io/qt-6/qwellarray.html#cellGeometry

    Parameters
    ----------

    row : int
      Passed on as it is.

    column : int
      Passed on as it is.

    Returns
    -------

    QRect
      A new cute QRect around the copy Qt gave back. Python owns it.
    """
    #  QRect QWellArray::cellGeometry(int row, int column)
    address = self.uglySide.call(
        'ritual_ZN10QWellArray12cellGeometryEii', row, column,
    )
    from ..QtCore import QRect
    return QRect._cuteOwning(address)

  @overload(int, int)
  def updateCell(self, row: int, column: int) -> None:
    """
    Calls Qt's 'void QWellArray::updateCell(int row, int column)'.

    Qt's own words: https://doc.qt.io/qt-6/qwellarray.html#updateCell

    Parameters
    ----------

    row : int
      Passed on as it is.

    column : int
      Passed on as it is.
    """
    #  void QWellArray::updateCell(int row, int column)
    self.uglySide.call('ritual_ZN10QWellArray10updateCellEii', row, column)

  @overload(int, int)
  def selected(self, row: int, col: int) -> None:
    """
    Calls Qt's 'void QWellArray::selected(int row, int col)'.

    Qt's own words: https://doc.qt.io/qt-6/qwellarray.html#selected

    Parameters
    ----------

    row : int
      Passed on as it is.

    col : int
      Passed on as it is.
    """
    #  void QWellArray::selected(int row, int col)
    self.uglySide.call('ritual_ZN10QWellArray8selectedEii', row, col)

  @overload(int, int)
  def currentChanged(self, row: int, col: int) -> None:
    """
    Calls Qt's 'void QWellArray::currentChanged(int row, int col)'.

    Qt's own words: https://doc.qt.io/qt-6/qwellarray.html#currentChanged

    Parameters
    ----------

    row : int
      Passed on as it is.

    col : int
      Passed on as it is.
    """
    #  void QWellArray::currentChanged(int row, int col)
    self.uglySide.call('ritual_ZN10QWellArray14currentChangedEii', row, col)

  @overload(QPainter, int, int, QRect)
  @overload(NoneType, int, int, QRect)
  def paintCell(
      self,
      p: Optional[QPainter],
      row: int,
      col: int,
      rect: QRect,
  ) -> None:
    """
    Calls Qt's 'void QWellArray::paintCell(QPainter *a0, int row, int col,
    const QRect &a3)'.

    Qt's own words: https://doc.qt.io/qt-6/qwellarray.html#paintCell

    Parameters
    ----------

    p : Optional[QPainter]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    row : int
      Passed on as it is.

    col : int
      Passed on as it is.

    rect : QRect
      Passed on as a value: Qt reads the C++ QRect, which stays Python's own.
    """
    #  void QWellArray::paintCell(QPainter *a0, int row, int col, const QRect
    #      &a3)
    ritual = 'ritual_ZN10QWellArray9paintCellEP8QPainteriiRK5QRect'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN10QWellArray9paintCellEP8QPainteriiRK5QRect'
    self.uglySide.call(
        ritual, self._addressOf(p), row, col, self._valueOf(rect),
    )

  @overload(QPainter, int, int, QRect)
  @overload(NoneType, int, int, QRect)
  def paintCellContents(
      self,
      p: Optional[QPainter],
      row: int,
      col: int,
      r: QRect,
  ) -> None:
    """
    Calls Qt's 'void QWellArray::paintCellContents(QPainter *a0, int row, int
    col, const QRect &a3)'.

    Qt's own words: https://doc.qt.io/qt-6/qwellarray.html#paintCellContents

    Parameters
    ----------

    p : Optional[QPainter]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    row : int
      Passed on as it is.

    col : int
      Passed on as it is.

    r : QRect
      Passed on as a value: Qt reads the C++ QRect, which stays Python's own.
    """
    #  void QWellArray::paintCellContents(QPainter *a0, int row, int col,
    #      const QRect &a3)
    ritual = 'ritual_ZN10QWellArray17paintCellContentsEP8QPainteriiRK5QRect'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN10QWellArray17paintCellContentsEP8QPainteriiRK5QRec'
          't')
    self.uglySide.call(
        ritual, self._addressOf(p), row, col, self._valueOf(r),
    )

  @overload(QMouseEvent)
  @overload(NoneType)
  def mousePressEvent(self, e: Optional[QMouseEvent]) -> None:
    """
    Calls Qt's 'void QWellArray::mousePressEvent(QMouseEvent *a0)'.

    Qt's own words: https://doc.qt.io/qt-6/qwellarray.html#mousePressEvent

    Parameters
    ----------

    e : Optional[QMouseEvent]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QWellArray::mousePressEvent(QMouseEvent *a0)
    ritual = 'ritual_ZN10QWellArray15mousePressEventEP11QMouseEvent'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN10QWellArray15mousePressEventEP11QMouseEvent'
    self.uglySide.call(ritual, self._addressOf(e))

  @overload(QMouseEvent)
  @overload(NoneType)
  def mouseReleaseEvent(self, a0: Optional[QMouseEvent]) -> None:
    """
    Calls Qt's 'void QWellArray::mouseReleaseEvent(QMouseEvent *a0)'.

    Qt's own words: https://doc.qt.io/qt-6/qwellarray.html#mouseReleaseEvent

    Parameters
    ----------

    a0 : Optional[QMouseEvent]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QWellArray::mouseReleaseEvent(QMouseEvent *a0)
    ritual = 'ritual_ZN10QWellArray17mouseReleaseEventEP11QMouseEvent'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN10QWellArray17mouseReleaseEventEP11QMouseEvent'
    self.uglySide.call(ritual, self._addressOf(a0))

  @overload(QKeyEvent)
  @overload(NoneType)
  def keyPressEvent(self, e: Optional[QKeyEvent]) -> None:
    """
    Calls Qt's 'void QWellArray::keyPressEvent(QKeyEvent *a0)'.

    Qt's own words: https://doc.qt.io/qt-6/qwellarray.html#keyPressEvent

    Parameters
    ----------

    e : Optional[QKeyEvent]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QWellArray::keyPressEvent(QKeyEvent *a0)
    ritual = 'ritual_ZN10QWellArray13keyPressEventEP9QKeyEvent'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN10QWellArray13keyPressEventEP9QKeyEvent'
    self.uglySide.call(ritual, self._addressOf(e))

  @overload(QFocusEvent)
  @overload(NoneType)
  def focusInEvent(self, a0: Optional[QFocusEvent]) -> None:
    """
    Calls Qt's 'void QWellArray::focusInEvent(QFocusEvent *a0)'.

    Qt's own words: https://doc.qt.io/qt-6/qwellarray.html#focusInEvent

    Parameters
    ----------

    a0 : Optional[QFocusEvent]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QWellArray::focusInEvent(QFocusEvent *a0)
    self.uglySide.call(
        'ritual_ZN10QWellArray12focusInEventEP11QFocusEvent',
        self._addressOf(a0),
    )

  @overload(QFocusEvent)
  @overload(NoneType)
  def focusOutEvent(self, a0: Optional[QFocusEvent]) -> None:
    """
    Calls Qt's 'void QWellArray::focusOutEvent(QFocusEvent *a0)'.

    Qt's own words: https://doc.qt.io/qt-6/qwellarray.html#focusOutEvent

    Parameters
    ----------

    a0 : Optional[QFocusEvent]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QWellArray::focusOutEvent(QFocusEvent *a0)
    ritual = 'ritual_ZN10QWellArray13focusOutEventEP11QFocusEvent'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN10QWellArray13focusOutEventEP11QFocusEvent'
    self.uglySide.call(ritual, self._addressOf(a0))

  @overload(QPaintEvent)
  @overload(NoneType)
  def paintEvent(self, e: Optional[QPaintEvent]) -> None:
    """
    Calls Qt's 'void QWellArray::paintEvent(QPaintEvent *a0)'.

    Qt's own words: https://doc.qt.io/qt-6/qwellarray.html#paintEvent

    Parameters
    ----------

    e : Optional[QPaintEvent]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QWellArray::paintEvent(QPaintEvent *a0)
    ritual = 'ritual_ZN10QWellArray10paintEventEP11QPaintEvent'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN10QWellArray10paintEventEP11QPaintEvent'
    self.uglySide.call(ritual, self._addressOf(e))

  def sendAccessibleChildFocusEvent(self) -> None:
    """
    Calls Qt's 'void QWellArray::sendAccessibleChildFocusEvent()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwellarray.html#sendAccessibleChildFocusEvent
    """
    #  void QWellArray::sendAccessibleChildFocusEvent()
    self.uglySide.call(
        'ritual_ZN10QWellArray29sendAccessibleChildFocusEventEv',
    )

  @staticmethod
  def colorChanged(*__, **_) -> Never:
    """
    Qt's 'void QWellArray::colorChanged(int index, QRgb color)': the compiler
    refuses its ritual as it would be written here: redefinition of 'index'
    with a different type: 'const int' vs 'int'.
    """
    raise NotImplementedError(
        "'QWellArray.colorChanged' has no cute function yet. Qt's 'void "
        "QWellArray::colorChanged(int index, QRgb color)': the compiler "
        "refuses its ritual as it would be written here: redefinition of "
        "'index' with a different type: 'const int' vs 'int'.")
