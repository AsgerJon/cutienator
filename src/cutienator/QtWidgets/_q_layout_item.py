"""
QLayoutItem binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtWidgets/qlayoutitem.h, Qt 6.12.0. Changes made here are lost, save
#  '__ugly_class__', '_startStanding', written by hand on 2026-12-23, and
#  '_callAs', written by hand on 2026-12-23, and '_findHolderAt', written by
#  hand on 2026-12-23, and '_cuteAnew', '__item_classes__', written by hand
#  on 2026-12-24, and kept by hand; see bin/dev_tooling/by_hand.txt.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import AbstractCute, CuteMixin, MetaCute, WAIT
from ..occult import LayoutUgly, Rituals
from ..QtCore import Qt
from . import QSizePolicy

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, Optional

  from ..QtCore import QRect, QSize
  from . import QLayout, QSpacerItem, QWidget
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QRect = WAIT['QRect']


class QLayoutItem(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QLayoutItem: a plain Python object standing in front
  of one C++ QLayoutItem.

  What exists
  -----------

  Every function of Qt's QLayoutItem that has a ritual and that Python can
  call so far, 17 names in all: 'sizeHint', 'minimumSize', 'maximumSize',
  'expandingDirections', 'setGeometry', 'geometry', 'isEmpty',
  'hasHeightForWidth', 'heightForWidth', 'minimumHeightForWidth',
  'invalidate', 'widget', 'layout', 'spacerItem', 'alignment',
  'setAlignment', 'controlTypes'. It can be made from Python, in 1 way; see
  '__init__'. The data members of Qt's QLayoutItem that Python can read are
  attributes, 1 in all: 'align'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QLayoutItem::~QLayoutItem()': the destructor: Python never removes
    a C++ QLayoutItem.

  What to expect
  --------------

  - The C++ QLayoutItem is created at the first use, not by
    'QLayoutItem(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QLayoutItem, but one taken out of a layout,
    as by 'takeAt', goes with its cute object; a layout is removed by Qt.
  - One for a widget that is gone raises 'RuntimeError' where Qt would read
    through that, and its 'widget()' gives None.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QLayoutItem'

  #  A C++ QLayoutItem Python makes is of a Cute++ class, in which Python can
  #  take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QLayoutItem'

  #  What stands for its C++ object knows when Qt has removed it, or its
  #  widget, and which layout it is in. By hand on 2026-12-23 (the ledger's
  #  P223 and P227).
  __ugly_class__ = LayoutUgly

  #  The functions Qt calls itself that QLayoutItem is the first to declare.
  #  A class of a program built on it can write one anew, and Qt then calls
  #  that. For each name: the key C++ knows the function by, what it gives,
  #  and what it takes.
  __virtual_functions__ = {
      'sizeHint': (
          ('_ZNK11QLayoutItem8sizeHintEv',
           ('address', 'value', 'QtCore:QSize'),
           ()),
      ),
      'minimumSize': (
          ('_ZNK11QLayoutItem11minimumSizeEv',
           ('address', 'value', 'QtCore:QSize'),
           ()),
      ),
      'maximumSize': (
          ('_ZNK11QLayoutItem11maximumSizeEv',
           ('address', 'value', 'QtCore:QSize'),
           ()),
      ),
      'expandingDirections': (
          ('_ZNK11QLayoutItem19expandingDirectionsEv',
           ('int', 'flags', 'QtCore:Qt.Orientation'),
           ()),
      ),
      'setGeometry': (
          ('_ZN11QLayoutItem11setGeometryERK5QRect',
           ('nothing', 'nothing', ''),
           (
               ('address', 'value', 'QtCore:QRect'),
           )),
      ),
      'geometry': (
          ('_ZNK11QLayoutItem8geometryEv',
           ('address', 'value', 'QtCore:QRect'),
           ()),
      ),
      'isEmpty': (
          ('_ZNK11QLayoutItem7isEmptyEv',
           ('bool', 'number', ''),
           ()),
      ),
      'hasHeightForWidth': (
          ('_ZNK11QLayoutItem17hasHeightForWidthEv',
           ('bool', 'number', ''),
           ()),
      ),
      'heightForWidth': (
          ('_ZNK11QLayoutItem14heightForWidthEi',
           ('int', 'number', ''),
           (
               ('int', 'number', ''),
           )),
      ),
      'minimumHeightForWidth': (
          ('_ZNK11QLayoutItem21minimumHeightForWidthEi',
           ('int', 'number', ''),
           (
               ('int', 'number', ''),
           )),
      ),
      'invalidate': (
          ('_ZN11QLayoutItem10invalidateEv',
           ('nothing', 'nothing', ''),
           ()),
      ),
      'widget': (
          ('_ZNK11QLayoutItem6widgetEv',
           ('address', 'address', 'QtWidgets:QWidget'),
           ()),
      ),
      'layout': (
          ('_ZN11QLayoutItem6layoutEv',
           ('address', 'address', 'QtWidgets:QLayout'),
           ()),
      ),
      'spacerItem': (
          ('_ZN11QLayoutItem10spacerItemEv',
           ('address', 'address', 'QtWidgets:QSpacerItem'),
           ()),
      ),
      'controlTypes': (
          ('_ZNK11QLayoutItem12controlTypesEv',
           ('int', 'flags', 'QtWidgets:QSizePolicy.ControlType'),
           ()),
      ),
  }

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QLayoutItem, each read and written by rituals
  #  of its own. A member that is a value of a class is read in place: what
  #  reading it gives stands for the member itself, so a change made through
  #  it changes this object, as in C++. One that cannot be changed has no
  #  function writing it, and writing it is refused.
  align = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @align.GET
  def _getAlign(self) -> Qt.Alignment:
    """
    Reads Qt's data member 'Qt::Alignment QLayoutItem::align'.
    """
    #  reads the data member Qt::Alignment QLayoutItem::align
    return Qt.Alignment(self._callAs(
        'QLayoutItem', 'ritual_get_11QLayoutItem5align',
    ))

  @AbstractCute
  def sizeHint(self) -> QSize:
    """
    Qt's 'QSize QLayoutItem::sizeHint() const', an abstract method: a class
    built on QLayoutItem writes it, and Qt calls what it wrote. No object is
    made of a class that leaves it unwritten; see 'AbstractCute'. Called on
    an eldritch object, one Qt made of a class of its own that writes the
    method in C++, it calls Qt.

    Qt's own words: https://doc.qt.io/qt-6/qlayoutitem.html#sizeHint

    Returns
    -------

    QSize
      A new cute QSize around the copy Qt gave back. Python owns it.

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program built on QLayoutItem, as
      'super().sizeHint()': Qt has no 'sizeHint' of its own to run.
    """
    #  QSize QLayoutItem::sizeHint() const
    if self.uglySide.isOurs():
      infoSpec = """Qt's QLayoutItem has no 'sizeHint' of its own: it is
      an abstract method, which '%s' writes itself."""
      info = infoSpec % type(self).__name__
      raise NotImplementedError(' '.join(info.split()))
    address = self._callAs(
        'QLayoutItem', 'ritual_ZNK11QLayoutItem8sizeHintEv',
    )
    from ..QtCore import QSize
    return QSize._cuteOwning(address)

  @AbstractCute
  def minimumSize(self) -> QSize:
    """
    Qt's 'QSize QLayoutItem::minimumSize() const', an abstract method: a
    class built on QLayoutItem writes it, and Qt calls what it wrote. No
    object is made of a class that leaves it unwritten; see 'AbstractCute'.
    Called on an eldritch object, one Qt made of a class of its own that
    writes the method in C++, it calls Qt.

    Qt's own words: https://doc.qt.io/qt-6/qlayoutitem.html#minimumSize

    Returns
    -------

    QSize
      A new cute QSize around the copy Qt gave back. Python owns it.

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program built on QLayoutItem, as
      'super().minimumSize()': Qt has no 'minimumSize' of its own to run.
    """
    #  QSize QLayoutItem::minimumSize() const
    if self.uglySide.isOurs():
      infoSpec = """Qt's QLayoutItem has no 'minimumSize' of its own: it
      is an abstract method, which '%s' writes itself."""
      info = infoSpec % type(self).__name__
      raise NotImplementedError(' '.join(info.split()))
    address = self._callAs(
        'QLayoutItem', 'ritual_ZNK11QLayoutItem11minimumSizeEv',
    )
    from ..QtCore import QSize
    return QSize._cuteOwning(address)

  @AbstractCute
  def maximumSize(self) -> QSize:
    """
    Qt's 'QSize QLayoutItem::maximumSize() const', an abstract method: a
    class built on QLayoutItem writes it, and Qt calls what it wrote. No
    object is made of a class that leaves it unwritten; see 'AbstractCute'.
    Called on an eldritch object, one Qt made of a class of its own that
    writes the method in C++, it calls Qt.

    Qt's own words: https://doc.qt.io/qt-6/qlayoutitem.html#maximumSize

    Returns
    -------

    QSize
      A new cute QSize around the copy Qt gave back. Python owns it.

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program built on QLayoutItem, as
      'super().maximumSize()': Qt has no 'maximumSize' of its own to run.
    """
    #  QSize QLayoutItem::maximumSize() const
    if self.uglySide.isOurs():
      infoSpec = """Qt's QLayoutItem has no 'maximumSize' of its own: it
      is an abstract method, which '%s' writes itself."""
      info = infoSpec % type(self).__name__
      raise NotImplementedError(' '.join(info.split()))
    address = self._callAs(
        'QLayoutItem', 'ritual_ZNK11QLayoutItem11maximumSizeEv',
    )
    from ..QtCore import QSize
    return QSize._cuteOwning(address)

  @AbstractCute
  def expandingDirections(self) -> Qt.Orientations:
    """
    Qt's 'Qt::Orientations QLayoutItem::expandingDirections() const', an
    abstract method: a class built on QLayoutItem writes it, and Qt calls
    what it wrote. No object is made of a class that leaves it unwritten; see
    'AbstractCute'. Called on an eldritch object, one Qt made of a class of
    its own that writes the method in C++, it calls Qt.

    Qt's own words:
    https://doc.qt.io/qt-6/qlayoutitem.html#expandingDirections

    Returns
    -------

    Qt.Orientations
      The value standing for the combination Qt gave back.

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program built on QLayoutItem, as
      'super().expandingDirections()': Qt has no 'expandingDirections' of its
      own to run.
    """
    #  Qt::Orientations QLayoutItem::expandingDirections() const
    if self.uglySide.isOurs():
      infoSpec = """Qt's QLayoutItem has no 'expandingDirections' of its
      own: it is an abstract method, which '%s' writes itself."""
      info = infoSpec % type(self).__name__
      raise NotImplementedError(' '.join(info.split()))
    return Qt.Orientations(self._callAs(
        'QLayoutItem', 'ritual_ZNK11QLayoutItem19expandingDirectionsEv',
    ))

  @AbstractCute
  def geometry(self) -> QRect:
    """
    Qt's 'QRect QLayoutItem::geometry() const', an abstract method: a class
    built on QLayoutItem writes it, and Qt calls what it wrote. No object is
    made of a class that leaves it unwritten; see 'AbstractCute'. Called on
    an eldritch object, one Qt made of a class of its own that writes the
    method in C++, it calls Qt.

    Qt's own words: https://doc.qt.io/qt-6/qlayoutitem.html#geometry

    Returns
    -------

    QRect
      A new cute QRect around the copy Qt gave back. Python owns it.

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program built on QLayoutItem, as
      'super().geometry()': Qt has no 'geometry' of its own to run.
    """
    #  QRect QLayoutItem::geometry() const
    if self.uglySide.isOurs():
      infoSpec = """Qt's QLayoutItem has no 'geometry' of its own: it is
      an abstract method, which '%s' writes itself."""
      info = infoSpec % type(self).__name__
      raise NotImplementedError(' '.join(info.split()))
    address = self._callAs(
        'QLayoutItem', 'ritual_ZNK11QLayoutItem8geometryEv',
    )
    from ..QtCore import QRect
    return QRect._cuteOwning(address)

  @AbstractCute
  def isEmpty(self) -> bool:
    """
    Qt's 'bool QLayoutItem::isEmpty() const', an abstract method: a class
    built on QLayoutItem writes it, and Qt calls what it wrote. No object is
    made of a class that leaves it unwritten; see 'AbstractCute'. Called on
    an eldritch object, one Qt made of a class of its own that writes the
    method in C++, it calls Qt.

    Qt's own words: https://doc.qt.io/qt-6/qlayoutitem.html#isEmpty

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program built on QLayoutItem, as
      'super().isEmpty()': Qt has no 'isEmpty' of its own to run.
    """
    #  bool QLayoutItem::isEmpty() const
    if self.uglySide.isOurs():
      infoSpec = """Qt's QLayoutItem has no 'isEmpty' of its own: it is an
      abstract method, which '%s' writes itself."""
      info = infoSpec % type(self).__name__
      raise NotImplementedError(' '.join(info.split()))
    return self._callAs('QLayoutItem', 'ritual_ZNK11QLayoutItem7isEmptyEv')

  def hasHeightForWidth(self) -> bool:
    """
    Calls Qt's 'bool QLayoutItem::hasHeightForWidth() const'.

    Qt's own words: https://doc.qt.io/qt-6/qlayoutitem.html#hasHeightForWidth
    """
    #  bool QLayoutItem::hasHeightForWidth() const
    ritual = 'ritual_ZNK11QLayoutItem17hasHeightForWidthEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK11QLayoutItem17hasHeightForWidthEv'
    return self._callAs('QLayoutItem', ritual)

  @overload(int)
  def heightForWidth(self, a0: int) -> int:
    """
    Calls Qt's 'int QLayoutItem::heightForWidth(int a0) const'.

    Qt's own words: https://doc.qt.io/qt-6/qlayoutitem.html#heightForWidth

    Parameters
    ----------

    a0 : int
      Passed on as it is.
    """
    #  int QLayoutItem::heightForWidth(int a0) const
    ritual = 'ritual_ZNK11QLayoutItem14heightForWidthEi'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK11QLayoutItem14heightForWidthEi'
    return self._callAs('QLayoutItem', ritual, a0)

  @overload(int)
  def minimumHeightForWidth(self, w: int) -> int:
    """
    Calls Qt's 'int QLayoutItem::minimumHeightForWidth(int a0) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qlayoutitem.html#minimumHeightForWidth

    Parameters
    ----------

    w : int
      Passed on as it is.
    """
    #  int QLayoutItem::minimumHeightForWidth(int a0) const
    ritual = 'ritual_ZNK11QLayoutItem21minimumHeightForWidthEi'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK11QLayoutItem21minimumHeightForWidthEi'
    return self._callAs('QLayoutItem', ritual, w)

  def widget(self) -> Optional[QWidget]:
    """
    Calls Qt's 'QWidget *QLayoutItem::widget() const'.

    Qt's own words: https://doc.qt.io/qt-6/qlayoutitem.html#widget

    Returns
    -------

    Optional[QWidget]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QWidget *QLayoutItem::widget() const
    ritual = 'ritual_ZNK11QLayoutItem6widgetEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK11QLayoutItem6widgetEv'
    address = self._callAs('QLayoutItem', ritual)
    from . import QWidget
    return QWidget._cuteAt(address)

  def alignment(self) -> Qt.Alignment:
    """
    Calls Qt's 'Qt::Alignment QLayoutItem::alignment() const'.

    Qt's own words: https://doc.qt.io/qt-6/qlayoutitem.html#alignment

    Returns
    -------

    Qt.Alignment
      The value standing for the combination Qt gave back.
    """
    #  Qt::Alignment QLayoutItem::alignment() const
    return Qt.Alignment(self._callAs(
        'QLayoutItem', 'ritual_ZNK11QLayoutItem9alignmentEv',
    ))

  def controlTypes(self) -> QSizePolicy.ControlTypes:
    """
    Calls Qt's 'QSizePolicy::ControlTypes QLayoutItem::controlTypes() const'.

    Qt's own words: https://doc.qt.io/qt-6/qlayoutitem.html#controlTypes

    Returns
    -------

    QSizePolicy.ControlTypes
      The value standing for the combination Qt gave back.
    """
    #  QSizePolicy::ControlTypes QLayoutItem::controlTypes() const
    ritual = 'ritual_ZNK11QLayoutItem12controlTypesEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK11QLayoutItem12controlTypesEv'
    return QSizePolicy.ControlTypes(self._callAs('QLayoutItem', ritual))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @align.SET
  def _setAlign(self, value: Qt.Alignment) -> None:
    """
    Writes Qt's data member 'Qt::Alignment QLayoutItem::align'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, Qt.Alignment):
      raise TypeException('align', value, Qt.Alignment)
    #  writes the data member Qt::Alignment QLayoutItem::align
    self._callAs(
        'QLayoutItem', 'ritual_set_11QLayoutItem5align', value.value,
    )

  @overload(QRect)
  @AbstractCute
  def setGeometry(self, a0: QRect) -> None:
    """
    Qt's 'void QLayoutItem::setGeometry(const QRect &a0)', an abstract
    method: a class built on QLayoutItem writes it, and Qt calls what it
    wrote. No object is made of a class that leaves it unwritten; see
    'AbstractCute'. Called on an eldritch object, one Qt made of a class of
    its own that writes the method in C++, it calls Qt.

    Qt's own words: https://doc.qt.io/qt-6/qlayoutitem.html#setGeometry

    Parameters
    ----------

    a0 : QRect
      Passed on as a value: Qt reads the C++ QRect, which stays Python's own.

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program built on QLayoutItem, as
      'super().setGeometry(a0)': Qt has no 'setGeometry' of its own to run.
    """
    #  void QLayoutItem::setGeometry(const QRect &a0)
    if self.uglySide.isOurs():
      infoSpec = """Qt's QLayoutItem has no 'setGeometry' of its own: it
      is an abstract method, which '%s' writes itself."""
      info = infoSpec % type(self).__name__
      raise NotImplementedError(' '.join(info.split()))
    self._callAs(
        'QLayoutItem', 'ritual_ZN11QLayoutItem11setGeometryERK5QRect',
        self._valueOf(a0),
    )

  @overload(Qt.Alignment)
  def setAlignment(self, a: Qt.Alignment) -> None:
    """
    Calls Qt's 'void QLayoutItem::setAlignment(Qt::Alignment a)'.

    Qt's own words: https://doc.qt.io/qt-6/qlayoutitem.html#setAlignment

    Parameters
    ----------

    a : Qt.Alignment
      Passed on as its number.
    """
    #  void QLayoutItem::setAlignment(Qt::Alignment a)
    self._callAs(
        'QLayoutItem',
        'ritual_ZN11QLayoutItem12setAlignmentE6QFlagsIN2Qt13AlignmentFlagEE',
        a.value,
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
  @overload(Qt.Alignment)
  def __init__(self, alignment: Qt.Alignment = Qt.Alignment()) -> None:
    """
    Notes what was given, for Qt's 'QLayoutItem::QLayoutItem(Qt::Alignment
    alignment)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qlayoutitem.html#QLayoutItem

    Parameters
    ----------

    alignment : Qt.Alignment
      Passed on as its number. May be left out, as in Qt: it is then
      Qt.Alignment().
    """
    #  QLayoutItem::QLayoutItem(Qt::Alignment alignment)
    self._noteCreation(QLayoutItem, lambda: Rituals.callFrom(
        'QtWidgets',
        'ritual_ZN11QLayoutItemC1E6QFlagsIN2Qt13AlignmentFlagEE',
        alignment.value,
    ))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  DOMAIN SPECIFIC  # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  The classes 'ritual_cute_layout_item_kind' numbers.
  __item_classes__ = (None, 'QWidgetItemV2', 'QWidgetItem', 'QSpacerItem')

  @classmethod
  def _cuteAnew(cls, address: int) -> Any:
    """
    Gives a new cute object for an item C++ made or the program let go of, of
    the class the item is of: 'itemAt' of Qt gives each one as a QLayoutItem,
    and a program asks 'isinstance(item, QSpacerItem)'. Written by hand on
    2026-12-24 (the ledger's P282); see 'QGraphicsItem._cuteAnew'.

    Parameters
    ----------

    address : int
      Where the QLayoutItem is.
    """
    if cls.__watched_by_qt__:
      #  A QLayout, whose address is that of the QObject.
      return super()._cuteAnew(address)
    from .. import QtWidgets
    layout = Rituals.callFrom(
        'QtWidgets', 'ritual_cute_layout_of_item', address)
    if layout is not None:
      return QtWidgets.QLayout._cuteAt(layout)
    name = cls.__item_classes__[Rituals.callFrom(
        'QtWidgets', 'ritual_cute_layout_item_kind', address)]
    found = cls if name is None else getattr(QtWidgets, name)
    if found is cls or not issubclass(found, cls):
      return super()._cuteAnew(address)
    return found._cuteAnew(address)

  def _startStanding(self) -> None:
    """
    What is to be done as a new cute object stands in front of an item Python
    did not make, as that of 'layout.addWidget(button)': C++ tells of its end
    from here on; see 'Ugly.haveTell'. One that does not is looked for in its
    layout; see 'QLayout._foundItem'. Written by hand on 2026-12-23 (the
    ledger's P223).
    """
    if not self.__watched_by_qt__:
      self.uglySide.haveTell('QLayoutItem')

  def _callAs(self, qtClass: str, ritualName: str, *args: Any) -> Any:
    """
    Runs a ritual of QLayoutItem on the item, as 'CuteMixin._callAs' does,
    once its widget was looked at where the function has to do with that; see
    'LayoutUgly.isWithout'. Written by hand on 2026-12-23 (the ledger's
    P227).
    """
    ugly = self.uglySide if self.__ugly_side__ is None else (
        self.__ugly_side__)
    #  Of an object with several halves the first may be of another class.
    if isinstance(ugly, LayoutUgly) and ugly.isWithout(ritualName):
      return None
    return super()._callAs(qtClass, ritualName, *args)

  @classmethod
  def _findHolderAt(cls, address: int) -> Optional[int]:
    """As 'CuteMixin._findHolderAt', by what the Ugly of an item noted, as Qt
    does not tell; see 'LayoutUgly.layoutAt'. Written by hand on 2026-12-23
    (the ledger's P234)."""
    return LayoutUgly.layoutAt(address)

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

  def invalidate(self) -> None:
    """
    Calls Qt's 'void QLayoutItem::invalidate()'.

    Qt's own words: https://doc.qt.io/qt-6/qlayoutitem.html#invalidate
    """
    #  void QLayoutItem::invalidate()
    ritual = 'ritual_ZN11QLayoutItem10invalidateEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN11QLayoutItem10invalidateEv'
    self._callAs('QLayoutItem', ritual)

  def layout(self) -> Optional[QLayout]:
    """
    Calls Qt's 'QLayout *QLayoutItem::layout()'.

    Qt's own words: https://doc.qt.io/qt-6/qlayoutitem.html#layout

    Returns
    -------

    Optional[QLayout]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QLayout *QLayoutItem::layout()
    ritual = 'ritual_ZN11QLayoutItem6layoutEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN11QLayoutItem6layoutEv'
    address = self._callAs('QLayoutItem', ritual)
    from . import QLayout
    return QLayout._cuteAt(address)

  def spacerItem(self) -> Optional[QSpacerItem]:
    """
    Calls Qt's 'QSpacerItem *QLayoutItem::spacerItem()'.

    Qt's own words: https://doc.qt.io/qt-6/qlayoutitem.html#spacerItem

    Returns
    -------

    Optional[QSpacerItem]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QSpacerItem *QLayoutItem::spacerItem()
    ritual = 'ritual_ZN11QLayoutItem10spacerItemEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN11QLayoutItem10spacerItemEv'
    address = self._callAs('QLayoutItem', ritual)
    from . import QSpacerItem
    return QSpacerItem._cuteAt(address)
