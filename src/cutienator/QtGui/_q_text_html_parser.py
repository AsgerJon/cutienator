"""
QTextHtmlParser binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtGui/6.12.0/QtGui/private/qtexthtmlparser_p.h, Qt 6.12.0. Changes made
#  here are lost.
#
#  Qt means QTextHtmlParser to be private: it declares the class in a header
#  it calls private. cutienator does not care. Qt hands objects of the class
#  out all the same, and a class we are handed is a class we have.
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
from . import QTextHTMLElements, QCss, QTextFrameFormat

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from ..QtCore import QChar
  from . import QBrush, QTextHtmlParserNode
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QChar = WAIT['QChar']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QTextHtmlParser(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QTextHtmlParser: a plain Python object standing in
  front of one C++ QTextHtmlParser.

  C++ hands a QTextHtmlParser around as a copy, so every C++ QTextHtmlParser
  behind a cute one is Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QTextHtmlParser that has a ritual and that Python
  can call so far, 34 names in all: 'at', '__getitem__', 'count', 'last',
  'depth', 'topMargin', 'bottomMargin', 'leftMargin', 'rightMargin',
  'topPadding', 'bottomPadding', 'leftPadding', 'rightPadding',
  'tableCellBorder', 'tableCellBorderStyle', 'tableCellBorderBrush',
  'dumpHtml', 'lookupElement', 'parseEntity', 'newNode', 'parseCloseTag',
  'parseExclamationTag', 'parseWord', 'resolveParent', 'resolveNode',
  'parseAttributes', 'applyAttributes', 'eatSpace', 'hasPrefix', 'margin',
  'nodeIsChildOf', 'declarationsForNode', 'resolveStyleSheetImports',
  'importStyleSheet'. It can be made from Python, in 2 ways; see '__init__'.
  The data members of Qt's QTextHtmlParser that Python can read are
  attributes, 8 in all: 'nodes', 'txt', 'pos', 'len', 'textEditMode',
  'externalStyleSheets', 'inlineStyleSheets', 'resourceProvider'; see the
  section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QTextHtmlParser::~QTextHtmlParser()': the destructor: Python
    removes its C++ QTextHtmlParser by it, and has no other use for it.

  What has no ritual
  ------------------

  3 of the 41 functions Qt declares: 2 leans on 'QTextHtmlParser; 1 Qt's
  library has no name for it, and its code in Qt's source does not compile
  apart from its file.

  What to expect
  --------------

  - The C++ QTextHtmlParser is created at the first use, not by
    'QTextHtmlParser(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QTextHtmlParser back gives a copy the ritual made for
    Python, in a new cute QTextHtmlParser.
  - Each name of Qt's QTextHtmlParser that has no cute function yet, 'parse',
    'parseTag', holds a function that raises 'NotImplementedError', and its
    docstring says why.
  - Qt's QTextHtmlParser has static functions beside functions of the object
    at 'parseEntity'. Through an object, as in C++, a call only a static
    function takes is handed to it, through the class.
  """

  #  The enums Qt writes inside QTextHtmlParser, each a class in here as in
  #  C++, and the names Qt has for the combinations of its flags enums.

  class Margin(CuteNum):
    """
    The enum 'QTextHtmlParser::Margin' of Qt, with the 4 names Qt gives in
    it.
    """

    MarginTop = Kee[int](0)
    MarginRight = Kee[int](1)
    MarginBottom = Kee[int](2)
    MarginLeft = Kee[int](3)

  #  The classes Qt writes inside QTextHtmlParser, each a class in here as in
  #  C++.

  class ExternalStyleSheet(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QTextHtmlParser::ExternalStyleSheet: a plain Python
    object standing in front of one C++ QTextHtmlParser::ExternalStyleSheet.

    C++ hands a QTextHtmlParser::ExternalStyleSheet around as a copy, so
    every C++ QTextHtmlParser::ExternalStyleSheet behind a cute one is
    Python's own: it is removed, by the ritual named in '__delete_ritual__',
    when the cute object goes.

    What exists
    -----------

    No function of Qt's QTextHtmlParser::ExternalStyleSheet yet. It can be
    made from Python, in 3 ways; see '__init__'. The data members of Qt's
    QTextHtmlParser::ExternalStyleSheet that Python can read are attributes,
    2 in all: 'url', 'sheet'; see the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QTextHtmlParser::ExternalStyleSheet::~ExternalStyleSheet()': the
      destructor: Python removes its C++ QTextHtmlParser::ExternalStyleSheet
      by it, and has no other use for it.

    What to expect
    --------------

    - The C++ QTextHtmlParser::ExternalStyleSheet is created at the first
      use, not by 'QTextHtmlParser::ExternalStyleSheet(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QTextHtmlParser::ExternalStyleSheet back gives a
      copy the ritual made for Python, in a new cute
      QTextHtmlParser::ExternalStyleSheet.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QTextHtmlParser::ExternalStyleSheet'

    #  Qt's '~QTextHtmlParser::ExternalStyleSheet()'. Naming it makes this a
    #  value class: Python owns every C++ QTextHtmlParser::ExternalStyleSheet
    #  behind a cute one, and removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN15QTextHtmlParser18ExternalStyleSheetD1Ev'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QTextHtmlParser::ExternalStyleSheet, each
    #  read and written by rituals of its own. A member that is a value of a
    #  class is read in place: what reading it gives stands for the member
    #  itself, so a change made through it changes this object, as in C++.
    #  One that cannot be changed has no function writing it, and writing it
    #  is refused.
    url = Field()
    sheet = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @url.GET
    def _getUrl(self) -> str:
      """
      Reads Qt's data member 'QString
      QTextHtmlParser::ExternalStyleSheet::url'.
      """
      #  reads the data member QString
      #      QTextHtmlParser::ExternalStyleSheet::url
      return self.uglySide.call(
          'ritual_get_15QTextHtmlParser18ExternalStyleSheet3url',
      )

    @sheet.GET
    def _getSheet(self) -> QCss.StyleSheet:
      """
      Reads Qt's data member 'QCss::StyleSheet
      QTextHtmlParser::ExternalStyleSheet::sheet' in place: what it gives
      stands for the member itself, and a change made through it changes this
      QTextHtmlParser::ExternalStyleSheet. It keeps this object alive while
      it is held.
      """
      #  reads the data member QCss::StyleSheet
      #      QTextHtmlParser::ExternalStyleSheet::sheet
      address = self.uglySide.call(
          'ritual_get_15QTextHtmlParser18ExternalStyleSheet5sheet',
      )
      return QCss.StyleSheet._cuteInside(address, self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @url.SET
    def _setUrl(self, value: str) -> None:
      """
      Writes Qt's data member 'QString
      QTextHtmlParser::ExternalStyleSheet::url'. Anything but what the member
      holds is refused with 'TypeException'.
      """
      if not isinstance(value, str):
        raise TypeException('url', value, str)
      #  writes the data member QString
      #      QTextHtmlParser::ExternalStyleSheet::url
      self.uglySide.call(
          'ritual_set_15QTextHtmlParser18ExternalStyleSheet3url', value,
      )

    @sheet.SET
    def _setSheet(self, value: QCss.StyleSheet) -> None:
      """
      Writes Qt's data member 'QCss::StyleSheet
      QTextHtmlParser::ExternalStyleSheet::sheet'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      if not isinstance(value, QCss.StyleSheet):
        raise TypeException('sheet', value, QCss.StyleSheet)
      #  writes the data member QCss::StyleSheet
      #      QTextHtmlParser::ExternalStyleSheet::sheet
      self.uglySide.call(
          'ritual_set_15QTextHtmlParser18ExternalStyleSheet5sheet',
          self._valueOf(value),
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> ExternalStyleSheet:
      """
      Gives a new QTextHtmlParser::ExternalStyleSheet made by Qt's copy
      constructor: a C++ QTextHtmlParser::ExternalStyleSheet of its own,
      which Python owns, holding what this one holds.
      """
      return QTextHtmlParser.ExternalStyleSheet(self)

    def __deepcopy__(self, memo: dict) -> ExternalStyleSheet:
      """As '__copy__': C++ copies a QTextHtmlParser::ExternalStyleSheet whole."""
      return QTextHtmlParser.ExternalStyleSheet(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QTextHtmlParser::ExternalStyleSheet::ExternalStyleSheet()', which is
      called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qtexthtmlparser-externalstylesheet.html
      """
      #  QTextHtmlParser::ExternalStyleSheet::ExternalStyleSheet()
      self._noteCreation(
          QTextHtmlParser.ExternalStyleSheet, lambda: Rituals.callFrom(
              'QtGui', 'ritual_ZN15QTextHtmlParser18ExternalStyleSheetC1Ev',
          ))

    @overload(str, WAIT['QCss.StyleSheet'])
    def __init__(self, _url: str, _sheet: QCss.StyleSheet) -> None:
      """
      Notes what was given, for Qt's
      'QTextHtmlParser::ExternalStyleSheet::ExternalStyleSheet(const QString
      &_url, const QCss::StyleSheet &_sheet)', which is called at the first
      use.

      Qt's own words:
      https://doc.qt.io/qt-6/qtexthtmlparser-externalstylesheet.html

      Parameters
      ----------

      _url : str
        Passed on as it is: a QString is made of it for the call.

      _sheet : QCss.StyleSheet
        Passed on as a value: Qt reads the C++ QCss::StyleSheet, which stays
        Python's own.
      """
      #  QTextHtmlParser::ExternalStyleSheet::ExternalStyleSheet(const
      #      QString &_url, const QCss::StyleSheet &_sheet)
      self._noteCreation(
          QTextHtmlParser.ExternalStyleSheet, lambda: Rituals.callFrom(
              'QtGui',
              'ritual_ZN15QTextHtmlParser18ExternalStyleSheetC1ERK7QStringR'
              'KN4QCss10StyleSheetE',
              _url, self._valueOf(_sheet),
          ))

    @overload(THIS)
    def __init__(self, other: QTextHtmlParser.ExternalStyleSheet) -> None:
      """
      Notes what was given, for Qt's
      'QTextHtmlParser::ExternalStyleSheet::ExternalStyleSheet(const
      QTextHtmlParser::ExternalStyleSheet &other)', which is called at the
      first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qtexthtmlparser-externalstylesheet.html

      Parameters
      ----------

      other : QTextHtmlParser.ExternalStyleSheet
        Passed on as a value: Qt reads the C++
        QTextHtmlParser::ExternalStyleSheet, which stays Python's own.
      """
      #  QTextHtmlParser::ExternalStyleSheet::ExternalStyleSheet(const
      #      QTextHtmlParser::ExternalStyleSheet &other)
      self._noteCreation(
          QTextHtmlParser.ExternalStyleSheet, lambda: Rituals.callFrom(
              'QtGui',
              'ritual_ZN15QTextHtmlParser18ExternalStyleSheetC1ERKS0_',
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

  #  Qt's 'QList<QTextHtmlParser::ExternalStyleSheet>': the list of
  #  QTextHtmlParser::ExternalStyleSheet, which 'QList[ExternalStyleSheet]'
  #  gives. It is made here, so that there is one as soon as there can be a
  #  QTextHtmlParser::ExternalStyleSheet.
  QList.createSpecialization(
      ExternalStyleSheet, 'value',
      make='ritual_list_make_QTextHtmlParser__ExternalStyleSheet',
      add='ritual_list_add_QTextHtmlParser__ExternalStyleSheet',
      size='ritual_list_size_QTextHtmlParser__ExternalStyleSheet',
      at='ritual_list_at_QTextHtmlParser__ExternalStyleSheet',
      drop='ritual_list_drop_QTextHtmlParser__ExternalStyleSheet',
  )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(str)
  def lookupElement(element: str) -> int:
    """
    Calls Qt's 'int QTextHtmlParser::lookupElement(QAnyStringView element)'.

    Qt's own words: https://doc.qt.io/qt-6/qtexthtmlparser.html#lookupElement

    Parameters
    ----------

    element : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  int QTextHtmlParser::lookupElement(QAnyStringView element)
    return Rituals.callFrom(
        'QtGui',
        'ritual_ZN15QTextHtmlParser13lookupElementE14QAnyStringView',
        element,
    )

  @staticmethod
  @overload(str)
  def parseEntity(entity: str) -> str:
    """
    Calls Qt's 'QString QTextHtmlParser::parseEntity(QStringView entity)'.

    Qt's own words: https://doc.qt.io/qt-6/qtexthtmlparser.html#parseEntity

    Parameters
    ----------

    entity : str
      Passed on as it is: a QString is made of it for the call.

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QTextHtmlParser::parseEntity(QStringView entity)
    return Rituals.callFrom(
        'QtGui', 'ritual_ZN15QTextHtmlParser11parseEntityE11QStringView',
        entity,
    )

  @overload()
  def parseEntity(self) -> str:
    """
    Calls Qt's 'QString QTextHtmlParser::parseEntity()'.

    Qt's own words: https://doc.qt.io/qt-6/qtexthtmlparser.html#parseEntity

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QTextHtmlParser::parseEntity()
    return self.uglySide.call('ritual_ZN15QTextHtmlParser11parseEntityEv')

  @overload(str)
  def parseEntity(self, *args: object, **kwargs: object) -> str:
    """
    Qt lets a static function be called through an object as well as through
    the class. This is the same call as 'QTextHtmlParser.parseEntity(...)',
    which calls Qt's 'static QString QTextHtmlParser::parseEntity(QStringView
    entity)'.
    """
    return QTextHtmlParser.parseEntity(*args, **kwargs)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QTextHtmlParser'

  #  Qt's '~QTextHtmlParser()'. Naming it makes this a value class: Python
  #  owns every C++ QTextHtmlParser behind a cute one, and removes it by this
  #  ritual.
  __delete_ritual__ = 'ritual_ZN15QTextHtmlParserD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QTextHtmlParser, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  nodes = Field()
  txt = Field()
  pos = Field()
  len = Field()
  textEditMode = Field()
  externalStyleSheets = Field()
  inlineStyleSheets = Field()
  resourceProvider = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @nodes.GET
  def _getNodes(self) -> QList[QTextHtmlParserNode]:
    """
    Reads Qt's data member 'QList<QTextHtmlParserNode *>
    QTextHtmlParser::nodes' in place: what it gives stands for the member
    itself, and a change made through it changes this QTextHtmlParser. It
    keeps this object alive while it is held.
    """
    #  reads the data member QList<QTextHtmlParserNode *>
    #      QTextHtmlParser::nodes
    address = self.uglySide.call('ritual_get_15QTextHtmlParser5nodes')
    from . import QTextHtmlParserNode
    return QList[QTextHtmlParserNode]._cuteInside(address, self)

  @txt.GET
  def _getTxt(self) -> str:
    """
    Reads Qt's data member 'QString QTextHtmlParser::txt'.
    """
    #  reads the data member QString QTextHtmlParser::txt
    return self.uglySide.call('ritual_get_15QTextHtmlParser3txt')

  @pos.GET
  def _getPos(self) -> int:
    """
    Reads Qt's data member 'int QTextHtmlParser::pos'.
    """
    #  reads the data member int QTextHtmlParser::pos
    return self.uglySide.call('ritual_get_15QTextHtmlParser3pos')

  @len.GET
  def _getLen(self) -> int:
    """
    Reads Qt's data member 'int QTextHtmlParser::len'.
    """
    #  reads the data member int QTextHtmlParser::len
    return self.uglySide.call('ritual_get_15QTextHtmlParser3len')

  @textEditMode.GET
  def _getTextEditMode(self) -> bool:
    """
    Reads Qt's data member 'bool QTextHtmlParser::textEditMode'.
    """
    #  reads the data member bool QTextHtmlParser::textEditMode
    return self.uglySide.call('ritual_get_15QTextHtmlParser12textEditMode')

  @externalStyleSheets.GET
  def _getExternalStyleSheets(self) -> QList[ExternalStyleSheet]:
    """
    Reads Qt's data member 'QList<QTextHtmlParser::ExternalStyleSheet>
    QTextHtmlParser::externalStyleSheets' in place: what it gives stands for
    the member itself, and a change made through it changes this
    QTextHtmlParser. It keeps this object alive while it is held.
    """
    #  reads the data member QList<ExternalStyleSheet>
    #      QTextHtmlParser::externalStyleSheets
    address = self.uglySide.call(
        'ritual_get_15QTextHtmlParser19externalStyleSheets',
    )
    return QList[QTextHtmlParser.ExternalStyleSheet]._cuteInside(address, self)

  @inlineStyleSheets.GET
  def _getInlineStyleSheets(self) -> QList[QCss.StyleSheet]:
    """
    Reads Qt's data member 'QList<QCss::StyleSheet>
    QTextHtmlParser::inlineStyleSheets' in place: what it gives stands for
    the member itself, and a change made through it changes this
    QTextHtmlParser. It keeps this object alive while it is held.
    """
    #  reads the data member QList<QCss::StyleSheet>
    #      QTextHtmlParser::inlineStyleSheets
    address = self.uglySide.call(
        'ritual_get_15QTextHtmlParser17inlineStyleSheets',
    )
    return QList[QCss.StyleSheet]._cuteInside(address, self)

  @resourceProvider.GET
  def _getResourceProvider(self) -> Optional[QTextDocument]:
    """
    Reads Qt's data member 'const QTextDocument *
    QTextHtmlParser::resourceProvider'.
    """
    #  reads the data member const QTextDocument *
    #      QTextHtmlParser::resourceProvider
    address = self.uglySide.call(
        'ritual_get_15QTextHtmlParser16resourceProvider',
    )
    from . import QTextDocument
    return QTextDocument._cuteAt(address)

  @overload(int)
  def at(self, i: int) -> QTextHtmlParserNode:
    """
    Calls Qt's 'const QTextHtmlParserNode &QTextHtmlParser::at(int i) const'.

    Qt's own words: https://doc.qt.io/qt-6/qtexthtmlparser.html#at

    Parameters
    ----------

    i : int
      Passed on as it is.

    Returns
    -------

    QTextHtmlParserNode
      A new cute QTextHtmlParserNode around the copy Qt gave back. Python
      owns it.
    """
    #  const QTextHtmlParserNode &QTextHtmlParser::at(int i) const
    address = self.uglySide.call('ritual_ZNK15QTextHtmlParser2atEi', i)
    from . import QTextHtmlParserNode
    return QTextHtmlParserNode._cuteOwning(address)

  def count(self) -> int:
    """
    Calls Qt's 'int QTextHtmlParser::count() const'.

    Qt's own words: https://doc.qt.io/qt-6/qtexthtmlparser.html#count
    """
    #  int QTextHtmlParser::count() const
    return self.uglySide.call('ritual_ZNK15QTextHtmlParser5countEv')

  def last(self) -> int:
    """
    Calls Qt's 'int QTextHtmlParser::last() const'.

    Qt's own words: https://doc.qt.io/qt-6/qtexthtmlparser.html#last
    """
    #  int QTextHtmlParser::last() const
    return self.uglySide.call('ritual_ZNK15QTextHtmlParser4lastEv')

  @overload(int)
  def depth(self, i: int) -> int:
    """
    Calls Qt's 'int QTextHtmlParser::depth(int i) const'.

    Qt's own words: https://doc.qt.io/qt-6/qtexthtmlparser.html#depth

    Parameters
    ----------

    i : int
      Passed on as it is.
    """
    #  int QTextHtmlParser::depth(int i) const
    return self.uglySide.call('ritual_ZNK15QTextHtmlParser5depthEi', i)

  @overload(int)
  def topMargin(self, i: int) -> int:
    """
    Calls Qt's 'int QTextHtmlParser::topMargin(int i) const'.

    Qt's own words: https://doc.qt.io/qt-6/qtexthtmlparser.html#topMargin

    Parameters
    ----------

    i : int
      Passed on as it is.
    """
    #  int QTextHtmlParser::topMargin(int i) const
    return self.uglySide.call('ritual_ZNK15QTextHtmlParser9topMarginEi', i)

  @overload(int)
  def bottomMargin(self, i: int) -> int:
    """
    Calls Qt's 'int QTextHtmlParser::bottomMargin(int i) const'.

    Qt's own words: https://doc.qt.io/qt-6/qtexthtmlparser.html#bottomMargin

    Parameters
    ----------

    i : int
      Passed on as it is.
    """
    #  int QTextHtmlParser::bottomMargin(int i) const
    return self.uglySide.call(
        'ritual_ZNK15QTextHtmlParser12bottomMarginEi', i,
    )

  @overload(int)
  def leftMargin(self, i: int) -> int:
    """
    Calls Qt's 'int QTextHtmlParser::leftMargin(int i) const'.

    Qt's own words: https://doc.qt.io/qt-6/qtexthtmlparser.html#leftMargin

    Parameters
    ----------

    i : int
      Passed on as it is.
    """
    #  int QTextHtmlParser::leftMargin(int i) const
    return self.uglySide.call('ritual_ZNK15QTextHtmlParser10leftMarginEi', i)

  @overload(int)
  def rightMargin(self, i: int) -> int:
    """
    Calls Qt's 'int QTextHtmlParser::rightMargin(int i) const'.

    Qt's own words: https://doc.qt.io/qt-6/qtexthtmlparser.html#rightMargin

    Parameters
    ----------

    i : int
      Passed on as it is.
    """
    #  int QTextHtmlParser::rightMargin(int i) const
    return self.uglySide.call(
        'ritual_ZNK15QTextHtmlParser11rightMarginEi', i,
    )

  @overload(int)
  def topPadding(self, i: int) -> int:
    """
    Calls Qt's 'int QTextHtmlParser::topPadding(int i) const'.

    Qt's own words: https://doc.qt.io/qt-6/qtexthtmlparser.html#topPadding

    Parameters
    ----------

    i : int
      Passed on as it is.
    """
    #  int QTextHtmlParser::topPadding(int i) const
    return self.uglySide.call('ritual_ZNK15QTextHtmlParser10topPaddingEi', i)

  @overload(int)
  def bottomPadding(self, i: int) -> int:
    """
    Calls Qt's 'int QTextHtmlParser::bottomPadding(int i) const'.

    Qt's own words: https://doc.qt.io/qt-6/qtexthtmlparser.html#bottomPadding

    Parameters
    ----------

    i : int
      Passed on as it is.
    """
    #  int QTextHtmlParser::bottomPadding(int i) const
    return self.uglySide.call(
        'ritual_ZNK15QTextHtmlParser13bottomPaddingEi', i,
    )

  @overload(int)
  def leftPadding(self, i: int) -> int:
    """
    Calls Qt's 'int QTextHtmlParser::leftPadding(int i) const'.

    Qt's own words: https://doc.qt.io/qt-6/qtexthtmlparser.html#leftPadding

    Parameters
    ----------

    i : int
      Passed on as it is.
    """
    #  int QTextHtmlParser::leftPadding(int i) const
    return self.uglySide.call(
        'ritual_ZNK15QTextHtmlParser11leftPaddingEi', i,
    )

  @overload(int)
  def rightPadding(self, i: int) -> int:
    """
    Calls Qt's 'int QTextHtmlParser::rightPadding(int i) const'.

    Qt's own words: https://doc.qt.io/qt-6/qtexthtmlparser.html#rightPadding

    Parameters
    ----------

    i : int
      Passed on as it is.
    """
    #  int QTextHtmlParser::rightPadding(int i) const
    return self.uglySide.call(
        'ritual_ZNK15QTextHtmlParser12rightPaddingEi', i,
    )

  @overload(int, int)
  def tableCellBorder(self, i: int, edge: int) -> float:
    """
    Calls Qt's 'qreal QTextHtmlParser::tableCellBorder(int i, int edge)
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtexthtmlparser.html#tableCellBorder

    Parameters
    ----------

    i : int
      Passed on as it is.

    edge : int
      Passed on as it is.
    """
    #  qreal QTextHtmlParser::tableCellBorder(int i, int edge) const
    return self.uglySide.call(
        'ritual_ZNK15QTextHtmlParser15tableCellBorderEii', i, edge,
    )

  @overload(int, int)
  def tableCellBorderStyle(
      self,
      i: int,
      edge: int,
  ) -> QTextFrameFormat.BorderStyle:
    """
    Calls Qt's 'QTextFrameFormat::BorderStyle
    QTextHtmlParser::tableCellBorderStyle(int i, int edge) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtexthtmlparser.html#tableCellBorderStyle

    Parameters
    ----------

    i : int
      Passed on as it is.

    edge : int
      Passed on as it is.

    Returns
    -------

    QTextFrameFormat.BorderStyle
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that
      'QTextFrameFormat.BorderStyle(number)' gives.
    """
    #  QTextFrameFormat::BorderStyle
    #      QTextHtmlParser::tableCellBorderStyle(int i, int edge) const
    return QTextFrameFormat.BorderStyle(self.uglySide.call(
        'ritual_ZNK15QTextHtmlParser20tableCellBorderStyleEii', i, edge,
    ))

  @overload(int, int)
  def tableCellBorderBrush(self, i: int, edge: int) -> QBrush:
    """
    Calls Qt's 'QBrush QTextHtmlParser::tableCellBorderBrush(int i, int edge)
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtexthtmlparser.html#tableCellBorderBrush

    Parameters
    ----------

    i : int
      Passed on as it is.

    edge : int
      Passed on as it is.

    Returns
    -------

    QBrush
      A new cute QBrush around the copy Qt gave back. Python owns it.
    """
    #  QBrush QTextHtmlParser::tableCellBorderBrush(int i, int edge) const
    address = self.uglySide.call(
        'ritual_ZNK15QTextHtmlParser20tableCellBorderBrushEii', i, edge,
    )
    from . import QBrush
    return QBrush._cuteOwning(address)

  @overload(QChar)
  @overload(QChar, int)
  def hasPrefix(self, c: QChar, lookahead: int = 0) -> bool:
    """
    Calls Qt's 'bool QTextHtmlParser::hasPrefix(QChar c, int lookahead)
    const'.

    Qt's own words: https://doc.qt.io/qt-6/qtexthtmlparser.html#hasPrefix

    Parameters
    ----------

    c : QChar
      Passed on as a value: Qt reads the C++ QChar, which stays Python's own.

    lookahead : int
      Passed on as it is. May be left out, as in Qt: it is then 0.
    """
    #  bool QTextHtmlParser::hasPrefix(QChar c, int lookahead) const
    return self.uglySide.call(
        'ritual_ZNK15QTextHtmlParser9hasPrefixE5QChari',
        self._valueOf(c), lookahead,
    )

  @overload(int, int)
  def margin(self, i: int, mar: int) -> int:
    """
    Calls Qt's 'int QTextHtmlParser::margin(int i, int mar) const'.

    Qt's own words: https://doc.qt.io/qt-6/qtexthtmlparser.html#margin

    Parameters
    ----------

    i : int
      Passed on as it is.

    mar : int
      Passed on as it is.
    """
    #  int QTextHtmlParser::margin(int i, int mar) const
    return self.uglySide.call(
        'ritual_ZNK15QTextHtmlParser6marginEii', i, mar,
    )

  @overload(int, QTextHTMLElements)
  def nodeIsChildOf(self, i: int, id: QTextHTMLElements) -> bool:
    """
    Calls Qt's 'bool QTextHtmlParser::nodeIsChildOf(int i, QTextHTMLElements
    id) const'.

    Qt's own words: https://doc.qt.io/qt-6/qtexthtmlparser.html#nodeIsChildOf

    Parameters
    ----------

    i : int
      Passed on as it is.

    id : QTextHTMLElements
      Passed on as its number.
    """
    #  bool QTextHtmlParser::nodeIsChildOf(int i, QTextHTMLElements id) const
    return self.uglySide.call(
        'ritual_ZNK15QTextHtmlParser13nodeIsChildOfEi17QTextHTMLElements',
        i, id.value,
    )

  @overload(int)
  def declarationsForNode(self, node: int) -> QList[QCss.Declaration]:
    """
    Calls Qt's 'QList<QCss::Declaration>
    QTextHtmlParser::declarationsForNode(int node) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtexthtmlparser.html#declarationsForNode

    Parameters
    ----------

    node : int
      Passed on as it is.

    Returns
    -------

    QList[QCss.Declaration]
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QList<QCss::Declaration> QTextHtmlParser::declarationsForNode(int
    #      node) const
    address = self.uglySide.call(
        'ritual_ZNK15QTextHtmlParser19declarationsForNodeEi', node,
    )
    return QList[QCss.Declaration]._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @nodes.SET
  def _setNodes(self, value: QList[QTextHtmlParserNode]) -> None:
    """
    Writes Qt's data member 'QList<QTextHtmlParserNode *>
    QTextHtmlParser::nodes'. Anything but what the member holds is refused
    with 'TypeException'.
    """
    from . import QTextHtmlParserNode
    if isinstance(value, (list, tuple)):
      value = QList[QTextHtmlParserNode](value)
    if not isinstance(value, QList[QTextHtmlParserNode]):
      raise TypeException('nodes', value, QList[QTextHtmlParserNode])
    #  writes the data member QList<QTextHtmlParserNode *>
    #      QTextHtmlParser::nodes
    self.uglySide.call(
        'ritual_set_15QTextHtmlParser5nodes', self._valueOf(value),
    )

  @txt.SET
  def _setTxt(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QTextHtmlParser::txt'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('txt', value, str)
    #  writes the data member QString QTextHtmlParser::txt
    self.uglySide.call('ritual_set_15QTextHtmlParser3txt', value)

  @pos.SET
  def _setPos(self, value: int) -> None:
    """
    Writes Qt's data member 'int QTextHtmlParser::pos'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('pos', value, int)
    #  writes the data member int QTextHtmlParser::pos
    self.uglySide.call('ritual_set_15QTextHtmlParser3pos', value)

  @len.SET
  def _setLen(self, value: int) -> None:
    """
    Writes Qt's data member 'int QTextHtmlParser::len'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('len', value, int)
    #  writes the data member int QTextHtmlParser::len
    self.uglySide.call('ritual_set_15QTextHtmlParser3len', value)

  @textEditMode.SET
  def _setTextEditMode(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QTextHtmlParser::textEditMode'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('textEditMode', value, bool)
    #  writes the data member bool QTextHtmlParser::textEditMode
    self.uglySide.call('ritual_set_15QTextHtmlParser12textEditMode', value)

  @externalStyleSheets.SET
  def _setExternalStyleSheets(
      self,
      value: QList[ExternalStyleSheet],
  ) -> None:
    """
    Writes Qt's data member 'QList<QTextHtmlParser::ExternalStyleSheet>
    QTextHtmlParser::externalStyleSheets'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList[QTextHtmlParser.ExternalStyleSheet](value)
    if not isinstance(value, QList[QTextHtmlParser.ExternalStyleSheet]):
      raise TypeException(
          'externalStyleSheets', value, QList[QTextHtmlParser.ExternalStyleSheet])
    #  writes the data member QList<ExternalStyleSheet>
    #      QTextHtmlParser::externalStyleSheets
    self.uglySide.call(
        'ritual_set_15QTextHtmlParser19externalStyleSheets',
        self._valueOf(value),
    )

  @inlineStyleSheets.SET
  def _setInlineStyleSheets(self, value: QList[QCss.StyleSheet]) -> None:
    """
    Writes Qt's data member 'QList<QCss::StyleSheet>
    QTextHtmlParser::inlineStyleSheets'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList[QCss.StyleSheet](value)
    if not isinstance(value, QList[QCss.StyleSheet]):
      raise TypeException('inlineStyleSheets', value, QList[QCss.StyleSheet])
    #  writes the data member QList<QCss::StyleSheet>
    #      QTextHtmlParser::inlineStyleSheets
    self.uglySide.call(
        'ritual_set_15QTextHtmlParser17inlineStyleSheets',
        self._valueOf(value),
    )

  @resourceProvider.SET
  def _setResourceProvider(self, value: QTextDocument) -> None:
    """
    Writes Qt's data member 'const QTextDocument *
    QTextHtmlParser::resourceProvider'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from . import QTextDocument
    if not isinstance(value, (QTextDocument, NoneType)):
      raise TypeException('resourceProvider', value, QTextDocument, NoneType)
    #  writes the data member const QTextDocument *
    #      QTextHtmlParser::resourceProvider
    self.uglySide.call(
        'ritual_set_15QTextHtmlParser16resourceProvider',
        self._addressOf(value),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QTextHtmlParser:
    """
    Gives a new QTextHtmlParser made by Qt's copy constructor: a C++
    QTextHtmlParser of its own, which Python owns, holding what this one
    holds.
    """
    return QTextHtmlParser(self)

  def __deepcopy__(self, memo: dict) -> QTextHtmlParser:
    """As '__copy__': C++ copies a QTextHtmlParser whole."""
    return QTextHtmlParser(self)

  @overload(int)
  def __getitem__(self, i: int) -> Optional[QTextHtmlParserNode]:
    """
    Calls Qt's 'QTextHtmlParserNode &QTextHtmlParser::operator[](int i)'.

    Qt's own words: https://doc.qt.io/qt-6/qtexthtmlparser.html#operator[]

    Parameters
    ----------

    i : int
      Passed on as it is.

    Returns
    -------

    Optional[QTextHtmlParserNode]
      The cute object standing for Qt's own object, which Qt keeps owning.
      None when Qt gave back no object.
    """
    #  QTextHtmlParserNode &QTextHtmlParser::operator[](int i)
    address = self.uglySide.call('ritual_ZN15QTextHtmlParserixEi', i)
    from . import QTextHtmlParserNode
    return QTextHtmlParserNode._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'QTextHtmlParser::QTextHtmlParser()',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qtexthtmlparser.html#QTextHtmlParser
    """
    #  QTextHtmlParser::QTextHtmlParser()
    self._noteCreation(QTextHtmlParser, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN15QTextHtmlParserC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QTextHtmlParser) -> None:
    """
    Notes what was given, for Qt's 'QTextHtmlParser::QTextHtmlParser(const
    QTextHtmlParser &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qtexthtmlparser.html#QTextHtmlParser

    Parameters
    ----------

    other : QTextHtmlParser
      Passed on as a value: Qt reads the C++ QTextHtmlParser, which stays
      Python's own.
    """
    #  QTextHtmlParser::QTextHtmlParser(const QTextHtmlParser &other)
    self._noteCreation(QTextHtmlParser, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN15QTextHtmlParserC1ERKS_', self._valueOf(other),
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

  def dumpHtml(self) -> None:
    """
    Calls Qt's 'void QTextHtmlParser::dumpHtml()'.

    Qt's own words: https://doc.qt.io/qt-6/qtexthtmlparser.html#dumpHtml
    """
    #  void QTextHtmlParser::dumpHtml()
    self.uglySide.call('ritual_ZN15QTextHtmlParser8dumpHtmlEv')

  @overload(int)
  def newNode(self, parent: int) -> Optional[QTextHtmlParserNode]:
    """
    Calls Qt's 'QTextHtmlParserNode *QTextHtmlParser::newNode(int parent)'.

    Qt's own words: https://doc.qt.io/qt-6/qtexthtmlparser.html#newNode

    Parameters
    ----------

    parent : int
      Passed on as it is.

    Returns
    -------

    Optional[QTextHtmlParserNode]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QTextHtmlParserNode *QTextHtmlParser::newNode(int parent)
    address = self.uglySide.call(
        'ritual_ZN15QTextHtmlParser7newNodeEi', parent,
    )
    from . import QTextHtmlParserNode
    return QTextHtmlParserNode._cuteAt(address)

  def parseCloseTag(self) -> None:
    """
    Calls Qt's 'void QTextHtmlParser::parseCloseTag()'.

    Qt's own words: https://doc.qt.io/qt-6/qtexthtmlparser.html#parseCloseTag
    """
    #  void QTextHtmlParser::parseCloseTag()
    self.uglySide.call('ritual_ZN15QTextHtmlParser13parseCloseTagEv')

  def parseExclamationTag(self) -> None:
    """
    Calls Qt's 'void QTextHtmlParser::parseExclamationTag()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtexthtmlparser.html#parseExclamationTag
    """
    #  void QTextHtmlParser::parseExclamationTag()
    self.uglySide.call('ritual_ZN15QTextHtmlParser19parseExclamationTagEv')

  def parseWord(self) -> str:
    """
    Calls Qt's 'QString QTextHtmlParser::parseWord()'.

    Qt's own words: https://doc.qt.io/qt-6/qtexthtmlparser.html#parseWord

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QTextHtmlParser::parseWord()
    return self.uglySide.call('ritual_ZN15QTextHtmlParser9parseWordEv')

  def resolveParent(self) -> Optional[QTextHtmlParserNode]:
    """
    Calls Qt's 'QTextHtmlParserNode *QTextHtmlParser::resolveParent()'.

    Qt's own words: https://doc.qt.io/qt-6/qtexthtmlparser.html#resolveParent

    Returns
    -------

    Optional[QTextHtmlParserNode]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QTextHtmlParserNode *QTextHtmlParser::resolveParent()
    address = self.uglySide.call(
        'ritual_ZN15QTextHtmlParser13resolveParentEv',
    )
    from . import QTextHtmlParserNode
    return QTextHtmlParserNode._cuteAt(address)

  def resolveNode(self) -> None:
    """
    Calls Qt's 'void QTextHtmlParser::resolveNode()'.

    Qt's own words: https://doc.qt.io/qt-6/qtexthtmlparser.html#resolveNode
    """
    #  void QTextHtmlParser::resolveNode()
    self.uglySide.call('ritual_ZN15QTextHtmlParser11resolveNodeEv')

  def parseAttributes(self) -> QStringList:
    """
    Calls Qt's 'QStringList QTextHtmlParser::parseAttributes()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtexthtmlparser.html#parseAttributes

    Returns
    -------

    QStringList
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QStringList QTextHtmlParser::parseAttributes()
    address = self.uglySide.call(
        'ritual_ZN15QTextHtmlParser15parseAttributesEv',
    )
    return QStringList._cuteOwning(address)

  @overload(QStringList)
  def applyAttributes(self, attributes: QStringList) -> None:
    """
    Calls Qt's 'void QTextHtmlParser::applyAttributes(const QStringList
    &attributes)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtexthtmlparser.html#applyAttributes

    Parameters
    ----------

    attributes : QStringList
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.
    """
    #  void QTextHtmlParser::applyAttributes(const QStringList &attributes)
    self.uglySide.call(
        'ritual_ZN15QTextHtmlParser15applyAttributesERK5QListI7QStringE',
        self._valueOf(attributes),
    )

  def eatSpace(self) -> None:
    """
    Calls Qt's 'void QTextHtmlParser::eatSpace()'.

    Qt's own words: https://doc.qt.io/qt-6/qtexthtmlparser.html#eatSpace
    """
    #  void QTextHtmlParser::eatSpace()
    self.uglySide.call('ritual_ZN15QTextHtmlParser8eatSpaceEv')

  @overload(WAIT['QCss.StyleSheet'])
  def resolveStyleSheetImports(self, sheet: QCss.StyleSheet) -> None:
    """
    Calls Qt's 'void QTextHtmlParser::resolveStyleSheetImports(const
    QCss::StyleSheet &sheet)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtexthtmlparser.html#resolveStyleSheetImports

    Parameters
    ----------

    sheet : QCss.StyleSheet
      Passed on as a value: Qt reads the C++ QCss::StyleSheet, which stays
      Python's own.
    """
    #  void QTextHtmlParser::resolveStyleSheetImports(const QCss::StyleSheet
    #      &sheet)
    self.uglySide.call(
        'ritual_ZN15QTextHtmlParser24resolveStyleSheetImportsERKN4QCss10Sty'
        'leSheetE',
        self._valueOf(sheet),
    )

  @overload(str)
  def importStyleSheet(self, href: str) -> None:
    """
    Calls Qt's 'void QTextHtmlParser::importStyleSheet(const QString &href)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtexthtmlparser.html#importStyleSheet

    Parameters
    ----------

    href : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void QTextHtmlParser::importStyleSheet(const QString &href)
    self.uglySide.call(
        'ritual_ZN15QTextHtmlParser16importStyleSheetERK7QString', href,
    )

  @staticmethod
  def parse(*__, **_) -> Never:
    """
    - Qt's 'void QTextHtmlParser::parse(const QString &text, const
      QTextDocument *resourceProvider)': leans on
      'QTextHtmlParser::parseTag()', which Qt's source does not mark for use
      from outside Qt and has no code for that could be taken.
    - Qt's 'void QTextHtmlParser::parse()': leans on
      'QTextHtmlParser::parseTag()', which Qt's source does not mark for use
      from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QTextHtmlParser.parse' has no cute function yet. Qt's 'void "
        "QTextHtmlParser::parse(const QString &text, const QTextDocument "
        "*resourceProvider)': leans on 'QTextHtmlParser::parseTag()', which "
        "Qt's source does not mark for use from outside Qt and has no code "
        "for that could be taken. Qt's 'void QTextHtmlParser::parse()': "
        "leans on 'QTextHtmlParser::parseTag()', which Qt's source does not "
        "mark for use from outside Qt and has no code for that could be "
        "taken.")

  @staticmethod
  def parseTag(*__, **_) -> Never:
    """
    Qt's 'void QTextHtmlParser::parseTag()': Qt's library has no name for it,
    and its code in Qt's source does not compile apart from its file: use of
    undeclared identifier 'lookupElementHelper'; did you mean
    'lookupElement'?.
    """
    raise NotImplementedError(
        "'QTextHtmlParser.parseTag' has no cute function yet. Qt's 'void "
        "QTextHtmlParser::parseTag()': Qt's library has no name for it, and "
        "its code in Qt's source does not compile apart from its file: use "
        "of undeclared identifier 'lookupElementHelper'; did you mean "
        "'lookupElement'?.")
