"""
QTextHtmlImporter binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtGui/6.12.0/QtGui/private/qtextdocumentfragment_p.h, Qt 6.12.0. Changes
#  made here are lost.
#
#  Qt means QTextHtmlImporter to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.keenum import Kee
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, CuteNum, MetaCute, WAIT
from ..occult import Rituals
from ..QtCore import QList, QStringList
from . import QTextHtmlParser, QTextHtmlParserNode

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from . import QTextBlockFormat, QTextCharFormat, QTextTable, QTextTableCell
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QTextBlockFormat = WAIT['QTextBlockFormat']
  QTextCharFormat = WAIT['QTextCharFormat']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QTextHtmlImporter(QTextHtmlParser):
  """
  The cute side of Qt's QTextHtmlImporter: a plain Python object standing in
  front of one C++ QTextHtmlImporter.

  It is built on the cute 'QTextHtmlParser', as Qt's QTextHtmlImporter is
  built on Qt's QTextHtmlParser, and has everything that class has.

  C++ hands a QTextHtmlImporter around as a copy, so every C++
  QTextHtmlImporter behind a cute one is Python's own: it is removed, by the
  ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QTextHtmlImporter that has a ritual and that Python
  can call so far, 7 names in all: 'import_', 'closeTag', 'scanTable',
  'appendBlock', 'appendNodeText', 'processBlockNode', 'processSpecialNodes'.
  It can be made from Python, in 1 way; see '__init__'. The data members of
  Qt's QTextHtmlImporter that Python can read are attributes, 15 in all:
  'lists', 'indent', 'headingLevel', 'namedAnchors', 'tables',
  'compressNextWhitespace', 'doc', 'cursor', 'wsm', 'importMode', 'hasBlock',
  'forceBlockMerging', 'blockTagClosed', 'currentNodeIdx', 'currentNode'; see
  the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QTextHtmlImporter::~QTextHtmlImporter()': the destructor: Python
    removes its C++ QTextHtmlImporter by it, and has no other use for it.

  What has no ritual
  ------------------

  1 of the 10 functions Qt declares: 1 leans on 'QTextHtmlParser.

  What to expect
  --------------

  - The C++ QTextHtmlImporter is created at the first use, not by
    'QTextHtmlImporter(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QTextHtmlImporter back gives a copy the ritual made
    for Python, in a new cute QTextHtmlImporter.
  """

  #  The enums Qt writes inside QTextHtmlImporter, each a class in here as in
  #  C++, and the names Qt has for the combinations of its flags enums.

  class ImportMode(CuteNum):
    """
    The enum 'QTextHtmlImporter::ImportMode' of Qt, with the 2 names Qt gives
    in it.
    """

    ImportToFragment = Kee[int](0)
    ImportToDocument = Kee[int](1)

  class ProcessNodeResult(CuteNum):
    """
    The enum 'QTextHtmlImporter::ProcessNodeResult' of Qt, with the 3 names
    Qt gives in it.
    """

    ContinueWithNextNode = Kee[int](0)
    ContinueWithCurrentNode = Kee[int](1)
    ContinueWithNextSibling = Kee[int](2)

  class WhiteSpace(CuteNum):
    """
    The enum 'QTextHtmlImporter::WhiteSpace' of Qt, with the 3 names Qt gives
    in it.
    """

    RemoveWhiteSpace = Kee[int](0)
    CollapseWhiteSpace = Kee[int](1)
    PreserveWhiteSpace = Kee[int](2)

  #  The classes Qt writes inside QTextHtmlImporter, each a class in here as
  #  in C++.

  class List(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QTextHtmlImporter::List: a plain Python object
    standing in front of one C++ QTextHtmlImporter::List.

    C++ hands a QTextHtmlImporter::List around as a copy, so every C++
    QTextHtmlImporter::List behind a cute one is Python's own: it is removed,
    by the ritual named in '__delete_ritual__', when the cute object goes.

    What exists
    -----------

    No function of Qt's QTextHtmlImporter::List yet. It can be made from
    Python, in 2 ways; see '__init__'. The data members of Qt's
    QTextHtmlImporter::List that Python can read are attributes, 3 in all:
    'format', 'listNode', 'list'; see the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QTextHtmlImporter::List::~List()': the destructor: Python removes
      its C++ QTextHtmlImporter::List by it, and has no other use for it.
    - Qt's 'writes the data member QPointer<QTextList>
      QTextHtmlImporter::List::list': a data member of a type Python has no
      way to hand over yet.

    What to expect
    --------------

    - The C++ QTextHtmlImporter::List is created at the first use, not by
      'QTextHtmlImporter::List(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QTextHtmlImporter::List back gives a copy the
      ritual made for Python, in a new cute QTextHtmlImporter::List.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QTextHtmlImporter::List'

    #  Qt's '~QTextHtmlImporter::List()'. Naming it makes this a value class:
    #  Python owns every C++ QTextHtmlImporter::List behind a cute one, and
    #  removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN17QTextHtmlImporter4ListD1Ev'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QTextHtmlImporter::List, each read and
    #  written by rituals of its own. A member that is a value of a class is
    #  read in place: what reading it gives stands for the member itself, so
    #  a change made through it changes this object, as in C++. One that
    #  cannot be changed has no function writing it, and writing it is
    #  refused.
    format = Field()
    listNode = Field()
    list = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @format.GET
    def _getFormat(self) -> QTextListFormat:
      """
      Reads Qt's data member 'QTextListFormat
      QTextHtmlImporter::List::format' in place: what it gives stands for the
      member itself, and a change made through it changes this
      QTextHtmlImporter::List. It keeps this object alive while it is held.
      """
      #  reads the data member QTextListFormat
      #      QTextHtmlImporter::List::format
      address = self.uglySide.call(
          'ritual_get_17QTextHtmlImporter4List6format',
      )
      from . import QTextListFormat
      return QTextListFormat._cuteInside(address, self)

    @listNode.GET
    def _getListNode(self) -> int:
      """
      Reads Qt's data member 'int QTextHtmlImporter::List::listNode'.
      """
      #  reads the data member int QTextHtmlImporter::List::listNode
      return self.uglySide.call(
          'ritual_get_17QTextHtmlImporter4List8listNode',
      )

    @list.GET
    def _getList(self) -> Optional[QTextList]:
      """
      Reads Qt's data member 'QPointer<QTextList>
      QTextHtmlImporter::List::list'.
      """
      #  reads the data member QPointer<QTextList>
      #      QTextHtmlImporter::List::list
      address = self.uglySide.call(
          'ritual_get_17QTextHtmlImporter4List4list',
      )
      from . import QTextList
      return QTextList._cuteAt(address)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @format.SET
    def _setFormat(self, value: QTextListFormat) -> None:
      """
      Writes Qt's data member 'QTextListFormat
      QTextHtmlImporter::List::format'. Anything but what the member holds is
      refused with 'TypeException'.
      """
      from . import QTextListFormat
      if not isinstance(value, QTextListFormat):
        raise TypeException('format', value, QTextListFormat)
      #  writes the data member QTextListFormat
      #      QTextHtmlImporter::List::format
      self.uglySide.call(
          'ritual_set_17QTextHtmlImporter4List6format', self._valueOf(value),
      )

    @listNode.SET
    def _setListNode(self, value: int) -> None:
      """
      Writes Qt's data member 'int QTextHtmlImporter::List::listNode'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('listNode', value, int)
      #  writes the data member int QTextHtmlImporter::List::listNode
      self.uglySide.call(
          'ritual_set_17QTextHtmlImporter4List8listNode', value,
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> List:
      """
      Gives a new QTextHtmlImporter::List made by Qt's copy constructor: a
      C++ QTextHtmlImporter::List of its own, which Python owns, holding what
      this one holds.
      """
      return QTextHtmlImporter.List(self)

    def __deepcopy__(self, memo: dict) -> List:
      """As '__copy__': C++ copies a QTextHtmlImporter::List whole."""
      return QTextHtmlImporter.List(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's 'QTextHtmlImporter::List::List()', which
      is called at the first use.

      Qt's own words: https://doc.qt.io/qt-6/qtexthtmlimporter-list.html#List
      """
      #  QTextHtmlImporter::List::List()
      self._noteCreation(QTextHtmlImporter.List, lambda: Rituals.callFrom(
          'QtGui', 'ritual_ZN17QTextHtmlImporter4ListC1Ev',
      ))

    @overload(THIS)
    def __init__(self, other: QTextHtmlImporter.List) -> None:
      """
      Notes what was given, for Qt's 'QTextHtmlImporter::List::List(const
      QTextHtmlImporter::List &other)', which is called at the first use.

      Qt's own words: https://doc.qt.io/qt-6/qtexthtmlimporter-list.html#List

      Parameters
      ----------

      other : QTextHtmlImporter.List
        Passed on as a value: Qt reads the C++ QTextHtmlImporter::List, which
        stays Python's own.
      """
      #  QTextHtmlImporter::List::List(const QTextHtmlImporter::List &other)
      self._noteCreation(QTextHtmlImporter.List, lambda: Rituals.callFrom(
          'QtGui', 'ritual_ZN17QTextHtmlImporter4ListC1ERKS0_',
          self._valueOf(other),
      ))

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

  #  Qt's 'QList<QTextHtmlImporter::List>': the list of
  #  QTextHtmlImporter::List, which 'QList[List]' gives. It is made here, so
  #  that there is one as soon as there can be a QTextHtmlImporter::List.
  QList.createSpecialization(
      List, 'value',
      make='ritual_list_make_QTextHtmlImporter__List',
      add='ritual_list_add_QTextHtmlImporter__List',
      size='ritual_list_size_QTextHtmlImporter__List',
      at='ritual_list_at_QTextHtmlImporter__List',
      drop='ritual_list_drop_QTextHtmlImporter__List',
  )

  class RowColSpanInfo(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QTextHtmlImporter::RowColSpanInfo: a plain Python
    object standing in front of one C++ QTextHtmlImporter::RowColSpanInfo.

    C++ hands a QTextHtmlImporter::RowColSpanInfo around as a copy, so every
    C++ QTextHtmlImporter::RowColSpanInfo behind a cute one is Python's own:
    it is removed, by the ritual named in '__delete_ritual__', when the cute
    object goes.

    What exists
    -----------

    No function of Qt's QTextHtmlImporter::RowColSpanInfo yet. It can be made
    from Python, in 2 ways; see '__init__'. The data members of Qt's
    QTextHtmlImporter::RowColSpanInfo that Python can read are attributes, 4
    in all: 'row', 'col', 'rowSpan', 'colSpan'; see the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QTextHtmlImporter::RowColSpanInfo::~RowColSpanInfo()': the
      destructor: Python removes its C++ QTextHtmlImporter::RowColSpanInfo by
      it, and has no other use for it.

    What to expect
    --------------

    - The C++ QTextHtmlImporter::RowColSpanInfo is created at the first use,
      not by 'QTextHtmlImporter::RowColSpanInfo(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QTextHtmlImporter::RowColSpanInfo back gives a copy
      the ritual made for Python, in a new cute
      QTextHtmlImporter::RowColSpanInfo.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QTextHtmlImporter::RowColSpanInfo'

    #  Qt's '~QTextHtmlImporter::RowColSpanInfo()'. Naming it makes this a
    #  value class: Python owns every C++ QTextHtmlImporter::RowColSpanInfo
    #  behind a cute one, and removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN17QTextHtmlImporter14RowColSpanInfoD1Ev'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QTextHtmlImporter::RowColSpanInfo, each read
    #  and written by rituals of its own. A member that is a value of a class
    #  is read in place: what reading it gives stands for the member itself,
    #  so a change made through it changes this object, as in C++. One that
    #  cannot be changed has no function writing it, and writing it is
    #  refused.
    row = Field()
    col = Field()
    rowSpan = Field()
    colSpan = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @row.GET
    def _getRow(self) -> int:
      """
      Reads Qt's data member 'int QTextHtmlImporter::RowColSpanInfo::row'.
      """
      #  reads the data member int QTextHtmlImporter::RowColSpanInfo::row
      return self.uglySide.call(
          'ritual_get_17QTextHtmlImporter14RowColSpanInfo3row',
      )

    @col.GET
    def _getCol(self) -> int:
      """
      Reads Qt's data member 'int QTextHtmlImporter::RowColSpanInfo::col'.
      """
      #  reads the data member int QTextHtmlImporter::RowColSpanInfo::col
      return self.uglySide.call(
          'ritual_get_17QTextHtmlImporter14RowColSpanInfo3col',
      )

    @rowSpan.GET
    def _getRowSpan(self) -> int:
      """
      Reads Qt's data member 'int
      QTextHtmlImporter::RowColSpanInfo::rowSpan'.
      """
      #  reads the data member int QTextHtmlImporter::RowColSpanInfo::rowSpan
      return self.uglySide.call(
          'ritual_get_17QTextHtmlImporter14RowColSpanInfo7rowSpan',
      )

    @colSpan.GET
    def _getColSpan(self) -> int:
      """
      Reads Qt's data member 'int
      QTextHtmlImporter::RowColSpanInfo::colSpan'.
      """
      #  reads the data member int QTextHtmlImporter::RowColSpanInfo::colSpan
      return self.uglySide.call(
          'ritual_get_17QTextHtmlImporter14RowColSpanInfo7colSpan',
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @row.SET
    def _setRow(self, value: int) -> None:
      """
      Writes Qt's data member 'int QTextHtmlImporter::RowColSpanInfo::row'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('row', value, int)
      #  writes the data member int QTextHtmlImporter::RowColSpanInfo::row
      self.uglySide.call(
          'ritual_set_17QTextHtmlImporter14RowColSpanInfo3row', value,
      )

    @col.SET
    def _setCol(self, value: int) -> None:
      """
      Writes Qt's data member 'int QTextHtmlImporter::RowColSpanInfo::col'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('col', value, int)
      #  writes the data member int QTextHtmlImporter::RowColSpanInfo::col
      self.uglySide.call(
          'ritual_set_17QTextHtmlImporter14RowColSpanInfo3col', value,
      )

    @rowSpan.SET
    def _setRowSpan(self, value: int) -> None:
      """
      Writes Qt's data member 'int
      QTextHtmlImporter::RowColSpanInfo::rowSpan'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('rowSpan', value, int)
      #  writes the data member int
      #      QTextHtmlImporter::RowColSpanInfo::rowSpan
      self.uglySide.call(
          'ritual_set_17QTextHtmlImporter14RowColSpanInfo7rowSpan', value,
      )

    @colSpan.SET
    def _setColSpan(self, value: int) -> None:
      """
      Writes Qt's data member 'int
      QTextHtmlImporter::RowColSpanInfo::colSpan'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('colSpan', value, int)
      #  writes the data member int
      #      QTextHtmlImporter::RowColSpanInfo::colSpan
      self.uglySide.call(
          'ritual_set_17QTextHtmlImporter14RowColSpanInfo7colSpan', value,
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> RowColSpanInfo:
      """
      Gives a new QTextHtmlImporter::RowColSpanInfo made by Qt's copy
      constructor: a C++ QTextHtmlImporter::RowColSpanInfo of its own, which
      Python owns, holding what this one holds.
      """
      return QTextHtmlImporter.RowColSpanInfo(self)

    def __deepcopy__(self, memo: dict) -> RowColSpanInfo:
      """As '__copy__': C++ copies a QTextHtmlImporter::RowColSpanInfo whole."""
      return QTextHtmlImporter.RowColSpanInfo(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QTextHtmlImporter::RowColSpanInfo::RowColSpanInfo()', which is called
      at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qtexthtmlimporter-rowcolspaninfo.html
      """
      #  QTextHtmlImporter::RowColSpanInfo::RowColSpanInfo()
      self._noteCreation(
          QTextHtmlImporter.RowColSpanInfo, lambda: Rituals.callFrom(
              'QtGui', 'ritual_ZN17QTextHtmlImporter14RowColSpanInfoC1Ev',
          ))

    @overload(THIS)
    def __init__(self, other: QTextHtmlImporter.RowColSpanInfo) -> None:
      """
      Notes what was given, for Qt's
      'QTextHtmlImporter::RowColSpanInfo::RowColSpanInfo(const
      QTextHtmlImporter::RowColSpanInfo &other)', which is called at the
      first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qtexthtmlimporter-rowcolspaninfo.html

      Parameters
      ----------

      other : QTextHtmlImporter.RowColSpanInfo
        Passed on as a value: Qt reads the C++
        QTextHtmlImporter::RowColSpanInfo, which stays Python's own.
      """
      #  QTextHtmlImporter::RowColSpanInfo::RowColSpanInfo(const
      #      QTextHtmlImporter::RowColSpanInfo &other)
      self._noteCreation(
          QTextHtmlImporter.RowColSpanInfo, lambda: Rituals.callFrom(
              'QtGui',
              'ritual_ZN17QTextHtmlImporter14RowColSpanInfoC1ERKS0_',
              self._valueOf(other),
          ))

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

  class Table(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QTextHtmlImporter::Table: a plain Python object
    standing in front of one C++ QTextHtmlImporter::Table.

    C++ hands a QTextHtmlImporter::Table around as a copy, so every C++
    QTextHtmlImporter::Table behind a cute one is Python's own: it is
    removed, by the ritual named in '__delete_ritual__', when the cute object
    goes.

    What exists
    -----------

    No function of Qt's QTextHtmlImporter::Table yet. It can be made from
    Python, in 2 ways; see '__init__'. The data members of Qt's
    QTextHtmlImporter::Table that Python can read are attributes, 6 in all:
    'frame', 'isTextFrame', 'rows', 'columns', 'currentRow', 'lastIndent';
    see the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QTextHtmlImporter::Table::~Table()': the destructor: Python
      removes its C++ QTextHtmlImporter::Table by it, and has no other use
      for it.
    - Qt's 'writes the data member QPointer<QTextFrame>
      QTextHtmlImporter::Table::frame': a data member of a type Python has no
      way to hand over yet.
    - Qt's 'reads the data member TableCellIterator
      QTextHtmlImporter::Table::currentCell': names
      'QTextHtmlImporter::TableCellIterator', which stands beside this class
      inside 'QTextHtmlImporter' and cannot be named from here.

    What to expect
    --------------

    - The C++ QTextHtmlImporter::Table is created at the first use, not by
      'QTextHtmlImporter::Table(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QTextHtmlImporter::Table back gives a copy the
      ritual made for Python, in a new cute QTextHtmlImporter::Table.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QTextHtmlImporter::Table'

    #  Qt's '~QTextHtmlImporter::Table()'. Naming it makes this a value
    #  class: Python owns every C++ QTextHtmlImporter::Table behind a cute
    #  one, and removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN17QTextHtmlImporter5TableD1Ev'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QTextHtmlImporter::Table, each read and
    #  written by rituals of its own. A member that is a value of a class is
    #  read in place: what reading it gives stands for the member itself, so
    #  a change made through it changes this object, as in C++. One that
    #  cannot be changed has no function writing it, and writing it is
    #  refused.
    frame = Field()
    isTextFrame = Field()
    rows = Field()
    columns = Field()
    currentRow = Field()
    lastIndent = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @frame.GET
    def _getFrame(self) -> Optional[QTextFrame]:
      """
      Reads Qt's data member 'QPointer<QTextFrame>
      QTextHtmlImporter::Table::frame'.
      """
      #  reads the data member QPointer<QTextFrame>
      #      QTextHtmlImporter::Table::frame
      address = self.uglySide.call(
          'ritual_get_17QTextHtmlImporter5Table5frame',
      )
      from . import QTextFrame
      return QTextFrame._cuteAt(address)

    @isTextFrame.GET
    def _getIsTextFrame(self) -> bool:
      """
      Reads Qt's data member 'bool QTextHtmlImporter::Table::isTextFrame'.
      """
      #  reads the data member bool QTextHtmlImporter::Table::isTextFrame
      return self.uglySide.call(
          'ritual_get_17QTextHtmlImporter5Table11isTextFrame',
      )

    @rows.GET
    def _getRows(self) -> int:
      """
      Reads Qt's data member 'int QTextHtmlImporter::Table::rows'.
      """
      #  reads the data member int QTextHtmlImporter::Table::rows
      return self.uglySide.call('ritual_get_17QTextHtmlImporter5Table4rows')

    @columns.GET
    def _getColumns(self) -> int:
      """
      Reads Qt's data member 'int QTextHtmlImporter::Table::columns'.
      """
      #  reads the data member int QTextHtmlImporter::Table::columns
      return self.uglySide.call(
          'ritual_get_17QTextHtmlImporter5Table7columns',
      )

    @currentRow.GET
    def _getCurrentRow(self) -> int:
      """
      Reads Qt's data member 'int QTextHtmlImporter::Table::currentRow'.
      """
      #  reads the data member int QTextHtmlImporter::Table::currentRow
      return self.uglySide.call(
          'ritual_get_17QTextHtmlImporter5Table10currentRow',
      )

    @lastIndent.GET
    def _getLastIndent(self) -> int:
      """
      Reads Qt's data member 'int QTextHtmlImporter::Table::lastIndent'.
      """
      #  reads the data member int QTextHtmlImporter::Table::lastIndent
      return self.uglySide.call(
          'ritual_get_17QTextHtmlImporter5Table10lastIndent',
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @isTextFrame.SET
    def _setIsTextFrame(self, value: bool) -> None:
      """
      Writes Qt's data member 'bool QTextHtmlImporter::Table::isTextFrame'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, bool):
        raise TypeException('isTextFrame', value, bool)
      #  writes the data member bool QTextHtmlImporter::Table::isTextFrame
      self.uglySide.call(
          'ritual_set_17QTextHtmlImporter5Table11isTextFrame', value,
      )

    @rows.SET
    def _setRows(self, value: int) -> None:
      """
      Writes Qt's data member 'int QTextHtmlImporter::Table::rows'. Anything
      but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('rows', value, int)
      #  writes the data member int QTextHtmlImporter::Table::rows
      self.uglySide.call('ritual_set_17QTextHtmlImporter5Table4rows', value)

    @columns.SET
    def _setColumns(self, value: int) -> None:
      """
      Writes Qt's data member 'int QTextHtmlImporter::Table::columns'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('columns', value, int)
      #  writes the data member int QTextHtmlImporter::Table::columns
      self.uglySide.call(
          'ritual_set_17QTextHtmlImporter5Table7columns', value,
      )

    @currentRow.SET
    def _setCurrentRow(self, value: int) -> None:
      """
      Writes Qt's data member 'int QTextHtmlImporter::Table::currentRow'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('currentRow', value, int)
      #  writes the data member int QTextHtmlImporter::Table::currentRow
      self.uglySide.call(
          'ritual_set_17QTextHtmlImporter5Table10currentRow', value,
      )

    @lastIndent.SET
    def _setLastIndent(self, value: int) -> None:
      """
      Writes Qt's data member 'int QTextHtmlImporter::Table::lastIndent'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('lastIndent', value, int)
      #  writes the data member int QTextHtmlImporter::Table::lastIndent
      self.uglySide.call(
          'ritual_set_17QTextHtmlImporter5Table10lastIndent', value,
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> Table:
      """
      Gives a new QTextHtmlImporter::Table made by Qt's copy constructor: a
      C++ QTextHtmlImporter::Table of its own, which Python owns, holding
      what this one holds.
      """
      return QTextHtmlImporter.Table(self)

    def __deepcopy__(self, memo: dict) -> Table:
      """As '__copy__': C++ copies a QTextHtmlImporter::Table whole."""
      return QTextHtmlImporter.Table(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's 'QTextHtmlImporter::Table::Table()',
      which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qtexthtmlimporter-table.html#Table
      """
      #  QTextHtmlImporter::Table::Table()
      self._noteCreation(QTextHtmlImporter.Table, lambda: Rituals.callFrom(
          'QtGui', 'ritual_ZN17QTextHtmlImporter5TableC1Ev',
      ))

    @overload(THIS)
    def __init__(self, other: QTextHtmlImporter.Table) -> None:
      """
      Notes what was given, for Qt's 'QTextHtmlImporter::Table::Table(const
      QTextHtmlImporter::Table &other)', which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qtexthtmlimporter-table.html#Table

      Parameters
      ----------

      other : QTextHtmlImporter.Table
        Passed on as a value: Qt reads the C++ QTextHtmlImporter::Table,
        which stays Python's own.
      """
      #  QTextHtmlImporter::Table::Table(const QTextHtmlImporter::Table
      #      &other)
      self._noteCreation(QTextHtmlImporter.Table, lambda: Rituals.callFrom(
          'QtGui', 'ritual_ZN17QTextHtmlImporter5TableC1ERKS0_',
          self._valueOf(other),
      ))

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

  #  Qt's 'QList<QTextHtmlImporter::Table>': the list of
  #  QTextHtmlImporter::Table, which 'QList[Table]' gives. It is made here,
  #  so that there is one as soon as there can be a QTextHtmlImporter::Table.
  QList.createSpecialization(
      Table, 'value',
      make='ritual_list_make_QTextHtmlImporter__Table',
      add='ritual_list_add_QTextHtmlImporter__Table',
      size='ritual_list_size_QTextHtmlImporter__Table',
      at='ritual_list_at_QTextHtmlImporter__Table',
      drop='ritual_list_drop_QTextHtmlImporter__Table',
  )

  class TableCellIterator(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QTextHtmlImporter::TableCellIterator: a plain
    Python object standing in front of one C++
    QTextHtmlImporter::TableCellIterator.

    C++ hands a QTextHtmlImporter::TableCellIterator around as a copy, so
    every C++ QTextHtmlImporter::TableCellIterator behind a cute one is
    Python's own: it is removed, by the ritual named in '__delete_ritual__',
    when the cute object goes.

    What exists
    -----------

    Every function of Qt's QTextHtmlImporter::TableCellIterator that has a
    ritual and that Python can call so far, 2 names in all: 'atEnd', 'cell'.
    It can be made from Python, in 2 ways; see '__init__'. The data members
    of Qt's QTextHtmlImporter::TableCellIterator that Python can read are
    attributes, 3 in all: 'table', 'row', 'column'; see the section
    'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'TableCellIterator
      &QTextHtmlImporter::TableCellIterator::operator++()': an operator
      Python has no name for.
    - Qt's 'QTextHtmlImporter::TableCellIterator::~TableCellIterator()': the
      destructor: Python removes its C++ QTextHtmlImporter::TableCellIterator
      by it, and has no other use for it.

    What to expect
    --------------

    - The C++ QTextHtmlImporter::TableCellIterator is created at the first
      use, not by 'QTextHtmlImporter::TableCellIterator(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QTextHtmlImporter::TableCellIterator back gives a
      copy the ritual made for Python, in a new cute
      QTextHtmlImporter::TableCellIterator.
    """

    #  The cute classes this class names and is not built on. Each waits
    #  until it is made; see 'WAIT'. A type checker reads the imports at the
    #  top of the file instead.
    if not TYPE_CHECKING:
      QTextTable = WAIT['QTextTable']

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QTextHtmlImporter::TableCellIterator'

    #  What C++ makes a QTextHtmlImporter::TableCellIterator of, unasked,
    #  where a QTextHtmlImporter::TableCellIterator is taken: the one
    #  argument of each constructor Qt does not declare 'explicit'. A call
    #  given one of these where a QTextHtmlImporter::TableCellIterator is
    #  taken makes one of it; see 'CuteSpace'.
    __implicit_from__ = ('QTextTable',)

    #  Qt's '~QTextHtmlImporter::TableCellIterator()'. Naming it makes this a
    #  value class: Python owns every C++
    #  QTextHtmlImporter::TableCellIterator behind a cute one, and removes it
    #  by this ritual.
    __delete_ritual__ = 'ritual_ZN17QTextHtmlImporter17TableCellIteratorD1Ev'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QTextHtmlImporter::TableCellIterator, each
    #  read and written by rituals of its own. A member that is a value of a
    #  class is read in place: what reading it gives stands for the member
    #  itself, so a change made through it changes this object, as in C++.
    #  One that cannot be changed has no function writing it, and writing it
    #  is refused.
    table = Field()
    row = Field()
    column = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @table.GET
    def _getTable(self) -> Optional[QTextTable]:
      """
      Reads Qt's data member 'QTextTable *
      QTextHtmlImporter::TableCellIterator::table'.
      """
      #  reads the data member QTextTable *
      #      QTextHtmlImporter::TableCellIterator::table
      address = self.uglySide.call(
          'ritual_get_17QTextHtmlImporter17TableCellIterator5table',
      )
      from . import QTextTable
      return QTextTable._cuteAt(address)

    @row.GET
    def _getRow(self) -> int:
      """
      Reads Qt's data member 'int QTextHtmlImporter::TableCellIterator::row'.
      """
      #  reads the data member int QTextHtmlImporter::TableCellIterator::row
      return self.uglySide.call(
          'ritual_get_17QTextHtmlImporter17TableCellIterator3row',
      )

    @column.GET
    def _getColumn(self) -> int:
      """
      Reads Qt's data member 'int
      QTextHtmlImporter::TableCellIterator::column'.
      """
      #  reads the data member int
      #      QTextHtmlImporter::TableCellIterator::column
      return self.uglySide.call(
          'ritual_get_17QTextHtmlImporter17TableCellIterator6column',
      )

    def atEnd(self) -> bool:
      """
      Calls Qt's 'bool QTextHtmlImporter::TableCellIterator::atEnd() const'.

      Qt's own words:
      https://doc.qt.io/qt-6/qtexthtmlimporter-tablecelliterator.html#atEnd
      """
      #  bool QTextHtmlImporter::TableCellIterator::atEnd() const
      return self.uglySide.call(
          'ritual_ZNK17QTextHtmlImporter17TableCellIterator5atEndEv',
      )

    def cell(self) -> QTextTableCell:
      """
      Calls Qt's 'QTextTableCell QTextHtmlImporter::TableCellIterator::cell()
      const'.

      Qt's own words:
      https://doc.qt.io/qt-6/qtexthtmlimporter-tablecelliterator.html#cell

      Returns
      -------

      QTextTableCell
        A new cute QTextTableCell around the copy Qt gave back. Python owns
        it.
      """
      #  QTextTableCell QTextHtmlImporter::TableCellIterator::cell() const
      address = self.uglySide.call(
          'ritual_ZNK17QTextHtmlImporter17TableCellIterator4cellEv',
      )
      from . import QTextTableCell
      return QTextTableCell._cuteOwning(address)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @table.SET
    def _setTable(self, value: QTextTable) -> None:
      """
      Writes Qt's data member 'QTextTable *
      QTextHtmlImporter::TableCellIterator::table'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      from . import QTextTable
      if not isinstance(value, (QTextTable, NoneType)):
        raise TypeException('table', value, QTextTable, NoneType)
      #  writes the data member QTextTable *
      #      QTextHtmlImporter::TableCellIterator::table
      self.uglySide.call(
          'ritual_set_17QTextHtmlImporter17TableCellIterator5table',
          self._addressOf(value),
      )

    @row.SET
    def _setRow(self, value: int) -> None:
      """
      Writes Qt's data member 'int
      QTextHtmlImporter::TableCellIterator::row'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('row', value, int)
      #  writes the data member int QTextHtmlImporter::TableCellIterator::row
      self.uglySide.call(
          'ritual_set_17QTextHtmlImporter17TableCellIterator3row', value,
      )

    @column.SET
    def _setColumn(self, value: int) -> None:
      """
      Writes Qt's data member 'int
      QTextHtmlImporter::TableCellIterator::column'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('column', value, int)
      #  writes the data member int
      #      QTextHtmlImporter::TableCellIterator::column
      self.uglySide.call(
          'ritual_set_17QTextHtmlImporter17TableCellIterator6column', value,
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> TableCellIterator:
      """
      Gives a new QTextHtmlImporter::TableCellIterator made by Qt's copy
      constructor: a C++ QTextHtmlImporter::TableCellIterator of its own,
      which Python owns, holding what this one holds.
      """
      return QTextHtmlImporter.TableCellIterator(self)

    def __deepcopy__(self, memo: dict) -> TableCellIterator:
      """As '__copy__': C++ copies a QTextHtmlImporter::TableCellIterator whole."""
      return QTextHtmlImporter.TableCellIterator(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    @overload(QTextTable)
    @overload(NoneType)
    def __init__(self, t: Optional[QTextTable] = None) -> None:
      """
      Notes what was given, for Qt's
      'QTextHtmlImporter::TableCellIterator::TableCellIterator(QTextTable
      *t)', which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qtexthtmlimporter-tablecelliterator.html

      Parameters
      ----------

      t : Optional[QTextTable]
        Passed on as the address of its C++ object. None is passed on as no
        object. May be left out, as in Qt: it is then None.
      """
      #  QTextHtmlImporter::TableCellIterator::TableCellIterator(QTextTable
      #      *t)
      self._noteCreation(
          QTextHtmlImporter.TableCellIterator, lambda: Rituals.callFrom(
              'QtGui',
              'ritual_ZN17QTextHtmlImporter17TableCellIteratorC1EP10QTextTa'
              'ble',
              self._addressOf(t),
          ))

    @overload(THIS)
    def __init__(self, other: QTextHtmlImporter.TableCellIterator) -> None:
      """
      Notes what was given, for Qt's
      'QTextHtmlImporter::TableCellIterator::TableCellIterator(const
      QTextHtmlImporter::TableCellIterator &other)', which is called at the
      first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qtexthtmlimporter-tablecelliterator.html

      Parameters
      ----------

      other : QTextHtmlImporter.TableCellIterator
        Passed on as a value: Qt reads the C++
        QTextHtmlImporter::TableCellIterator, which stays Python's own.
      """
      #  QTextHtmlImporter::TableCellIterator::TableCellIterator(const
      #      QTextHtmlImporter::TableCellIterator &other)
      self._noteCreation(
          QTextHtmlImporter.TableCellIterator, lambda: Rituals.callFrom(
              'QtGui',
              'ritual_ZN17QTextHtmlImporter17TableCellIteratorC1ERKS0_',
              self._valueOf(other),
          ))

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

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QTextHtmlImporter'

  #  Qt's '~QTextHtmlImporter()'. Naming it makes this a value class: Python
  #  owns every C++ QTextHtmlImporter behind a cute one, and removes it by
  #  this ritual.
  __delete_ritual__ = 'ritual_ZN17QTextHtmlImporterD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QTextHtmlImporter, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  lists = Field()
  indent = Field()
  headingLevel = Field()
  namedAnchors = Field()
  tables = Field()
  compressNextWhitespace = Field()
  doc = Field()
  cursor = Field()
  wsm = Field()
  importMode = Field()
  hasBlock = Field()
  forceBlockMerging = Field()
  blockTagClosed = Field()
  currentNodeIdx = Field()
  currentNode = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @lists.GET
  def _getLists(self) -> QList[List]:
    """
    Reads Qt's data member 'QList<QTextHtmlImporter::List>
    QTextHtmlImporter::lists' in place: what it gives stands for the member
    itself, and a change made through it changes this QTextHtmlImporter. It
    keeps this object alive while it is held.
    """
    #  reads the data member QList<List> QTextHtmlImporter::lists
    address = self.uglySide.call('ritual_get_17QTextHtmlImporter5lists')
    return QList[QTextHtmlImporter.List]._cuteInside(address, self)

  @indent.GET
  def _getIndent(self) -> int:
    """
    Reads Qt's data member 'int QTextHtmlImporter::indent'.
    """
    #  reads the data member int QTextHtmlImporter::indent
    return self.uglySide.call('ritual_get_17QTextHtmlImporter6indent')

  @headingLevel.GET
  def _getHeadingLevel(self) -> int:
    """
    Reads Qt's data member 'int QTextHtmlImporter::headingLevel'.
    """
    #  reads the data member int QTextHtmlImporter::headingLevel
    return self.uglySide.call('ritual_get_17QTextHtmlImporter12headingLevel')

  @namedAnchors.GET
  def _getNamedAnchors(self) -> QStringList:
    """
    Reads Qt's data member 'QStringList QTextHtmlImporter::namedAnchors' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QTextHtmlImporter. It keeps this object alive
    while it is held.
    """
    #  reads the data member QStringList QTextHtmlImporter::namedAnchors
    address = self.uglySide.call(
        'ritual_get_17QTextHtmlImporter12namedAnchors',
    )
    return QStringList._cuteInside(address, self)

  @tables.GET
  def _getTables(self) -> QList[Table]:
    """
    Reads Qt's data member 'QList<QTextHtmlImporter::Table>
    QTextHtmlImporter::tables' in place: what it gives stands for the member
    itself, and a change made through it changes this QTextHtmlImporter. It
    keeps this object alive while it is held.
    """
    #  reads the data member QList<Table> QTextHtmlImporter::tables
    address = self.uglySide.call('ritual_get_17QTextHtmlImporter6tables')
    return QList[QTextHtmlImporter.Table]._cuteInside(address, self)

  @compressNextWhitespace.GET
  def _getCompressNextWhitespace(self) -> WhiteSpace:
    """
    Reads Qt's data member 'QTextHtmlImporter::WhiteSpace
    QTextHtmlImporter::compressNextWhitespace'.
    """
    #  reads the data member WhiteSpace
    #      QTextHtmlImporter::compressNextWhitespace
    return QTextHtmlImporter.WhiteSpace(self.uglySide.call(
        'ritual_get_17QTextHtmlImporter22compressNextWhitespace',
    ))

  @doc.GET
  def _getDoc(self) -> Optional[QTextDocument]:
    """
    Reads Qt's data member 'QTextDocument * QTextHtmlImporter::doc'.
    """
    #  reads the data member QTextDocument * QTextHtmlImporter::doc
    address = self.uglySide.call('ritual_get_17QTextHtmlImporter3doc')
    from . import QTextDocument
    return QTextDocument._cuteAt(address)

  @cursor.GET
  def _getCursor(self) -> QTextCursor:
    """
    Reads Qt's data member 'QTextCursor QTextHtmlImporter::cursor' in place:
    what it gives stands for the member itself, and a change made through it
    changes this QTextHtmlImporter. It keeps this object alive while it is
    held.
    """
    #  reads the data member QTextCursor QTextHtmlImporter::cursor
    address = self.uglySide.call('ritual_get_17QTextHtmlImporter6cursor')
    from . import QTextCursor
    return QTextCursor._cuteInside(address, self)

  @wsm.GET
  def _getWsm(self) -> QTextHtmlParserNode.WhiteSpaceMode:
    """
    Reads Qt's data member 'QTextHtmlParserNode::WhiteSpaceMode
    QTextHtmlImporter::wsm'.
    """
    #  reads the data member QTextHtmlParserNode::WhiteSpaceMode
    #      QTextHtmlImporter::wsm
    return QTextHtmlParserNode.WhiteSpaceMode(self.uglySide.call(
        'ritual_get_17QTextHtmlImporter3wsm',
    ))

  @importMode.GET
  def _getImportMode(self) -> ImportMode:
    """
    Reads Qt's data member 'QTextHtmlImporter::ImportMode
    QTextHtmlImporter::importMode'.
    """
    #  reads the data member ImportMode QTextHtmlImporter::importMode
    return QTextHtmlImporter.ImportMode(self.uglySide.call(
        'ritual_get_17QTextHtmlImporter10importMode',
    ))

  @hasBlock.GET
  def _getHasBlock(self) -> bool:
    """
    Reads Qt's data member 'bool QTextHtmlImporter::hasBlock'.
    """
    #  reads the data member bool QTextHtmlImporter::hasBlock
    return self.uglySide.call('ritual_get_17QTextHtmlImporter8hasBlock')

  @forceBlockMerging.GET
  def _getForceBlockMerging(self) -> bool:
    """
    Reads Qt's data member 'bool QTextHtmlImporter::forceBlockMerging'.
    """
    #  reads the data member bool QTextHtmlImporter::forceBlockMerging
    return self.uglySide.call(
        'ritual_get_17QTextHtmlImporter17forceBlockMerging',
    )

  @blockTagClosed.GET
  def _getBlockTagClosed(self) -> bool:
    """
    Reads Qt's data member 'bool QTextHtmlImporter::blockTagClosed'.
    """
    #  reads the data member bool QTextHtmlImporter::blockTagClosed
    return self.uglySide.call(
        'ritual_get_17QTextHtmlImporter14blockTagClosed',
    )

  @currentNodeIdx.GET
  def _getCurrentNodeIdx(self) -> int:
    """
    Reads Qt's data member 'int QTextHtmlImporter::currentNodeIdx'.
    """
    #  reads the data member int QTextHtmlImporter::currentNodeIdx
    return self.uglySide.call(
        'ritual_get_17QTextHtmlImporter14currentNodeIdx',
    )

  @currentNode.GET
  def _getCurrentNode(self) -> Optional[QTextHtmlParserNode]:
    """
    Reads Qt's data member 'const QTextHtmlParserNode *
    QTextHtmlImporter::currentNode'.
    """
    #  reads the data member const QTextHtmlParserNode *
    #      QTextHtmlImporter::currentNode
    address = self.uglySide.call(
        'ritual_get_17QTextHtmlImporter11currentNode',
    )
    return QTextHtmlParserNode._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @lists.SET
  def _setLists(self, value: QList[List]) -> None:
    """
    Writes Qt's data member 'QList<QTextHtmlImporter::List>
    QTextHtmlImporter::lists'. Anything but what the member holds is refused
    with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList[QTextHtmlImporter.List](value)
    if not isinstance(value, QList[QTextHtmlImporter.List]):
      raise TypeException('lists', value, QList[QTextHtmlImporter.List])
    #  writes the data member QList<List> QTextHtmlImporter::lists
    self.uglySide.call(
        'ritual_set_17QTextHtmlImporter5lists', self._valueOf(value),
    )

  @indent.SET
  def _setIndent(self, value: int) -> None:
    """
    Writes Qt's data member 'int QTextHtmlImporter::indent'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('indent', value, int)
    #  writes the data member int QTextHtmlImporter::indent
    self.uglySide.call('ritual_set_17QTextHtmlImporter6indent', value)

  @headingLevel.SET
  def _setHeadingLevel(self, value: int) -> None:
    """
    Writes Qt's data member 'int QTextHtmlImporter::headingLevel'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('headingLevel', value, int)
    #  writes the data member int QTextHtmlImporter::headingLevel
    self.uglySide.call('ritual_set_17QTextHtmlImporter12headingLevel', value)

  @namedAnchors.SET
  def _setNamedAnchors(self, value: QStringList) -> None:
    """
    Writes Qt's data member 'QStringList QTextHtmlImporter::namedAnchors'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QStringList(value)
    if not isinstance(value, QStringList):
      raise TypeException('namedAnchors', value, QStringList)
    #  writes the data member QStringList QTextHtmlImporter::namedAnchors
    self.uglySide.call(
        'ritual_set_17QTextHtmlImporter12namedAnchors', self._valueOf(value),
    )

  @tables.SET
  def _setTables(self, value: QList[Table]) -> None:
    """
    Writes Qt's data member 'QList<QTextHtmlImporter::Table>
    QTextHtmlImporter::tables'. Anything but what the member holds is refused
    with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList[QTextHtmlImporter.Table](value)
    if not isinstance(value, QList[QTextHtmlImporter.Table]):
      raise TypeException('tables', value, QList[QTextHtmlImporter.Table])
    #  writes the data member QList<Table> QTextHtmlImporter::tables
    self.uglySide.call(
        'ritual_set_17QTextHtmlImporter6tables', self._valueOf(value),
    )

  @compressNextWhitespace.SET
  def _setCompressNextWhitespace(self, value: WhiteSpace) -> None:
    """
    Writes Qt's data member 'QTextHtmlImporter::WhiteSpace
    QTextHtmlImporter::compressNextWhitespace'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, QTextHtmlImporter.WhiteSpace):
      raise TypeException(
          'compressNextWhitespace', value, QTextHtmlImporter.WhiteSpace)
    #  writes the data member WhiteSpace
    #      QTextHtmlImporter::compressNextWhitespace
    self.uglySide.call(
        'ritual_set_17QTextHtmlImporter22compressNextWhitespace',
        value.value,
    )

  @doc.SET
  def _setDoc(self, value: QTextDocument) -> None:
    """
    Writes Qt's data member 'QTextDocument * QTextHtmlImporter::doc'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from . import QTextDocument
    if not isinstance(value, (QTextDocument, NoneType)):
      raise TypeException('doc', value, QTextDocument, NoneType)
    #  writes the data member QTextDocument * QTextHtmlImporter::doc
    self.uglySide.call(
        'ritual_set_17QTextHtmlImporter3doc', self._addressOf(value),
    )

  @cursor.SET
  def _setCursor(self, value: QTextCursor) -> None:
    """
    Writes Qt's data member 'QTextCursor QTextHtmlImporter::cursor'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    from . import QTextCursor
    if not isinstance(value, QTextCursor):
      raise TypeException('cursor', value, QTextCursor)
    #  writes the data member QTextCursor QTextHtmlImporter::cursor
    self.uglySide.call(
        'ritual_set_17QTextHtmlImporter6cursor', self._valueOf(value),
    )

  @wsm.SET
  def _setWsm(self, value: QTextHtmlParserNode.WhiteSpaceMode) -> None:
    """
    Writes Qt's data member 'QTextHtmlParserNode::WhiteSpaceMode
    QTextHtmlImporter::wsm'. Anything but what the member holds is refused
    with 'TypeException'.
    """
    if not isinstance(value, QTextHtmlParserNode.WhiteSpaceMode):
      raise TypeException('wsm', value, QTextHtmlParserNode.WhiteSpaceMode)
    #  writes the data member QTextHtmlParserNode::WhiteSpaceMode
    #      QTextHtmlImporter::wsm
    self.uglySide.call('ritual_set_17QTextHtmlImporter3wsm', value.value)

  @importMode.SET
  def _setImportMode(self, value: ImportMode) -> None:
    """
    Writes Qt's data member 'QTextHtmlImporter::ImportMode
    QTextHtmlImporter::importMode'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, QTextHtmlImporter.ImportMode):
      raise TypeException('importMode', value, QTextHtmlImporter.ImportMode)
    #  writes the data member ImportMode QTextHtmlImporter::importMode
    self.uglySide.call(
        'ritual_set_17QTextHtmlImporter10importMode', value.value,
    )

  @hasBlock.SET
  def _setHasBlock(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QTextHtmlImporter::hasBlock'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('hasBlock', value, bool)
    #  writes the data member bool QTextHtmlImporter::hasBlock
    self.uglySide.call('ritual_set_17QTextHtmlImporter8hasBlock', value)

  @forceBlockMerging.SET
  def _setForceBlockMerging(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QTextHtmlImporter::forceBlockMerging'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('forceBlockMerging', value, bool)
    #  writes the data member bool QTextHtmlImporter::forceBlockMerging
    self.uglySide.call(
        'ritual_set_17QTextHtmlImporter17forceBlockMerging', value,
    )

  @blockTagClosed.SET
  def _setBlockTagClosed(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QTextHtmlImporter::blockTagClosed'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('blockTagClosed', value, bool)
    #  writes the data member bool QTextHtmlImporter::blockTagClosed
    self.uglySide.call(
        'ritual_set_17QTextHtmlImporter14blockTagClosed', value,
    )

  @currentNodeIdx.SET
  def _setCurrentNodeIdx(self, value: int) -> None:
    """
    Writes Qt's data member 'int QTextHtmlImporter::currentNodeIdx'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('currentNodeIdx', value, int)
    #  writes the data member int QTextHtmlImporter::currentNodeIdx
    self.uglySide.call(
        'ritual_set_17QTextHtmlImporter14currentNodeIdx', value,
    )

  @currentNode.SET
  def _setCurrentNode(self, value: QTextHtmlParserNode) -> None:
    """
    Writes Qt's data member 'const QTextHtmlParserNode *
    QTextHtmlImporter::currentNode'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, (QTextHtmlParserNode, NoneType)):
      raise TypeException(
          'currentNode', value, QTextHtmlParserNode, NoneType)
    #  writes the data member const QTextHtmlParserNode *
    #      QTextHtmlImporter::currentNode
    self.uglySide.call(
        'ritual_set_17QTextHtmlImporter11currentNode',
        self._addressOf(value),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QTextHtmlImporter:
    """
    Gives a new QTextHtmlImporter made by Qt's copy constructor: a C++
    QTextHtmlImporter of its own, which Python owns, holding what this one
    holds.
    """
    return QTextHtmlImporter(self)

  def __deepcopy__(self, memo: dict) -> QTextHtmlImporter:
    """As '__copy__': C++ copies a QTextHtmlImporter whole."""
    return QTextHtmlImporter(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(THIS)
  def __init__(self, other: QTextHtmlImporter) -> None:
    """
    Notes what was given, for Qt's
    'QTextHtmlImporter::QTextHtmlImporter(const QTextHtmlImporter &other)',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qtexthtmlimporter.html#QTextHtmlImporter

    Parameters
    ----------

    other : QTextHtmlImporter
      Passed on as a value: Qt reads the C++ QTextHtmlImporter, which stays
      Python's own.
    """
    #  QTextHtmlImporter::QTextHtmlImporter(const QTextHtmlImporter &other)
    self._noteCreation(QTextHtmlImporter, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN17QTextHtmlImporterC1ERKS_', self._valueOf(other),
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

  def import_(self) -> None:
    """
    Calls Qt's 'void QTextHtmlImporter::import()'.

    Qt's own words: https://doc.qt.io/qt-6/qtexthtmlimporter.html#import
    """
    #  void QTextHtmlImporter::import()
    self.uglySide.call('ritual_ZN17QTextHtmlImporter6importEv')

  def closeTag(self) -> bool:
    """
    Calls Qt's 'bool QTextHtmlImporter::closeTag()'.

    Qt's own words: https://doc.qt.io/qt-6/qtexthtmlimporter.html#closeTag
    """
    #  bool QTextHtmlImporter::closeTag()
    return self.uglySide.call('ritual_ZN17QTextHtmlImporter8closeTagEv')

  @overload(int)
  def scanTable(self, tableNodeIdx: int) -> Table:
    """
    Calls Qt's 'Table QTextHtmlImporter::scanTable(int tableNodeIdx)'.

    Qt's own words: https://doc.qt.io/qt-6/qtexthtmlimporter.html#scanTable

    Parameters
    ----------

    tableNodeIdx : int
      Passed on as it is.

    Returns
    -------

    Table
      A new cute QTextHtmlImporter::Table around the copy Qt gave back.
      Python owns it.
    """
    #  Table QTextHtmlImporter::scanTable(int tableNodeIdx)
    address = self.uglySide.call(
        'ritual_ZN17QTextHtmlImporter9scanTableEi', tableNodeIdx,
    )
    return QTextHtmlImporter.Table._cuteOwning(address)

  @overload(QTextBlockFormat)
  @overload(QTextBlockFormat, QTextCharFormat)
  def appendBlock(
      self,
      format: QTextBlockFormat,
      charFmt: Optional[QTextCharFormat] = None,
  ) -> None:
    """
    Calls Qt's 'void QTextHtmlImporter::appendBlock(const QTextBlockFormat
    &format, QTextCharFormat charFmt)'.

    Qt's own words: https://doc.qt.io/qt-6/qtexthtmlimporter.html#appendBlock

    Parameters
    ----------

    format : QTextBlockFormat
      Passed on as a value: Qt reads the C++ QTextBlockFormat, which stays
      Python's own.

    charFmt : Optional[QTextCharFormat]
      Passed on as a value: Qt reads the C++ QTextCharFormat, which stays
      Python's own. May be left out, as in Qt: a new 'QTextCharFormat()' is
      then passed on.
    """
    #  void QTextHtmlImporter::appendBlock(const QTextBlockFormat &format,
    #      QTextCharFormat charFmt)
    if charFmt is None:
      from . import QTextCharFormat
      charFmt = QTextCharFormat()
    self.uglySide.call(
        'ritual_ZN17QTextHtmlImporter11appendBlockERK16QTextBlockFormat15QT'
        'extCharFormat',
        self._valueOf(format), self._valueOf(charFmt),
    )

  def appendNodeText(self) -> bool:
    """
    Calls Qt's 'bool QTextHtmlImporter::appendNodeText()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtexthtmlimporter.html#appendNodeText
    """
    #  bool QTextHtmlImporter::appendNodeText()
    return self.uglySide.call(
        'ritual_ZN17QTextHtmlImporter14appendNodeTextEv',
    )

  def processBlockNode(self) -> ProcessNodeResult:
    """
    Calls Qt's 'ProcessNodeResult QTextHtmlImporter::processBlockNode()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtexthtmlimporter.html#processBlockNode

    Returns
    -------

    ProcessNodeResult
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that
      'ProcessNodeResult(number)' gives.
    """
    #  ProcessNodeResult QTextHtmlImporter::processBlockNode()
    return QTextHtmlImporter.ProcessNodeResult(self.uglySide.call(
        'ritual_ZN17QTextHtmlImporter16processBlockNodeEv',
    ))

  def processSpecialNodes(self) -> ProcessNodeResult:
    """
    Calls Qt's 'ProcessNodeResult QTextHtmlImporter::processSpecialNodes()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtexthtmlimporter.html#processSpecialNodes

    Returns
    -------

    ProcessNodeResult
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that
      'ProcessNodeResult(number)' gives.
    """
    #  ProcessNodeResult QTextHtmlImporter::processSpecialNodes()
    return QTextHtmlImporter.ProcessNodeResult(self.uglySide.call(
        'ritual_ZN17QTextHtmlImporter19processSpecialNodesEv',
    ))
