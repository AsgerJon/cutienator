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

from ..cute import CuteNum, WAIT
from ..occult import Rituals
from ..QtCore import QStringList
from . import QTextHtmlParser, QTextHtmlParserNode

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from . import QTextBlockFormat, QTextCharFormat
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
  can call so far, 4 names in all: 'import_', 'closeTag', 'appendBlock',
  'appendNodeText'. It can be made from Python, in 1 way; see '__init__'. The
  data members of Qt's QTextHtmlImporter that Python can read are attributes,
  12 in all: 'indent', 'headingLevel', 'namedAnchors', 'doc', 'cursor',
  'wsm', 'importMode', 'hasBlock', 'forceBlockMerging', 'blockTagClosed',
  'currentNodeIdx', 'currentNode'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'Table QTextHtmlImporter::scanTable(int tableNodeIdx)': gives a type
    Python has no way to take yet.
  - Qt's 'ProcessNodeResult QTextHtmlImporter::processBlockNode()': gives the
    enum 'QTextHtmlImporter::ProcessNodeResult', whose class cannot be named
    here.
  - Qt's 'ProcessNodeResult QTextHtmlImporter::processSpecialNodes()': gives
    the enum 'QTextHtmlImporter::ProcessNodeResult', whose class cannot be
    named here.
  - Qt's 'QTextHtmlImporter::~QTextHtmlImporter()': the destructor: Python
    removes its C++ QTextHtmlImporter by it, and has no other use for it.
  - Qt's 'reads the data member WhiteSpace
    QTextHtmlImporter::compressNextWhitespace': gives the enum
    'QTextHtmlImporter::WhiteSpace', whose class cannot be named here.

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
  - Each name of Qt's QTextHtmlImporter that has no cute function yet,
    'processBlockNode', 'processSpecialNodes', 'scanTable', holds a function
    that raises 'NotImplementedError', and its docstring says why.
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
  indent = Field()
  headingLevel = Field()
  namedAnchors = Field()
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
    self._noteCreation(QTextHtmlImporter, lambda: Rituals.call(
        'ritual_ZN17QTextHtmlImporterC1ERKS_', self._valueOf(other),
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

  @staticmethod
  def processBlockNode(*__, **_) -> Never:
    """
    Qt's 'ProcessNodeResult QTextHtmlImporter::processBlockNode()': gives the
    enum 'QTextHtmlImporter::ProcessNodeResult', whose class cannot be named
    here.
    """
    raise NotImplementedError(
        "'QTextHtmlImporter.processBlockNode' has no cute function yet. "
        "Qt's 'ProcessNodeResult QTextHtmlImporter::processBlockNode()': "
        "gives the enum 'QTextHtmlImporter::ProcessNodeResult', whose class "
        "cannot be named here.")

  @staticmethod
  def processSpecialNodes(*__, **_) -> Never:
    """
    Qt's 'ProcessNodeResult QTextHtmlImporter::processSpecialNodes()': gives
    the enum 'QTextHtmlImporter::ProcessNodeResult', whose class cannot be
    named here.
    """
    raise NotImplementedError(
        "'QTextHtmlImporter.processSpecialNodes' has no cute function yet. "
        "Qt's 'ProcessNodeResult QTextHtmlImporter::processSpecialNodes()': "
        "gives the enum 'QTextHtmlImporter::ProcessNodeResult', whose class "
        "cannot be named here.")

  @staticmethod
  def scanTable(*__, **_) -> Never:
    """
    Qt's 'Table QTextHtmlImporter::scanTable(int tableNodeIdx)': gives a type
    Python has no way to take yet.
    """
    raise NotImplementedError(
        "'QTextHtmlImporter.scanTable' has no cute function yet. Qt's "
        "'Table QTextHtmlImporter::scanTable(int tableNodeIdx)': gives a "
        "type Python has no way to take yet.")
