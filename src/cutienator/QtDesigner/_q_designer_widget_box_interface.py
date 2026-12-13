"""
QDesignerWidgetBoxInterface binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtDesigner/abstractwidgetbox.h, Qt 6.12.0. Changes made here are lost,
#  save 'Category.__doc__', 'Category.widget', 'Category.addWidget',
#  'Category.removeWidget', 'Category._checkPlace', written by hand on
#  2026-12-12 and kept by hand; see bin/dev_tooling/by_hand.txt.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.keenum import Kee

from ..cute import AbstractCute, CuteMixin, CuteNum, MetaCute, WAIT
from ..occult import Rituals
from ..QtCore import Qt, QList
from ..QtWidgets import QWidget

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QMetaObject, QPoint
  from . import QDesignerDnDItemInterface
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QDesignerDnDItemInterface = WAIT['QDesignerDnDItemInterface']
  QPoint = WAIT['QPoint']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QDesignerWidgetBoxInterface(QWidget):
  """
  The cute side of Qt's QDesignerWidgetBoxInterface: a plain Python object
  standing in front of one C++ QDesignerWidgetBoxInterface.

  It is built on the cute 'QWidget', as Qt's QDesignerWidgetBoxInterface is
  built on Qt's QWidget, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QDesignerWidgetBoxInterface that has a ritual and
  that Python can call so far, 16 names in all: 'metaObject', 'tr',
  'categoryCount', 'category', 'addCategory', 'removeCategory',
  'widgetCount', 'widget', 'addWidget', 'removeWidget',
  'findOrInsertCategory', 'dropWidgets', 'setFileName', 'fileName', 'load',
  'save'. It can be made from Python, in 1 way; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *QDesignerWidgetBoxInterface::qt_metacast(const char *a0)':
    one of Qt's own inner workings.
  - Qt's 'int QDesignerWidgetBoxInterface::qt_metacall(QMetaObject::Call a0,
    int a1, void **a2)': one of Qt's own inner workings.
  - Qt's 'QDesignerWidgetBoxInterface::~QDesignerWidgetBoxInterface()': the
    destructor: Python never removes a C++ QDesignerWidgetBoxInterface.

  What has no ritual
  ------------------

  2 of the 22 functions Qt declares: 2 not a gap.

  What to expect
  --------------

  - The C++ QDesignerWidgetBoxInterface is created at the first use, not by
    'QDesignerWidgetBoxInterface(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QDesignerWidgetBoxInterface.
  - Qt tells when it has removed the C++ QDesignerWidgetBoxInterface. Every
    call on the cute object, and every use of it as an argument, then raises
    'RuntimeError', and nothing reaches C++.
  """

  #  The classes Qt writes inside QDesignerWidgetBoxInterface, each a class
  #  in here as in C++.

  class Category(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QDesignerWidgetBoxInterface::Category: a plain
    Python object standing in front of one C++
    QDesignerWidgetBoxInterface::Category.

    C++ hands a QDesignerWidgetBoxInterface::Category around as a copy, so
    every C++ QDesignerWidgetBoxInterface::Category behind a cute one is
    Python's own: it is removed, by the ritual named in '__delete_ritual__',
    when the cute object goes.

    What exists
    -----------

    Every function of Qt's QDesignerWidgetBoxInterface::Category that has a
    ritual and that Python can call so far, 9 names in all: 'name',
    'setName', 'widgetCount', 'widget', 'removeWidget', 'addWidget', 'type',
    'setType', 'isNull'. It can be made from Python, in 2 ways; see
    '__init__'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QDesignerWidgetBoxInterface::Category::~Category()': the
      destructor: Python removes its C++
      QDesignerWidgetBoxInterface::Category by it, and has no other use for
      it.

    What to expect
    --------------

    - The C++ QDesignerWidgetBoxInterface::Category is created at the first
      use, not by 'QDesignerWidgetBoxInterface::Category(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QDesignerWidgetBoxInterface::Category back gives a
      copy the ritual made for Python, in a new cute
      QDesignerWidgetBoxInterface::Category.
    - 'widget', 'addWidget' and 'removeWidget' are written by hand on
      2026-12-12. 'widget' and 'addWidget' name
      'QDesignerWidgetBoxInterface.Widget', the class beside this one, which
      ClassGenerator cannot name from here: 'addWidget' names it by
      'WAIT', and worktoy puts the class in its place once it is made,
      further down this file. 'widget' and 'removeWidget' refuse a place
      the category does not have with 'IndexError' before C++: Qt reads
      and removes at it unchecked, which ends the program.
    """

    #  The enums Qt writes inside QDesignerWidgetBoxInterface::Category, each
    #  a class in here as in C++, and the names Qt has for the combinations
    #  of its flags enums.

    class Type(CuteNum):
      """
      The enum 'QDesignerWidgetBoxInterface::Category::Type' of Qt, with the
      2 names Qt gives in it.
      """

      Default = Kee[int](0)
      Scratchpad = Kee[int](1)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QDesignerWidgetBoxInterface::Category'

    #  What C++ makes a QDesignerWidgetBoxInterface::Category of, unasked,
    #  where a QDesignerWidgetBoxInterface::Category is taken: the one
    #  argument of each constructor Qt does not declare 'explicit'. A call
    #  given one of these where a QDesignerWidgetBoxInterface::Category is
    #  taken makes one of it; see 'CuteSpace'.
    __implicit_from__ = ('str',)

    #  Qt's '~QDesignerWidgetBoxInterface::Category()'. Naming it makes this
    #  a value class: Python owns every C++
    #  QDesignerWidgetBoxInterface::Category behind a cute one, and removes
    #  it by this ritual.
    __delete_ritual__ = 'ritual_ZN27QDesignerWidgetBoxInterface8CategoryD1Ev'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def name(self) -> str:
      """
      Calls Qt's 'QString QDesignerWidgetBoxInterface::Category::name()
      const'.

      Qt's own words:
      https://doc.qt.io/qt-6/qdesignerwidgetboxinterface-category.html#name

      Returns
      -------

      str
        The text Qt gave back.
      """
      #  QString QDesignerWidgetBoxInterface::Category::name() const
      return self.uglySide.call(
          'ritual_ZNK27QDesignerWidgetBoxInterface8Category4nameEv',
      )

    def widgetCount(self) -> int:
      """
      Calls Qt's 'int QDesignerWidgetBoxInterface::Category::widgetCount()
      const'.

      Qt's own words:
      https://doc.qt.io/qt-6/qdesignerwidgetboxinterface-category.html
      """
      #  int QDesignerWidgetBoxInterface::Category::widgetCount() const
      return self.uglySide.call(
          'ritual_ZNK27QDesignerWidgetBoxInterface8Category11widgetCountEv',
      )

    def type(self) -> Type:
      """
      Calls Qt's 'Type QDesignerWidgetBoxInterface::Category::type() const'.

      Qt's own words:
      https://doc.qt.io/qt-6/qdesignerwidgetboxinterface-category.html#type

      Returns
      -------

      Type
        The member standing for the number Qt gave back. For a number Qt
        gives no name it is the member without a name that 'Type(number)'
        gives.
      """
      #  Type QDesignerWidgetBoxInterface::Category::type() const
      return QDesignerWidgetBoxInterface.Category.Type(self.uglySide.call(
          'ritual_ZNK27QDesignerWidgetBoxInterface8Category4typeEv',
      ))

    def isNull(self) -> bool:
      """
      Calls Qt's 'bool QDesignerWidgetBoxInterface::Category::isNull()
      const'.

      Qt's own words:
      https://doc.qt.io/qt-6/qdesignerwidgetboxinterface-category.html#isNull
      """
      #  bool QDesignerWidgetBoxInterface::Category::isNull() const
      return self.uglySide.call(
          'ritual_ZNK27QDesignerWidgetBoxInterface8Category6isNullEv',
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload(str)
    def setName(self, aname: str) -> None:
      """
      Calls Qt's 'void QDesignerWidgetBoxInterface::Category::setName(const
      QString &aname)'.

      Qt's own words:
      https://doc.qt.io/qt-6/qdesignerwidgetboxinterface-category.html

      Parameters
      ----------

      aname : str
        Passed on as it is: a QString is made of it for the call.
      """
      #  void QDesignerWidgetBoxInterface::Category::setName(const QString
      #      &aname)
      self.uglySide.call(
          'ritual_ZN27QDesignerWidgetBoxInterface8Category7setNameERK7QStri'
          'ng',
          aname,
      )

    @overload(Type)
    def setType(self, atype: Type) -> None:
      """
      Calls Qt's 'void QDesignerWidgetBoxInterface::Category::setType(Type
      atype)'.

      Qt's own words:
      https://doc.qt.io/qt-6/qdesignerwidgetboxinterface-category.html

      Parameters
      ----------

      atype : Type
        Passed on as its number.
      """
      #  void QDesignerWidgetBoxInterface::Category::setType(Type atype)
      self.uglySide.call(
          'ritual_ZN27QDesignerWidgetBoxInterface8Category7setTypeENS0_4Typ'
          'eE',
          atype.value,
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> Category:
      """
      Gives a new QDesignerWidgetBoxInterface::Category made by Qt's copy
      constructor: a C++ QDesignerWidgetBoxInterface::Category of its own,
      which Python owns, holding what this one holds.
      """
      return QDesignerWidgetBoxInterface.Category(self)

    def __deepcopy__(self, memo: dict) -> Category:
      """As '__copy__': C++ copies a QDesignerWidgetBoxInterface::Category whole."""
      return QDesignerWidgetBoxInterface.Category(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    @overload(str)
    @overload(str, Type)
    def __init__(
        self,
        aname: Optional[str] = None,
        atype: Type = Type.Default,
    ) -> None:
      """
      Notes what was given, for Qt's
      'QDesignerWidgetBoxInterface::Category::Category(const QString &aname,
      Type atype)', which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qdesignerwidgetboxinterface-category.html

      Parameters
      ----------

      aname : Optional[str]
        Passed on as it is: a QString is made of it for the call. May be left
        out, as in Qt: it is then None, passed on as a null QString, as Qt's
        'QString()' is, which Qt may tell from an empty one.

      atype : Type
        Passed on as its number. May be left out, as in Qt: it is then
        Type.Default.
      """
      #  QDesignerWidgetBoxInterface::Category::Category(const QString
      #      &aname, Type atype)
      self._noteCreation(
          QDesignerWidgetBoxInterface.Category, lambda: Rituals.callFrom(
              'QtDesigner',
              'ritual_ZN27QDesignerWidgetBoxInterface8CategoryC1ERK7QString'
              'NS0_4TypeE',
              aname, atype.value,
          ))

    @overload(THIS)
    def __init__(self, other: QDesignerWidgetBoxInterface.Category) -> None:
      """
      Calls Qt's 'QDesignerWidgetBoxInterface::Category::Category(const
      QDesignerWidgetBoxInterface::Category &other)' at once, as C++ does: Qt
      reads what it is handed as it is now.

      Qt's own words:
      https://doc.qt.io/qt-6/qdesignerwidgetboxinterface-category.html

      Parameters
      ----------

      other : QDesignerWidgetBoxInterface.Category
        Passed on as a value: Qt reads the C++
        QDesignerWidgetBoxInterface::Category, which stays Python's own.
      """
      #  QDesignerWidgetBoxInterface::Category::Category(const
      #      QDesignerWidgetBoxInterface::Category &other)
      self._noteCreation(
          QDesignerWidgetBoxInterface.Category, lambda: Rituals.callFrom(
              'QtDesigner',
              'ritual_ZN27QDesignerWidgetBoxInterface8CategoryC1ERKS0_',
              self._valueOf(other),
          ))
      self._getUglySide()

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  DOMAIN SPECIFIC  # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  OPTIONAL METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  REQUIRED METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  PARENT METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  PUBLIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload(int)
    def removeWidget(self, idx: int) -> None:
      """
      Calls Qt's 'void
      QDesignerWidgetBoxInterface::Category::removeWidget(int idx)'.
      Written by hand on 2026-12-12: the place is checked first.

      Qt's own words:
      https://doc.qt.io/qt-6/qdesignerwidgetboxinterface-category.html

      Parameters
      ----------

      idx : int
        Passed on as it is: a place the category has, from 0 to one less
        than 'widgetCount()'.

      Raises
      ------

      IndexError
        The category has no widget at 'idx', a negative place among them.
        Qt removes at it unchecked, which ends the program, so it never
        reaches C++.
      """
      #  void QDesignerWidgetBoxInterface::Category::removeWidget(int idx)
      self._checkPlace('removeWidget', idx)
      self.uglySide.call(
          'ritual_ZN27QDesignerWidgetBoxInterface8Category12removeWidgetEi',
          idx,
      )

    @overload(WAIT['QDesignerWidgetBoxInterface.Widget'])
    def addWidget(self, awidget: QDesignerWidgetBoxInterface.Widget) -> None:
      """
      Calls Qt's 'void QDesignerWidgetBoxInterface::Category::addWidget(const
      Widget &awidget)': the category holds a copy of the widget after its
      last one. Written by hand on 2026-12-12, on the ritual
      RitualGenerator writes.

      Qt's own words:
      https://doc.qt.io/qt-6/qdesignerwidgetboxinterface-category.html

      Parameters
      ----------

      awidget : QDesignerWidgetBoxInterface.Widget
        Passed on as a value: Qt copies the C++
        QDesignerWidgetBoxInterface::Widget, which stays Python's own.
      """
      #  void QDesignerWidgetBoxInterface::Category::addWidget(const Widget
      #      &awidget)
      self.uglySide.call(
          'ritual_ZN27QDesignerWidgetBoxInterface8Category9addWidgetERKNS_6'
          'WidgetE',
          self._valueOf(awidget),
      )

    @overload(int)
    def widget(self, idx: int) -> QDesignerWidgetBoxInterface.Widget:
      """
      Calls Qt's 'Widget QDesignerWidgetBoxInterface::Category::widget(int
      idx) const'. Written by hand on 2026-12-12, on the ritual
      RitualGenerator writes.

      Qt's own words:
      https://doc.qt.io/qt-6/qdesignerwidgetboxinterface-category.html

      Parameters
      ----------

      idx : int
        Passed on as it is: a place the category has, from 0 to one less
        than 'widgetCount()'.

      Returns
      -------

      QDesignerWidgetBoxInterface.Widget
        A new cute QDesignerWidgetBoxInterface.Widget around the copy Qt
        gave back. Python owns it.

      Raises
      ------

      IndexError
        The category has no widget at 'idx', a negative place among them.
        Qt reads at it unchecked, which ends the program, so it never
        reaches C++.
      """
      #  Widget QDesignerWidgetBoxInterface::Category::widget(int idx) const
      self._checkPlace('widget', idx)
      address = self.uglySide.call(
          'ritual_ZNK27QDesignerWidgetBoxInterface8Category6widgetEi', idx,
      )
      return QDesignerWidgetBoxInterface.Widget._cuteOwning(address)

    def _checkPlace(self, name: str, idx: int) -> None:
      """
      Refuses a place the category has no widget at, for 'widget' and
      'removeWidget', written by hand on 2026-12-12: Qt's own read
      'm_widget_list.at(idx)' and 'm_widget_list.removeAt(idx)' unchecked,
      and a place out of the list ends the program.

      Raises
      ------

      IndexError
        'idx' is negative, or not less than 'widgetCount()'.
      """
      count = self.widgetCount()
      if 0 <= idx < count:
        return
      infoSpec = """'%s' takes the place of a widget the category
      holds, counted from 0, and the category holds %d widgets, none at
      %d."""
      info = infoSpec % (name, count, idx)
      raise IndexError(' '.join(info.split()))

  class Widget(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QDesignerWidgetBoxInterface::Widget: a plain Python
    object standing in front of one C++ QDesignerWidgetBoxInterface::Widget.

    C++ hands a QDesignerWidgetBoxInterface::Widget around as a copy, so
    every C++ QDesignerWidgetBoxInterface::Widget behind a cute one is
    Python's own: it is removed, by the ritual named in '__delete_ritual__',
    when the cute object goes.

    What exists
    -----------

    Every function of Qt's QDesignerWidgetBoxInterface::Widget that has a
    ritual and that Python can call so far, 9 names in all: 'name',
    'setName', 'domXml', 'setDomXml', 'iconName', 'setIconName', 'type',
    'setType', 'isNull'. It can be made from Python, in 2 ways; see
    '__init__'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QDesignerWidgetBoxInterface::Widget::~Widget()': the destructor:
      Python removes its C++ QDesignerWidgetBoxInterface::Widget by it, and
      has no other use for it.
    - Qt's 'Widget &QDesignerWidgetBoxInterface::Widget::operator=(const
      Widget &w)': assignment: Python binds a name and has no operator for
      it.

    What to expect
    --------------

    - The C++ QDesignerWidgetBoxInterface::Widget is created by
      'QDesignerWidgetBoxInterface::Widget(...)' at once where it is handed a
      cute object, a list, a map or memory, which Qt reads as it is then, as
      C++ does; else at the first use.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QDesignerWidgetBoxInterface::Widget back gives a
      copy the ritual made for Python, in a new cute
      QDesignerWidgetBoxInterface::Widget.
    """

    #  The enums Qt writes inside QDesignerWidgetBoxInterface::Widget, each a
    #  class in here as in C++, and the names Qt has for the combinations of
    #  its flags enums.

    class Type(CuteNum):
      """
      The enum 'QDesignerWidgetBoxInterface::Widget::Type' of Qt, with the 2
      names Qt gives in it.
      """

      Default = Kee[int](0)
      Custom = Kee[int](1)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QDesignerWidgetBoxInterface::Widget'

    #  What C++ makes a QDesignerWidgetBoxInterface::Widget of, unasked,
    #  where a QDesignerWidgetBoxInterface::Widget is taken: the one argument
    #  of each constructor Qt does not declare 'explicit'. A call given one
    #  of these where a QDesignerWidgetBoxInterface::Widget is taken makes
    #  one of it; see 'CuteSpace'.
    __implicit_from__ = ('str',)

    #  Qt's '~QDesignerWidgetBoxInterface::Widget()'. Naming it makes this a
    #  value class: Python owns every C++ QDesignerWidgetBoxInterface::Widget
    #  behind a cute one, and removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN27QDesignerWidgetBoxInterface6WidgetD1Ev'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def name(self) -> str:
      """
      Calls Qt's 'QString QDesignerWidgetBoxInterface::Widget::name() const'.

      Qt's own words:
      https://doc.qt.io/qt-6/qdesignerwidgetboxinterface-widget.html#name

      Returns
      -------

      str
        The text Qt gave back.
      """
      #  QString QDesignerWidgetBoxInterface::Widget::name() const
      return self.uglySide.call(
          'ritual_ZNK27QDesignerWidgetBoxInterface6Widget4nameEv',
      )

    def domXml(self) -> str:
      """
      Calls Qt's 'QString QDesignerWidgetBoxInterface::Widget::domXml()
      const'.

      Qt's own words:
      https://doc.qt.io/qt-6/qdesignerwidgetboxinterface-widget.html#domXml

      Returns
      -------

      str
        The text Qt gave back.
      """
      #  QString QDesignerWidgetBoxInterface::Widget::domXml() const
      return self.uglySide.call(
          'ritual_ZNK27QDesignerWidgetBoxInterface6Widget6domXmlEv',
      )

    def iconName(self) -> str:
      """
      Calls Qt's 'QString QDesignerWidgetBoxInterface::Widget::iconName()
      const'.

      Qt's own words:
      https://doc.qt.io/qt-6/qdesignerwidgetboxinterface-widget.html#iconName

      Returns
      -------

      str
        The text Qt gave back.
      """
      #  QString QDesignerWidgetBoxInterface::Widget::iconName() const
      return self.uglySide.call(
          'ritual_ZNK27QDesignerWidgetBoxInterface6Widget8iconNameEv',
      )

    def type(self) -> Type:
      """
      Calls Qt's 'Type QDesignerWidgetBoxInterface::Widget::type() const'.

      Qt's own words:
      https://doc.qt.io/qt-6/qdesignerwidgetboxinterface-widget.html#type

      Returns
      -------

      Type
        The member standing for the number Qt gave back. For a number Qt
        gives no name it is the member without a name that 'Type(number)'
        gives.
      """
      #  Type QDesignerWidgetBoxInterface::Widget::type() const
      return QDesignerWidgetBoxInterface.Widget.Type(self.uglySide.call(
          'ritual_ZNK27QDesignerWidgetBoxInterface6Widget4typeEv',
      ))

    def isNull(self) -> bool:
      """
      Calls Qt's 'bool QDesignerWidgetBoxInterface::Widget::isNull() const'.

      Qt's own words:
      https://doc.qt.io/qt-6/qdesignerwidgetboxinterface-widget.html#isNull
      """
      #  bool QDesignerWidgetBoxInterface::Widget::isNull() const
      return self.uglySide.call(
          'ritual_ZNK27QDesignerWidgetBoxInterface6Widget6isNullEv',
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload(str)
    def setName(self, aname: str) -> None:
      """
      Calls Qt's 'void QDesignerWidgetBoxInterface::Widget::setName(const
      QString &aname)'.

      Qt's own words:
      https://doc.qt.io/qt-6/qdesignerwidgetboxinterface-widget.html#setName

      Parameters
      ----------

      aname : str
        Passed on as it is: a QString is made of it for the call.
      """
      #  void QDesignerWidgetBoxInterface::Widget::setName(const QString
      #      &aname)
      self.uglySide.call(
          'ritual_ZN27QDesignerWidgetBoxInterface6Widget7setNameERK7QString',
          aname,
      )

    @overload(str)
    def setDomXml(self, xml: str) -> None:
      """
      Calls Qt's 'void QDesignerWidgetBoxInterface::Widget::setDomXml(const
      QString &xml)'.

      Qt's own words:
      https://doc.qt.io/qt-6/qdesignerwidgetboxinterface-widget.html

      Parameters
      ----------

      xml : str
        Passed on as it is: a QString is made of it for the call.
      """
      #  void QDesignerWidgetBoxInterface::Widget::setDomXml(const QString
      #      &xml)
      self.uglySide.call(
          'ritual_ZN27QDesignerWidgetBoxInterface6Widget9setDomXmlERK7QStri'
          'ng',
          xml,
      )

    @overload(str)
    def setIconName(self, icon_name: str) -> None:
      """
      Calls Qt's 'void QDesignerWidgetBoxInterface::Widget::setIconName(const
      QString &icon_name)'.

      Qt's own words:
      https://doc.qt.io/qt-6/qdesignerwidgetboxinterface-widget.html

      Parameters
      ----------

      icon_name : str
        Passed on as it is: a QString is made of it for the call.
      """
      #  void QDesignerWidgetBoxInterface::Widget::setIconName(const QString
      #      &icon_name)
      self.uglySide.call(
          'ritual_ZN27QDesignerWidgetBoxInterface6Widget11setIconNameERK7QS'
          'tring',
          icon_name,
      )

    @overload(Type)
    def setType(self, atype: Type) -> None:
      """
      Calls Qt's 'void QDesignerWidgetBoxInterface::Widget::setType(Type
      atype)'.

      Qt's own words:
      https://doc.qt.io/qt-6/qdesignerwidgetboxinterface-widget.html#setType

      Parameters
      ----------

      atype : Type
        Passed on as its number.
      """
      #  void QDesignerWidgetBoxInterface::Widget::setType(Type atype)
      self.uglySide.call(
          'ritual_ZN27QDesignerWidgetBoxInterface6Widget7setTypeENS0_4TypeE',
          atype.value,
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> Widget:
      """
      Gives a new QDesignerWidgetBoxInterface::Widget made by Qt's copy
      constructor: a C++ QDesignerWidgetBoxInterface::Widget of its own,
      which Python owns, holding what this one holds.
      """
      return QDesignerWidgetBoxInterface.Widget(self)

    def __deepcopy__(self, memo: dict) -> Widget:
      """As '__copy__': C++ copies a QDesignerWidgetBoxInterface::Widget whole."""
      return QDesignerWidgetBoxInterface.Widget(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    @overload(str)
    @overload(str, str)
    @overload(str, str, str)
    @overload(str, str, str, Type)
    def __init__(
        self,
        aname: Optional[str] = None,
        xml: Optional[str] = None,
        icon_name: Optional[str] = None,
        atype: Type = Type.Default,
    ) -> None:
      """
      Notes what was given, for Qt's
      'QDesignerWidgetBoxInterface::Widget::Widget(const QString &aname,
      const QString &xml, const QString &icon_name, Type atype)', which is
      called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qdesignerwidgetboxinterface-widget.html#Widget

      Parameters
      ----------

      aname : Optional[str]
        Passed on as it is: a QString is made of it for the call. May be left
        out, as in Qt: it is then None, passed on as a null QString, as Qt's
        'QString()' is, which Qt may tell from an empty one.

      xml : Optional[str]
        Passed on as it is: a QString is made of it for the call. May be left
        out, as in Qt: it is then None, passed on as a null QString, as Qt's
        'QString()' is, which Qt may tell from an empty one.

      icon_name : Optional[str]
        Passed on as it is: a QString is made of it for the call. May be left
        out, as in Qt: it is then None, passed on as a null QString, as Qt's
        'QString()' is, which Qt may tell from an empty one.

      atype : Type
        Passed on as its number. May be left out, as in Qt: it is then
        Type.Default.
      """
      #  QDesignerWidgetBoxInterface::Widget::Widget(const QString &aname,
      #      const QString &xml, const QString &icon_name, Type atype)
      self._noteCreation(
          QDesignerWidgetBoxInterface.Widget, lambda: Rituals.callFrom(
              'QtDesigner',
              'ritual_ZN27QDesignerWidgetBoxInterface6WidgetC1ERK7QStringS3'
              '_S3_NS0_4TypeE',
              aname, xml, icon_name, atype.value,
          ))

    @overload(THIS)
    def __init__(self, w: QDesignerWidgetBoxInterface.Widget) -> None:
      """
      Calls Qt's 'QDesignerWidgetBoxInterface::Widget::Widget(const Widget
      &w)' at once, as C++ does: Qt reads what it is handed as it is now.

      Qt's own words:
      https://doc.qt.io/qt-6/qdesignerwidgetboxinterface-widget.html#Widget

      Parameters
      ----------

      w : QDesignerWidgetBoxInterface.Widget
        Passed on as a value: Qt reads the C++
        QDesignerWidgetBoxInterface::Widget, which stays Python's own.
      """
      #  QDesignerWidgetBoxInterface::Widget::Widget(const Widget &w)
      self._noteCreation(
          QDesignerWidgetBoxInterface.Widget, lambda: Rituals.callFrom(
              'QtDesigner',
              'ritual_ZN27QDesignerWidgetBoxInterface6WidgetC1ERKS0_',
              self._valueOf(w),
          ))
      self._getUglySide()

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  DOMAIN SPECIFIC  # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  OPTIONAL METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  REQUIRED METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  PARENT METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  PUBLIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Qt's 'QList<QDesignerWidgetBoxInterface::Widget>': the list of
  #  QDesignerWidgetBoxInterface::Widget, which 'QList[Widget]' gives. It is
  #  made here, so that there is one as soon as there can be a
  #  QDesignerWidgetBoxInterface::Widget.
  QList.createSpecialization(
      Widget, 'value',
      make='ritual_list_make_QDesignerWidgetBoxInterface__Widget',
      add='ritual_list_add_QDesignerWidgetBoxInterface__Widget',
      size='ritual_list_size_QDesignerWidgetBoxInterface__Widget',
      at='ritual_list_at_QDesignerWidgetBoxInterface__Widget',
      drop='ritual_list_drop_QDesignerWidgetBoxInterface__Widget',
  )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(str)
  @overload(NoneType)
  @overload(str, str)
  @overload(str, NoneType)
  @overload(NoneType, str)
  @overload(NoneType, NoneType)
  @overload(str, str, int)
  @overload(str, NoneType, int)
  @overload(NoneType, str, int)
  @overload(NoneType, NoneType, int)
  def tr(s: Optional[str], c: Optional[str] = None, n: int = -1) -> str:
    """
    Calls Qt's 'QString QDesignerWidgetBoxInterface::tr(const char *s, const
    char *c, int n)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesignerwidgetboxinterface.html#tr

    Parameters
    ----------

    s : Optional[str]
      Passed on as the bytes of the text. None is passed on as no text.

    c : Optional[str]
      Passed on as the bytes of the text. None is passed on as no text. May
      be left out, as in Qt: it is then None.

    n : int
      Passed on as it is. May be left out, as in Qt: it is then -1.

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QDesignerWidgetBoxInterface::tr(const char *s, const char *c,
    #      int n)
    return Rituals.callFrom(
        'QtDesigner', 'ritual_ZN27QDesignerWidgetBoxInterface2trEPKcS1_i',
        CuteMixin._bytesOf(s), CuteMixin._bytesOf(c), n,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QDesignerWidgetBoxInterface'

  #  A C++ QDesignerWidgetBoxInterface Python makes is of a Cute++ class, in
  #  which Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QDesignerWidgetBoxInterface'

  #  The functions Qt calls itself that QDesignerWidgetBoxInterface is the
  #  first to declare. A class of a program built on it can write one anew,
  #  and Qt then calls that. For each name: the key C++ knows the function
  #  by, what it gives, and what it takes.
  __virtual_functions__ = {
      'categoryCount': (
          ('_ZNK27QDesignerWidgetBoxInterface13categoryCountEv',
           ('int', 'number', ''),
           ()),
      ),
      'category': (
          ('_ZNK27QDesignerWidgetBoxInterface8categoryEi',
           ('address', 'value',
            'QtDesigner:QDesignerWidgetBoxInterface.Category'),
           (
               ('int', 'number', ''),
           )),
      ),
      'addCategory': (
          ('_ZN27QDesignerWidgetBoxInterface11addCategoryERKNS_8CategoryE',
           ('nothing', 'nothing', ''),
           (
               ('address', 'value',
                'QtDesigner:QDesignerWidgetBoxInterface.Category'),
           )),
      ),
      'removeCategory': (
          ('_ZN27QDesignerWidgetBoxInterface14removeCategoryEi',
           ('nothing', 'nothing', ''),
           (
               ('int', 'number', ''),
           )),
      ),
      'widgetCount': (
          ('_ZNK27QDesignerWidgetBoxInterface11widgetCountEi',
           ('int', 'number', ''),
           (
               ('int', 'number', ''),
           )),
      ),
      'widget': (
          ('_ZNK27QDesignerWidgetBoxInterface6widgetEii',
           ('address', 'value',
            'QtDesigner:QDesignerWidgetBoxInterface.Widget'),
           (
               ('int', 'number', ''),
               ('int', 'number', ''),
           )),
      ),
      'addWidget': (
          ('_ZN27QDesignerWidgetBoxInterface9addWidgetEiRKNS_6WidgetE',
           ('nothing', 'nothing', ''),
           (
               ('int', 'number', ''),
               ('address', 'value',
                'QtDesigner:QDesignerWidgetBoxInterface.Widget'),
           )),
      ),
      'removeWidget': (
          ('_ZN27QDesignerWidgetBoxInterface12removeWidgetEii',
           ('nothing', 'nothing', ''),
           (
               ('int', 'number', ''),
               ('int', 'number', ''),
           )),
      ),
      'dropWidgets': (
          ('_ZN27QDesignerWidgetBoxInterface11dropWidgetsERK5QListIP25QDesi'
           'gnerDnDItemInterfaceERK6QPoint',
           ('nothing', 'nothing', ''),
           (
               ('address', 'list',
                'QList|QtDesigner:QDesignerDnDItemInterface'),
               ('address', 'value', 'QtCore:QPoint'),
           )),
      ),
      'setFileName': (
          ('_ZN27QDesignerWidgetBoxInterface11setFileNameERK7QString',
           ('nothing', 'nothing', ''),
           (
               ('address', 'text', ''),
           )),
      ),
      'fileName': (
          ('_ZNK27QDesignerWidgetBoxInterface8fileNameEv',
           ('address', 'text', ''),
           ()),
      ),
      'load': (
          ('_ZN27QDesignerWidgetBoxInterface4loadEv',
           ('bool', 'number', ''),
           ()),
      ),
      'save': (
          ('_ZN27QDesignerWidgetBoxInterface4saveEv',
           ('bool', 'number', ''),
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

  def metaObject(self) -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject *QDesignerWidgetBoxInterface::metaObject()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesignerwidgetboxinterface.html#metaObject

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *QDesignerWidgetBoxInterface::metaObject() const
    address = self.uglySide.call(
        'ritual_ZNK27QDesignerWidgetBoxInterface10metaObjectEv',
    )
    from ..QtCore import QMetaObject
    return QMetaObject._cuteAt(address)

  @AbstractCute
  def categoryCount(self) -> int:
    """
    Qt's 'int QDesignerWidgetBoxInterface::categoryCount() const', an
    abstract method: a class built on QDesignerWidgetBoxInterface writes it,
    and Qt calls what it wrote. No object is made of a class that leaves it
    unwritten; see 'AbstractCute'. Called on an eldritch object, one Qt made
    of a class of its own that writes the method in C++, it calls Qt.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesignerwidgetboxinterface.html#categoryCount

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program built on
      QDesignerWidgetBoxInterface, as 'super().categoryCount()': Qt has no
      'categoryCount' of its own to run.
    """
    #  int QDesignerWidgetBoxInterface::categoryCount() const
    if self.uglySide.isOurs():
      infoSpec = """Qt's QDesignerWidgetBoxInterface has no
      'categoryCount' of its own: it is an abstract method, which '%s'
      writes itself."""
      info = infoSpec % type(self).__name__
      raise NotImplementedError(' '.join(info.split()))
    return self.uglySide.call(
        'ritual_ZNK27QDesignerWidgetBoxInterface13categoryCountEv',
    )

  @overload(int)
  @AbstractCute
  def category(self, cat_idx: int) -> Category:
    """
    Qt's 'Category QDesignerWidgetBoxInterface::category(int cat_idx) const',
    an abstract method: a class built on QDesignerWidgetBoxInterface writes
    it, and Qt calls what it wrote. No object is made of a class that leaves
    it unwritten; see 'AbstractCute'. Called on an eldritch object, one Qt
    made of a class of its own that writes the method in C++, it calls Qt.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesignerwidgetboxinterface.html#category

    Parameters
    ----------

    cat_idx : int
      Passed on as it is.

    Returns
    -------

    Category
      A new cute QDesignerWidgetBoxInterface::Category around the copy Qt
      gave back. Python owns it.

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program built on
      QDesignerWidgetBoxInterface, as 'super().category(cat_idx)': Qt has no
      'category' of its own to run.
    """
    #  Category QDesignerWidgetBoxInterface::category(int cat_idx) const
    if self.uglySide.isOurs():
      infoSpec = """Qt's QDesignerWidgetBoxInterface has no 'category' of
      its own: it is an abstract method, which '%s' writes itself."""
      info = infoSpec % type(self).__name__
      raise NotImplementedError(' '.join(info.split()))
    address = self.uglySide.call(
        'ritual_ZNK27QDesignerWidgetBoxInterface8categoryEi', cat_idx,
    )
    return QDesignerWidgetBoxInterface.Category._cuteOwning(address)

  @overload(int)
  @AbstractCute
  def widgetCount(self, cat_idx: int) -> int:
    """
    Qt's 'int QDesignerWidgetBoxInterface::widgetCount(int cat_idx) const',
    an abstract method: a class built on QDesignerWidgetBoxInterface writes
    it, and Qt calls what it wrote. No object is made of a class that leaves
    it unwritten; see 'AbstractCute'. Called on an eldritch object, one Qt
    made of a class of its own that writes the method in C++, it calls Qt.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesignerwidgetboxinterface.html#widgetCount

    Parameters
    ----------

    cat_idx : int
      Passed on as it is.

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program built on
      QDesignerWidgetBoxInterface, as 'super().widgetCount(cat_idx)': Qt has
      no 'widgetCount' of its own to run.
    """
    #  int QDesignerWidgetBoxInterface::widgetCount(int cat_idx) const
    if self.uglySide.isOurs():
      infoSpec = """Qt's QDesignerWidgetBoxInterface has no 'widgetCount'
      of its own: it is an abstract method, which '%s' writes itself."""
      info = infoSpec % type(self).__name__
      raise NotImplementedError(' '.join(info.split()))
    return self.uglySide.call(
        'ritual_ZNK27QDesignerWidgetBoxInterface11widgetCountEi', cat_idx,
    )

  @overload(int, int)
  @AbstractCute
  def widget(self, cat_idx: int, wgt_idx: int) -> Widget:
    """
    Qt's 'Widget QDesignerWidgetBoxInterface::widget(int cat_idx, int
    wgt_idx) const', an abstract method: a class built on
    QDesignerWidgetBoxInterface writes it, and Qt calls what it wrote. No
    object is made of a class that leaves it unwritten; see 'AbstractCute'.
    Called on an eldritch object, one Qt made of a class of its own that
    writes the method in C++, it calls Qt.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesignerwidgetboxinterface.html#widget

    Parameters
    ----------

    cat_idx : int
      Passed on as it is.

    wgt_idx : int
      Passed on as it is.

    Returns
    -------

    Widget
      A new cute QDesignerWidgetBoxInterface::Widget around the copy Qt gave
      back. Python owns it.

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program built on
      QDesignerWidgetBoxInterface, as 'super().widget(cat_idx, wgt_idx)': Qt
      has no 'widget' of its own to run.
    """
    #  Widget QDesignerWidgetBoxInterface::widget(int cat_idx, int wgt_idx)
    #      const
    if self.uglySide.isOurs():
      infoSpec = """Qt's QDesignerWidgetBoxInterface has no 'widget' of
      its own: it is an abstract method, which '%s' writes itself."""
      info = infoSpec % type(self).__name__
      raise NotImplementedError(' '.join(info.split()))
    address = self.uglySide.call(
        'ritual_ZNK27QDesignerWidgetBoxInterface6widgetEii',
        cat_idx, wgt_idx,
    )
    return QDesignerWidgetBoxInterface.Widget._cuteOwning(address)

  @AbstractCute
  def fileName(self) -> str:
    """
    Qt's 'QString QDesignerWidgetBoxInterface::fileName() const', an abstract
    method: a class built on QDesignerWidgetBoxInterface writes it, and Qt
    calls what it wrote. No object is made of a class that leaves it
    unwritten; see 'AbstractCute'. Called on an eldritch object, one Qt made
    of a class of its own that writes the method in C++, it calls Qt.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesignerwidgetboxinterface.html#fileName

    Returns
    -------

    str
      The text Qt gave back.

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program built on
      QDesignerWidgetBoxInterface, as 'super().fileName()': Qt has no
      'fileName' of its own to run.
    """
    #  QString QDesignerWidgetBoxInterface::fileName() const
    if self.uglySide.isOurs():
      infoSpec = """Qt's QDesignerWidgetBoxInterface has no 'fileName' of
      its own: it is an abstract method, which '%s' writes itself."""
      info = infoSpec % type(self).__name__
      raise NotImplementedError(' '.join(info.split()))
    return self.uglySide.call(
        'ritual_ZNK27QDesignerWidgetBoxInterface8fileNameEv',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(str)
  @AbstractCute
  def setFileName(self, file_name: str) -> None:
    """
    Qt's 'void QDesignerWidgetBoxInterface::setFileName(const QString
    &file_name)', an abstract method: a class built on
    QDesignerWidgetBoxInterface writes it, and Qt calls what it wrote. No
    object is made of a class that leaves it unwritten; see 'AbstractCute'.
    Called on an eldritch object, one Qt made of a class of its own that
    writes the method in C++, it calls Qt.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesignerwidgetboxinterface.html#setFileName

    Parameters
    ----------

    file_name : str
      Passed on as it is: a QString is made of it for the call.

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program built on
      QDesignerWidgetBoxInterface, as 'super().setFileName(file_name)': Qt
      has no 'setFileName' of its own to run.
    """
    #  void QDesignerWidgetBoxInterface::setFileName(const QString
    #      &file_name)
    if self.uglySide.isOurs():
      infoSpec = """Qt's QDesignerWidgetBoxInterface has no 'setFileName'
      of its own: it is an abstract method, which '%s' writes itself."""
      info = infoSpec % type(self).__name__
      raise NotImplementedError(' '.join(info.split()))
    self.uglySide.call(
        'ritual_ZN27QDesignerWidgetBoxInterface11setFileNameERK7QString',
        file_name,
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
  @overload(QWidget)
  @overload(NoneType)
  @overload(QWidget, Qt.WindowFlags)
  @overload(NoneType, Qt.WindowFlags)
  def __init__(
      self,
      parent: Optional[QWidget] = None,
      flags: Qt.WindowFlags = Qt.WindowFlags(),
  ) -> None:
    """
    Calls Qt's
    'QDesignerWidgetBoxInterface::QDesignerWidgetBoxInterface(QWidget
    *parent, Qt::WindowFlags flags)' at once: Qt watches the object from then
    on.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesignerwidgetboxinterface.html

    Parameters
    ----------

    parent : Optional[QWidget]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.

    flags : Qt.WindowFlags
      Passed on as its number. May be left out, as in Qt: it is then
      Qt.WindowFlags().
    """
    #  QDesignerWidgetBoxInterface::QDesignerWidgetBoxInterface(QWidget
    #      *parent, Qt::WindowFlags flags)
    self._noteCreation(QDesignerWidgetBoxInterface, lambda: Rituals.callFrom(
        'QtDesigner',
        'ritual_ZN27QDesignerWidgetBoxInterfaceC1EP7QWidget6QFlagsIN2Qt10Wi'
        'ndowTypeEE',
        self._addressOf(parent), flags.value,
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

  @overload(Category)
  @AbstractCute
  def addCategory(self, cat: Category) -> None:
    """
    Qt's 'void QDesignerWidgetBoxInterface::addCategory(const Category
    &cat)', an abstract method: a class built on QDesignerWidgetBoxInterface
    writes it, and Qt calls what it wrote. No object is made of a class that
    leaves it unwritten; see 'AbstractCute'. Called on an eldritch object,
    one Qt made of a class of its own that writes the method in C++, it calls
    Qt.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesignerwidgetboxinterface.html#addCategory

    Parameters
    ----------

    cat : Category
      Passed on as a value: Qt reads the C++
      QDesignerWidgetBoxInterface::Category, which stays Python's own.

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program built on
      QDesignerWidgetBoxInterface, as 'super().addCategory(cat)': Qt has no
      'addCategory' of its own to run.
    """
    #  void QDesignerWidgetBoxInterface::addCategory(const Category &cat)
    if self.uglySide.isOurs():
      infoSpec = """Qt's QDesignerWidgetBoxInterface has no 'addCategory'
      of its own: it is an abstract method, which '%s' writes itself."""
      info = infoSpec % type(self).__name__
      raise NotImplementedError(' '.join(info.split()))
    self.uglySide.call(
        'ritual_ZN27QDesignerWidgetBoxInterface11addCategoryERKNS_8Category'
        'E',
        self._valueOf(cat),
    )

  @overload(int)
  @AbstractCute
  def removeCategory(self, cat_idx: int) -> None:
    """
    Qt's 'void QDesignerWidgetBoxInterface::removeCategory(int cat_idx)', an
    abstract method: a class built on QDesignerWidgetBoxInterface writes it,
    and Qt calls what it wrote. No object is made of a class that leaves it
    unwritten; see 'AbstractCute'. Called on an eldritch object, one Qt made
    of a class of its own that writes the method in C++, it calls Qt.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesignerwidgetboxinterface.html#removeCategory

    Parameters
    ----------

    cat_idx : int
      Passed on as it is.

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program built on
      QDesignerWidgetBoxInterface, as 'super().removeCategory(cat_idx)': Qt
      has no 'removeCategory' of its own to run.
    """
    #  void QDesignerWidgetBoxInterface::removeCategory(int cat_idx)
    if self.uglySide.isOurs():
      infoSpec = """Qt's QDesignerWidgetBoxInterface has no
      'removeCategory' of its own: it is an abstract method, which '%s'
      writes itself."""
      info = infoSpec % type(self).__name__
      raise NotImplementedError(' '.join(info.split()))
    self.uglySide.call(
        'ritual_ZN27QDesignerWidgetBoxInterface14removeCategoryEi', cat_idx,
    )

  @overload(int, Widget)
  @AbstractCute
  def addWidget(self, cat_idx: int, wgt: Widget) -> None:
    """
    Qt's 'void QDesignerWidgetBoxInterface::addWidget(int cat_idx, const
    Widget &wgt)', an abstract method: a class built on
    QDesignerWidgetBoxInterface writes it, and Qt calls what it wrote. No
    object is made of a class that leaves it unwritten; see 'AbstractCute'.
    Called on an eldritch object, one Qt made of a class of its own that
    writes the method in C++, it calls Qt.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesignerwidgetboxinterface.html#addWidget

    Parameters
    ----------

    cat_idx : int
      Passed on as it is.

    wgt : Widget
      Passed on as a value: Qt reads the C++
      QDesignerWidgetBoxInterface::Widget, which stays Python's own.

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program built on
      QDesignerWidgetBoxInterface, as 'super().addWidget(cat_idx, wgt)': Qt
      has no 'addWidget' of its own to run.
    """
    #  void QDesignerWidgetBoxInterface::addWidget(int cat_idx, const Widget
    #      &wgt)
    if self.uglySide.isOurs():
      infoSpec = """Qt's QDesignerWidgetBoxInterface has no 'addWidget' of
      its own: it is an abstract method, which '%s' writes itself."""
      info = infoSpec % type(self).__name__
      raise NotImplementedError(' '.join(info.split()))
    self.uglySide.call(
        'ritual_ZN27QDesignerWidgetBoxInterface9addWidgetEiRKNS_6WidgetE',
        cat_idx, self._valueOf(wgt),
    )

  @overload(int, int)
  @AbstractCute
  def removeWidget(self, cat_idx: int, wgt_idx: int) -> None:
    """
    Qt's 'void QDesignerWidgetBoxInterface::removeWidget(int cat_idx, int
    wgt_idx)', an abstract method: a class built on
    QDesignerWidgetBoxInterface writes it, and Qt calls what it wrote. No
    object is made of a class that leaves it unwritten; see 'AbstractCute'.
    Called on an eldritch object, one Qt made of a class of its own that
    writes the method in C++, it calls Qt.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesignerwidgetboxinterface.html#removeWidget

    Parameters
    ----------

    cat_idx : int
      Passed on as it is.

    wgt_idx : int
      Passed on as it is.

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program built on
      QDesignerWidgetBoxInterface, as 'super().removeWidget(cat_idx,
      wgt_idx)': Qt has no 'removeWidget' of its own to run.
    """
    #  void QDesignerWidgetBoxInterface::removeWidget(int cat_idx, int
    #      wgt_idx)
    if self.uglySide.isOurs():
      infoSpec = """Qt's QDesignerWidgetBoxInterface has no 'removeWidget'
      of its own: it is an abstract method, which '%s' writes itself."""
      info = infoSpec % type(self).__name__
      raise NotImplementedError(' '.join(info.split()))
    self.uglySide.call(
        'ritual_ZN27QDesignerWidgetBoxInterface12removeWidgetEii',
        cat_idx, wgt_idx,
    )

  @overload(str)
  def findOrInsertCategory(self, categoryName: str) -> int:
    """
    Calls Qt's 'int QDesignerWidgetBoxInterface::findOrInsertCategory(const
    QString &categoryName)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesignerwidgetboxinterface.html

    Parameters
    ----------

    categoryName : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  int QDesignerWidgetBoxInterface::findOrInsertCategory(const QString
    #      &categoryName)
    return self.uglySide.call(
        'ritual_ZN27QDesignerWidgetBoxInterface20findOrInsertCategoryERK7QS'
        'tring',
        categoryName,
    )

  @overload(QList[QDesignerDnDItemInterface], QPoint)
  @AbstractCute
  def dropWidgets(
      self,
      item_list: QList[QDesignerDnDItemInterface],
      global_mouse_pos: QPoint,
  ) -> None:
    """
    Qt's 'void QDesignerWidgetBoxInterface::dropWidgets(const
    QList<QDesignerDnDItemInterface *> &item_list, const QPoint
    &global_mouse_pos)', an abstract method: a class built on
    QDesignerWidgetBoxInterface writes it, and Qt calls what it wrote. No
    object is made of a class that leaves it unwritten; see 'AbstractCute'.
    Called on an eldritch object, one Qt made of a class of its own that
    writes the method in C++, it calls Qt.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesignerwidgetboxinterface.html#dropWidgets

    Parameters
    ----------

    item_list : QList[QDesignerDnDItemInterface]
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.

    global_mouse_pos : QPoint
      Passed on as a value: Qt reads the C++ QPoint, which stays Python's
      own.

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program built on
      QDesignerWidgetBoxInterface, as 'super().dropWidgets(item_list,
      global_mouse_pos)': Qt has no 'dropWidgets' of its own to run.
    """
    #  void QDesignerWidgetBoxInterface::dropWidgets(const
    #      QList<QDesignerDnDItemInterface *> &item_list, const QPoint
    #      &global_mouse_pos)
    if self.uglySide.isOurs():
      infoSpec = """Qt's QDesignerWidgetBoxInterface has no 'dropWidgets'
      of its own: it is an abstract method, which '%s' writes itself."""
      info = infoSpec % type(self).__name__
      raise NotImplementedError(' '.join(info.split()))
    self.uglySide.call(
        'ritual_ZN27QDesignerWidgetBoxInterface11dropWidgetsERK5QListIP25QD'
        'esignerDnDItemInterfaceERK6QPoint',
        self._valueOf(item_list), self._valueOf(global_mouse_pos),
    )

  @AbstractCute
  def load(self) -> bool:
    """
    Qt's 'bool QDesignerWidgetBoxInterface::load()', an abstract method: a
    class built on QDesignerWidgetBoxInterface writes it, and Qt calls what
    it wrote. No object is made of a class that leaves it unwritten; see
    'AbstractCute'. Called on an eldritch object, one Qt made of a class of
    its own that writes the method in C++, it calls Qt.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesignerwidgetboxinterface.html#load

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program built on
      QDesignerWidgetBoxInterface, as 'super().load()': Qt has no 'load' of
      its own to run.
    """
    #  bool QDesignerWidgetBoxInterface::load()
    if self.uglySide.isOurs():
      infoSpec = """Qt's QDesignerWidgetBoxInterface has no 'load' of its
      own: it is an abstract method, which '%s' writes itself."""
      info = infoSpec % type(self).__name__
      raise NotImplementedError(' '.join(info.split()))
    return self.uglySide.call(
        'ritual_ZN27QDesignerWidgetBoxInterface4loadEv',
    )

  @AbstractCute
  def save(self) -> bool:
    """
    Qt's 'bool QDesignerWidgetBoxInterface::save()', an abstract method: a
    class built on QDesignerWidgetBoxInterface writes it, and Qt calls what
    it wrote. No object is made of a class that leaves it unwritten; see
    'AbstractCute'. Called on an eldritch object, one Qt made of a class of
    its own that writes the method in C++, it calls Qt.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesignerwidgetboxinterface.html#save

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program built on
      QDesignerWidgetBoxInterface, as 'super().save()': Qt has no 'save' of
      its own to run.
    """
    #  bool QDesignerWidgetBoxInterface::save()
    if self.uglySide.isOurs():
      infoSpec = """Qt's QDesignerWidgetBoxInterface has no 'save' of its
      own: it is an abstract method, which '%s' writes itself."""
      info = infoSpec % type(self).__name__
      raise NotImplementedError(' '.join(info.split()))
    return self.uglySide.call(
        'ritual_ZN27QDesignerWidgetBoxInterface4saveEv',
    )
