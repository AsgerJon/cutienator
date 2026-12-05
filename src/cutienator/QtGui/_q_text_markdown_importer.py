"""
QTextMarkdownImporter binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtGui/6.12.0/QtGui/private/qtextmarkdownimporter_p.h, Qt 6.12.0. Changes
#  made here are lost.
#
#  Qt means QTextMarkdownImporter to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, CuteFlags, MetaCute
from ..occult import Rituals
from ..QtCore import QList
from . import QTextBlockFormat, QTextDocument

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QTextMarkdownImporter(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QTextMarkdownImporter: a plain Python object standing
  in front of one C++ QTextMarkdownImporter.

  C++ hands a QTextMarkdownImporter around as a copy, so every C++
  QTextMarkdownImporter behind a cute one is Python's own: it is removed, by
  the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QTextMarkdownImporter that has a ritual and that
  Python can call so far, 7 names in all: 'import_', 'cbEnterBlock',
  'cbLeaveBlock', 'cbEnterSpan', 'cbLeaveSpan', 'cbText', 'insertBlock'. It
  can be made from Python, in 3 ways; see '__init__'. The data members of
  Qt's QTextMarkdownImporter that Python can read are attributes, 24 in all:
  'm_cursor', 'm_currentTable', 'm_htmlAccumulator', 'm_blockCodeLanguage',
  'm_nonEmptyTableCells', 'm_monoFont', 'm_palette', 'm_htmlTagDepth',
  'm_blockQuoteDepth', 'm_tableColumnCount', 'm_tableRowCount', 'm_tableCol',
  'm_paragraphMargin', 'm_blockType', 'm_blockCodeFence', 'm_features',
  'm_imageFormat', 'm_listFormat', 'm_markerType', 'm_needsInsertBlock',
  'm_needsInsertList', 'm_listItem', 'm_codeBlock', 'm_imageSpan'; see the
  section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QTextMarkdownImporter::~QTextMarkdownImporter()': the destructor:
    Python removes its C++ QTextMarkdownImporter by it, and has no other use
    for it.
  - Qt's 'writes the data member char
    QTextMarkdownImporter::m_blockCodeFence': a data member of a type Python
    has no way to hand over yet.

  What to expect
  --------------

  - The C++ QTextMarkdownImporter is created at the first use, not by
    'QTextMarkdownImporter(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QTextMarkdownImporter back gives a copy the ritual
    made for Python, in a new cute QTextMarkdownImporter.
  """

  #  The enums Qt writes inside QTextMarkdownImporter, each a class in here
  #  as in C++, and the names Qt has for the combinations of its flags enums.

  class Feature(CuteFlags):
    """
    The flags enum 'QTextMarkdownImporter::Feature' of Qt, with the 17 names
    Qt gives in it. Qt names the type of its combinations
    'QTextMarkdownImporter::Features'.
    """

    FeatureCollapseWhitespace = 0x1
    FeaturePermissiveATXHeaders = 0x2
    FeaturePermissiveURLAutoLinks = 0x4
    FeaturePermissiveMailAutoLinks = 0x8
    FeatureNoIndentedCodeBlocks = 0x10
    FeatureNoHTMLBlocks = 0x20
    FeatureNoHTMLSpans = 0x40
    FeatureTables = 0x100
    FeatureStrikeThrough = 0x200
    FeaturePermissiveWWWAutoLinks = 0x400
    FeatureTasklists = 0x800
    FeatureUnderline = 0x4000
    FeatureFrontMatter = 0x100000
    FeaturePermissiveAutoLinks = 0x40c
    FeatureNoHTML = 0x60
    DialectCommonMark = 0x0
    DialectGitHub = 0x104f0c

  Features = Feature

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QTextMarkdownImporter'

  #  Qt's '~QTextMarkdownImporter()'. Naming it makes this a value class:
  #  Python owns every C++ QTextMarkdownImporter behind a cute one, and
  #  removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN21QTextMarkdownImporterD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QTextMarkdownImporter, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  m_cursor = Field()
  m_currentTable = Field()
  m_htmlAccumulator = Field()
  m_blockCodeLanguage = Field()
  m_nonEmptyTableCells = Field()
  m_monoFont = Field()
  m_palette = Field()
  m_htmlTagDepth = Field()
  m_blockQuoteDepth = Field()
  m_tableColumnCount = Field()
  m_tableRowCount = Field()
  m_tableCol = Field()
  m_paragraphMargin = Field()
  m_blockType = Field()
  m_blockCodeFence = Field()
  m_features = Field()
  m_imageFormat = Field()
  m_listFormat = Field()
  m_markerType = Field()
  m_needsInsertBlock = Field()
  m_needsInsertList = Field()
  m_listItem = Field()
  m_codeBlock = Field()
  m_imageSpan = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_cursor.GET
  def _getM_cursor(self) -> QTextCursor:
    """
    Reads Qt's data member 'QTextCursor QTextMarkdownImporter::m_cursor' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QTextMarkdownImporter. It keeps this object alive
    while it is held.
    """
    #  reads the data member QTextCursor QTextMarkdownImporter::m_cursor
    address = self.uglySide.call(
        'ritual_get_21QTextMarkdownImporter8m_cursor',
    )
    from . import QTextCursor
    return QTextCursor._cuteInside(address, self)

  @m_currentTable.GET
  def _getM_currentTable(self) -> Optional[QTextTable]:
    """
    Reads Qt's data member 'QTextTable *
    QTextMarkdownImporter::m_currentTable'.
    """
    #  reads the data member QTextTable *
    #      QTextMarkdownImporter::m_currentTable
    address = self.uglySide.call(
        'ritual_get_21QTextMarkdownImporter14m_currentTable',
    )
    from . import QTextTable
    return QTextTable._cuteAt(address)

  @m_htmlAccumulator.GET
  def _getM_htmlAccumulator(self) -> str:
    """
    Reads Qt's data member 'QString
    QTextMarkdownImporter::m_htmlAccumulator'.
    """
    #  reads the data member QString QTextMarkdownImporter::m_htmlAccumulator
    return self.uglySide.call(
        'ritual_get_21QTextMarkdownImporter17m_htmlAccumulator',
    )

  @m_blockCodeLanguage.GET
  def _getM_blockCodeLanguage(self) -> str:
    """
    Reads Qt's data member 'QString
    QTextMarkdownImporter::m_blockCodeLanguage'.
    """
    #  reads the data member QString
    #      QTextMarkdownImporter::m_blockCodeLanguage
    return self.uglySide.call(
        'ritual_get_21QTextMarkdownImporter19m_blockCodeLanguage',
    )

  @m_nonEmptyTableCells.GET
  def _getM_nonEmptyTableCells(self) -> QList[int]:
    """
    Reads Qt's data member 'QList<int>
    QTextMarkdownImporter::m_nonEmptyTableCells' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QTextMarkdownImporter. It keeps this object alive while it is held.
    """
    #  reads the data member QList<int>
    #      QTextMarkdownImporter::m_nonEmptyTableCells
    address = self.uglySide.call(
        'ritual_get_21QTextMarkdownImporter20m_nonEmptyTableCells',
    )
    return QList[int]._cuteInside(address, self)

  @m_monoFont.GET
  def _getM_monoFont(self) -> QFont:
    """
    Reads Qt's data member 'QFont QTextMarkdownImporter::m_monoFont' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QTextMarkdownImporter. It keeps this object alive
    while it is held.
    """
    #  reads the data member QFont QTextMarkdownImporter::m_monoFont
    address = self.uglySide.call(
        'ritual_get_21QTextMarkdownImporter10m_monoFont',
    )
    from . import QFont
    return QFont._cuteInside(address, self)

  @m_palette.GET
  def _getM_palette(self) -> QPalette:
    """
    Reads Qt's data member 'QPalette QTextMarkdownImporter::m_palette' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QTextMarkdownImporter. It keeps this object alive
    while it is held.
    """
    #  reads the data member QPalette QTextMarkdownImporter::m_palette
    address = self.uglySide.call(
        'ritual_get_21QTextMarkdownImporter9m_palette',
    )
    from . import QPalette
    return QPalette._cuteInside(address, self)

  @m_htmlTagDepth.GET
  def _getM_htmlTagDepth(self) -> int:
    """
    Reads Qt's data member 'int QTextMarkdownImporter::m_htmlTagDepth'.
    """
    #  reads the data member int QTextMarkdownImporter::m_htmlTagDepth
    return self.uglySide.call(
        'ritual_get_21QTextMarkdownImporter14m_htmlTagDepth',
    )

  @m_blockQuoteDepth.GET
  def _getM_blockQuoteDepth(self) -> int:
    """
    Reads Qt's data member 'int QTextMarkdownImporter::m_blockQuoteDepth'.
    """
    #  reads the data member int QTextMarkdownImporter::m_blockQuoteDepth
    return self.uglySide.call(
        'ritual_get_21QTextMarkdownImporter17m_blockQuoteDepth',
    )

  @m_tableColumnCount.GET
  def _getM_tableColumnCount(self) -> int:
    """
    Reads Qt's data member 'int QTextMarkdownImporter::m_tableColumnCount'.
    """
    #  reads the data member int QTextMarkdownImporter::m_tableColumnCount
    return self.uglySide.call(
        'ritual_get_21QTextMarkdownImporter18m_tableColumnCount',
    )

  @m_tableRowCount.GET
  def _getM_tableRowCount(self) -> int:
    """
    Reads Qt's data member 'int QTextMarkdownImporter::m_tableRowCount'.
    """
    #  reads the data member int QTextMarkdownImporter::m_tableRowCount
    return self.uglySide.call(
        'ritual_get_21QTextMarkdownImporter15m_tableRowCount',
    )

  @m_tableCol.GET
  def _getM_tableCol(self) -> int:
    """
    Reads Qt's data member 'int QTextMarkdownImporter::m_tableCol'.
    """
    #  reads the data member int QTextMarkdownImporter::m_tableCol
    return self.uglySide.call(
        'ritual_get_21QTextMarkdownImporter10m_tableCol',
    )

  @m_paragraphMargin.GET
  def _getM_paragraphMargin(self) -> int:
    """
    Reads Qt's data member 'int QTextMarkdownImporter::m_paragraphMargin'.
    """
    #  reads the data member int QTextMarkdownImporter::m_paragraphMargin
    return self.uglySide.call(
        'ritual_get_21QTextMarkdownImporter17m_paragraphMargin',
    )

  @m_blockType.GET
  def _getM_blockType(self) -> int:
    """
    Reads Qt's data member 'int QTextMarkdownImporter::m_blockType'.
    """
    #  reads the data member int QTextMarkdownImporter::m_blockType
    return self.uglySide.call(
        'ritual_get_21QTextMarkdownImporter11m_blockType',
    )

  @m_blockCodeFence.GET
  def _getM_blockCodeFence(self) -> str:
    """
    Reads Qt's data member 'char QTextMarkdownImporter::m_blockCodeFence'.
    """
    #  reads the data member char QTextMarkdownImporter::m_blockCodeFence
    letter = self.uglySide.call(
        'ritual_get_21QTextMarkdownImporter16m_blockCodeFence',
    )
    return letter.decode('latin-1')

  @m_features.GET
  def _getM_features(self) -> Features:
    """
    Reads Qt's data member 'QTextMarkdownImporter::Features
    QTextMarkdownImporter::m_features'.
    """
    #  reads the data member Features QTextMarkdownImporter::m_features
    return QTextMarkdownImporter.Features(self.uglySide.call(
        'ritual_get_21QTextMarkdownImporter10m_features',
    ))

  @m_imageFormat.GET
  def _getM_imageFormat(self) -> QTextImageFormat:
    """
    Reads Qt's data member 'QTextImageFormat
    QTextMarkdownImporter::m_imageFormat' in place: what it gives stands for
    the member itself, and a change made through it changes this
    QTextMarkdownImporter. It keeps this object alive while it is held.
    """
    #  reads the data member QTextImageFormat
    #      QTextMarkdownImporter::m_imageFormat
    address = self.uglySide.call(
        'ritual_get_21QTextMarkdownImporter13m_imageFormat',
    )
    from . import QTextImageFormat
    return QTextImageFormat._cuteInside(address, self)

  @m_listFormat.GET
  def _getM_listFormat(self) -> QTextListFormat:
    """
    Reads Qt's data member 'QTextListFormat
    QTextMarkdownImporter::m_listFormat' in place: what it gives stands for
    the member itself, and a change made through it changes this
    QTextMarkdownImporter. It keeps this object alive while it is held.
    """
    #  reads the data member QTextListFormat
    #      QTextMarkdownImporter::m_listFormat
    address = self.uglySide.call(
        'ritual_get_21QTextMarkdownImporter12m_listFormat',
    )
    from . import QTextListFormat
    return QTextListFormat._cuteInside(address, self)

  @m_markerType.GET
  def _getM_markerType(self) -> QTextBlockFormat.MarkerType:
    """
    Reads Qt's data member 'QTextBlockFormat::MarkerType
    QTextMarkdownImporter::m_markerType'.
    """
    #  reads the data member QTextBlockFormat::MarkerType
    #      QTextMarkdownImporter::m_markerType
    return QTextBlockFormat.MarkerType(self.uglySide.call(
        'ritual_get_21QTextMarkdownImporter12m_markerType',
    ))

  @m_needsInsertBlock.GET
  def _getM_needsInsertBlock(self) -> bool:
    """
    Reads Qt's data member 'bool QTextMarkdownImporter::m_needsInsertBlock'.
    """
    #  reads the data member bool QTextMarkdownImporter::m_needsInsertBlock
    return self.uglySide.call(
        'ritual_get_21QTextMarkdownImporter18m_needsInsertBlock',
    )

  @m_needsInsertList.GET
  def _getM_needsInsertList(self) -> bool:
    """
    Reads Qt's data member 'bool QTextMarkdownImporter::m_needsInsertList'.
    """
    #  reads the data member bool QTextMarkdownImporter::m_needsInsertList
    return self.uglySide.call(
        'ritual_get_21QTextMarkdownImporter17m_needsInsertList',
    )

  @m_listItem.GET
  def _getM_listItem(self) -> bool:
    """
    Reads Qt's data member 'bool QTextMarkdownImporter::m_listItem'.
    """
    #  reads the data member bool QTextMarkdownImporter::m_listItem
    return self.uglySide.call(
        'ritual_get_21QTextMarkdownImporter10m_listItem',
    )

  @m_codeBlock.GET
  def _getM_codeBlock(self) -> bool:
    """
    Reads Qt's data member 'bool QTextMarkdownImporter::m_codeBlock'.
    """
    #  reads the data member bool QTextMarkdownImporter::m_codeBlock
    return self.uglySide.call(
        'ritual_get_21QTextMarkdownImporter11m_codeBlock',
    )

  @m_imageSpan.GET
  def _getM_imageSpan(self) -> bool:
    """
    Reads Qt's data member 'bool QTextMarkdownImporter::m_imageSpan'.
    """
    #  reads the data member bool QTextMarkdownImporter::m_imageSpan
    return self.uglySide.call(
        'ritual_get_21QTextMarkdownImporter11m_imageSpan',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_cursor.SET
  def _setM_cursor(self, value: QTextCursor) -> None:
    """
    Writes Qt's data member 'QTextCursor QTextMarkdownImporter::m_cursor'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from . import QTextCursor
    if not isinstance(value, QTextCursor):
      raise TypeException('m_cursor', value, QTextCursor)
    #  writes the data member QTextCursor QTextMarkdownImporter::m_cursor
    self.uglySide.call(
        'ritual_set_21QTextMarkdownImporter8m_cursor', self._valueOf(value),
    )

  @m_currentTable.SET
  def _setM_currentTable(self, value: QTextTable) -> None:
    """
    Writes Qt's data member 'QTextTable *
    QTextMarkdownImporter::m_currentTable'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from . import QTextTable
    if not isinstance(value, (QTextTable, NoneType)):
      raise TypeException('m_currentTable', value, QTextTable, NoneType)
    #  writes the data member QTextTable *
    #      QTextMarkdownImporter::m_currentTable
    self.uglySide.call(
        'ritual_set_21QTextMarkdownImporter14m_currentTable',
        self._addressOf(value),
    )

  @m_htmlAccumulator.SET
  def _setM_htmlAccumulator(self, value: str) -> None:
    """
    Writes Qt's data member 'QString
    QTextMarkdownImporter::m_htmlAccumulator'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('m_htmlAccumulator', value, str)
    #  writes the data member QString
    #      QTextMarkdownImporter::m_htmlAccumulator
    self.uglySide.call(
        'ritual_set_21QTextMarkdownImporter17m_htmlAccumulator', value,
    )

  @m_blockCodeLanguage.SET
  def _setM_blockCodeLanguage(self, value: str) -> None:
    """
    Writes Qt's data member 'QString
    QTextMarkdownImporter::m_blockCodeLanguage'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('m_blockCodeLanguage', value, str)
    #  writes the data member QString
    #      QTextMarkdownImporter::m_blockCodeLanguage
    self.uglySide.call(
        'ritual_set_21QTextMarkdownImporter19m_blockCodeLanguage', value,
    )

  @m_nonEmptyTableCells.SET
  def _setM_nonEmptyTableCells(self, value: QList[int]) -> None:
    """
    Writes Qt's data member 'QList<int>
    QTextMarkdownImporter::m_nonEmptyTableCells'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList[int](value)
    if not isinstance(value, QList[int]):
      raise TypeException('m_nonEmptyTableCells', value, QList[int])
    #  writes the data member QList<int>
    #      QTextMarkdownImporter::m_nonEmptyTableCells
    self.uglySide.call(
        'ritual_set_21QTextMarkdownImporter20m_nonEmptyTableCells',
        self._valueOf(value),
    )

  @m_monoFont.SET
  def _setM_monoFont(self, value: QFont) -> None:
    """
    Writes Qt's data member 'QFont QTextMarkdownImporter::m_monoFont'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from . import QFont
    if not isinstance(value, QFont):
      raise TypeException('m_monoFont', value, QFont)
    #  writes the data member QFont QTextMarkdownImporter::m_monoFont
    self.uglySide.call(
        'ritual_set_21QTextMarkdownImporter10m_monoFont',
        self._valueOf(value),
    )

  @m_palette.SET
  def _setM_palette(self, value: QPalette) -> None:
    """
    Writes Qt's data member 'QPalette QTextMarkdownImporter::m_palette'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from . import QPalette
    if not isinstance(value, QPalette):
      raise TypeException('m_palette', value, QPalette)
    #  writes the data member QPalette QTextMarkdownImporter::m_palette
    self.uglySide.call(
        'ritual_set_21QTextMarkdownImporter9m_palette', self._valueOf(value),
    )

  @m_htmlTagDepth.SET
  def _setM_htmlTagDepth(self, value: int) -> None:
    """
    Writes Qt's data member 'int QTextMarkdownImporter::m_htmlTagDepth'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_htmlTagDepth', value, int)
    #  writes the data member int QTextMarkdownImporter::m_htmlTagDepth
    self.uglySide.call(
        'ritual_set_21QTextMarkdownImporter14m_htmlTagDepth', value,
    )

  @m_blockQuoteDepth.SET
  def _setM_blockQuoteDepth(self, value: int) -> None:
    """
    Writes Qt's data member 'int QTextMarkdownImporter::m_blockQuoteDepth'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_blockQuoteDepth', value, int)
    #  writes the data member int QTextMarkdownImporter::m_blockQuoteDepth
    self.uglySide.call(
        'ritual_set_21QTextMarkdownImporter17m_blockQuoteDepth', value,
    )

  @m_tableColumnCount.SET
  def _setM_tableColumnCount(self, value: int) -> None:
    """
    Writes Qt's data member 'int QTextMarkdownImporter::m_tableColumnCount'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_tableColumnCount', value, int)
    #  writes the data member int QTextMarkdownImporter::m_tableColumnCount
    self.uglySide.call(
        'ritual_set_21QTextMarkdownImporter18m_tableColumnCount', value,
    )

  @m_tableRowCount.SET
  def _setM_tableRowCount(self, value: int) -> None:
    """
    Writes Qt's data member 'int QTextMarkdownImporter::m_tableRowCount'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_tableRowCount', value, int)
    #  writes the data member int QTextMarkdownImporter::m_tableRowCount
    self.uglySide.call(
        'ritual_set_21QTextMarkdownImporter15m_tableRowCount', value,
    )

  @m_tableCol.SET
  def _setM_tableCol(self, value: int) -> None:
    """
    Writes Qt's data member 'int QTextMarkdownImporter::m_tableCol'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_tableCol', value, int)
    #  writes the data member int QTextMarkdownImporter::m_tableCol
    self.uglySide.call(
        'ritual_set_21QTextMarkdownImporter10m_tableCol', value,
    )

  @m_paragraphMargin.SET
  def _setM_paragraphMargin(self, value: int) -> None:
    """
    Writes Qt's data member 'int QTextMarkdownImporter::m_paragraphMargin'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_paragraphMargin', value, int)
    #  writes the data member int QTextMarkdownImporter::m_paragraphMargin
    self.uglySide.call(
        'ritual_set_21QTextMarkdownImporter17m_paragraphMargin', value,
    )

  @m_blockType.SET
  def _setM_blockType(self, value: int) -> None:
    """
    Writes Qt's data member 'int QTextMarkdownImporter::m_blockType'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_blockType', value, int)
    #  writes the data member int QTextMarkdownImporter::m_blockType
    self.uglySide.call(
        'ritual_set_21QTextMarkdownImporter11m_blockType', value,
    )

  @m_features.SET
  def _setM_features(self, value: Features) -> None:
    """
    Writes Qt's data member 'QTextMarkdownImporter::Features
    QTextMarkdownImporter::m_features'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, QTextMarkdownImporter.Features):
      raise TypeException(
          'm_features', value, QTextMarkdownImporter.Features)
    #  writes the data member Features QTextMarkdownImporter::m_features
    self.uglySide.call(
        'ritual_set_21QTextMarkdownImporter10m_features', value.value,
    )

  @m_imageFormat.SET
  def _setM_imageFormat(self, value: QTextImageFormat) -> None:
    """
    Writes Qt's data member 'QTextImageFormat
    QTextMarkdownImporter::m_imageFormat'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    from . import QTextImageFormat
    if not isinstance(value, QTextImageFormat):
      raise TypeException('m_imageFormat', value, QTextImageFormat)
    #  writes the data member QTextImageFormat
    #      QTextMarkdownImporter::m_imageFormat
    self.uglySide.call(
        'ritual_set_21QTextMarkdownImporter13m_imageFormat',
        self._valueOf(value),
    )

  @m_listFormat.SET
  def _setM_listFormat(self, value: QTextListFormat) -> None:
    """
    Writes Qt's data member 'QTextListFormat
    QTextMarkdownImporter::m_listFormat'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    from . import QTextListFormat
    if not isinstance(value, QTextListFormat):
      raise TypeException('m_listFormat', value, QTextListFormat)
    #  writes the data member QTextListFormat
    #      QTextMarkdownImporter::m_listFormat
    self.uglySide.call(
        'ritual_set_21QTextMarkdownImporter12m_listFormat',
        self._valueOf(value),
    )

  @m_markerType.SET
  def _setM_markerType(self, value: QTextBlockFormat.MarkerType) -> None:
    """
    Writes Qt's data member 'QTextBlockFormat::MarkerType
    QTextMarkdownImporter::m_markerType'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    if not isinstance(value, QTextBlockFormat.MarkerType):
      raise TypeException('m_markerType', value, QTextBlockFormat.MarkerType)
    #  writes the data member QTextBlockFormat::MarkerType
    #      QTextMarkdownImporter::m_markerType
    self.uglySide.call(
        'ritual_set_21QTextMarkdownImporter12m_markerType', value.value,
    )

  @m_needsInsertBlock.SET
  def _setM_needsInsertBlock(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QTextMarkdownImporter::m_needsInsertBlock'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_needsInsertBlock', value, bool)
    #  writes the data member bool QTextMarkdownImporter::m_needsInsertBlock
    self.uglySide.call(
        'ritual_set_21QTextMarkdownImporter18m_needsInsertBlock', value,
    )

  @m_needsInsertList.SET
  def _setM_needsInsertList(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QTextMarkdownImporter::m_needsInsertList'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_needsInsertList', value, bool)
    #  writes the data member bool QTextMarkdownImporter::m_needsInsertList
    self.uglySide.call(
        'ritual_set_21QTextMarkdownImporter17m_needsInsertList', value,
    )

  @m_listItem.SET
  def _setM_listItem(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QTextMarkdownImporter::m_listItem'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_listItem', value, bool)
    #  writes the data member bool QTextMarkdownImporter::m_listItem
    self.uglySide.call(
        'ritual_set_21QTextMarkdownImporter10m_listItem', value,
    )

  @m_codeBlock.SET
  def _setM_codeBlock(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QTextMarkdownImporter::m_codeBlock'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_codeBlock', value, bool)
    #  writes the data member bool QTextMarkdownImporter::m_codeBlock
    self.uglySide.call(
        'ritual_set_21QTextMarkdownImporter11m_codeBlock', value,
    )

  @m_imageSpan.SET
  def _setM_imageSpan(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QTextMarkdownImporter::m_imageSpan'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_imageSpan', value, bool)
    #  writes the data member bool QTextMarkdownImporter::m_imageSpan
    self.uglySide.call(
        'ritual_set_21QTextMarkdownImporter11m_imageSpan', value,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QTextMarkdownImporter:
    """
    Gives a new QTextMarkdownImporter made by Qt's copy constructor: a C++
    QTextMarkdownImporter of its own, which Python owns, holding what this
    one holds.
    """
    return QTextMarkdownImporter(self)

  def __deepcopy__(self, memo: dict) -> QTextMarkdownImporter:
    """As '__copy__': C++ copies a QTextMarkdownImporter whole."""
    return QTextMarkdownImporter(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(QTextDocument, Features)
  @overload(NoneType, Features)
  def __init__(
      self,
      doc: Optional[QTextDocument],
      features: Features,
  ) -> None:
    """
    Notes what was given, for Qt's
    'QTextMarkdownImporter::QTextMarkdownImporter(QTextDocument *doc,
    Features features)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qtextmarkdownimporter.html#QTextMarkdownImporter

    Parameters
    ----------

    doc : Optional[QTextDocument]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    features : Features
      Passed on as its number.
    """
    #  QTextMarkdownImporter::QTextMarkdownImporter(QTextDocument *doc,
    #      Features features)
    self._noteCreation(QTextMarkdownImporter, lambda: Rituals.callFrom(
        'QtGui',
        'ritual_ZN21QTextMarkdownImporterC1EP13QTextDocument6QFlagsINS_7Fea'
        'tureEE',
        self._addressOf(doc), features.value,
    ))

  @overload(QTextDocument, QTextDocument.MarkdownFeatures)
  @overload(NoneType, QTextDocument.MarkdownFeatures)
  def __init__(
      self,
      doc: Optional[QTextDocument],
      features: QTextDocument.MarkdownFeatures,
  ) -> None:
    """
    Notes what was given, for Qt's
    'QTextMarkdownImporter::QTextMarkdownImporter(QTextDocument *doc,
    QTextDocument::MarkdownFeatures features)', which is called at the first
    use.

    Qt's own words:
    https://doc.qt.io/qt-6/qtextmarkdownimporter.html#QTextMarkdownImporter

    Parameters
    ----------

    doc : Optional[QTextDocument]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    features : QTextDocument.MarkdownFeatures
      Passed on as its number.
    """
    #  QTextMarkdownImporter::QTextMarkdownImporter(QTextDocument *doc,
    #      QTextDocument::MarkdownFeatures features)
    self._noteCreation(QTextMarkdownImporter, lambda: Rituals.callFrom(
        'QtGui',
        'ritual_ZN21QTextMarkdownImporterC1EP13QTextDocument6QFlagsINS0_15M'
        'arkdownFeatureEE',
        self._addressOf(doc), features.value,
    ))

  @overload(THIS)
  def __init__(self, other: QTextMarkdownImporter) -> None:
    """
    Notes what was given, for Qt's
    'QTextMarkdownImporter::QTextMarkdownImporter(const QTextMarkdownImporter
    &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qtextmarkdownimporter.html#QTextMarkdownImporter

    Parameters
    ----------

    other : QTextMarkdownImporter
      Passed on as a value: Qt reads the C++ QTextMarkdownImporter, which
      stays Python's own.
    """
    #  QTextMarkdownImporter::QTextMarkdownImporter(const
    #      QTextMarkdownImporter &other)
    self._noteCreation(QTextMarkdownImporter, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN21QTextMarkdownImporterC1ERKS_',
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

  @overload(str)
  def import_(self, markdown: str) -> None:
    """
    Calls Qt's 'void QTextMarkdownImporter::import(const QString &markdown)'.

    Qt's own words: https://doc.qt.io/qt-6/qtextmarkdownimporter.html#import

    Parameters
    ----------

    markdown : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void QTextMarkdownImporter::import(const QString &markdown)
    self.uglySide.call(
        'ritual_ZN21QTextMarkdownImporter6importERK7QString', markdown,
    )

  @overload(int, object)
  def cbEnterBlock(self, blockType: int, detail: object) -> int:
    """
    Calls Qt's 'int QTextMarkdownImporter::cbEnterBlock(int blockType, void
    *detail)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtextmarkdownimporter.html#cbEnterBlock

    Parameters
    ----------

    blockType : int
      Passed on as it is.

    detail : object
      Memory Qt writes: a writable object with the buffer protocol, as a
      bytearray, a writable memoryview or an array.array, as large as Qt
      needs: Python cannot know how much Qt writes there. Qt is handed where
      it begins. An int is taken as an address and passed on as it is, and
      None as no address.
    """
    #  int QTextMarkdownImporter::cbEnterBlock(int blockType, void *detail)
    detail = self._memoryOf(detail, None, True)
    return self.uglySide.call(
        'ritual_ZN21QTextMarkdownImporter12cbEnterBlockEiPv',
        blockType, detail[0],
    )

  @overload(int, object)
  def cbLeaveBlock(self, blockType: int, detail: object) -> int:
    """
    Calls Qt's 'int QTextMarkdownImporter::cbLeaveBlock(int blockType, void
    *detail)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtextmarkdownimporter.html#cbLeaveBlock

    Parameters
    ----------

    blockType : int
      Passed on as it is.

    detail : object
      Memory Qt writes: a writable object with the buffer protocol, as a
      bytearray, a writable memoryview or an array.array, as large as Qt
      needs: Python cannot know how much Qt writes there. Qt is handed where
      it begins. An int is taken as an address and passed on as it is, and
      None as no address.
    """
    #  int QTextMarkdownImporter::cbLeaveBlock(int blockType, void *detail)
    detail = self._memoryOf(detail, None, True)
    return self.uglySide.call(
        'ritual_ZN21QTextMarkdownImporter12cbLeaveBlockEiPv',
        blockType, detail[0],
    )

  @overload(int, object)
  def cbEnterSpan(self, spanType: int, detail: object) -> int:
    """
    Calls Qt's 'int QTextMarkdownImporter::cbEnterSpan(int spanType, void
    *detail)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtextmarkdownimporter.html#cbEnterSpan

    Parameters
    ----------

    spanType : int
      Passed on as it is.

    detail : object
      Memory Qt writes: a writable object with the buffer protocol, as a
      bytearray, a writable memoryview or an array.array, as large as Qt
      needs: Python cannot know how much Qt writes there. Qt is handed where
      it begins. An int is taken as an address and passed on as it is, and
      None as no address.
    """
    #  int QTextMarkdownImporter::cbEnterSpan(int spanType, void *detail)
    detail = self._memoryOf(detail, None, True)
    return self.uglySide.call(
        'ritual_ZN21QTextMarkdownImporter11cbEnterSpanEiPv',
        spanType, detail[0],
    )

  @overload(int, object)
  def cbLeaveSpan(self, spanType: int, detail: object) -> int:
    """
    Calls Qt's 'int QTextMarkdownImporter::cbLeaveSpan(int spanType, void
    *detail)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtextmarkdownimporter.html#cbLeaveSpan

    Parameters
    ----------

    spanType : int
      Passed on as it is.

    detail : object
      Memory Qt writes: a writable object with the buffer protocol, as a
      bytearray, a writable memoryview or an array.array, as large as Qt
      needs: Python cannot know how much Qt writes there. Qt is handed where
      it begins. An int is taken as an address and passed on as it is, and
      None as no address.
    """
    #  int QTextMarkdownImporter::cbLeaveSpan(int spanType, void *detail)
    detail = self._memoryOf(detail, None, True)
    return self.uglySide.call(
        'ritual_ZN21QTextMarkdownImporter11cbLeaveSpanEiPv',
        spanType, detail[0],
    )

  @overload(int, bytes)
  def cbText(self, textType: int, text: bytes) -> int:
    """
    Calls Qt's 'int QTextMarkdownImporter::cbText(int textType, const char
    *text, unsigned int size)'.

    Qt's own words: https://doc.qt.io/qt-6/qtextmarkdownimporter.html#cbText

    Parameters
    ----------

    textType : int
      Passed on as it is.

    text : bytes
      Passed on as Qt takes them: where the bytes begin, and how many there
      are.
    """
    #  int QTextMarkdownImporter::cbText(int textType, const char *text,
    #      unsigned int size)
    return self.uglySide.call(
        'ritual_ZN21QTextMarkdownImporter6cbTextEiPKcj',
        textType, text, len(text),
    )

  def insertBlock(self) -> None:
    """
    Calls Qt's 'void QTextMarkdownImporter::insertBlock()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtextmarkdownimporter.html#insertBlock
    """
    #  void QTextMarkdownImporter::insertBlock()
    self.uglySide.call('ritual_ZN21QTextMarkdownImporter11insertBlockEv')
