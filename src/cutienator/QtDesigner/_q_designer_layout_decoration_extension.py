"""
QDesignerLayoutDecorationExtension binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtDesigner/layoutdecoration.h, Qt 6.12.0. Changes made here are lost,
#  save 'currentCell', 'insertWidget', written by hand on 2026-12-06 and
#  kept by hand; see bin/dev_tooling/by_hand.txt.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import abstract, overload
from worktoy.keenum import Kee

from ..cute import CuteMixin, CuteNum, MetaCute, WAIT
from ..QtCore import QList

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from ..QtCore import QPoint, QRect
  from ..QtWidgets import QLayout, QLayoutItem, QWidget
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QLayout = WAIT['QLayout']
  QLayoutItem = WAIT['QLayoutItem']
  QPoint = WAIT['QPoint']
  QWidget = WAIT['QWidget']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QDesignerLayoutDecorationExtension(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QDesignerLayoutDecorationExtension: a plain Python
  object standing in front of one C++ QDesignerLayoutDecorationExtension.

  What exists
  -----------

  Every function of Qt's QDesignerLayoutDecorationExtension that has a ritual
  and that Python can call so far, 13 names in all: 'widgets', 'itemInfo',
  'indexOf', 'currentInsertMode', 'currentIndex', 'removeWidget',
  'insertRow', 'insertColumn', 'simplify', 'findItemAt', 'adjustIndicator',
  'currentCell', 'insertWidget'.
  None can be made from Python: one comes out of a function of another class
  that gives one back.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's
    'QDesignerLayoutDecorationExtension::~QDesignerLayoutDecorationExtension(
    )': the destructor: Python never removes a C++
    QDesignerLayoutDecorationExtension.

  What has no ritual
  ------------------

  5 of the 21 functions Qt declares: 4 forbidden; 1 the class is abstract, so
  C++ cannot make one, and the Cute++ class does not fill in every function
  it leaves open.

  What to expect
  --------------

  - The C++ QDesignerLayoutDecorationExtension is created at the first use,
    not by 'QDesignerLayoutDecorationExtension(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QDesignerLayoutDecorationExtension.
  - Each name of Qt's QDesignerLayoutDecorationExtension that has no cute
    function yet, '__init__', holds a function that raises
    'NotImplementedError', and its docstring says why.
  - 'currentCell' and 'insertWidget' are written by hand: the cell, Qt's
    'QPair<int, int>', is a tuple '(row, column)' given back by
    'currentCell', and any sequence of two ints taken by
    'insertWidget(widget, cell)'. Both run the function of an extension Qt
    Designer handed out; a class of Python built on this one cannot write
    them anew, as '__virtual_left_out__' says.
  """

  #  The enums Qt writes inside QDesignerLayoutDecorationExtension, each a
  #  class in here as in C++, and the names Qt has for the combinations of
  #  its flags enums.

  class InsertMode(CuteNum):
    """
    The enum 'QDesignerLayoutDecorationExtension::InsertMode' of Qt, with the
    3 names Qt gives in it.
    """

    InsertWidgetMode = Kee[int](0)
    InsertRowMode = Kee[int](1)
    InsertColumnMode = Kee[int](2)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QDesignerLayoutDecorationExtension'

  #  A C++ QDesignerLayoutDecorationExtension Python makes is of a Cute++
  #  class, in which Python can take functions over. This ritual hands one
  #  over; see 'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QDesignerLayoutDecorationExtension'

  #  The functions Qt calls itself that QDesignerLayoutDecorationExtension is
  #  the first to declare and that cannot be handed to Python yet, each as Qt
  #  declares it. A class of a program that writes one of them anew is
  #  refused, since Qt would never call what it wrote; see
  #  'CuteMixin._refuseLeftOut'.
  __virtual_left_out__ = {
      'currentCell': (
          'QPair<int, int> '
          'QDesignerLayoutDecorationExtension::currentCell() const',
      ),
      'insertWidget': (
          'void QDesignerLayoutDecorationExtension::insertWidget(QWidget '
          '*, const QPair<int, int> &)',
      ),
  }

  #  The functions Qt calls itself that QDesignerLayoutDecorationExtension is
  #  the first to declare. A class of a program built on it can write one
  #  anew, and Qt then calls that. For each name: the key C++ knows the
  #  function by, what it gives, and what it takes.
  __virtual_functions__ = {
      'widgets': (
          ('_ZNK34QDesignerLayoutDecorationExtension7widgetsEP7QLayout',
           ('address', 'list', 'QList|QtWidgets:QWidget'),
           (
               ('address', 'address', 'QtWidgets:QLayout'),
           )),
      ),
      'itemInfo': (
          ('_ZNK34QDesignerLayoutDecorationExtension8itemInfoEi',
           ('address', 'value', 'QtCore:QRect'),
           (
               ('int', 'number', ''),
           )),
      ),
      'indexOf': (
          ('_ZNK34QDesignerLayoutDecorationExtension7indexOfEP7QWidget',
           ('int', 'number', ''),
           (
               ('address', 'address', 'QtWidgets:QWidget'),
           )),
          ('_ZNK34QDesignerLayoutDecorationExtension7indexOfEP11QLayoutItem',
           ('int', 'number', ''),
           (
               ('address', 'address', 'QtWidgets:QLayoutItem'),
           )),
      ),
      'currentInsertMode': (
          ('_ZNK34QDesignerLayoutDecorationExtension17currentInsertModeEv',
           ('int', 'enum',
            'QtDesigner:QDesignerLayoutDecorationExtension.InsertMode'),
           ()),
      ),
      'currentIndex': (
          ('_ZNK34QDesignerLayoutDecorationExtension12currentIndexEv',
           ('int', 'number', ''),
           ()),
      ),
      'removeWidget': (
          ('_ZN34QDesignerLayoutDecorationExtension12removeWidgetEP7QWidget',
           ('nothing', 'nothing', ''),
           (
               ('address', 'address', 'QtWidgets:QWidget'),
           )),
      ),
      'insertRow': (
          ('_ZN34QDesignerLayoutDecorationExtension9insertRowEi',
           ('nothing', 'nothing', ''),
           (
               ('int', 'number', ''),
           )),
      ),
      'insertColumn': (
          ('_ZN34QDesignerLayoutDecorationExtension12insertColumnEi',
           ('nothing', 'nothing', ''),
           (
               ('int', 'number', ''),
           )),
      ),
      'simplify': (
          ('_ZN34QDesignerLayoutDecorationExtension8simplifyEv',
           ('nothing', 'nothing', ''),
           ()),
      ),
      'findItemAt': (
          ('_ZNK34QDesignerLayoutDecorationExtension10findItemAtERK6QPoint',
           ('int', 'number', ''),
           (
               ('address', 'value', 'QtCore:QPoint'),
           )),
          ('_ZNK34QDesignerLayoutDecorationExtension10findItemAtEii',
           ('int', 'number', ''),
           (
               ('int', 'number', ''),
               ('int', 'number', ''),
           )),
      ),
      'adjustIndicator': (
          ('_ZN34QDesignerLayoutDecorationExtension15adjustIndicatorERK6QPo'
           'inti',
           ('nothing', 'nothing', ''),
           (
               ('address', 'value', 'QtCore:QPoint'),
               ('int', 'number', ''),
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

  @overload(QLayout)
  @overload(NoneType)
  @abstract
  def widgets(self, layout: Optional[QLayout]) -> QList[QWidget]:
    """
    Qt's 'QList<QWidget *>
    QDesignerLayoutDecorationExtension::widgets(QLayout *layout) const', an
    abstract method: a class built on QDesignerLayoutDecorationExtension
    writes it, and Qt calls what it wrote. worktoy's '@abstract' makes no
    object of a class that leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesignerlayoutdecorationextension.html#widgets

    Parameters
    ----------

    layout : Optional[QLayout]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    QList[QWidget]
      A new cute list around the copy Qt gave back. Python owns it.
    """

  @overload(int)
  @abstract
  def itemInfo(self, index: int) -> QRect:
    """
    Qt's 'QRect QDesignerLayoutDecorationExtension::itemInfo(int index)
    const', an abstract method: a class built on
    QDesignerLayoutDecorationExtension writes it, and Qt calls what it wrote.
    worktoy's '@abstract' makes no object of a class that leaves it
    unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesignerlayoutdecorationextension.html#itemInfo

    Parameters
    ----------

    index : int
      Passed on as it is.

    Returns
    -------

    QRect
      A new cute QRect around the copy Qt gave back. Python owns it.
    """

  @overload(QWidget)
  @overload(NoneType)
  @abstract
  def indexOf(self, widget: Optional[QWidget]) -> int:
    """
    Qt's 'int QDesignerLayoutDecorationExtension::indexOf(QWidget *widget)
    const', an abstract method: a class built on
    QDesignerLayoutDecorationExtension writes it, and Qt calls what it wrote.
    worktoy's '@abstract' makes no object of a class that leaves it
    unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesignerlayoutdecorationextension.html#indexOf

    Parameters
    ----------

    widget : Optional[QWidget]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """

  @overload(QLayoutItem)
  @abstract
  def indexOf(self, item: Optional[QLayoutItem]) -> int:
    """
    Qt's 'int QDesignerLayoutDecorationExtension::indexOf(QLayoutItem *item)
    const', an abstract method: a class built on
    QDesignerLayoutDecorationExtension writes it, and Qt calls what it wrote.
    worktoy's '@abstract' makes no object of a class that leaves it
    unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesignerlayoutdecorationextension.html#indexOf

    Parameters
    ----------

    item : Optional[QLayoutItem]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """

  @abstract
  def currentInsertMode(self) -> InsertMode:
    """
    Qt's 'InsertMode QDesignerLayoutDecorationExtension::currentInsertMode()
    const', an abstract method: a class built on
    QDesignerLayoutDecorationExtension writes it, and Qt calls what it wrote.
    worktoy's '@abstract' makes no object of a class that leaves it
    unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesignerlayoutdecorationextension.html

    Returns
    -------

    InsertMode
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that 'InsertMode(number)'
      gives.
    """

  @abstract
  def currentIndex(self) -> int:
    """
    Qt's 'int QDesignerLayoutDecorationExtension::currentIndex() const', an
    abstract method: a class built on QDesignerLayoutDecorationExtension
    writes it, and Qt calls what it wrote. worktoy's '@abstract' makes no
    object of a class that leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesignerlayoutdecorationextension.html
    """

  @overload(QPoint)
  @abstract
  def findItemAt(self, pos: QPoint) -> int:
    """
    Qt's 'int QDesignerLayoutDecorationExtension::findItemAt(const QPoint
    &pos) const', an abstract method: a class built on
    QDesignerLayoutDecorationExtension writes it, and Qt calls what it wrote.
    worktoy's '@abstract' makes no object of a class that leaves it
    unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesignerlayoutdecorationextension.html#findItemAt

    Parameters
    ----------

    pos : QPoint
      Passed on as a value: Qt reads the C++ QPoint, which stays Python's
      own.
    """

  @overload(int, int)
  @abstract
  def findItemAt(self, row: int, column: int) -> int:
    """
    Qt's 'int QDesignerLayoutDecorationExtension::findItemAt(int row, int
    column) const', an abstract method: a class built on
    QDesignerLayoutDecorationExtension writes it, and Qt calls what it wrote.
    worktoy's '@abstract' makes no object of a class that leaves it
    unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesignerlayoutdecorationextension.html#findItemAt

    Parameters
    ----------

    row : int
      Passed on as it is.

    column : int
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
    Qt's
    'QDesignerLayoutDecorationExtension::QDesignerLayoutDecorationExtension(
    )': the class is abstract, so C++ cannot make one, and the Cute++ class
    does not fill in every function it leaves open.
    """
    raise NotImplementedError(
        "'QDesignerLayoutDecorationExtension.__init__' has no cute function "
        "yet. Qt's "
        "'QDesignerLayoutDecorationExtension::QDesignerLayoutDecorationExten"
        "sion()': the class is abstract, so C++ cannot make one, and the "
        "Cute++ class does not fill in every function it leaves open.")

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

  @overload(QWidget)
  @overload(NoneType)
  @abstract
  def removeWidget(self, widget: Optional[QWidget]) -> None:
    """
    Qt's 'void QDesignerLayoutDecorationExtension::removeWidget(QWidget
    *widget)', an abstract method: a class built on
    QDesignerLayoutDecorationExtension writes it, and Qt calls what it wrote.
    worktoy's '@abstract' makes no object of a class that leaves it
    unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesignerlayoutdecorationextension.html

    Parameters
    ----------

    widget : Optional[QWidget]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """

  @overload(int)
  @abstract
  def insertRow(self, row: int) -> None:
    """
    Qt's 'void QDesignerLayoutDecorationExtension::insertRow(int row)', an
    abstract method: a class built on QDesignerLayoutDecorationExtension
    writes it, and Qt calls what it wrote. worktoy's '@abstract' makes no
    object of a class that leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesignerlayoutdecorationextension.html#insertRow

    Parameters
    ----------

    row : int
      Passed on as it is.
    """

  @overload(int)
  @abstract
  def insertColumn(self, column: int) -> None:
    """
    Qt's 'void QDesignerLayoutDecorationExtension::insertColumn(int column)',
    an abstract method: a class built on QDesignerLayoutDecorationExtension
    writes it, and Qt calls what it wrote. worktoy's '@abstract' makes no
    object of a class that leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesignerlayoutdecorationextension.html

    Parameters
    ----------

    column : int
      Passed on as it is.
    """

  @abstract
  def simplify(self) -> None:
    """
    Qt's 'void QDesignerLayoutDecorationExtension::simplify()', an abstract
    method: a class built on QDesignerLayoutDecorationExtension writes it,
    and Qt calls what it wrote. worktoy's '@abstract' makes no object of a
    class that leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesignerlayoutdecorationextension.html#simplify
    """

  @overload(QPoint, int)
  @abstract
  def adjustIndicator(self, pos: QPoint, index: int) -> None:
    """
    Qt's 'void QDesignerLayoutDecorationExtension::adjustIndicator(const
    QPoint &pos, int index)', an abstract method: a class built on
    QDesignerLayoutDecorationExtension writes it, and Qt calls what it wrote.
    worktoy's '@abstract' makes no object of a class that leaves it
    unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesignerlayoutdecorationextension.html

    Parameters
    ----------

    pos : QPoint
      Passed on as a value: Qt reads the C++ QPoint, which stays Python's
      own.

    index : int
      Passed on as it is.
    """

  def currentCell(self) -> tuple:
    """
    Gives the cell of the grid the insertion indicator stands in, as Qt's
    'QPair<int, int> QDesignerLayoutDecorationExtension::currentCell()
    const': the pair Qt gives, the row and the column, as a tuple, as
    'row, column = extension.currentCell()'. Written by hand, on two
    rituals RitualGenerator writes: the one of the function, which gives
    the pair as a new C++ QPair, and the one that removes that QPair once
    its two numbers are read.

    Qt runs the function of the C++ object, an extension Qt Designer made
    and handed out, of a class of its own built on
    QDesignerLayoutDecorationExtension. A class of Python built on
    QDesignerLayoutDecorationExtension cannot write 'currentCell' anew:
    the Cute++ class takes no Python function for it, so Qt would never
    call what was written, and such a class is refused (see
    '__virtual_left_out__').

    Qt's own words:
    https://doc.qt.io/qt-6/qdesignerlayoutdecorationextension.html

    Returns
    -------

    tuple
      '(row, column)', two ints.
    """
    import ctypes
    from ..occult import Rituals
    #  QPair<int, int> QDesignerLayoutDecorationExtension::currentCell()
    #      const
    address = self.uglySide.call(
        'ritual_ZNK34QDesignerLayoutDecorationExtension11currentCellEv')
    try:
      #  QPair<int, int> is a std::pair of two of C's 'int', 'first' and
      #  then 'second', with nothing between them.
      pair = (ctypes.c_int * 2).from_address(address)
      row, column = pair[0], pair[1]
    finally:
      Rituals.callFrom(
          'QtDesigner',
          'ritual_drop_QDesignerLayoutDecorationExtension__QPair_int_int',
          address)
    return row, column

  @overload(QWidget, object)
  @overload(NoneType, object)
  def insertWidget(self, widget: Optional[QWidget], cell: tuple) -> None:
    """
    Puts a widget into the layout at a cell of its grid, as Qt's 'void
    QDesignerLayoutDecorationExtension::insertWidget(QWidget *widget,
    const QPair<int, int> &cell)': the cell is the pair, the row and the
    column, given as a tuple, or any sequence of two ints, as
    'extension.insertWidget(widget, (row, column))'. Written by hand, on
    the hand ritual 'ritual_cute_layout_insert_widget', which makes the
    QPair Qt takes of the two numbers.

    Qt runs the function of the C++ object, an extension Qt Designer made
    and handed out. A class of Python built on
    QDesignerLayoutDecorationExtension cannot write 'insertWidget' anew:
    Qt would never call what was written, and such a class is refused (see
    '__virtual_left_out__').

    Qt's own words:
    https://doc.qt.io/qt-6/qdesignerlayoutdecorationextension.html

    Parameters
    ----------

    widget : Optional[QWidget]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    cell : tuple
      The row and the column, two ints, each passed on as C's 'int'.

    Raises
    ------

    TypeError
      'cell' is not a sequence of two numbers (a set, a dict, str or
      bytes is none), or one of them is no int (a bool among them), which
      C++ refuses for a 'QPair<int, int>'.

    OverflowError
      A number of 'cell' is too large for C's 'int'.
    """
    #  Brought in here: ClassGenerator keeps a function written by hand,
    #  and not a line at the top of the file bringing in for it.
    from collections.abc import Sequence as SequenceType
    from worktoy.waitaminute import TypeException
    #  A sequence, the row first: a set or a dict of two has no order of
    #  its own, and str or bytes is text.
    if isinstance(cell, (str, bytes, bytearray)) or not isinstance(
        cell, SequenceType):
      raise TypeException('cell', cell, tuple)
    if len(cell) != 2:
      infoSpec = """Qt's 'insertWidget' takes the cell as a pair of two
      numbers, the row and the column, and not as %d."""
      raise TypeError(' '.join((infoSpec % len(cell)).split()))
    row, column = cell
    for number in (row, column):
      if not isinstance(number, int) or isinstance(number, bool):
        raise TypeException('cell', number, int)
      if not -2 ** 31 <= number < 2 ** 31:
        infoSpec = """%d is too large for C's 'int', which Qt's
        'insertWidget' takes for the row and the column."""
        raise OverflowError(' '.join((infoSpec % number).split()))
    #  void QDesignerLayoutDecorationExtension::insertWidget(QWidget
    #      *widget, const QPair<int, int> &cell)
    self.uglySide.call(
        'ritual_cute_layout_insert_widget', self._addressOf(widget), row,
        column)
