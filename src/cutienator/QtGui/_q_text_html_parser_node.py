"""
QTextHtmlParserNode binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtGui/6.12.0/QtGui/private/qtexthtmlparser_p.h, Qt 6.12.0. Changes made
#  here are lost.
#
#  Qt means QTextHtmlParserNode to be private: it declares the class in a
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
from . import QTextHTMLElements, QCss, QTextFrameFormat, QTextListFormat

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from . import QTextDocument, QTextHtmlParser
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QTextDocument = WAIT['QTextDocument']
  QTextHtmlParser = WAIT['QTextHtmlParser']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QTextHtmlParserNode(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QTextHtmlParserNode: a plain Python object standing
  in front of one C++ QTextHtmlParserNode.

  C++ hands a QTextHtmlParserNode around as a copy, so every C++
  QTextHtmlParserNode behind a cute one is Python's own: it is removed, by
  the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QTextHtmlParserNode that has a ritual and that
  Python can call so far, 15 names in all: 'isListStart', 'isTableCell',
  'isBlock', 'isNotSelfNesting', 'allowedInContext', 'mayNotHaveChildren',
  'initializeProperties', 'uncollapsedMargin', 'isNestedList',
  'parseStyleAttribute', 'applyCssDeclarations', 'setListStyle',
  'applyForegroundImage', 'applyBackgroundImage', 'hasOnlyWhitespace'. It can
  be made from Python, in 2 ways; see '__init__'. The data members of Qt's
  QTextHtmlParserNode that Python can read are attributes, 39 in all: 'tag',
  'text', 'attributes', 'parent', 'children', 'id', 'charFormat',
  'blockFormat', 'cssFloat', 'hasOwnListStyle', 'hasOwnLineHeightType',
  'hasLineHeightMultiplier', 'hasCssListIndent', 'isEmptyParagraph',
  'isTextFrame', 'isRootFrame', 'displayMode', 'hasHref', 'listStyle',
  'listStart', 'textListNumberPrefix', 'textListNumberSuffix', 'imageName',
  'imageAlt', 'imageWidth', 'imageHeight', 'width', 'height', 'tableBorder',
  'tableCellRowSpan', 'tableCellColSpan', 'tableCellSpacing',
  'tableCellPadding', 'borderBrush', 'borderStyle', 'borderCollapse',
  'userState', 'cssListIndent', 'wsm'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QTextHtmlParserNode::~QTextHtmlParserNode()': the destructor:
    Python removes its C++ QTextHtmlParserNode by it, and has no other use
    for it.

  What to expect
  --------------

  - The C++ QTextHtmlParserNode is created at the first use, not by
    'QTextHtmlParserNode(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QTextHtmlParserNode back gives a copy the ritual made
    for Python, in a new cute QTextHtmlParserNode.
  """

  #  The enums Qt writes inside QTextHtmlParserNode, each a class in here as
  #  in C++, and the names Qt has for the combinations of its flags enums.

  class WhiteSpaceMode(CuteNum):
    """
    The enum 'QTextHtmlParserNode::WhiteSpaceMode' of Qt, with the 6 names Qt
    gives in it.
    """

    WhiteSpaceNormal = Kee[int](0)
    WhiteSpacePre = Kee[int](1)
    WhiteSpaceNoWrap = Kee[int](2)
    WhiteSpacePreWrap = Kee[int](3)
    WhiteSpacePreLine = Kee[int](4)
    WhiteSpaceModeUndefined = Kee[int](-1)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QTextHtmlParserNode'

  #  Qt's '~QTextHtmlParserNode()'. Naming it makes this a value class:
  #  Python owns every C++ QTextHtmlParserNode behind a cute one, and removes
  #  it by this ritual.
  __delete_ritual__ = 'ritual_ZN19QTextHtmlParserNodeD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QTextHtmlParserNode, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  tag = Field()
  text = Field()
  attributes = Field()
  parent = Field()
  children = Field()
  id = Field()
  charFormat = Field()
  blockFormat = Field()
  cssFloat = Field()
  hasOwnListStyle = Field()
  hasOwnLineHeightType = Field()
  hasLineHeightMultiplier = Field()
  hasCssListIndent = Field()
  isEmptyParagraph = Field()
  isTextFrame = Field()
  isRootFrame = Field()
  displayMode = Field()
  hasHref = Field()
  listStyle = Field()
  listStart = Field()
  textListNumberPrefix = Field()
  textListNumberSuffix = Field()
  imageName = Field()
  imageAlt = Field()
  imageWidth = Field()
  imageHeight = Field()
  width = Field()
  height = Field()
  tableBorder = Field()
  tableCellRowSpan = Field()
  tableCellColSpan = Field()
  tableCellSpacing = Field()
  tableCellPadding = Field()
  borderBrush = Field()
  borderStyle = Field()
  borderCollapse = Field()
  userState = Field()
  cssListIndent = Field()
  wsm = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @tag.GET
  def _getTag(self) -> str:
    """
    Reads Qt's data member 'QString QTextHtmlParserNode::tag'.
    """
    #  reads the data member QString QTextHtmlParserNode::tag
    return self.uglySide.call('ritual_get_19QTextHtmlParserNode3tag')

  @text.GET
  def _getText(self) -> str:
    """
    Reads Qt's data member 'QString QTextHtmlParserNode::text'.
    """
    #  reads the data member QString QTextHtmlParserNode::text
    return self.uglySide.call('ritual_get_19QTextHtmlParserNode4text')

  @attributes.GET
  def _getAttributes(self) -> QStringList:
    """
    Reads Qt's data member 'QStringList QTextHtmlParserNode::attributes' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QTextHtmlParserNode. It keeps this object alive
    while it is held.
    """
    #  reads the data member QStringList QTextHtmlParserNode::attributes
    address = self.uglySide.call(
        'ritual_get_19QTextHtmlParserNode10attributes',
    )
    return QStringList._cuteInside(address, self)

  @parent.GET
  def _getParent(self) -> int:
    """
    Reads Qt's data member 'int QTextHtmlParserNode::parent'.
    """
    #  reads the data member int QTextHtmlParserNode::parent
    return self.uglySide.call('ritual_get_19QTextHtmlParserNode6parent')

  @children.GET
  def _getChildren(self) -> QList[int]:
    """
    Reads Qt's data member 'QList<int> QTextHtmlParserNode::children' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QTextHtmlParserNode. It keeps this object alive
    while it is held.
    """
    #  reads the data member QList<int> QTextHtmlParserNode::children
    address = self.uglySide.call('ritual_get_19QTextHtmlParserNode8children')
    return QList[int]._cuteInside(address, self)

  @id.GET
  def _getId(self) -> QTextHTMLElements:
    """
    Reads Qt's data member 'QTextHTMLElements QTextHtmlParserNode::id'.
    """
    #  reads the data member QTextHTMLElements QTextHtmlParserNode::id
    return QTextHTMLElements(self.uglySide.call(
        'ritual_get_19QTextHtmlParserNode2id',
    ))

  @charFormat.GET
  def _getCharFormat(self) -> QTextCharFormat:
    """
    Reads Qt's data member 'QTextCharFormat QTextHtmlParserNode::charFormat'
    in place: what it gives stands for the member itself, and a change made
    through it changes this QTextHtmlParserNode. It keeps this object alive
    while it is held.
    """
    #  reads the data member QTextCharFormat QTextHtmlParserNode::charFormat
    address = self.uglySide.call(
        'ritual_get_19QTextHtmlParserNode10charFormat',
    )
    from . import QTextCharFormat
    return QTextCharFormat._cuteInside(address, self)

  @blockFormat.GET
  def _getBlockFormat(self) -> QTextBlockFormat:
    """
    Reads Qt's data member 'QTextBlockFormat
    QTextHtmlParserNode::blockFormat' in place: what it gives stands for the
    member itself, and a change made through it changes this
    QTextHtmlParserNode. It keeps this object alive while it is held.
    """
    #  reads the data member QTextBlockFormat
    #      QTextHtmlParserNode::blockFormat
    address = self.uglySide.call(
        'ritual_get_19QTextHtmlParserNode11blockFormat',
    )
    from . import QTextBlockFormat
    return QTextBlockFormat._cuteInside(address, self)

  @cssFloat.GET
  def _getCssFloat(self) -> int:
    """
    Reads Qt's data member 'uint QTextHtmlParserNode::cssFloat'.
    """
    #  reads the data member uint QTextHtmlParserNode::cssFloat
    return self.uglySide.call('ritual_get_19QTextHtmlParserNode8cssFloat')

  @hasOwnListStyle.GET
  def _getHasOwnListStyle(self) -> int:
    """
    Reads Qt's data member 'uint QTextHtmlParserNode::hasOwnListStyle'.
    """
    #  reads the data member uint QTextHtmlParserNode::hasOwnListStyle
    return self.uglySide.call(
        'ritual_get_19QTextHtmlParserNode15hasOwnListStyle',
    )

  @hasOwnLineHeightType.GET
  def _getHasOwnLineHeightType(self) -> int:
    """
    Reads Qt's data member 'uint QTextHtmlParserNode::hasOwnLineHeightType'.
    """
    #  reads the data member uint QTextHtmlParserNode::hasOwnLineHeightType
    return self.uglySide.call(
        'ritual_get_19QTextHtmlParserNode20hasOwnLineHeightType',
    )

  @hasLineHeightMultiplier.GET
  def _getHasLineHeightMultiplier(self) -> int:
    """
    Reads Qt's data member 'uint
    QTextHtmlParserNode::hasLineHeightMultiplier'.
    """
    #  reads the data member uint
    #      QTextHtmlParserNode::hasLineHeightMultiplier
    return self.uglySide.call(
        'ritual_get_19QTextHtmlParserNode23hasLineHeightMultiplier',
    )

  @hasCssListIndent.GET
  def _getHasCssListIndent(self) -> int:
    """
    Reads Qt's data member 'uint QTextHtmlParserNode::hasCssListIndent'.
    """
    #  reads the data member uint QTextHtmlParserNode::hasCssListIndent
    return self.uglySide.call(
        'ritual_get_19QTextHtmlParserNode16hasCssListIndent',
    )

  @isEmptyParagraph.GET
  def _getIsEmptyParagraph(self) -> int:
    """
    Reads Qt's data member 'uint QTextHtmlParserNode::isEmptyParagraph'.
    """
    #  reads the data member uint QTextHtmlParserNode::isEmptyParagraph
    return self.uglySide.call(
        'ritual_get_19QTextHtmlParserNode16isEmptyParagraph',
    )

  @isTextFrame.GET
  def _getIsTextFrame(self) -> int:
    """
    Reads Qt's data member 'uint QTextHtmlParserNode::isTextFrame'.
    """
    #  reads the data member uint QTextHtmlParserNode::isTextFrame
    return self.uglySide.call(
        'ritual_get_19QTextHtmlParserNode11isTextFrame',
    )

  @isRootFrame.GET
  def _getIsRootFrame(self) -> int:
    """
    Reads Qt's data member 'uint QTextHtmlParserNode::isRootFrame'.
    """
    #  reads the data member uint QTextHtmlParserNode::isRootFrame
    return self.uglySide.call(
        'ritual_get_19QTextHtmlParserNode11isRootFrame',
    )

  @displayMode.GET
  def _getDisplayMode(self) -> int:
    """
    Reads Qt's data member 'uint QTextHtmlParserNode::displayMode'.
    """
    #  reads the data member uint QTextHtmlParserNode::displayMode
    return self.uglySide.call(
        'ritual_get_19QTextHtmlParserNode11displayMode',
    )

  @hasHref.GET
  def _getHasHref(self) -> int:
    """
    Reads Qt's data member 'uint QTextHtmlParserNode::hasHref'.
    """
    #  reads the data member uint QTextHtmlParserNode::hasHref
    return self.uglySide.call('ritual_get_19QTextHtmlParserNode7hasHref')

  @listStyle.GET
  def _getListStyle(self) -> QTextListFormat.Style:
    """
    Reads Qt's data member 'QTextListFormat::Style
    QTextHtmlParserNode::listStyle'.
    """
    #  reads the data member QTextListFormat::Style
    #      QTextHtmlParserNode::listStyle
    return QTextListFormat.Style(self.uglySide.call(
        'ritual_get_19QTextHtmlParserNode9listStyle',
    ))

  @listStart.GET
  def _getListStart(self) -> int:
    """
    Reads Qt's data member 'int QTextHtmlParserNode::listStart'.
    """
    #  reads the data member int QTextHtmlParserNode::listStart
    return self.uglySide.call('ritual_get_19QTextHtmlParserNode9listStart')

  @textListNumberPrefix.GET
  def _getTextListNumberPrefix(self) -> str:
    """
    Reads Qt's data member 'QString
    QTextHtmlParserNode::textListNumberPrefix'.
    """
    #  reads the data member QString
    #      QTextHtmlParserNode::textListNumberPrefix
    return self.uglySide.call(
        'ritual_get_19QTextHtmlParserNode20textListNumberPrefix',
    )

  @textListNumberSuffix.GET
  def _getTextListNumberSuffix(self) -> str:
    """
    Reads Qt's data member 'QString
    QTextHtmlParserNode::textListNumberSuffix'.
    """
    #  reads the data member QString
    #      QTextHtmlParserNode::textListNumberSuffix
    return self.uglySide.call(
        'ritual_get_19QTextHtmlParserNode20textListNumberSuffix',
    )

  @imageName.GET
  def _getImageName(self) -> str:
    """
    Reads Qt's data member 'QString QTextHtmlParserNode::imageName'.
    """
    #  reads the data member QString QTextHtmlParserNode::imageName
    return self.uglySide.call('ritual_get_19QTextHtmlParserNode9imageName')

  @imageAlt.GET
  def _getImageAlt(self) -> str:
    """
    Reads Qt's data member 'QString QTextHtmlParserNode::imageAlt'.
    """
    #  reads the data member QString QTextHtmlParserNode::imageAlt
    return self.uglySide.call('ritual_get_19QTextHtmlParserNode8imageAlt')

  @imageWidth.GET
  def _getImageWidth(self) -> float:
    """
    Reads Qt's data member 'qreal QTextHtmlParserNode::imageWidth'.
    """
    #  reads the data member qreal QTextHtmlParserNode::imageWidth
    return self.uglySide.call('ritual_get_19QTextHtmlParserNode10imageWidth')

  @imageHeight.GET
  def _getImageHeight(self) -> float:
    """
    Reads Qt's data member 'qreal QTextHtmlParserNode::imageHeight'.
    """
    #  reads the data member qreal QTextHtmlParserNode::imageHeight
    return self.uglySide.call(
        'ritual_get_19QTextHtmlParserNode11imageHeight',
    )

  @width.GET
  def _getWidth(self) -> QTextLength:
    """
    Reads Qt's data member 'QTextLength QTextHtmlParserNode::width' in place:
    what it gives stands for the member itself, and a change made through it
    changes this QTextHtmlParserNode. It keeps this object alive while it is
    held.
    """
    #  reads the data member QTextLength QTextHtmlParserNode::width
    address = self.uglySide.call('ritual_get_19QTextHtmlParserNode5width')
    from . import QTextLength
    return QTextLength._cuteInside(address, self)

  @height.GET
  def _getHeight(self) -> QTextLength:
    """
    Reads Qt's data member 'QTextLength QTextHtmlParserNode::height' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QTextHtmlParserNode. It keeps this object alive
    while it is held.
    """
    #  reads the data member QTextLength QTextHtmlParserNode::height
    address = self.uglySide.call('ritual_get_19QTextHtmlParserNode6height')
    from . import QTextLength
    return QTextLength._cuteInside(address, self)

  @tableBorder.GET
  def _getTableBorder(self) -> float:
    """
    Reads Qt's data member 'qreal QTextHtmlParserNode::tableBorder'.
    """
    #  reads the data member qreal QTextHtmlParserNode::tableBorder
    return self.uglySide.call(
        'ritual_get_19QTextHtmlParserNode11tableBorder',
    )

  @tableCellRowSpan.GET
  def _getTableCellRowSpan(self) -> int:
    """
    Reads Qt's data member 'int QTextHtmlParserNode::tableCellRowSpan'.
    """
    #  reads the data member int QTextHtmlParserNode::tableCellRowSpan
    return self.uglySide.call(
        'ritual_get_19QTextHtmlParserNode16tableCellRowSpan',
    )

  @tableCellColSpan.GET
  def _getTableCellColSpan(self) -> int:
    """
    Reads Qt's data member 'int QTextHtmlParserNode::tableCellColSpan'.
    """
    #  reads the data member int QTextHtmlParserNode::tableCellColSpan
    return self.uglySide.call(
        'ritual_get_19QTextHtmlParserNode16tableCellColSpan',
    )

  @tableCellSpacing.GET
  def _getTableCellSpacing(self) -> float:
    """
    Reads Qt's data member 'qreal QTextHtmlParserNode::tableCellSpacing'.
    """
    #  reads the data member qreal QTextHtmlParserNode::tableCellSpacing
    return self.uglySide.call(
        'ritual_get_19QTextHtmlParserNode16tableCellSpacing',
    )

  @tableCellPadding.GET
  def _getTableCellPadding(self) -> float:
    """
    Reads Qt's data member 'qreal QTextHtmlParserNode::tableCellPadding'.
    """
    #  reads the data member qreal QTextHtmlParserNode::tableCellPadding
    return self.uglySide.call(
        'ritual_get_19QTextHtmlParserNode16tableCellPadding',
    )

  @borderBrush.GET
  def _getBorderBrush(self) -> QBrush:
    """
    Reads Qt's data member 'QBrush QTextHtmlParserNode::borderBrush' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QTextHtmlParserNode. It keeps this object alive
    while it is held.
    """
    #  reads the data member QBrush QTextHtmlParserNode::borderBrush
    address = self.uglySide.call(
        'ritual_get_19QTextHtmlParserNode11borderBrush',
    )
    from . import QBrush
    return QBrush._cuteInside(address, self)

  @borderStyle.GET
  def _getBorderStyle(self) -> QTextFrameFormat.BorderStyle:
    """
    Reads Qt's data member 'QTextFrameFormat::BorderStyle
    QTextHtmlParserNode::borderStyle'.
    """
    #  reads the data member QTextFrameFormat::BorderStyle
    #      QTextHtmlParserNode::borderStyle
    return QTextFrameFormat.BorderStyle(self.uglySide.call(
        'ritual_get_19QTextHtmlParserNode11borderStyle',
    ))

  @borderCollapse.GET
  def _getBorderCollapse(self) -> bool:
    """
    Reads Qt's data member 'bool QTextHtmlParserNode::borderCollapse'.
    """
    #  reads the data member bool QTextHtmlParserNode::borderCollapse
    return self.uglySide.call(
        'ritual_get_19QTextHtmlParserNode14borderCollapse',
    )

  @userState.GET
  def _getUserState(self) -> int:
    """
    Reads Qt's data member 'int QTextHtmlParserNode::userState'.
    """
    #  reads the data member int QTextHtmlParserNode::userState
    return self.uglySide.call('ritual_get_19QTextHtmlParserNode9userState')

  @cssListIndent.GET
  def _getCssListIndent(self) -> int:
    """
    Reads Qt's data member 'int QTextHtmlParserNode::cssListIndent'.
    """
    #  reads the data member int QTextHtmlParserNode::cssListIndent
    return self.uglySide.call(
        'ritual_get_19QTextHtmlParserNode13cssListIndent',
    )

  @wsm.GET
  def _getWsm(self) -> WhiteSpaceMode:
    """
    Reads Qt's data member 'QTextHtmlParserNode::WhiteSpaceMode
    QTextHtmlParserNode::wsm'.
    """
    #  reads the data member WhiteSpaceMode QTextHtmlParserNode::wsm
    return QTextHtmlParserNode.WhiteSpaceMode(self.uglySide.call(
        'ritual_get_19QTextHtmlParserNode3wsm',
    ))

  def isListStart(self) -> bool:
    """
    Calls Qt's 'bool QTextHtmlParserNode::isListStart() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtexthtmlparsernode.html#isListStart
    """
    #  bool QTextHtmlParserNode::isListStart() const
    return self.uglySide.call(
        'ritual_ZNK19QTextHtmlParserNode11isListStartEv',
    )

  def isTableCell(self) -> bool:
    """
    Calls Qt's 'bool QTextHtmlParserNode::isTableCell() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtexthtmlparsernode.html#isTableCell
    """
    #  bool QTextHtmlParserNode::isTableCell() const
    return self.uglySide.call(
        'ritual_ZNK19QTextHtmlParserNode11isTableCellEv',
    )

  def isBlock(self) -> bool:
    """
    Calls Qt's 'bool QTextHtmlParserNode::isBlock() const'.

    Qt's own words: https://doc.qt.io/qt-6/qtexthtmlparsernode.html#isBlock
    """
    #  bool QTextHtmlParserNode::isBlock() const
    return self.uglySide.call('ritual_ZNK19QTextHtmlParserNode7isBlockEv')

  def isNotSelfNesting(self) -> bool:
    """
    Calls Qt's 'bool QTextHtmlParserNode::isNotSelfNesting() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtexthtmlparsernode.html#isNotSelfNesting
    """
    #  bool QTextHtmlParserNode::isNotSelfNesting() const
    return self.uglySide.call(
        'ritual_ZNK19QTextHtmlParserNode16isNotSelfNestingEv',
    )

  @overload(int)
  def allowedInContext(self, parentId: int) -> bool:
    """
    Calls Qt's 'bool QTextHtmlParserNode::allowedInContext(int parentId)
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtexthtmlparsernode.html#allowedInContext

    Parameters
    ----------

    parentId : int
      Passed on as it is.
    """
    #  bool QTextHtmlParserNode::allowedInContext(int parentId) const
    return self.uglySide.call(
        'ritual_ZNK19QTextHtmlParserNode16allowedInContextEi', parentId,
    )

  def mayNotHaveChildren(self) -> bool:
    """
    Calls Qt's 'bool QTextHtmlParserNode::mayNotHaveChildren() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtexthtmlparsernode.html#mayNotHaveChildren
    """
    #  bool QTextHtmlParserNode::mayNotHaveChildren() const
    return self.uglySide.call(
        'ritual_ZNK19QTextHtmlParserNode18mayNotHaveChildrenEv',
    )

  @overload(int)
  def uncollapsedMargin(self, mar: int) -> int:
    """
    Calls Qt's 'int QTextHtmlParserNode::uncollapsedMargin(int mar) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtexthtmlparsernode.html#uncollapsedMargin

    Parameters
    ----------

    mar : int
      Passed on as it is.
    """
    #  int QTextHtmlParserNode::uncollapsedMargin(int mar) const
    return self.uglySide.call(
        'ritual_ZNK19QTextHtmlParserNode17uncollapsedMarginEi', mar,
    )

  @overload(QTextHtmlParser)
  @overload(NoneType)
  def isNestedList(self, parser: Optional[QTextHtmlParser]) -> bool:
    """
    Calls Qt's 'bool QTextHtmlParserNode::isNestedList(const QTextHtmlParser
    *parser) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtexthtmlparsernode.html#isNestedList

    Parameters
    ----------

    parser : Optional[QTextHtmlParser]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  bool QTextHtmlParserNode::isNestedList(const QTextHtmlParser *parser)
    #      const
    return self.uglySide.call(
        'ritual_ZNK19QTextHtmlParserNode12isNestedListEPK15QTextHtmlParser',
        self._addressOf(parser),
    )

  def hasOnlyWhitespace(self) -> bool:
    """
    Calls Qt's 'bool QTextHtmlParserNode::hasOnlyWhitespace() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtexthtmlparsernode.html#hasOnlyWhitespace
    """
    #  bool QTextHtmlParserNode::hasOnlyWhitespace() const
    return self.uglySide.call(
        'ritual_ZNK19QTextHtmlParserNode17hasOnlyWhitespaceEv',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @tag.SET
  def _setTag(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QTextHtmlParserNode::tag'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('tag', value, str)
    #  writes the data member QString QTextHtmlParserNode::tag
    self.uglySide.call('ritual_set_19QTextHtmlParserNode3tag', value)

  @text.SET
  def _setText(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QTextHtmlParserNode::text'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('text', value, str)
    #  writes the data member QString QTextHtmlParserNode::text
    self.uglySide.call('ritual_set_19QTextHtmlParserNode4text', value)

  @attributes.SET
  def _setAttributes(self, value: QStringList) -> None:
    """
    Writes Qt's data member 'QStringList QTextHtmlParserNode::attributes'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QStringList(value)
    if not isinstance(value, QStringList):
      raise TypeException('attributes', value, QStringList)
    #  writes the data member QStringList QTextHtmlParserNode::attributes
    self.uglySide.call(
        'ritual_set_19QTextHtmlParserNode10attributes', self._valueOf(value),
    )

  @parent.SET
  def _setParent(self, value: int) -> None:
    """
    Writes Qt's data member 'int QTextHtmlParserNode::parent'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('parent', value, int)
    #  writes the data member int QTextHtmlParserNode::parent
    self.uglySide.call('ritual_set_19QTextHtmlParserNode6parent', value)

  @children.SET
  def _setChildren(self, value: QList[int]) -> None:
    """
    Writes Qt's data member 'QList<int> QTextHtmlParserNode::children'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList[int](value)
    if not isinstance(value, QList[int]):
      raise TypeException('children', value, QList[int])
    #  writes the data member QList<int> QTextHtmlParserNode::children
    self.uglySide.call(
        'ritual_set_19QTextHtmlParserNode8children', self._valueOf(value),
    )

  @id.SET
  def _setId(self, value: QTextHTMLElements) -> None:
    """
    Writes Qt's data member 'QTextHTMLElements QTextHtmlParserNode::id'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, QTextHTMLElements):
      raise TypeException('id', value, QTextHTMLElements)
    #  writes the data member QTextHTMLElements QTextHtmlParserNode::id
    self.uglySide.call('ritual_set_19QTextHtmlParserNode2id', value.value)

  @charFormat.SET
  def _setCharFormat(self, value: QTextCharFormat) -> None:
    """
    Writes Qt's data member 'QTextCharFormat
    QTextHtmlParserNode::charFormat'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from . import QTextCharFormat
    if not isinstance(value, QTextCharFormat):
      raise TypeException('charFormat', value, QTextCharFormat)
    #  writes the data member QTextCharFormat QTextHtmlParserNode::charFormat
    self.uglySide.call(
        'ritual_set_19QTextHtmlParserNode10charFormat', self._valueOf(value),
    )

  @blockFormat.SET
  def _setBlockFormat(self, value: QTextBlockFormat) -> None:
    """
    Writes Qt's data member 'QTextBlockFormat
    QTextHtmlParserNode::blockFormat'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from . import QTextBlockFormat
    if not isinstance(value, QTextBlockFormat):
      raise TypeException('blockFormat', value, QTextBlockFormat)
    #  writes the data member QTextBlockFormat
    #      QTextHtmlParserNode::blockFormat
    self.uglySide.call(
        'ritual_set_19QTextHtmlParserNode11blockFormat',
        self._valueOf(value),
    )

  @cssFloat.SET
  def _setCssFloat(self, value: int) -> None:
    """
    Writes Qt's data member 'uint QTextHtmlParserNode::cssFloat'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('cssFloat', value, int)
    #  writes the data member uint QTextHtmlParserNode::cssFloat
    self.uglySide.call('ritual_set_19QTextHtmlParserNode8cssFloat', value)

  @hasOwnListStyle.SET
  def _setHasOwnListStyle(self, value: int) -> None:
    """
    Writes Qt's data member 'uint QTextHtmlParserNode::hasOwnListStyle'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('hasOwnListStyle', value, int)
    #  writes the data member uint QTextHtmlParserNode::hasOwnListStyle
    self.uglySide.call(
        'ritual_set_19QTextHtmlParserNode15hasOwnListStyle', value,
    )

  @hasOwnLineHeightType.SET
  def _setHasOwnLineHeightType(self, value: int) -> None:
    """
    Writes Qt's data member 'uint QTextHtmlParserNode::hasOwnLineHeightType'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('hasOwnLineHeightType', value, int)
    #  writes the data member uint QTextHtmlParserNode::hasOwnLineHeightType
    self.uglySide.call(
        'ritual_set_19QTextHtmlParserNode20hasOwnLineHeightType', value,
    )

  @hasLineHeightMultiplier.SET
  def _setHasLineHeightMultiplier(self, value: int) -> None:
    """
    Writes Qt's data member 'uint
    QTextHtmlParserNode::hasLineHeightMultiplier'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('hasLineHeightMultiplier', value, int)
    #  writes the data member uint
    #      QTextHtmlParserNode::hasLineHeightMultiplier
    self.uglySide.call(
        'ritual_set_19QTextHtmlParserNode23hasLineHeightMultiplier', value,
    )

  @hasCssListIndent.SET
  def _setHasCssListIndent(self, value: int) -> None:
    """
    Writes Qt's data member 'uint QTextHtmlParserNode::hasCssListIndent'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('hasCssListIndent', value, int)
    #  writes the data member uint QTextHtmlParserNode::hasCssListIndent
    self.uglySide.call(
        'ritual_set_19QTextHtmlParserNode16hasCssListIndent', value,
    )

  @isEmptyParagraph.SET
  def _setIsEmptyParagraph(self, value: int) -> None:
    """
    Writes Qt's data member 'uint QTextHtmlParserNode::isEmptyParagraph'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('isEmptyParagraph', value, int)
    #  writes the data member uint QTextHtmlParserNode::isEmptyParagraph
    self.uglySide.call(
        'ritual_set_19QTextHtmlParserNode16isEmptyParagraph', value,
    )

  @isTextFrame.SET
  def _setIsTextFrame(self, value: int) -> None:
    """
    Writes Qt's data member 'uint QTextHtmlParserNode::isTextFrame'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('isTextFrame', value, int)
    #  writes the data member uint QTextHtmlParserNode::isTextFrame
    self.uglySide.call(
        'ritual_set_19QTextHtmlParserNode11isTextFrame', value,
    )

  @isRootFrame.SET
  def _setIsRootFrame(self, value: int) -> None:
    """
    Writes Qt's data member 'uint QTextHtmlParserNode::isRootFrame'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('isRootFrame', value, int)
    #  writes the data member uint QTextHtmlParserNode::isRootFrame
    self.uglySide.call(
        'ritual_set_19QTextHtmlParserNode11isRootFrame', value,
    )

  @displayMode.SET
  def _setDisplayMode(self, value: int) -> None:
    """
    Writes Qt's data member 'uint QTextHtmlParserNode::displayMode'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('displayMode', value, int)
    #  writes the data member uint QTextHtmlParserNode::displayMode
    self.uglySide.call(
        'ritual_set_19QTextHtmlParserNode11displayMode', value,
    )

  @hasHref.SET
  def _setHasHref(self, value: int) -> None:
    """
    Writes Qt's data member 'uint QTextHtmlParserNode::hasHref'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('hasHref', value, int)
    #  writes the data member uint QTextHtmlParserNode::hasHref
    self.uglySide.call('ritual_set_19QTextHtmlParserNode7hasHref', value)

  @listStyle.SET
  def _setListStyle(self, value: QTextListFormat.Style) -> None:
    """
    Writes Qt's data member 'QTextListFormat::Style
    QTextHtmlParserNode::listStyle'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, QTextListFormat.Style):
      raise TypeException('listStyle', value, QTextListFormat.Style)
    #  writes the data member QTextListFormat::Style
    #      QTextHtmlParserNode::listStyle
    self.uglySide.call(
        'ritual_set_19QTextHtmlParserNode9listStyle', value.value,
    )

  @listStart.SET
  def _setListStart(self, value: int) -> None:
    """
    Writes Qt's data member 'int QTextHtmlParserNode::listStart'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('listStart', value, int)
    #  writes the data member int QTextHtmlParserNode::listStart
    self.uglySide.call('ritual_set_19QTextHtmlParserNode9listStart', value)

  @textListNumberPrefix.SET
  def _setTextListNumberPrefix(self, value: str) -> None:
    """
    Writes Qt's data member 'QString
    QTextHtmlParserNode::textListNumberPrefix'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('textListNumberPrefix', value, str)
    #  writes the data member QString
    #      QTextHtmlParserNode::textListNumberPrefix
    self.uglySide.call(
        'ritual_set_19QTextHtmlParserNode20textListNumberPrefix', value,
    )

  @textListNumberSuffix.SET
  def _setTextListNumberSuffix(self, value: str) -> None:
    """
    Writes Qt's data member 'QString
    QTextHtmlParserNode::textListNumberSuffix'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('textListNumberSuffix', value, str)
    #  writes the data member QString
    #      QTextHtmlParserNode::textListNumberSuffix
    self.uglySide.call(
        'ritual_set_19QTextHtmlParserNode20textListNumberSuffix', value,
    )

  @imageName.SET
  def _setImageName(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QTextHtmlParserNode::imageName'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('imageName', value, str)
    #  writes the data member QString QTextHtmlParserNode::imageName
    self.uglySide.call('ritual_set_19QTextHtmlParserNode9imageName', value)

  @imageAlt.SET
  def _setImageAlt(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QTextHtmlParserNode::imageAlt'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('imageAlt', value, str)
    #  writes the data member QString QTextHtmlParserNode::imageAlt
    self.uglySide.call('ritual_set_19QTextHtmlParserNode8imageAlt', value)

  @imageWidth.SET
  def _setImageWidth(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal QTextHtmlParserNode::imageWidth'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('imageWidth', value, int, float)
    #  writes the data member qreal QTextHtmlParserNode::imageWidth
    self.uglySide.call('ritual_set_19QTextHtmlParserNode10imageWidth', value)

  @imageHeight.SET
  def _setImageHeight(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal QTextHtmlParserNode::imageHeight'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('imageHeight', value, int, float)
    #  writes the data member qreal QTextHtmlParserNode::imageHeight
    self.uglySide.call(
        'ritual_set_19QTextHtmlParserNode11imageHeight', value,
    )

  @width.SET
  def _setWidth(self, value: QTextLength) -> None:
    """
    Writes Qt's data member 'QTextLength QTextHtmlParserNode::width'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from . import QTextLength
    if not isinstance(value, QTextLength):
      raise TypeException('width', value, QTextLength)
    #  writes the data member QTextLength QTextHtmlParserNode::width
    self.uglySide.call(
        'ritual_set_19QTextHtmlParserNode5width', self._valueOf(value),
    )

  @height.SET
  def _setHeight(self, value: QTextLength) -> None:
    """
    Writes Qt's data member 'QTextLength QTextHtmlParserNode::height'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from . import QTextLength
    if not isinstance(value, QTextLength):
      raise TypeException('height', value, QTextLength)
    #  writes the data member QTextLength QTextHtmlParserNode::height
    self.uglySide.call(
        'ritual_set_19QTextHtmlParserNode6height', self._valueOf(value),
    )

  @tableBorder.SET
  def _setTableBorder(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal QTextHtmlParserNode::tableBorder'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('tableBorder', value, int, float)
    #  writes the data member qreal QTextHtmlParserNode::tableBorder
    self.uglySide.call(
        'ritual_set_19QTextHtmlParserNode11tableBorder', value,
    )

  @tableCellRowSpan.SET
  def _setTableCellRowSpan(self, value: int) -> None:
    """
    Writes Qt's data member 'int QTextHtmlParserNode::tableCellRowSpan'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('tableCellRowSpan', value, int)
    #  writes the data member int QTextHtmlParserNode::tableCellRowSpan
    self.uglySide.call(
        'ritual_set_19QTextHtmlParserNode16tableCellRowSpan', value,
    )

  @tableCellColSpan.SET
  def _setTableCellColSpan(self, value: int) -> None:
    """
    Writes Qt's data member 'int QTextHtmlParserNode::tableCellColSpan'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('tableCellColSpan', value, int)
    #  writes the data member int QTextHtmlParserNode::tableCellColSpan
    self.uglySide.call(
        'ritual_set_19QTextHtmlParserNode16tableCellColSpan', value,
    )

  @tableCellSpacing.SET
  def _setTableCellSpacing(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal QTextHtmlParserNode::tableCellSpacing'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('tableCellSpacing', value, int, float)
    #  writes the data member qreal QTextHtmlParserNode::tableCellSpacing
    self.uglySide.call(
        'ritual_set_19QTextHtmlParserNode16tableCellSpacing', value,
    )

  @tableCellPadding.SET
  def _setTableCellPadding(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal QTextHtmlParserNode::tableCellPadding'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('tableCellPadding', value, int, float)
    #  writes the data member qreal QTextHtmlParserNode::tableCellPadding
    self.uglySide.call(
        'ritual_set_19QTextHtmlParserNode16tableCellPadding', value,
    )

  @borderBrush.SET
  def _setBorderBrush(self, value: QBrush) -> None:
    """
    Writes Qt's data member 'QBrush QTextHtmlParserNode::borderBrush'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from . import QBrush
    if not isinstance(value, QBrush):
      raise TypeException('borderBrush', value, QBrush)
    #  writes the data member QBrush QTextHtmlParserNode::borderBrush
    self.uglySide.call(
        'ritual_set_19QTextHtmlParserNode11borderBrush',
        self._valueOf(value),
    )

  @borderStyle.SET
  def _setBorderStyle(self, value: QTextFrameFormat.BorderStyle) -> None:
    """
    Writes Qt's data member 'QTextFrameFormat::BorderStyle
    QTextHtmlParserNode::borderStyle'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, QTextFrameFormat.BorderStyle):
      raise TypeException('borderStyle', value, QTextFrameFormat.BorderStyle)
    #  writes the data member QTextFrameFormat::BorderStyle
    #      QTextHtmlParserNode::borderStyle
    self.uglySide.call(
        'ritual_set_19QTextHtmlParserNode11borderStyle', value.value,
    )

  @borderCollapse.SET
  def _setBorderCollapse(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QTextHtmlParserNode::borderCollapse'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('borderCollapse', value, bool)
    #  writes the data member bool QTextHtmlParserNode::borderCollapse
    self.uglySide.call(
        'ritual_set_19QTextHtmlParserNode14borderCollapse', value,
    )

  @userState.SET
  def _setUserState(self, value: int) -> None:
    """
    Writes Qt's data member 'int QTextHtmlParserNode::userState'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('userState', value, int)
    #  writes the data member int QTextHtmlParserNode::userState
    self.uglySide.call('ritual_set_19QTextHtmlParserNode9userState', value)

  @cssListIndent.SET
  def _setCssListIndent(self, value: int) -> None:
    """
    Writes Qt's data member 'int QTextHtmlParserNode::cssListIndent'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('cssListIndent', value, int)
    #  writes the data member int QTextHtmlParserNode::cssListIndent
    self.uglySide.call(
        'ritual_set_19QTextHtmlParserNode13cssListIndent', value,
    )

  @wsm.SET
  def _setWsm(self, value: WhiteSpaceMode) -> None:
    """
    Writes Qt's data member 'QTextHtmlParserNode::WhiteSpaceMode
    QTextHtmlParserNode::wsm'. Anything but what the member holds is refused
    with 'TypeException'.
    """
    if not isinstance(value, QTextHtmlParserNode.WhiteSpaceMode):
      raise TypeException('wsm', value, QTextHtmlParserNode.WhiteSpaceMode)
    #  writes the data member WhiteSpaceMode QTextHtmlParserNode::wsm
    self.uglySide.call('ritual_set_19QTextHtmlParserNode3wsm', value.value)

  @overload(QList[WAIT['QCss.Value']])
  def setListStyle(self, cssValues: QList[QCss.Value]) -> None:
    """
    Calls Qt's 'void QTextHtmlParserNode::setListStyle(const
    QList<QCss::Value> &cssValues)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtexthtmlparsernode.html#setListStyle

    Parameters
    ----------

    cssValues : QList[QCss.Value]
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.
    """
    #  void QTextHtmlParserNode::setListStyle(const QList<QCss::Value>
    #      &cssValues)
    self.uglySide.call(
        'ritual_ZN19QTextHtmlParserNode12setListStyleERK5QListIN4QCss5Value'
        'EE',
        self._valueOf(cssValues),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QTextHtmlParserNode:
    """
    Gives a new QTextHtmlParserNode made by Qt's copy constructor: a C++
    QTextHtmlParserNode of its own, which Python owns, holding what this one
    holds.
    """
    return QTextHtmlParserNode(self)

  def __deepcopy__(self, memo: dict) -> QTextHtmlParserNode:
    """As '__copy__': C++ copies a QTextHtmlParserNode whole."""
    return QTextHtmlParserNode(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QTextHtmlParserNode::QTextHtmlParserNode()', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qtexthtmlparsernode.html#QTextHtmlParserNode
    """
    #  QTextHtmlParserNode::QTextHtmlParserNode()
    self._noteCreation(QTextHtmlParserNode, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN19QTextHtmlParserNodeC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QTextHtmlParserNode) -> None:
    """
    Notes what was given, for Qt's
    'QTextHtmlParserNode::QTextHtmlParserNode(const QTextHtmlParserNode
    &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qtexthtmlparsernode.html#QTextHtmlParserNode

    Parameters
    ----------

    other : QTextHtmlParserNode
      Passed on as a value: Qt reads the C++ QTextHtmlParserNode, which stays
      Python's own.
    """
    #  QTextHtmlParserNode::QTextHtmlParserNode(const QTextHtmlParserNode
    #      &other)
    self._noteCreation(QTextHtmlParserNode, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN19QTextHtmlParserNodeC1ERKS_',
        self._valueOf(other),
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

  @overload(THIS, QTextHtmlParser)
  @overload(THIS, NoneType)
  @overload(NoneType, QTextHtmlParser)
  @overload(NoneType, NoneType)
  def initializeProperties(
      self,
      parent: Optional[QTextHtmlParserNode],
      parser: Optional[QTextHtmlParser],
  ) -> None:
    """
    Calls Qt's 'void QTextHtmlParserNode::initializeProperties(const
    QTextHtmlParserNode *parent, const QTextHtmlParser *parser)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtexthtmlparsernode.html#initializeProperties

    Parameters
    ----------

    parent : Optional[QTextHtmlParserNode]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    parser : Optional[QTextHtmlParser]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QTextHtmlParserNode::initializeProperties(const
    #      QTextHtmlParserNode *parent, const QTextHtmlParser *parser)
    self.uglySide.call(
        'ritual_ZN19QTextHtmlParserNode20initializePropertiesEPKS_PK15QText'
        'HtmlParser',
        self._addressOf(parent), self._addressOf(parser),
    )

  @overload(str, QTextDocument)
  @overload(str, NoneType)
  def parseStyleAttribute(
      self,
      value: str,
      resourceProvider: Optional[QTextDocument],
  ) -> None:
    """
    Calls Qt's 'void QTextHtmlParserNode::parseStyleAttribute(const QString
    &value, const QTextDocument *resourceProvider)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtexthtmlparsernode.html#parseStyleAttribute

    Parameters
    ----------

    value : str
      Passed on as it is: a QString is made of it for the call.

    resourceProvider : Optional[QTextDocument]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QTextHtmlParserNode::parseStyleAttribute(const QString &value,
    #      const QTextDocument *resourceProvider)
    self.uglySide.call(
        'ritual_ZN19QTextHtmlParserNode19parseStyleAttributeERK7QStringPK13'
        'QTextDocument',
        value, self._addressOf(resourceProvider),
    )

  @overload(QList[WAIT['QCss.Declaration']], QTextDocument)
  @overload(QList[WAIT['QCss.Declaration']], NoneType)
  def applyCssDeclarations(
      self,
      declarations: QList[QCss.Declaration],
      resourceProvider: Optional[QTextDocument],
  ) -> None:
    """
    Calls Qt's 'void QTextHtmlParserNode::applyCssDeclarations(const
    QList<QCss::Declaration> &declarations, const QTextDocument
    *resourceProvider)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtexthtmlparsernode.html#applyCssDeclarations

    Parameters
    ----------

    declarations : QList[QCss.Declaration]
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.

    resourceProvider : Optional[QTextDocument]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QTextHtmlParserNode::applyCssDeclarations(const
    #      QList<QCss::Declaration> &declarations, const QTextDocument
    #      *resourceProvider)
    self.uglySide.call(
        'ritual_ZN19QTextHtmlParserNode20applyCssDeclarationsERK5QListIN4QC'
        'ss11DeclarationEEPK13QTextDocument',
        self._valueOf(declarations), self._addressOf(resourceProvider),
    )

  @overload(int, QTextDocument)
  @overload(int, NoneType)
  def applyForegroundImage(
      self,
      cacheKey: int,
      resourceProvider: Optional[QTextDocument],
  ) -> None:
    """
    Calls Qt's 'void QTextHtmlParserNode::applyForegroundImage(qint64
    cacheKey, const QTextDocument *resourceProvider)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtexthtmlparsernode.html#applyForegroundImage

    Parameters
    ----------

    cacheKey : int
      Passed on as it is.

    resourceProvider : Optional[QTextDocument]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QTextHtmlParserNode::applyForegroundImage(qint64 cacheKey, const
    #      QTextDocument *resourceProvider)
    self.uglySide.call(
        'ritual_ZN19QTextHtmlParserNode20applyForegroundImageExPK13QTextDoc'
        'ument',
        cacheKey, self._addressOf(resourceProvider),
    )

  @overload(str, QTextDocument)
  @overload(str, NoneType)
  def applyBackgroundImage(
      self,
      url: str,
      resourceProvider: Optional[QTextDocument],
  ) -> None:
    """
    Calls Qt's 'void QTextHtmlParserNode::applyBackgroundImage(const QString
    &url, const QTextDocument *resourceProvider)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtexthtmlparsernode.html#applyBackgroundImage

    Parameters
    ----------

    url : str
      Passed on as it is: a QString is made of it for the call.

    resourceProvider : Optional[QTextDocument]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QTextHtmlParserNode::applyBackgroundImage(const QString &url,
    #      const QTextDocument *resourceProvider)
    self.uglySide.call(
        'ritual_ZN19QTextHtmlParserNode20applyBackgroundImageERK7QStringPK1'
        '3QTextDocument',
        url, self._addressOf(resourceProvider),
    )


#  Qt's 'QList<QTextHtmlParserNode *>': the list of QTextHtmlParserNode,
#  which 'QList[QTextHtmlParserNode]' gives. It is made here, so that there
#  is one as soon as there can be a QTextHtmlParserNode.
QList.createSpecialization(
    QTextHtmlParserNode, 'address',
    make='ritual_list_make_QTextHtmlParserNode_ptr',
    add='ritual_list_add_QTextHtmlParserNode_ptr',
    size='ritual_list_size_QTextHtmlParserNode_ptr',
    at='ritual_list_at_QTextHtmlParserNode_ptr',
    drop='ritual_list_drop_QTextHtmlParserNode_ptr',
)
