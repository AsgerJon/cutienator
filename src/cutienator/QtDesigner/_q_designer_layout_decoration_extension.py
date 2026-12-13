"""
QDesignerLayoutDecorationExtension binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtDesigner/layoutdecoration.h, Qt 6.12.0. Changes made here are lost,
#  save 'currentCell', 'insertWidget', written by hand on 2026-12-06, and
#  '__doc__', '__init__', '__virtual_functions__' (with 'currentCell' and
#  'insertWidget'), written by hand on 2026-12-12 and kept by hand; see
#  bin/dev_tooling/by_hand.txt. Taken out by hand on 2026-12-12:
#  '__virtual_left_out__', whose two functions are among the virtual
#  functions now.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.keenum import Kee

from ..cute import AbstractCute, CuteMixin, CuteNum, MetaCute, WAIT
from ..occult import Rituals
from ..QtCore import QList

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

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
  'currentCell', 'insertWidget'. It can be made from Python, in 1 way; see
  '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's
    'QDesignerLayoutDecorationExtension::~QDesignerLayoutDecorationExtension(
    )': the destructor: Python never removes a C++
    QDesignerLayoutDecorationExtension.

  What has no ritual
  ------------------

  4 of the 21 functions Qt declares: 4 forbidden.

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
  - 'currentCell' and 'insertWidget' are written by hand: the cell, Qt's
    'QPair<int, int>', is a tuple '(row, column)' given back by
    'currentCell', and any sequence of two ints taken by
    'insertWidget(widget, cell)'. Both run the function of an extension Qt
    Designer handed out.
  - A class of a program built on QDesignerLayoutDecorationExtension writes
    a function of '__virtual_functions__' in the shape of the cute function
    of its name: 'currentCell(self)' gives back the tuple '(row, column)',
    two ints; see 'CuteMixin._writeReferences'; and 'insertWidget(self,
    widget, cell)' is handed the widget and the cell as such a tuple, read
    from Qt's 'QPair<int, int>'; see 'pair' in 'CuteMixin._cuteOfHanded'.
    It writes every abstract method, which worktoy holds it to, and these
    two as well, which Qt leaves open too: written by hand, they are no
    '@abstract', so '__init__' refuses a class leaving one unwritten, with
    worktoy's 'MissingImplementation', as worktoy refuses one leaving an
    abstract method unwritten. Qt would otherwise get the cell (0, 0) from
    the first, and the second would put no widget in, quietly.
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
      'currentCell': (
          ('_ZNK34QDesignerLayoutDecorationExtension11currentCellEv',
           ('nothing', 'nothing', ''),
           (
               ('address', 'number given back', 'int'),
               ('address', 'number given back', 'int'),
           )),
      ),
      'insertWidget': (
          ('_ZN34QDesignerLayoutDecorationExtension12insertWidgetEP7QWidget'
           'RKSt4pairIiiE',
           ('nothing', 'nothing', ''),
           (
               ('address', 'address', 'QtWidgets:QWidget'),
               ('address', 'pair', 'int|int'),
           )),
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
  @AbstractCute
  def widgets(self, layout: Optional[QLayout]) -> QList[QWidget]:
    """
    Qt's 'QList<QWidget *>
    QDesignerLayoutDecorationExtension::widgets(QLayout *layout) const', an
    abstract method: a class built on QDesignerLayoutDecorationExtension
    writes it, and Qt calls what it wrote. No object is made of a class that
    leaves it unwritten; see 'AbstractCute'. Called on an eldritch object,
    one Qt made of a class of its own that writes the method in C++, it calls
    Qt.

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

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program built on
      QDesignerLayoutDecorationExtension, as 'super().widgets(layout)': Qt
      has no 'widgets' of its own to run.
    """
    #  QList<QWidget *> QDesignerLayoutDecorationExtension::widgets(QLayout
    #      *layout) const
    if self.uglySide.isOurs():
      infoSpec = """Qt's QDesignerLayoutDecorationExtension has no
      'widgets' of its own: it is an abstract method, which '%s' writes
      itself."""
      info = infoSpec % type(self).__name__
      raise NotImplementedError(' '.join(info.split()))
    address = self.uglySide.call(
        'ritual_ZNK34QDesignerLayoutDecorationExtension7widgetsEP7QLayout',
        self._addressOf(layout),
    )
    from ..QtWidgets import QWidget
    return QList[QWidget]._cuteOwning(address)

  @overload(int)
  @AbstractCute
  def itemInfo(self, index: int) -> QRect:
    """
    Qt's 'QRect QDesignerLayoutDecorationExtension::itemInfo(int index)
    const', an abstract method: a class built on
    QDesignerLayoutDecorationExtension writes it, and Qt calls what it wrote.
    No object is made of a class that leaves it unwritten; see
    'AbstractCute'. Called on an eldritch object, one Qt made of a class of
    its own that writes the method in C++, it calls Qt.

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

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program built on
      QDesignerLayoutDecorationExtension, as 'super().itemInfo(index)': Qt
      has no 'itemInfo' of its own to run.
    """
    #  QRect QDesignerLayoutDecorationExtension::itemInfo(int index) const
    if self.uglySide.isOurs():
      infoSpec = """Qt's QDesignerLayoutDecorationExtension has no
      'itemInfo' of its own: it is an abstract method, which '%s' writes
      itself."""
      info = infoSpec % type(self).__name__
      raise NotImplementedError(' '.join(info.split()))
    address = self.uglySide.call(
        'ritual_ZNK34QDesignerLayoutDecorationExtension8itemInfoEi', index,
    )
    from ..QtCore import QRect
    return QRect._cuteOwning(address)

  @overload(QWidget)
  @overload(NoneType)
  @AbstractCute
  def indexOf(self, widget: Optional[QWidget]) -> int:
    """
    Qt's 'int QDesignerLayoutDecorationExtension::indexOf(QWidget *widget)
    const', an abstract method: a class built on
    QDesignerLayoutDecorationExtension writes it, and Qt calls what it wrote.
    No object is made of a class that leaves it unwritten; see
    'AbstractCute'. Called on an eldritch object, one Qt made of a class of
    its own that writes the method in C++, it calls Qt.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesignerlayoutdecorationextension.html#indexOf

    Parameters
    ----------

    widget : Optional[QWidget]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program built on
      QDesignerLayoutDecorationExtension, as 'super().indexOf(widget)': Qt
      has no 'indexOf' of its own to run.
    """
    #  int QDesignerLayoutDecorationExtension::indexOf(QWidget *widget) const
    if self.uglySide.isOurs():
      infoSpec = """Qt's QDesignerLayoutDecorationExtension has no
      'indexOf' of its own: it is an abstract method, which '%s' writes
      itself."""
      info = infoSpec % type(self).__name__
      raise NotImplementedError(' '.join(info.split()))
    return self.uglySide.call(
        'ritual_ZNK34QDesignerLayoutDecorationExtension7indexOfEP7QWidget',
        self._addressOf(widget),
    )

  @overload(QLayoutItem)
  @AbstractCute
  def indexOf(self, item: Optional[QLayoutItem]) -> int:
    """
    Qt's 'int QDesignerLayoutDecorationExtension::indexOf(QLayoutItem *item)
    const', an abstract method: a class built on
    QDesignerLayoutDecorationExtension writes it, and Qt calls what it wrote.
    No object is made of a class that leaves it unwritten; see
    'AbstractCute'. Called on an eldritch object, one Qt made of a class of
    its own that writes the method in C++, it calls Qt.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesignerlayoutdecorationextension.html#indexOf

    Parameters
    ----------

    item : Optional[QLayoutItem]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program built on
      QDesignerLayoutDecorationExtension, as 'super().indexOf(item)': Qt has
      no 'indexOf' of its own to run.
    """
    #  int QDesignerLayoutDecorationExtension::indexOf(QLayoutItem *item)
    #      const
    if self.uglySide.isOurs():
      infoSpec = """Qt's QDesignerLayoutDecorationExtension has no
      'indexOf' of its own: it is an abstract method, which '%s' writes
      itself."""
      info = infoSpec % type(self).__name__
      raise NotImplementedError(' '.join(info.split()))
    return self.uglySide.call(
        'ritual_ZNK34QDesignerLayoutDecorationExtension7indexOfEP11QLayoutI'
        'tem',
        self._addressOf(item, 'QLayoutItem'),
    )

  @AbstractCute
  def currentInsertMode(self) -> InsertMode:
    """
    Qt's 'InsertMode QDesignerLayoutDecorationExtension::currentInsertMode()
    const', an abstract method: a class built on
    QDesignerLayoutDecorationExtension writes it, and Qt calls what it wrote.
    No object is made of a class that leaves it unwritten; see
    'AbstractCute'. Called on an eldritch object, one Qt made of a class of
    its own that writes the method in C++, it calls Qt.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesignerlayoutdecorationextension.html

    Returns
    -------

    InsertMode
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that 'InsertMode(number)'
      gives.

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program built on
      QDesignerLayoutDecorationExtension, as 'super().currentInsertMode()':
      Qt has no 'currentInsertMode' of its own to run.
    """
    #  InsertMode QDesignerLayoutDecorationExtension::currentInsertMode()
    #      const
    if self.uglySide.isOurs():
      infoSpec = """Qt's QDesignerLayoutDecorationExtension has no
      'currentInsertMode' of its own: it is an abstract method, which '%s'
      writes itself."""
      info = infoSpec % type(self).__name__
      raise NotImplementedError(' '.join(info.split()))
    return QDesignerLayoutDecorationExtension.InsertMode(self.uglySide.call(
        'ritual_ZNK34QDesignerLayoutDecorationExtension17currentInsertModeE'
        'v',
    ))

  @AbstractCute
  def currentIndex(self) -> int:
    """
    Qt's 'int QDesignerLayoutDecorationExtension::currentIndex() const', an
    abstract method: a class built on QDesignerLayoutDecorationExtension
    writes it, and Qt calls what it wrote. No object is made of a class that
    leaves it unwritten; see 'AbstractCute'. Called on an eldritch object,
    one Qt made of a class of its own that writes the method in C++, it calls
    Qt.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesignerlayoutdecorationextension.html

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program built on
      QDesignerLayoutDecorationExtension, as 'super().currentIndex()': Qt has
      no 'currentIndex' of its own to run.
    """
    #  int QDesignerLayoutDecorationExtension::currentIndex() const
    if self.uglySide.isOurs():
      infoSpec = """Qt's QDesignerLayoutDecorationExtension has no
      'currentIndex' of its own: it is an abstract method, which '%s'
      writes itself."""
      info = infoSpec % type(self).__name__
      raise NotImplementedError(' '.join(info.split()))
    return self.uglySide.call(
        'ritual_ZNK34QDesignerLayoutDecorationExtension12currentIndexEv',
    )

  @overload(QPoint)
  @AbstractCute
  def findItemAt(self, pos: QPoint) -> int:
    """
    Qt's 'int QDesignerLayoutDecorationExtension::findItemAt(const QPoint
    &pos) const', an abstract method: a class built on
    QDesignerLayoutDecorationExtension writes it, and Qt calls what it wrote.
    No object is made of a class that leaves it unwritten; see
    'AbstractCute'. Called on an eldritch object, one Qt made of a class of
    its own that writes the method in C++, it calls Qt.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesignerlayoutdecorationextension.html#findItemAt

    Parameters
    ----------

    pos : QPoint
      Passed on as a value: Qt reads the C++ QPoint, which stays Python's
      own.

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program built on
      QDesignerLayoutDecorationExtension, as 'super().findItemAt(pos)': Qt
      has no 'findItemAt' of its own to run.
    """
    #  int QDesignerLayoutDecorationExtension::findItemAt(const QPoint &pos)
    #      const
    if self.uglySide.isOurs():
      infoSpec = """Qt's QDesignerLayoutDecorationExtension has no
      'findItemAt' of its own: it is an abstract method, which '%s' writes
      itself."""
      info = infoSpec % type(self).__name__
      raise NotImplementedError(' '.join(info.split()))
    return self.uglySide.call(
        'ritual_ZNK34QDesignerLayoutDecorationExtension10findItemAtERK6QPoi'
        'nt',
        self._valueOf(pos),
    )

  @overload(int, int)
  @AbstractCute
  def findItemAt(self, row: int, column: int) -> int:
    """
    Qt's 'int QDesignerLayoutDecorationExtension::findItemAt(int row, int
    column) const', an abstract method: a class built on
    QDesignerLayoutDecorationExtension writes it, and Qt calls what it wrote.
    No object is made of a class that leaves it unwritten; see
    'AbstractCute'. Called on an eldritch object, one Qt made of a class of
    its own that writes the method in C++, it calls Qt.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesignerlayoutdecorationextension.html#findItemAt

    Parameters
    ----------

    row : int
      Passed on as it is.

    column : int
      Passed on as it is.

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program built on
      QDesignerLayoutDecorationExtension, as 'super().findItemAt(row,
      column)': Qt has no 'findItemAt' of its own to run.
    """
    #  int QDesignerLayoutDecorationExtension::findItemAt(int row, int
    #      column) const
    if self.uglySide.isOurs():
      infoSpec = """Qt's QDesignerLayoutDecorationExtension has no
      'findItemAt' of its own: it is an abstract method, which '%s' writes
      itself."""
      info = infoSpec % type(self).__name__
      raise NotImplementedError(' '.join(info.split()))
    return self.uglySide.call(
        'ritual_ZNK34QDesignerLayoutDecorationExtension10findItemAtEii',
        row, column,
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
    'QDesignerLayoutDecorationExtension::QDesignerLayoutDecorationExtension(
    )', which is called at the first use. Written by hand on 2026-12-12:
    the C++ object is of the Cute++ class, which fills in every function
    Qt leaves open, 'currentCell' and 'insertWidget' among them.

    The class is abstract: only a class of a program built on it, which
    writes every abstract method, is made. It writes 'currentCell' and
    'insertWidget' as well, which are no worktoy '@abstract' (see their
    docstrings), and a class leaving one of them unwritten is refused
    here, as worktoy refuses one leaving an abstract method unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesignerlayoutdecorationextension.html

    Raises
    ------

    MissingImplementation
      The class of the program leaves 'currentCell' or 'insertWidget'
      unwritten. Qt Designer asks the extension for the cell a widget it
      puts into the layout goes to, and has it put the widget there: the
      C++ object would answer (0, 0), and put nothing in, quietly.
    """
    from worktoy.waitaminute.meta import MissingImplementation
    written, _ = self._findWritten()
    missing = [name for name in ('currentCell', 'insertWidget') if not any(
        self._wroteItself(one, name) for one in written)]
    if missing:
      raise MissingImplementation(type(self), *missing)
    #  QDesignerLayoutDecorationExtension::
    #      QDesignerLayoutDecorationExtension()
    self._noteCreation(
        QDesignerLayoutDecorationExtension, lambda: Rituals.callFrom(
            'QtDesigner',
            'ritual_ZN34QDesignerLayoutDecorationExtensionC1Ev',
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

  @overload(QWidget)
  @overload(NoneType)
  @AbstractCute
  def removeWidget(self, widget: Optional[QWidget]) -> None:
    """
    Qt's 'void QDesignerLayoutDecorationExtension::removeWidget(QWidget
    *widget)', an abstract method: a class built on
    QDesignerLayoutDecorationExtension writes it, and Qt calls what it wrote.
    No object is made of a class that leaves it unwritten; see
    'AbstractCute'. Called on an eldritch object, one Qt made of a class of
    its own that writes the method in C++, it calls Qt.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesignerlayoutdecorationextension.html

    Parameters
    ----------

    widget : Optional[QWidget]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program built on
      QDesignerLayoutDecorationExtension, as 'super().removeWidget(widget)':
      Qt has no 'removeWidget' of its own to run.
    """
    #  void QDesignerLayoutDecorationExtension::removeWidget(QWidget *widget)
    if self.uglySide.isOurs():
      infoSpec = """Qt's QDesignerLayoutDecorationExtension has no
      'removeWidget' of its own: it is an abstract method, which '%s'
      writes itself."""
      info = infoSpec % type(self).__name__
      raise NotImplementedError(' '.join(info.split()))
    self.uglySide.call(
        'ritual_ZN34QDesignerLayoutDecorationExtension12removeWidgetEP7QWid'
        'get',
        self._addressOf(widget),
    )

  @overload(int)
  @AbstractCute
  def insertRow(self, row: int) -> None:
    """
    Qt's 'void QDesignerLayoutDecorationExtension::insertRow(int row)', an
    abstract method: a class built on QDesignerLayoutDecorationExtension
    writes it, and Qt calls what it wrote. No object is made of a class that
    leaves it unwritten; see 'AbstractCute'. Called on an eldritch object,
    one Qt made of a class of its own that writes the method in C++, it calls
    Qt.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesignerlayoutdecorationextension.html#insertRow

    Parameters
    ----------

    row : int
      Passed on as it is.

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program built on
      QDesignerLayoutDecorationExtension, as 'super().insertRow(row)': Qt has
      no 'insertRow' of its own to run.
    """
    #  void QDesignerLayoutDecorationExtension::insertRow(int row)
    if self.uglySide.isOurs():
      infoSpec = """Qt's QDesignerLayoutDecorationExtension has no
      'insertRow' of its own: it is an abstract method, which '%s' writes
      itself."""
      info = infoSpec % type(self).__name__
      raise NotImplementedError(' '.join(info.split()))
    self.uglySide.call(
        'ritual_ZN34QDesignerLayoutDecorationExtension9insertRowEi', row,
    )

  @overload(int)
  @AbstractCute
  def insertColumn(self, column: int) -> None:
    """
    Qt's 'void QDesignerLayoutDecorationExtension::insertColumn(int column)',
    an abstract method: a class built on QDesignerLayoutDecorationExtension
    writes it, and Qt calls what it wrote. No object is made of a class that
    leaves it unwritten; see 'AbstractCute'. Called on an eldritch object,
    one Qt made of a class of its own that writes the method in C++, it calls
    Qt.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesignerlayoutdecorationextension.html

    Parameters
    ----------

    column : int
      Passed on as it is.

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program built on
      QDesignerLayoutDecorationExtension, as 'super().insertColumn(column)':
      Qt has no 'insertColumn' of its own to run.
    """
    #  void QDesignerLayoutDecorationExtension::insertColumn(int column)
    if self.uglySide.isOurs():
      infoSpec = """Qt's QDesignerLayoutDecorationExtension has no
      'insertColumn' of its own: it is an abstract method, which '%s'
      writes itself."""
      info = infoSpec % type(self).__name__
      raise NotImplementedError(' '.join(info.split()))
    self.uglySide.call(
        'ritual_ZN34QDesignerLayoutDecorationExtension12insertColumnEi',
        column,
    )

  @AbstractCute
  def simplify(self) -> None:
    """
    Qt's 'void QDesignerLayoutDecorationExtension::simplify()', an abstract
    method: a class built on QDesignerLayoutDecorationExtension writes it,
    and Qt calls what it wrote. No object is made of a class that leaves it
    unwritten; see 'AbstractCute'. Called on an eldritch object, one Qt made
    of a class of its own that writes the method in C++, it calls Qt.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesignerlayoutdecorationextension.html#simplify

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program built on
      QDesignerLayoutDecorationExtension, as 'super().simplify()': Qt has no
      'simplify' of its own to run.
    """
    #  void QDesignerLayoutDecorationExtension::simplify()
    if self.uglySide.isOurs():
      infoSpec = """Qt's QDesignerLayoutDecorationExtension has no
      'simplify' of its own: it is an abstract method, which '%s' writes
      itself."""
      info = infoSpec % type(self).__name__
      raise NotImplementedError(' '.join(info.split()))
    self.uglySide.call(
        'ritual_ZN34QDesignerLayoutDecorationExtension8simplifyEv',
    )

  @overload(QPoint, int)
  @AbstractCute
  def adjustIndicator(self, pos: QPoint, index: int) -> None:
    """
    Qt's 'void QDesignerLayoutDecorationExtension::adjustIndicator(const
    QPoint &pos, int index)', an abstract method: a class built on
    QDesignerLayoutDecorationExtension writes it, and Qt calls what it wrote.
    No object is made of a class that leaves it unwritten; see
    'AbstractCute'. Called on an eldritch object, one Qt made of a class of
    its own that writes the method in C++, it calls Qt.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesignerlayoutdecorationextension.html

    Parameters
    ----------

    pos : QPoint
      Passed on as a value: Qt reads the C++ QPoint, which stays Python's
      own.

    index : int
      Passed on as it is.

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program built on
      QDesignerLayoutDecorationExtension, as 'super().adjustIndicator(pos,
      index)': Qt has no 'adjustIndicator' of its own to run.
    """
    #  void QDesignerLayoutDecorationExtension::adjustIndicator(const QPoint
    #      &pos, int index)
    if self.uglySide.isOurs():
      infoSpec = """Qt's QDesignerLayoutDecorationExtension has no
      'adjustIndicator' of its own: it is an abstract method, which '%s'
      writes itself."""
      info = infoSpec % type(self).__name__
      raise NotImplementedError(' '.join(info.split()))
    self.uglySide.call(
        'ritual_ZN34QDesignerLayoutDecorationExtension15adjustIndicatorERK6'
        'QPointi',
        self._valueOf(pos), index,
    )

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
    QDesignerLayoutDecorationExtension.

    In Qt it is an abstract method: a class of a program built on
    QDesignerLayoutDecorationExtension writes it, and Qt calls what it
    wrote, in the shape of this function, 'currentCell(self)', giving
    back '(row, column)' (since 2026-12-12, by hand: the Cute++ class
    hands Python the places of the two numbers; see
    '__virtual_functions__'). It is no worktoy '@abstract', which would
    run nothing for an extension Qt Designer made, so '__init__' refuses
    a class that leaves it unwritten, as worktoy refuses one leaving an
    abstract method unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesignerlayoutdecorationextension.html

    Returns
    -------

    tuple
      '(row, column)', two ints.

    Raises
    ------

    NotImplementedError
      Called on an object Python made, of a class of a program built on
      QDesignerLayoutDecorationExtension, as 'super().currentCell()': Qt
      has no 'currentCell' of its own to run.
    """
    import ctypes
    #  QPair<int, int> QDesignerLayoutDecorationExtension::currentCell()
    #      const
    if self.uglySide.isOurs():
      infoSpec = """Qt's QDesignerLayoutDecorationExtension has no
      'currentCell' of its own to run for this '%s', which Python made:
      it is an abstract method, and Qt calls the one a class of the
      program wrote."""
      info = infoSpec % type(self).__name__
      raise NotImplementedError(' '.join(info.split()))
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
    QDesignerLayoutDecorationExtension writes 'insertWidget(self, widget,
    cell)' itself, since Qt has none of its own, and Qt then calls what it
    wrote, with the cell as a tuple of two ints.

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

    NotImplementedError
      Called on an object Python made, of a class of a program built on
      QDesignerLayoutDecorationExtension, as 'super().insertWidget(...)':
      Qt has no 'insertWidget' of its own to run.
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
    if self.uglySide.isOurs():
      infoSpec = """Qt's QDesignerLayoutDecorationExtension has no
      'insertWidget' of its own to run for this '%s', which Python made:
      it is an abstract method, and Qt calls the one a class of the
      program wrote."""
      info = infoSpec % type(self).__name__
      raise NotImplementedError(' '.join(info.split()))
    #  void QDesignerLayoutDecorationExtension::insertWidget(QWidget
    #      *widget, const QPair<int, int> &cell)
    self.uglySide.call(
        'ritual_cute_layout_insert_widget', self._addressOf(widget), row,
        column)
