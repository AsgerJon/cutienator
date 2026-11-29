"""
QXmlSimpleReaderPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCore5Compat/6.12.0/QtCore5Compat/private/qxml_p.h, Qt 6.12.0. Changes
#  made here are lost.
#
#  Qt means QXmlSimpleReaderPrivate to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from ..QtCore import QString
  from . import QXmlInputSource, QXmlSimpleReader
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QString = WAIT['QString']
  QXmlInputSource = WAIT['QXmlInputSource']
  QXmlSimpleReader = WAIT['QXmlSimpleReader']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QXmlSimpleReaderPrivate(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QXmlSimpleReaderPrivate: a plain Python object
  standing in front of one C++ QXmlSimpleReaderPrivate.

  What exists
  -----------

  Every function of Qt's QXmlSimpleReaderPrivate that has a ritual and that
  Python can call so far, 21 names in all: 'initIncrementalParsing',
  'string', 'stringClear', 'stringAddC', 'nameClear', 'nameAddC', 'refClear',
  'refAddC', 'next', 'atEnd', 'init', 'initData', 'entityExist',
  'processElementEmptyTag', 'processElementAttribute', 'processReference',
  'insertXmlRef', 'reportEndEntities', 'reportParseError',
  'isExpandedEntityValueTooLarge', 'q_func'. It can be made from Python, in 1
  way; see '__init__'. The data members of Qt's QXmlSimpleReaderPrivate that
  Python can read are attributes, 47 in all: 'doctype', 'xmlVersion',
  'encoding', 'publicId', 'systemId', 'thisPublicId', 'thisSystemId',
  'attDeclEName', 'attDeclAName', 'useNamespaces', 'useNamespacePrefixes',
  'reportWhitespaceCharData', 'reportEntities', 'attList',
  'contentCharDataRead', 'skipped_entity_in_content', 'error',
  'parsePI_xmldecl', 'parseName_useRef', 'parseReference_charDataRead',
  'parseExternalID_allowPublicID', 'parseString_s', 'xmldecl_possible',
  'doctype_read', 'startDTDwasReported', 'Done', 'contentHnd', 'errorHnd',
  'dtdHnd', 'entityRes', 'lexicalHnd', 'declHnd', 'inputSource', 'c',
  'lineNr', 'columnNr', 'nameValue', 'nameArrayPos', 'nameValueLen',
  'refValue', 'refArrayPos', 'refValueLen', 'stringValue', 'stringArrayPos',
  'stringValueLen', 'emptyStr', 'q_ptr'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QXmlSimpleReaderPrivate::~QXmlSimpleReaderPrivate()': the
    destructor: Python never removes a C++ QXmlSimpleReaderPrivate.
  - Qt's 'const QXmlSimpleReader *QXmlSimpleReaderPrivate::q_func() const':
    takes in Python what 'QXmlSimpleReader
    *QXmlSimpleReaderPrivate::q_func()' takes.
  - Qt's 'reads the data member Standalone
    QXmlSimpleReaderPrivate::standalone': gives the enum
    'QXmlSimpleReaderPrivate::Standalone', whose class cannot be named here.
  - Qt's 'reads the data member EntityRecognitionContext
    QXmlSimpleReaderPrivate::parseReference_context': gives the enum
    'QXmlSimpleReaderPrivate::EntityRecognitionContext', whose class cannot
    be named here.
  - Qt's 'reads the data member EntityRecognitionContext
    QXmlSimpleReaderPrivate::parsePEReference_context': gives the enum
    'QXmlSimpleReaderPrivate::EntityRecognitionContext', whose class cannot
    be named here.
  - Qt's 'reads the data member QStack<ParseState> *
    QXmlSimpleReaderPrivate::parseStack': gives
    'QStack<QXmlSimpleReaderPrivate::ParseState>', which has no cute class
    yet.

  What has no ritual
  ------------------

  41 of the 65 functions Qt declares: 29 Qt's library has no name for it, and
  its code in Qt's source does not compile apart from its file; 8 leans on
  'QXmlSimpleReaderPrivate; 4 takes or gives a type that cannot be passed
  yet.

  What to expect
  --------------

  - The C++ QXmlSimpleReaderPrivate is created at the first use, not by
    'QXmlSimpleReaderPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QXmlSimpleReaderPrivate.
  - Each name of Qt's QXmlSimpleReaderPrivate that has no cute function yet,
    'eat_ws', 'name', 'next_eat_ws', 'parseAttType', 'parseAttValue',
    'parseAttlistDecl', 'parseAttribute', 'parseBeginOrContinue',
    'parseChoiceSeq', 'parseChoiceSeqFrame', 'parseComment', 'parseContent',
    'parseContentFrame', 'parseDoctype', 'parseElement', 'parseElementDecl',
    'parseElementFrame', 'parseEntityDecl', 'parseEntityValue',
    'parseExternalID', 'parseFailed', 'parseMarkupdecl', 'parseMisc',
    'parseName', 'parseNestedFrames', 'parseNmtoken', 'parseNotationDecl',
    'parsePEReference', 'parsePI', 'parseProlog', 'parseReference',
    'parseString', 'processElementETagBegin2', 'pushParseState', 'ref',
    'resumeSuspendedCall', 'tryUnwindParseStack', 'unexpectedEof', holds a
    function that raises 'NotImplementedError', and its docstring says why.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QXmlSimpleReaderPrivate'

  #  What C++ makes a QXmlSimpleReaderPrivate of, unasked, where a
  #  QXmlSimpleReaderPrivate is taken: the one argument of each constructor
  #  Qt does not declare 'explicit'. A call given one of these where a
  #  QXmlSimpleReaderPrivate is taken makes one of it; see 'CuteSpace'.
  __implicit_from__ = ('QXmlSimpleReader',)

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QXmlSimpleReaderPrivate, each read and written
  #  by rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  doctype = Field()
  xmlVersion = Field()
  encoding = Field()
  publicId = Field()
  systemId = Field()
  thisPublicId = Field()
  thisSystemId = Field()
  attDeclEName = Field()
  attDeclAName = Field()
  useNamespaces = Field()
  useNamespacePrefixes = Field()
  reportWhitespaceCharData = Field()
  reportEntities = Field()
  attList = Field()
  contentCharDataRead = Field()
  skipped_entity_in_content = Field()
  error = Field()
  parsePI_xmldecl = Field()
  parseName_useRef = Field()
  parseReference_charDataRead = Field()
  parseExternalID_allowPublicID = Field()
  parseString_s = Field()
  xmldecl_possible = Field()
  doctype_read = Field()
  startDTDwasReported = Field()
  Done = Field()
  contentHnd = Field()
  errorHnd = Field()
  dtdHnd = Field()
  entityRes = Field()
  lexicalHnd = Field()
  declHnd = Field()
  inputSource = Field()
  c = Field()
  lineNr = Field()
  columnNr = Field()
  nameValue = Field()
  nameArrayPos = Field()
  nameValueLen = Field()
  refValue = Field()
  refArrayPos = Field()
  refValueLen = Field()
  stringValue = Field()
  stringArrayPos = Field()
  stringValueLen = Field()
  emptyStr = Field()
  q_ptr = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @doctype.GET
  def _getDoctype(self) -> str:
    """
    Reads Qt's data member 'QString QXmlSimpleReaderPrivate::doctype'.
    """
    #  reads the data member QString QXmlSimpleReaderPrivate::doctype
    return self.uglySide.call('ritual_get_23QXmlSimpleReaderPrivate7doctype')

  @xmlVersion.GET
  def _getXmlVersion(self) -> str:
    """
    Reads Qt's data member 'QString QXmlSimpleReaderPrivate::xmlVersion'.
    """
    #  reads the data member QString QXmlSimpleReaderPrivate::xmlVersion
    return self.uglySide.call(
        'ritual_get_23QXmlSimpleReaderPrivate10xmlVersion',
    )

  @encoding.GET
  def _getEncoding(self) -> str:
    """
    Reads Qt's data member 'QString QXmlSimpleReaderPrivate::encoding'.
    """
    #  reads the data member QString QXmlSimpleReaderPrivate::encoding
    return self.uglySide.call(
        'ritual_get_23QXmlSimpleReaderPrivate8encoding',
    )

  @publicId.GET
  def _getPublicId(self) -> str:
    """
    Reads Qt's data member 'QString QXmlSimpleReaderPrivate::publicId'.
    """
    #  reads the data member QString QXmlSimpleReaderPrivate::publicId
    return self.uglySide.call(
        'ritual_get_23QXmlSimpleReaderPrivate8publicId',
    )

  @systemId.GET
  def _getSystemId(self) -> str:
    """
    Reads Qt's data member 'QString QXmlSimpleReaderPrivate::systemId'.
    """
    #  reads the data member QString QXmlSimpleReaderPrivate::systemId
    return self.uglySide.call(
        'ritual_get_23QXmlSimpleReaderPrivate8systemId',
    )

  @thisPublicId.GET
  def _getThisPublicId(self) -> str:
    """
    Reads Qt's data member 'QString QXmlSimpleReaderPrivate::thisPublicId'.
    """
    #  reads the data member QString QXmlSimpleReaderPrivate::thisPublicId
    return self.uglySide.call(
        'ritual_get_23QXmlSimpleReaderPrivate12thisPublicId',
    )

  @thisSystemId.GET
  def _getThisSystemId(self) -> str:
    """
    Reads Qt's data member 'QString QXmlSimpleReaderPrivate::thisSystemId'.
    """
    #  reads the data member QString QXmlSimpleReaderPrivate::thisSystemId
    return self.uglySide.call(
        'ritual_get_23QXmlSimpleReaderPrivate12thisSystemId',
    )

  @attDeclEName.GET
  def _getAttDeclEName(self) -> str:
    """
    Reads Qt's data member 'QString QXmlSimpleReaderPrivate::attDeclEName'.
    """
    #  reads the data member QString QXmlSimpleReaderPrivate::attDeclEName
    return self.uglySide.call(
        'ritual_get_23QXmlSimpleReaderPrivate12attDeclEName',
    )

  @attDeclAName.GET
  def _getAttDeclAName(self) -> str:
    """
    Reads Qt's data member 'QString QXmlSimpleReaderPrivate::attDeclAName'.
    """
    #  reads the data member QString QXmlSimpleReaderPrivate::attDeclAName
    return self.uglySide.call(
        'ritual_get_23QXmlSimpleReaderPrivate12attDeclAName',
    )

  @useNamespaces.GET
  def _getUseNamespaces(self) -> bool:
    """
    Reads Qt's data member 'bool QXmlSimpleReaderPrivate::useNamespaces'.
    """
    #  reads the data member bool QXmlSimpleReaderPrivate::useNamespaces
    return self.uglySide.call(
        'ritual_get_23QXmlSimpleReaderPrivate13useNamespaces',
    )

  @useNamespacePrefixes.GET
  def _getUseNamespacePrefixes(self) -> bool:
    """
    Reads Qt's data member 'bool
    QXmlSimpleReaderPrivate::useNamespacePrefixes'.
    """
    #  reads the data member bool
    #      QXmlSimpleReaderPrivate::useNamespacePrefixes
    return self.uglySide.call(
        'ritual_get_23QXmlSimpleReaderPrivate20useNamespacePrefixes',
    )

  @reportWhitespaceCharData.GET
  def _getReportWhitespaceCharData(self) -> bool:
    """
    Reads Qt's data member 'bool
    QXmlSimpleReaderPrivate::reportWhitespaceCharData'.
    """
    #  reads the data member bool
    #      QXmlSimpleReaderPrivate::reportWhitespaceCharData
    return self.uglySide.call(
        'ritual_get_23QXmlSimpleReaderPrivate24reportWhitespaceCharData',
    )

  @reportEntities.GET
  def _getReportEntities(self) -> bool:
    """
    Reads Qt's data member 'bool QXmlSimpleReaderPrivate::reportEntities'.
    """
    #  reads the data member bool QXmlSimpleReaderPrivate::reportEntities
    return self.uglySide.call(
        'ritual_get_23QXmlSimpleReaderPrivate14reportEntities',
    )

  @attList.GET
  def _getAttList(self) -> QXmlAttributes:
    """
    Reads Qt's data member 'QXmlAttributes QXmlSimpleReaderPrivate::attList'
    in place: what it gives stands for the member itself, and a change made
    through it changes this QXmlSimpleReaderPrivate. It keeps this object
    alive while it is held.
    """
    #  reads the data member QXmlAttributes QXmlSimpleReaderPrivate::attList
    address = self.uglySide.call(
        'ritual_get_23QXmlSimpleReaderPrivate7attList',
    )
    from . import QXmlAttributes
    return QXmlAttributes._cuteInside(address, self)

  @contentCharDataRead.GET
  def _getContentCharDataRead(self) -> bool:
    """
    Reads Qt's data member 'bool
    QXmlSimpleReaderPrivate::contentCharDataRead'.
    """
    #  reads the data member bool
    #      QXmlSimpleReaderPrivate::contentCharDataRead
    return self.uglySide.call(
        'ritual_get_23QXmlSimpleReaderPrivate19contentCharDataRead',
    )

  @skipped_entity_in_content.GET
  def _getSkipped_entity_in_content(self) -> bool:
    """
    Reads Qt's data member 'bool
    QXmlSimpleReaderPrivate::skipped_entity_in_content'.
    """
    #  reads the data member bool
    #      QXmlSimpleReaderPrivate::skipped_entity_in_content
    return self.uglySide.call(
        'ritual_get_23QXmlSimpleReaderPrivate25skipped_entity_in_content',
    )

  @error.GET
  def _getError(self) -> str:
    """
    Reads Qt's data member 'QString QXmlSimpleReaderPrivate::error'.
    """
    #  reads the data member QString QXmlSimpleReaderPrivate::error
    return self.uglySide.call('ritual_get_23QXmlSimpleReaderPrivate5error')

  @parsePI_xmldecl.GET
  def _getParsePI_xmldecl(self) -> bool:
    """
    Reads Qt's data member 'bool QXmlSimpleReaderPrivate::parsePI_xmldecl'.
    """
    #  reads the data member bool QXmlSimpleReaderPrivate::parsePI_xmldecl
    return self.uglySide.call(
        'ritual_get_23QXmlSimpleReaderPrivate15parsePI_xmldecl',
    )

  @parseName_useRef.GET
  def _getParseName_useRef(self) -> bool:
    """
    Reads Qt's data member 'bool QXmlSimpleReaderPrivate::parseName_useRef'.
    """
    #  reads the data member bool QXmlSimpleReaderPrivate::parseName_useRef
    return self.uglySide.call(
        'ritual_get_23QXmlSimpleReaderPrivate16parseName_useRef',
    )

  @parseReference_charDataRead.GET
  def _getParseReference_charDataRead(self) -> bool:
    """
    Reads Qt's data member 'bool
    QXmlSimpleReaderPrivate::parseReference_charDataRead'.
    """
    #  reads the data member bool
    #      QXmlSimpleReaderPrivate::parseReference_charDataRead
    return self.uglySide.call(
        'ritual_get_23QXmlSimpleReaderPrivate27parseReference_charDataRead',
    )

  @parseExternalID_allowPublicID.GET
  def _getParseExternalID_allowPublicID(self) -> bool:
    """
    Reads Qt's data member 'bool
    QXmlSimpleReaderPrivate::parseExternalID_allowPublicID'.
    """
    #  reads the data member bool
    #      QXmlSimpleReaderPrivate::parseExternalID_allowPublicID
    return self.uglySide.call(
        'ritual_get_23QXmlSimpleReaderPrivate29parseExternalID_allowPublicI'
        'D',
    )

  @parseString_s.GET
  def _getParseString_s(self) -> str:
    """
    Reads Qt's data member 'QString QXmlSimpleReaderPrivate::parseString_s'.
    """
    #  reads the data member QString QXmlSimpleReaderPrivate::parseString_s
    return self.uglySide.call(
        'ritual_get_23QXmlSimpleReaderPrivate13parseString_s',
    )

  @xmldecl_possible.GET
  def _getXmldecl_possible(self) -> bool:
    """
    Reads Qt's data member 'bool QXmlSimpleReaderPrivate::xmldecl_possible'.
    """
    #  reads the data member bool QXmlSimpleReaderPrivate::xmldecl_possible
    return self.uglySide.call(
        'ritual_get_23QXmlSimpleReaderPrivate16xmldecl_possible',
    )

  @doctype_read.GET
  def _getDoctype_read(self) -> bool:
    """
    Reads Qt's data member 'bool QXmlSimpleReaderPrivate::doctype_read'.
    """
    #  reads the data member bool QXmlSimpleReaderPrivate::doctype_read
    return self.uglySide.call(
        'ritual_get_23QXmlSimpleReaderPrivate12doctype_read',
    )

  @startDTDwasReported.GET
  def _getStartDTDwasReported(self) -> bool:
    """
    Reads Qt's data member 'bool
    QXmlSimpleReaderPrivate::startDTDwasReported'.
    """
    #  reads the data member bool
    #      QXmlSimpleReaderPrivate::startDTDwasReported
    return self.uglySide.call(
        'ritual_get_23QXmlSimpleReaderPrivate19startDTDwasReported',
    )

  @Done.GET
  def _getDone(self) -> int:
    """
    Reads Qt's data member 'signed char QXmlSimpleReaderPrivate::Done'.
    """
    #  reads the data member signed char QXmlSimpleReaderPrivate::Done
    return self.uglySide.call('ritual_get_23QXmlSimpleReaderPrivate4Done')

  @contentHnd.GET
  def _getContentHnd(self) -> Optional[QXmlContentHandler]:
    """
    Reads Qt's data member 'QXmlContentHandler *
    QXmlSimpleReaderPrivate::contentHnd'.
    """
    #  reads the data member QXmlContentHandler *
    #      QXmlSimpleReaderPrivate::contentHnd
    address = self.uglySide.call(
        'ritual_get_23QXmlSimpleReaderPrivate10contentHnd',
    )
    from . import QXmlContentHandler
    return QXmlContentHandler._cuteAt(address)

  @errorHnd.GET
  def _getErrorHnd(self) -> Optional[QXmlErrorHandler]:
    """
    Reads Qt's data member 'QXmlErrorHandler *
    QXmlSimpleReaderPrivate::errorHnd'.
    """
    #  reads the data member QXmlErrorHandler *
    #      QXmlSimpleReaderPrivate::errorHnd
    address = self.uglySide.call(
        'ritual_get_23QXmlSimpleReaderPrivate8errorHnd',
    )
    from . import QXmlErrorHandler
    return QXmlErrorHandler._cuteAt(address)

  @dtdHnd.GET
  def _getDtdHnd(self) -> Optional[QXmlDTDHandler]:
    """
    Reads Qt's data member 'QXmlDTDHandler *
    QXmlSimpleReaderPrivate::dtdHnd'.
    """
    #  reads the data member QXmlDTDHandler * QXmlSimpleReaderPrivate::dtdHnd
    address = self.uglySide.call(
        'ritual_get_23QXmlSimpleReaderPrivate6dtdHnd',
    )
    from . import QXmlDTDHandler
    return QXmlDTDHandler._cuteAt(address)

  @entityRes.GET
  def _getEntityRes(self) -> Optional[QXmlEntityResolver]:
    """
    Reads Qt's data member 'QXmlEntityResolver *
    QXmlSimpleReaderPrivate::entityRes'.
    """
    #  reads the data member QXmlEntityResolver *
    #      QXmlSimpleReaderPrivate::entityRes
    address = self.uglySide.call(
        'ritual_get_23QXmlSimpleReaderPrivate9entityRes',
    )
    from . import QXmlEntityResolver
    return QXmlEntityResolver._cuteAt(address)

  @lexicalHnd.GET
  def _getLexicalHnd(self) -> Optional[QXmlLexicalHandler]:
    """
    Reads Qt's data member 'QXmlLexicalHandler *
    QXmlSimpleReaderPrivate::lexicalHnd'.
    """
    #  reads the data member QXmlLexicalHandler *
    #      QXmlSimpleReaderPrivate::lexicalHnd
    address = self.uglySide.call(
        'ritual_get_23QXmlSimpleReaderPrivate10lexicalHnd',
    )
    from . import QXmlLexicalHandler
    return QXmlLexicalHandler._cuteAt(address)

  @declHnd.GET
  def _getDeclHnd(self) -> Optional[QXmlDeclHandler]:
    """
    Reads Qt's data member 'QXmlDeclHandler *
    QXmlSimpleReaderPrivate::declHnd'.
    """
    #  reads the data member QXmlDeclHandler *
    #      QXmlSimpleReaderPrivate::declHnd
    address = self.uglySide.call(
        'ritual_get_23QXmlSimpleReaderPrivate7declHnd',
    )
    from . import QXmlDeclHandler
    return QXmlDeclHandler._cuteAt(address)

  @inputSource.GET
  def _getInputSource(self) -> Optional[QXmlInputSource]:
    """
    Reads Qt's data member 'QXmlInputSource *
    QXmlSimpleReaderPrivate::inputSource'.
    """
    #  reads the data member QXmlInputSource *
    #      QXmlSimpleReaderPrivate::inputSource
    address = self.uglySide.call(
        'ritual_get_23QXmlSimpleReaderPrivate11inputSource',
    )
    from . import QXmlInputSource
    return QXmlInputSource._cuteAt(address)

  @c.GET
  def _getC(self) -> QChar:
    """
    Reads Qt's data member 'QChar QXmlSimpleReaderPrivate::c' in place: what
    it gives stands for the member itself, and a change made through it
    changes this QXmlSimpleReaderPrivate. It keeps this object alive while it
    is held.
    """
    #  reads the data member QChar QXmlSimpleReaderPrivate::c
    address = self.uglySide.call('ritual_get_23QXmlSimpleReaderPrivate1c')
    from ..QtCore import QChar
    return QChar._cuteInside(address, self)

  @lineNr.GET
  def _getLineNr(self) -> int:
    """
    Reads Qt's data member 'int QXmlSimpleReaderPrivate::lineNr'.
    """
    #  reads the data member int QXmlSimpleReaderPrivate::lineNr
    return self.uglySide.call('ritual_get_23QXmlSimpleReaderPrivate6lineNr')

  @columnNr.GET
  def _getColumnNr(self) -> int:
    """
    Reads Qt's data member 'int QXmlSimpleReaderPrivate::columnNr'.
    """
    #  reads the data member int QXmlSimpleReaderPrivate::columnNr
    return self.uglySide.call(
        'ritual_get_23QXmlSimpleReaderPrivate8columnNr',
    )

  @nameValue.GET
  def _getNameValue(self) -> str:
    """
    Reads Qt's data member 'QString QXmlSimpleReaderPrivate::nameValue'.
    """
    #  reads the data member QString QXmlSimpleReaderPrivate::nameValue
    return self.uglySide.call(
        'ritual_get_23QXmlSimpleReaderPrivate9nameValue',
    )

  @nameArrayPos.GET
  def _getNameArrayPos(self) -> int:
    """
    Reads Qt's data member 'int QXmlSimpleReaderPrivate::nameArrayPos'.
    """
    #  reads the data member int QXmlSimpleReaderPrivate::nameArrayPos
    return self.uglySide.call(
        'ritual_get_23QXmlSimpleReaderPrivate12nameArrayPos',
    )

  @nameValueLen.GET
  def _getNameValueLen(self) -> int:
    """
    Reads Qt's data member 'int QXmlSimpleReaderPrivate::nameValueLen'.
    """
    #  reads the data member int QXmlSimpleReaderPrivate::nameValueLen
    return self.uglySide.call(
        'ritual_get_23QXmlSimpleReaderPrivate12nameValueLen',
    )

  @refValue.GET
  def _getRefValue(self) -> str:
    """
    Reads Qt's data member 'QString QXmlSimpleReaderPrivate::refValue'.
    """
    #  reads the data member QString QXmlSimpleReaderPrivate::refValue
    return self.uglySide.call(
        'ritual_get_23QXmlSimpleReaderPrivate8refValue',
    )

  @refArrayPos.GET
  def _getRefArrayPos(self) -> int:
    """
    Reads Qt's data member 'int QXmlSimpleReaderPrivate::refArrayPos'.
    """
    #  reads the data member int QXmlSimpleReaderPrivate::refArrayPos
    return self.uglySide.call(
        'ritual_get_23QXmlSimpleReaderPrivate11refArrayPos',
    )

  @refValueLen.GET
  def _getRefValueLen(self) -> int:
    """
    Reads Qt's data member 'int QXmlSimpleReaderPrivate::refValueLen'.
    """
    #  reads the data member int QXmlSimpleReaderPrivate::refValueLen
    return self.uglySide.call(
        'ritual_get_23QXmlSimpleReaderPrivate11refValueLen',
    )

  @stringValue.GET
  def _getStringValue(self) -> str:
    """
    Reads Qt's data member 'QString QXmlSimpleReaderPrivate::stringValue'.
    """
    #  reads the data member QString QXmlSimpleReaderPrivate::stringValue
    return self.uglySide.call(
        'ritual_get_23QXmlSimpleReaderPrivate11stringValue',
    )

  @stringArrayPos.GET
  def _getStringArrayPos(self) -> int:
    """
    Reads Qt's data member 'int QXmlSimpleReaderPrivate::stringArrayPos'.
    """
    #  reads the data member int QXmlSimpleReaderPrivate::stringArrayPos
    return self.uglySide.call(
        'ritual_get_23QXmlSimpleReaderPrivate14stringArrayPos',
    )

  @stringValueLen.GET
  def _getStringValueLen(self) -> int:
    """
    Reads Qt's data member 'int QXmlSimpleReaderPrivate::stringValueLen'.
    """
    #  reads the data member int QXmlSimpleReaderPrivate::stringValueLen
    return self.uglySide.call(
        'ritual_get_23QXmlSimpleReaderPrivate14stringValueLen',
    )

  @emptyStr.GET
  def _getEmptyStr(self) -> str:
    """
    Reads Qt's data member 'QString QXmlSimpleReaderPrivate::emptyStr'.
    """
    #  reads the data member QString QXmlSimpleReaderPrivate::emptyStr
    return self.uglySide.call(
        'ritual_get_23QXmlSimpleReaderPrivate8emptyStr',
    )

  @q_ptr.GET
  def _getQ_ptr(self) -> Optional[QXmlSimpleReader]:
    """
    Reads Qt's data member 'QXmlSimpleReader *
    QXmlSimpleReaderPrivate::q_ptr'.
    """
    #  reads the data member QXmlSimpleReader *
    #      QXmlSimpleReaderPrivate::q_ptr
    address = self.uglySide.call(
        'ritual_get_23QXmlSimpleReaderPrivate5q_ptr',
    )
    from . import QXmlSimpleReader
    return QXmlSimpleReader._cuteAt(address)

  @overload(str)
  def entityExist(self, e: str) -> bool:
    """
    Calls Qt's 'bool QXmlSimpleReaderPrivate::entityExist(const QString &a0)
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qxmlsimplereaderprivate.html#entityExist

    Parameters
    ----------

    e : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  bool QXmlSimpleReaderPrivate::entityExist(const QString &a0) const
    return self.uglySide.call(
        'ritual_ZNK23QXmlSimpleReaderPrivate11entityExistERK7QString', e,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @doctype.SET
  def _setDoctype(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QXmlSimpleReaderPrivate::doctype'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('doctype', value, str)
    #  writes the data member QString QXmlSimpleReaderPrivate::doctype
    self.uglySide.call('ritual_set_23QXmlSimpleReaderPrivate7doctype', value)

  @xmlVersion.SET
  def _setXmlVersion(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QXmlSimpleReaderPrivate::xmlVersion'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('xmlVersion', value, str)
    #  writes the data member QString QXmlSimpleReaderPrivate::xmlVersion
    self.uglySide.call(
        'ritual_set_23QXmlSimpleReaderPrivate10xmlVersion', value,
    )

  @encoding.SET
  def _setEncoding(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QXmlSimpleReaderPrivate::encoding'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('encoding', value, str)
    #  writes the data member QString QXmlSimpleReaderPrivate::encoding
    self.uglySide.call(
        'ritual_set_23QXmlSimpleReaderPrivate8encoding', value,
    )

  @publicId.SET
  def _setPublicId(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QXmlSimpleReaderPrivate::publicId'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('publicId', value, str)
    #  writes the data member QString QXmlSimpleReaderPrivate::publicId
    self.uglySide.call(
        'ritual_set_23QXmlSimpleReaderPrivate8publicId', value,
    )

  @systemId.SET
  def _setSystemId(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QXmlSimpleReaderPrivate::systemId'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('systemId', value, str)
    #  writes the data member QString QXmlSimpleReaderPrivate::systemId
    self.uglySide.call(
        'ritual_set_23QXmlSimpleReaderPrivate8systemId', value,
    )

  @thisPublicId.SET
  def _setThisPublicId(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QXmlSimpleReaderPrivate::thisPublicId'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('thisPublicId', value, str)
    #  writes the data member QString QXmlSimpleReaderPrivate::thisPublicId
    self.uglySide.call(
        'ritual_set_23QXmlSimpleReaderPrivate12thisPublicId', value,
    )

  @thisSystemId.SET
  def _setThisSystemId(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QXmlSimpleReaderPrivate::thisSystemId'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('thisSystemId', value, str)
    #  writes the data member QString QXmlSimpleReaderPrivate::thisSystemId
    self.uglySide.call(
        'ritual_set_23QXmlSimpleReaderPrivate12thisSystemId', value,
    )

  @attDeclEName.SET
  def _setAttDeclEName(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QXmlSimpleReaderPrivate::attDeclEName'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('attDeclEName', value, str)
    #  writes the data member QString QXmlSimpleReaderPrivate::attDeclEName
    self.uglySide.call(
        'ritual_set_23QXmlSimpleReaderPrivate12attDeclEName', value,
    )

  @attDeclAName.SET
  def _setAttDeclAName(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QXmlSimpleReaderPrivate::attDeclAName'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('attDeclAName', value, str)
    #  writes the data member QString QXmlSimpleReaderPrivate::attDeclAName
    self.uglySide.call(
        'ritual_set_23QXmlSimpleReaderPrivate12attDeclAName', value,
    )

  @useNamespaces.SET
  def _setUseNamespaces(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QXmlSimpleReaderPrivate::useNamespaces'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('useNamespaces', value, bool)
    #  writes the data member bool QXmlSimpleReaderPrivate::useNamespaces
    self.uglySide.call(
        'ritual_set_23QXmlSimpleReaderPrivate13useNamespaces', value,
    )

  @useNamespacePrefixes.SET
  def _setUseNamespacePrefixes(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QXmlSimpleReaderPrivate::useNamespacePrefixes'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('useNamespacePrefixes', value, bool)
    #  writes the data member bool
    #      QXmlSimpleReaderPrivate::useNamespacePrefixes
    self.uglySide.call(
        'ritual_set_23QXmlSimpleReaderPrivate20useNamespacePrefixes', value,
    )

  @reportWhitespaceCharData.SET
  def _setReportWhitespaceCharData(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QXmlSimpleReaderPrivate::reportWhitespaceCharData'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('reportWhitespaceCharData', value, bool)
    #  writes the data member bool
    #      QXmlSimpleReaderPrivate::reportWhitespaceCharData
    self.uglySide.call(
        'ritual_set_23QXmlSimpleReaderPrivate24reportWhitespaceCharData',
        value,
    )

  @reportEntities.SET
  def _setReportEntities(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QXmlSimpleReaderPrivate::reportEntities'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('reportEntities', value, bool)
    #  writes the data member bool QXmlSimpleReaderPrivate::reportEntities
    self.uglySide.call(
        'ritual_set_23QXmlSimpleReaderPrivate14reportEntities', value,
    )

  @attList.SET
  def _setAttList(self, value: QXmlAttributes) -> None:
    """
    Writes Qt's data member 'QXmlAttributes
    QXmlSimpleReaderPrivate::attList'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from . import QXmlAttributes
    if not isinstance(value, QXmlAttributes):
      raise TypeException('attList', value, QXmlAttributes)
    #  writes the data member QXmlAttributes QXmlSimpleReaderPrivate::attList
    self.uglySide.call(
        'ritual_set_23QXmlSimpleReaderPrivate7attList', self._valueOf(value),
    )

  @contentCharDataRead.SET
  def _setContentCharDataRead(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QXmlSimpleReaderPrivate::contentCharDataRead'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('contentCharDataRead', value, bool)
    #  writes the data member bool
    #      QXmlSimpleReaderPrivate::contentCharDataRead
    self.uglySide.call(
        'ritual_set_23QXmlSimpleReaderPrivate19contentCharDataRead', value,
    )

  @skipped_entity_in_content.SET
  def _setSkipped_entity_in_content(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QXmlSimpleReaderPrivate::skipped_entity_in_content'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('skipped_entity_in_content', value, bool)
    #  writes the data member bool
    #      QXmlSimpleReaderPrivate::skipped_entity_in_content
    self.uglySide.call(
        'ritual_set_23QXmlSimpleReaderPrivate25skipped_entity_in_content',
        value,
    )

  @error.SET
  def _setError(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QXmlSimpleReaderPrivate::error'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('error', value, str)
    #  writes the data member QString QXmlSimpleReaderPrivate::error
    self.uglySide.call('ritual_set_23QXmlSimpleReaderPrivate5error', value)

  @parsePI_xmldecl.SET
  def _setParsePI_xmldecl(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QXmlSimpleReaderPrivate::parsePI_xmldecl'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('parsePI_xmldecl', value, bool)
    #  writes the data member bool QXmlSimpleReaderPrivate::parsePI_xmldecl
    self.uglySide.call(
        'ritual_set_23QXmlSimpleReaderPrivate15parsePI_xmldecl', value,
    )

  @parseName_useRef.SET
  def _setParseName_useRef(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QXmlSimpleReaderPrivate::parseName_useRef'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('parseName_useRef', value, bool)
    #  writes the data member bool QXmlSimpleReaderPrivate::parseName_useRef
    self.uglySide.call(
        'ritual_set_23QXmlSimpleReaderPrivate16parseName_useRef', value,
    )

  @parseReference_charDataRead.SET
  def _setParseReference_charDataRead(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QXmlSimpleReaderPrivate::parseReference_charDataRead'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('parseReference_charDataRead', value, bool)
    #  writes the data member bool
    #      QXmlSimpleReaderPrivate::parseReference_charDataRead
    self.uglySide.call(
        'ritual_set_23QXmlSimpleReaderPrivate27parseReference_charDataRead',
        value,
    )

  @parseExternalID_allowPublicID.SET
  def _setParseExternalID_allowPublicID(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QXmlSimpleReaderPrivate::parseExternalID_allowPublicID'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('parseExternalID_allowPublicID', value, bool)
    #  writes the data member bool
    #      QXmlSimpleReaderPrivate::parseExternalID_allowPublicID
    self.uglySide.call(
        'ritual_set_23QXmlSimpleReaderPrivate29parseExternalID_allowPublicI'
        'D',
        value,
    )

  @parseString_s.SET
  def _setParseString_s(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QXmlSimpleReaderPrivate::parseString_s'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('parseString_s', value, str)
    #  writes the data member QString QXmlSimpleReaderPrivate::parseString_s
    self.uglySide.call(
        'ritual_set_23QXmlSimpleReaderPrivate13parseString_s', value,
    )

  @xmldecl_possible.SET
  def _setXmldecl_possible(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QXmlSimpleReaderPrivate::xmldecl_possible'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('xmldecl_possible', value, bool)
    #  writes the data member bool QXmlSimpleReaderPrivate::xmldecl_possible
    self.uglySide.call(
        'ritual_set_23QXmlSimpleReaderPrivate16xmldecl_possible', value,
    )

  @doctype_read.SET
  def _setDoctype_read(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QXmlSimpleReaderPrivate::doctype_read'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('doctype_read', value, bool)
    #  writes the data member bool QXmlSimpleReaderPrivate::doctype_read
    self.uglySide.call(
        'ritual_set_23QXmlSimpleReaderPrivate12doctype_read', value,
    )

  @startDTDwasReported.SET
  def _setStartDTDwasReported(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QXmlSimpleReaderPrivate::startDTDwasReported'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('startDTDwasReported', value, bool)
    #  writes the data member bool
    #      QXmlSimpleReaderPrivate::startDTDwasReported
    self.uglySide.call(
        'ritual_set_23QXmlSimpleReaderPrivate19startDTDwasReported', value,
    )

  @Done.SET
  def _setDone(self, value: int) -> None:
    """
    Writes Qt's data member 'signed char QXmlSimpleReaderPrivate::Done'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('Done', value, int)
    #  writes the data member signed char QXmlSimpleReaderPrivate::Done
    self.uglySide.call('ritual_set_23QXmlSimpleReaderPrivate4Done', value)

  @contentHnd.SET
  def _setContentHnd(self, value: QXmlContentHandler) -> None:
    """
    Writes Qt's data member 'QXmlContentHandler *
    QXmlSimpleReaderPrivate::contentHnd'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    from . import QXmlContentHandler
    if not isinstance(value, (QXmlContentHandler, NoneType)):
      raise TypeException('contentHnd', value, QXmlContentHandler, NoneType)
    #  writes the data member QXmlContentHandler *
    #      QXmlSimpleReaderPrivate::contentHnd
    self.uglySide.call(
        'ritual_set_23QXmlSimpleReaderPrivate10contentHnd',
        self._addressOf(value),
    )

  @errorHnd.SET
  def _setErrorHnd(self, value: QXmlErrorHandler) -> None:
    """
    Writes Qt's data member 'QXmlErrorHandler *
    QXmlSimpleReaderPrivate::errorHnd'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from . import QXmlErrorHandler
    if not isinstance(value, (QXmlErrorHandler, NoneType)):
      raise TypeException('errorHnd', value, QXmlErrorHandler, NoneType)
    #  writes the data member QXmlErrorHandler *
    #      QXmlSimpleReaderPrivate::errorHnd
    self.uglySide.call(
        'ritual_set_23QXmlSimpleReaderPrivate8errorHnd',
        self._addressOf(value, 'QXmlErrorHandler'),
    )

  @dtdHnd.SET
  def _setDtdHnd(self, value: QXmlDTDHandler) -> None:
    """
    Writes Qt's data member 'QXmlDTDHandler *
    QXmlSimpleReaderPrivate::dtdHnd'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from . import QXmlDTDHandler
    if not isinstance(value, (QXmlDTDHandler, NoneType)):
      raise TypeException('dtdHnd', value, QXmlDTDHandler, NoneType)
    #  writes the data member QXmlDTDHandler *
    #      QXmlSimpleReaderPrivate::dtdHnd
    self.uglySide.call(
        'ritual_set_23QXmlSimpleReaderPrivate6dtdHnd',
        self._addressOf(value, 'QXmlDTDHandler'),
    )

  @entityRes.SET
  def _setEntityRes(self, value: QXmlEntityResolver) -> None:
    """
    Writes Qt's data member 'QXmlEntityResolver *
    QXmlSimpleReaderPrivate::entityRes'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    from . import QXmlEntityResolver
    if not isinstance(value, (QXmlEntityResolver, NoneType)):
      raise TypeException('entityRes', value, QXmlEntityResolver, NoneType)
    #  writes the data member QXmlEntityResolver *
    #      QXmlSimpleReaderPrivate::entityRes
    self.uglySide.call(
        'ritual_set_23QXmlSimpleReaderPrivate9entityRes',
        self._addressOf(value, 'QXmlEntityResolver'),
    )

  @lexicalHnd.SET
  def _setLexicalHnd(self, value: QXmlLexicalHandler) -> None:
    """
    Writes Qt's data member 'QXmlLexicalHandler *
    QXmlSimpleReaderPrivate::lexicalHnd'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    from . import QXmlLexicalHandler
    if not isinstance(value, (QXmlLexicalHandler, NoneType)):
      raise TypeException('lexicalHnd', value, QXmlLexicalHandler, NoneType)
    #  writes the data member QXmlLexicalHandler *
    #      QXmlSimpleReaderPrivate::lexicalHnd
    self.uglySide.call(
        'ritual_set_23QXmlSimpleReaderPrivate10lexicalHnd',
        self._addressOf(value, 'QXmlLexicalHandler'),
    )

  @declHnd.SET
  def _setDeclHnd(self, value: QXmlDeclHandler) -> None:
    """
    Writes Qt's data member 'QXmlDeclHandler *
    QXmlSimpleReaderPrivate::declHnd'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from . import QXmlDeclHandler
    if not isinstance(value, (QXmlDeclHandler, NoneType)):
      raise TypeException('declHnd', value, QXmlDeclHandler, NoneType)
    #  writes the data member QXmlDeclHandler *
    #      QXmlSimpleReaderPrivate::declHnd
    self.uglySide.call(
        'ritual_set_23QXmlSimpleReaderPrivate7declHnd',
        self._addressOf(value, 'QXmlDeclHandler'),
    )

  @inputSource.SET
  def _setInputSource(self, value: QXmlInputSource) -> None:
    """
    Writes Qt's data member 'QXmlInputSource *
    QXmlSimpleReaderPrivate::inputSource'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    from . import QXmlInputSource
    if not isinstance(value, (QXmlInputSource, NoneType)):
      raise TypeException('inputSource', value, QXmlInputSource, NoneType)
    #  writes the data member QXmlInputSource *
    #      QXmlSimpleReaderPrivate::inputSource
    self.uglySide.call(
        'ritual_set_23QXmlSimpleReaderPrivate11inputSource',
        self._addressOf(value),
    )

  @c.SET
  def _setC(self, value: QChar) -> None:
    """
    Writes Qt's data member 'QChar QXmlSimpleReaderPrivate::c'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QChar
    if not isinstance(value, QChar):
      raise TypeException('c', value, QChar)
    #  writes the data member QChar QXmlSimpleReaderPrivate::c
    self.uglySide.call(
        'ritual_set_23QXmlSimpleReaderPrivate1c', self._valueOf(value),
    )

  @lineNr.SET
  def _setLineNr(self, value: int) -> None:
    """
    Writes Qt's data member 'int QXmlSimpleReaderPrivate::lineNr'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('lineNr', value, int)
    #  writes the data member int QXmlSimpleReaderPrivate::lineNr
    self.uglySide.call('ritual_set_23QXmlSimpleReaderPrivate6lineNr', value)

  @columnNr.SET
  def _setColumnNr(self, value: int) -> None:
    """
    Writes Qt's data member 'int QXmlSimpleReaderPrivate::columnNr'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('columnNr', value, int)
    #  writes the data member int QXmlSimpleReaderPrivate::columnNr
    self.uglySide.call(
        'ritual_set_23QXmlSimpleReaderPrivate8columnNr', value,
    )

  @nameValue.SET
  def _setNameValue(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QXmlSimpleReaderPrivate::nameValue'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('nameValue', value, str)
    #  writes the data member QString QXmlSimpleReaderPrivate::nameValue
    self.uglySide.call(
        'ritual_set_23QXmlSimpleReaderPrivate9nameValue', value,
    )

  @nameArrayPos.SET
  def _setNameArrayPos(self, value: int) -> None:
    """
    Writes Qt's data member 'int QXmlSimpleReaderPrivate::nameArrayPos'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('nameArrayPos', value, int)
    #  writes the data member int QXmlSimpleReaderPrivate::nameArrayPos
    self.uglySide.call(
        'ritual_set_23QXmlSimpleReaderPrivate12nameArrayPos', value,
    )

  @nameValueLen.SET
  def _setNameValueLen(self, value: int) -> None:
    """
    Writes Qt's data member 'int QXmlSimpleReaderPrivate::nameValueLen'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('nameValueLen', value, int)
    #  writes the data member int QXmlSimpleReaderPrivate::nameValueLen
    self.uglySide.call(
        'ritual_set_23QXmlSimpleReaderPrivate12nameValueLen', value,
    )

  @refValue.SET
  def _setRefValue(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QXmlSimpleReaderPrivate::refValue'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('refValue', value, str)
    #  writes the data member QString QXmlSimpleReaderPrivate::refValue
    self.uglySide.call(
        'ritual_set_23QXmlSimpleReaderPrivate8refValue', value,
    )

  @refArrayPos.SET
  def _setRefArrayPos(self, value: int) -> None:
    """
    Writes Qt's data member 'int QXmlSimpleReaderPrivate::refArrayPos'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('refArrayPos', value, int)
    #  writes the data member int QXmlSimpleReaderPrivate::refArrayPos
    self.uglySide.call(
        'ritual_set_23QXmlSimpleReaderPrivate11refArrayPos', value,
    )

  @refValueLen.SET
  def _setRefValueLen(self, value: int) -> None:
    """
    Writes Qt's data member 'int QXmlSimpleReaderPrivate::refValueLen'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('refValueLen', value, int)
    #  writes the data member int QXmlSimpleReaderPrivate::refValueLen
    self.uglySide.call(
        'ritual_set_23QXmlSimpleReaderPrivate11refValueLen', value,
    )

  @stringValue.SET
  def _setStringValue(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QXmlSimpleReaderPrivate::stringValue'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('stringValue', value, str)
    #  writes the data member QString QXmlSimpleReaderPrivate::stringValue
    self.uglySide.call(
        'ritual_set_23QXmlSimpleReaderPrivate11stringValue', value,
    )

  @stringArrayPos.SET
  def _setStringArrayPos(self, value: int) -> None:
    """
    Writes Qt's data member 'int QXmlSimpleReaderPrivate::stringArrayPos'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('stringArrayPos', value, int)
    #  writes the data member int QXmlSimpleReaderPrivate::stringArrayPos
    self.uglySide.call(
        'ritual_set_23QXmlSimpleReaderPrivate14stringArrayPos', value,
    )

  @stringValueLen.SET
  def _setStringValueLen(self, value: int) -> None:
    """
    Writes Qt's data member 'int QXmlSimpleReaderPrivate::stringValueLen'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('stringValueLen', value, int)
    #  writes the data member int QXmlSimpleReaderPrivate::stringValueLen
    self.uglySide.call(
        'ritual_set_23QXmlSimpleReaderPrivate14stringValueLen', value,
    )

  @emptyStr.SET
  def _setEmptyStr(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QXmlSimpleReaderPrivate::emptyStr'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('emptyStr', value, str)
    #  writes the data member QString QXmlSimpleReaderPrivate::emptyStr
    self.uglySide.call(
        'ritual_set_23QXmlSimpleReaderPrivate8emptyStr', value,
    )

  @q_ptr.SET
  def _setQ_ptr(self, value: QXmlSimpleReader) -> None:
    """
    Writes Qt's data member 'QXmlSimpleReader *
    QXmlSimpleReaderPrivate::q_ptr'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from . import QXmlSimpleReader
    if not isinstance(value, (QXmlSimpleReader, NoneType)):
      raise TypeException('q_ptr', value, QXmlSimpleReader, NoneType)
    #  writes the data member QXmlSimpleReader *
    #      QXmlSimpleReaderPrivate::q_ptr
    self.uglySide.call(
        'ritual_set_23QXmlSimpleReaderPrivate5q_ptr', self._addressOf(value),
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

  @overload(QXmlSimpleReader)
  @overload(NoneType)
  def __init__(self, reader: Optional[QXmlSimpleReader]) -> None:
    """
    Notes what was given, for Qt's
    'QXmlSimpleReaderPrivate::QXmlSimpleReaderPrivate(QXmlSimpleReader
    *reader)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qxmlsimplereaderprivate.html

    Parameters
    ----------

    reader : Optional[QXmlSimpleReader]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  QXmlSimpleReaderPrivate::QXmlSimpleReaderPrivate(QXmlSimpleReader
    #      *reader)
    self._noteCreation(QXmlSimpleReaderPrivate, lambda: Rituals.call(
        'ritual_ZN23QXmlSimpleReaderPrivateC1EP16QXmlSimpleReader',
        self._addressOf(reader),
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

  def initIncrementalParsing(self) -> None:
    """
    Calls Qt's 'void QXmlSimpleReaderPrivate::initIncrementalParsing()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qxmlsimplereaderprivate.html
    """
    #  void QXmlSimpleReaderPrivate::initIncrementalParsing()
    self.uglySide.call(
        'ritual_ZN23QXmlSimpleReaderPrivate22initIncrementalParsingEv',
    )

  def string(self) -> str:
    """
    Calls Qt's 'const QString &QXmlSimpleReaderPrivate::string()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qxmlsimplereaderprivate.html#string

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  const QString &QXmlSimpleReaderPrivate::string()
    return self.uglySide.call('ritual_ZN23QXmlSimpleReaderPrivate6stringEv')

  def stringClear(self) -> None:
    """
    Calls Qt's 'void QXmlSimpleReaderPrivate::stringClear()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qxmlsimplereaderprivate.html#stringClear
    """
    #  void QXmlSimpleReaderPrivate::stringClear()
    self.uglySide.call('ritual_ZN23QXmlSimpleReaderPrivate11stringClearEv')

  def stringAddC(self) -> None:
    """
    Calls Qt's 'void QXmlSimpleReaderPrivate::stringAddC()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qxmlsimplereaderprivate.html#stringAddC
    """
    #  void QXmlSimpleReaderPrivate::stringAddC()
    self.uglySide.call('ritual_ZN23QXmlSimpleReaderPrivate10stringAddCEv')

  def nameClear(self) -> None:
    """
    Calls Qt's 'void QXmlSimpleReaderPrivate::nameClear()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qxmlsimplereaderprivate.html#nameClear
    """
    #  void QXmlSimpleReaderPrivate::nameClear()
    self.uglySide.call('ritual_ZN23QXmlSimpleReaderPrivate9nameClearEv')

  def nameAddC(self) -> None:
    """
    Calls Qt's 'void QXmlSimpleReaderPrivate::nameAddC()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qxmlsimplereaderprivate.html#nameAddC
    """
    #  void QXmlSimpleReaderPrivate::nameAddC()
    self.uglySide.call('ritual_ZN23QXmlSimpleReaderPrivate8nameAddCEv')

  def refClear(self) -> None:
    """
    Calls Qt's 'void QXmlSimpleReaderPrivate::refClear()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qxmlsimplereaderprivate.html#refClear
    """
    #  void QXmlSimpleReaderPrivate::refClear()
    self.uglySide.call('ritual_ZN23QXmlSimpleReaderPrivate8refClearEv')

  def refAddC(self) -> None:
    """
    Calls Qt's 'void QXmlSimpleReaderPrivate::refAddC()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qxmlsimplereaderprivate.html#refAddC
    """
    #  void QXmlSimpleReaderPrivate::refAddC()
    self.uglySide.call('ritual_ZN23QXmlSimpleReaderPrivate7refAddCEv')

  def next(self) -> None:
    """
    Calls Qt's 'void QXmlSimpleReaderPrivate::next()'.

    Qt's own words: https://doc.qt.io/qt-6/qxmlsimplereaderprivate.html#next
    """
    #  void QXmlSimpleReaderPrivate::next()
    self.uglySide.call('ritual_ZN23QXmlSimpleReaderPrivate4nextEv')

  def atEnd(self) -> bool:
    """
    Calls Qt's 'bool QXmlSimpleReaderPrivate::atEnd()'.

    Qt's own words: https://doc.qt.io/qt-6/qxmlsimplereaderprivate.html#atEnd
    """
    #  bool QXmlSimpleReaderPrivate::atEnd()
    return self.uglySide.call('ritual_ZN23QXmlSimpleReaderPrivate5atEndEv')

  @overload(QXmlInputSource)
  @overload(NoneType)
  def init(self, i: Optional[QXmlInputSource]) -> None:
    """
    Calls Qt's 'void QXmlSimpleReaderPrivate::init(const QXmlInputSource
    *i)'.

    Qt's own words: https://doc.qt.io/qt-6/qxmlsimplereaderprivate.html#init

    Parameters
    ----------

    i : Optional[QXmlInputSource]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QXmlSimpleReaderPrivate::init(const QXmlInputSource *i)
    self.uglySide.call(
        'ritual_ZN23QXmlSimpleReaderPrivate4initEPK15QXmlInputSource',
        self._addressOf(i),
    )

  def initData(self) -> None:
    """
    Calls Qt's 'void QXmlSimpleReaderPrivate::initData()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qxmlsimplereaderprivate.html#initData
    """
    #  void QXmlSimpleReaderPrivate::initData()
    self.uglySide.call('ritual_ZN23QXmlSimpleReaderPrivate8initDataEv')

  def processElementEmptyTag(self) -> bool:
    """
    Calls Qt's 'bool QXmlSimpleReaderPrivate::processElementEmptyTag()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qxmlsimplereaderprivate.html
    """
    #  bool QXmlSimpleReaderPrivate::processElementEmptyTag()
    return self.uglySide.call(
        'ritual_ZN23QXmlSimpleReaderPrivate22processElementEmptyTagEv',
    )

  def processElementAttribute(self) -> bool:
    """
    Calls Qt's 'bool QXmlSimpleReaderPrivate::processElementAttribute()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qxmlsimplereaderprivate.html
    """
    #  bool QXmlSimpleReaderPrivate::processElementAttribute()
    return self.uglySide.call(
        'ritual_ZN23QXmlSimpleReaderPrivate23processElementAttributeEv',
    )

  def processReference(self) -> bool:
    """
    Calls Qt's 'bool QXmlSimpleReaderPrivate::processReference()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qxmlsimplereaderprivate.html#processReference
    """
    #  bool QXmlSimpleReaderPrivate::processReference()
    return self.uglySide.call(
        'ritual_ZN23QXmlSimpleReaderPrivate16processReferenceEv',
    )

  @overload(str, str, bool)
  def insertXmlRef(self, data: str, name: str, inLiteral: bool) -> bool:
    """
    Calls Qt's 'bool QXmlSimpleReaderPrivate::insertXmlRef(const QString &a0,
    const QString &a1, bool a2)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qxmlsimplereaderprivate.html#insertXmlRef

    Parameters
    ----------

    data : str
      Passed on as it is: a QString is made of it for the call.

    name : str
      Passed on as it is: a QString is made of it for the call.

    inLiteral : bool
      Passed on as it is.
    """
    #  bool QXmlSimpleReaderPrivate::insertXmlRef(const QString &a0, const
    #      QString &a1, bool a2)
    return self.uglySide.call(
        'ritual_ZN23QXmlSimpleReaderPrivate12insertXmlRefERK7QStringS2_b',
        data, name, inLiteral,
    )

  def reportEndEntities(self) -> bool:
    """
    Calls Qt's 'bool QXmlSimpleReaderPrivate::reportEndEntities()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qxmlsimplereaderprivate.html#reportEndEntities
    """
    #  bool QXmlSimpleReaderPrivate::reportEndEntities()
    return self.uglySide.call(
        'ritual_ZN23QXmlSimpleReaderPrivate17reportEndEntitiesEv',
    )

  @overload(str)
  def reportParseError(self, error: str) -> None:
    """
    Calls Qt's 'void QXmlSimpleReaderPrivate::reportParseError(const QString
    &error)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qxmlsimplereaderprivate.html#reportParseError

    Parameters
    ----------

    error : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void QXmlSimpleReaderPrivate::reportParseError(const QString &error)
    self.uglySide.call(
        'ritual_ZN23QXmlSimpleReaderPrivate16reportParseErrorERK7QString',
        error,
    )

  @overload(QString)
  @overload(NoneType)
  def isExpandedEntityValueTooLarge(
      self,
      errorMessage: Optional[QString],
  ) -> bool:
    """
    Calls Qt's 'bool
    QXmlSimpleReaderPrivate::isExpandedEntityValueTooLarge(QString
    *errorMessage)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qxmlsimplereaderprivate.html

    Parameters
    ----------

    errorMessage : Optional[QString]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  bool QXmlSimpleReaderPrivate::isExpandedEntityValueTooLarge(QString
    #      *errorMessage)
    return self.uglySide.call(
        'ritual_ZN23QXmlSimpleReaderPrivate29isExpandedEntityValueTooLargeE'
        'P7QString',
        self._addressOf(errorMessage),
    )

  def q_func(self) -> Optional[QXmlSimpleReader]:
    """
    Calls Qt's 'QXmlSimpleReader *QXmlSimpleReaderPrivate::q_func()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qxmlsimplereaderprivate.html#q_func

    Returns
    -------

    Optional[QXmlSimpleReader]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QXmlSimpleReader *QXmlSimpleReaderPrivate::q_func()
    address = self.uglySide.call(
        'ritual_ZN23QXmlSimpleReaderPrivate6q_funcEv',
    )
    from . import QXmlSimpleReader
    return QXmlSimpleReader._cuteAt(address)

  @staticmethod
  def eat_ws(*__, **_) -> Never:
    """
    Qt's 'bool QXmlSimpleReaderPrivate::eat_ws()': leans on
    'QXmlSimpleReaderPrivate::unexpectedEof(bool
    (QXmlSimpleReaderPrivate::*)(), int)', which Qt's source does not mark
    for use from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QXmlSimpleReaderPrivate.eat_ws' has no cute function yet. Qt's "
        "'bool QXmlSimpleReaderPrivate::eat_ws()': leans on "
        "'QXmlSimpleReaderPrivate::unexpectedEof(bool "
        "(QXmlSimpleReaderPrivate::*)(), int)', which Qt's source does not "
        "mark for use from outside Qt and has no code for that could be "
        "taken.")

  @staticmethod
  def name(*__, **_) -> Never:
    """
    Qt's 'const QString &QXmlSimpleReaderPrivate::name()': Qt's library has
    no name for it, and its code in Qt's source does not compile apart from
    its file: use of undeclared identifier 'updateValue'.
    """
    raise NotImplementedError(
        "'QXmlSimpleReaderPrivate.name' has no cute function yet. Qt's "
        "'const QString &QXmlSimpleReaderPrivate::name()': Qt's library has "
        "no name for it, and its code in Qt's source does not compile apart "
        "from its file: use of undeclared identifier 'updateValue'.")

  @staticmethod
  def next_eat_ws(*__, **_) -> Never:
    """
    Qt's 'bool QXmlSimpleReaderPrivate::next_eat_ws()': leans on
    'QXmlSimpleReaderPrivate::unexpectedEof(bool
    (QXmlSimpleReaderPrivate::*)(), int)', which Qt's source does not mark
    for use from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QXmlSimpleReaderPrivate.next_eat_ws' has no cute function yet. "
        "Qt's 'bool QXmlSimpleReaderPrivate::next_eat_ws()': leans on "
        "'QXmlSimpleReaderPrivate::unexpectedEof(bool "
        "(QXmlSimpleReaderPrivate::*)(), int)', which Qt's source does not "
        "mark for use from outside Qt and has no code for that could be "
        "taken.")

  @staticmethod
  def parseAttType(*__, **_) -> Never:
    """
    Qt's 'bool QXmlSimpleReaderPrivate::parseAttType()': Qt's library has no
    name for it, and its code in Qt's source does not compile apart from its
    file: use of undeclared identifier 'ItemInitState'.
    """
    raise NotImplementedError(
        "'QXmlSimpleReaderPrivate.parseAttType' has no cute function yet. "
        "Qt's 'bool QXmlSimpleReaderPrivate::parseAttType()': Qt's library "
        "has no name for it, and its code in Qt's source does not compile "
        "apart from its file: use of undeclared identifier 'ItemInitState'.")

  @staticmethod
  def parseAttValue(*__, **_) -> Never:
    """
    Qt's 'bool QXmlSimpleReaderPrivate::parseAttValue()': Qt's library has no
    name for it, and its code in Qt's source does not compile apart from its
    file: use of undeclared identifier 'ItemInitState'.
    """
    raise NotImplementedError(
        "'QXmlSimpleReaderPrivate.parseAttValue' has no cute function yet. "
        "Qt's 'bool QXmlSimpleReaderPrivate::parseAttValue()': Qt's library "
        "has no name for it, and its code in Qt's source does not compile "
        "apart from its file: use of undeclared identifier 'ItemInitState'.")

  @staticmethod
  def parseAttlistDecl(*__, **_) -> Never:
    """
    Qt's 'bool QXmlSimpleReaderPrivate::parseAttlistDecl()': Qt's library has
    no name for it, and its code in Qt's source does not compile apart from
    its file: use of undeclared identifier 'ItemInitState'.
    """
    raise NotImplementedError(
        "'QXmlSimpleReaderPrivate.parseAttlistDecl' has no cute function "
        "yet. Qt's 'bool QXmlSimpleReaderPrivate::parseAttlistDecl()': Qt's "
        "library has no name for it, and its code in Qt's source does not "
        "compile apart from its file: use of undeclared identifier "
        "'ItemInitState'.")

  @staticmethod
  def parseAttribute(*__, **_) -> Never:
    """
    Qt's 'bool QXmlSimpleReaderPrivate::parseAttribute()': Qt's library has
    no name for it, and its code in Qt's source does not compile apart from
    its file: use of undeclared identifier 'ItemInitState'.
    """
    raise NotImplementedError(
        "'QXmlSimpleReaderPrivate.parseAttribute' has no cute function yet. "
        "Qt's 'bool QXmlSimpleReaderPrivate::parseAttribute()': Qt's "
        "library has no name for it, and its code in Qt's source does not "
        "compile apart from its file: use of undeclared identifier "
        "'ItemInitState'.")

  @staticmethod
  def parseBeginOrContinue(*__, **_) -> Never:
    """
    Qt's 'bool QXmlSimpleReaderPrivate::parseBeginOrContinue(int state, bool
    incremental)': Qt's library has no name for it, and its code in Qt's
    source does not compile apart from its file: use of undeclared identifier
    'clear'.
    """
    raise NotImplementedError(
        "'QXmlSimpleReaderPrivate.parseBeginOrContinue' has no cute "
        "function yet. Qt's 'bool "
        "QXmlSimpleReaderPrivate::parseBeginOrContinue(int state, bool "
        "incremental)': Qt's library has no name for it, and its code in "
        "Qt's source does not compile apart from its file: use of "
        "undeclared identifier 'clear'.")

  @staticmethod
  def parseChoiceSeq(*__, **_) -> Never:
    """
    Qt's 'bool QXmlSimpleReaderPrivate::parseChoiceSeq()': leans on
    'QXmlSimpleReaderPrivate::unexpectedEof(bool
    (QXmlSimpleReaderPrivate::*)(), int)', which Qt's source does not mark
    for use from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QXmlSimpleReaderPrivate.parseChoiceSeq' has no cute function yet. "
        "Qt's 'bool QXmlSimpleReaderPrivate::parseChoiceSeq()': leans on "
        "'QXmlSimpleReaderPrivate::unexpectedEof(bool "
        "(QXmlSimpleReaderPrivate::*)(), int)', which Qt's source does not "
        "mark for use from outside Qt and has no code for that could be "
        "taken.")

  @staticmethod
  def parseChoiceSeqFrame(*__, **_) -> Never:
    """
    Qt's 'FrameParseResult QXmlSimpleReaderPrivate::parseChoiceSeqFrame(int
    &state)': Qt's library has no name for it, and its code in Qt's source
    does not compile apart from its file: use of undeclared identifier
    'ItemInitState'.
    """
    raise NotImplementedError(
        "'QXmlSimpleReaderPrivate.parseChoiceSeqFrame' has no cute function "
        "yet. Qt's 'FrameParseResult "
        "QXmlSimpleReaderPrivate::parseChoiceSeqFrame(int &state)': Qt's "
        "library has no name for it, and its code in Qt's source does not "
        "compile apart from its file: use of undeclared identifier "
        "'ItemInitState'.")

  @staticmethod
  def parseComment(*__, **_) -> Never:
    """
    Qt's 'bool QXmlSimpleReaderPrivate::parseComment()': Qt's library has no
    name for it, and its code in Qt's source does not compile apart from its
    file: use of undeclared identifier 'ItemInitState'.
    """
    raise NotImplementedError(
        "'QXmlSimpleReaderPrivate.parseComment' has no cute function yet. "
        "Qt's 'bool QXmlSimpleReaderPrivate::parseComment()': Qt's library "
        "has no name for it, and its code in Qt's source does not compile "
        "apart from its file: use of undeclared identifier 'ItemInitState'.")

  @staticmethod
  def parseContent(*__, **_) -> Never:
    """
    Qt's 'bool QXmlSimpleReaderPrivate::parseContent()': leans on
    'QXmlSimpleReaderPrivate::unexpectedEof(bool
    (QXmlSimpleReaderPrivate::*)(), int)', which Qt's source does not mark
    for use from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QXmlSimpleReaderPrivate.parseContent' has no cute function yet. "
        "Qt's 'bool QXmlSimpleReaderPrivate::parseContent()': leans on "
        "'QXmlSimpleReaderPrivate::unexpectedEof(bool "
        "(QXmlSimpleReaderPrivate::*)(), int)', which Qt's source does not "
        "mark for use from outside Qt and has no code for that could be "
        "taken.")

  @staticmethod
  def parseContentFrame(*__, **_) -> Never:
    """
    Qt's 'FrameParseResult QXmlSimpleReaderPrivate::parseContentFrame(int
    &state)': Qt's library has no name for it, and its code in Qt's source
    does not compile apart from its file: use of undeclared identifier
    'ItemInitState'.
    """
    raise NotImplementedError(
        "'QXmlSimpleReaderPrivate.parseContentFrame' has no cute function "
        "yet. Qt's 'FrameParseResult "
        "QXmlSimpleReaderPrivate::parseContentFrame(int &state)': Qt's "
        "library has no name for it, and its code in Qt's source does not "
        "compile apart from its file: use of undeclared identifier "
        "'ItemInitState'.")

  @staticmethod
  def parseDoctype(*__, **_) -> Never:
    """
    Qt's 'bool QXmlSimpleReaderPrivate::parseDoctype()': Qt's library has no
    name for it, and its code in Qt's source does not compile apart from its
    file: use of undeclared identifier 'ItemInitState'.
    """
    raise NotImplementedError(
        "'QXmlSimpleReaderPrivate.parseDoctype' has no cute function yet. "
        "Qt's 'bool QXmlSimpleReaderPrivate::parseDoctype()': Qt's library "
        "has no name for it, and its code in Qt's source does not compile "
        "apart from its file: use of undeclared identifier 'ItemInitState'.")

  @staticmethod
  def parseElement(*__, **_) -> Never:
    """
    Qt's 'bool QXmlSimpleReaderPrivate::parseElement()': leans on
    'QXmlSimpleReaderPrivate::unexpectedEof(bool
    (QXmlSimpleReaderPrivate::*)(), int)', which Qt's source does not mark
    for use from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QXmlSimpleReaderPrivate.parseElement' has no cute function yet. "
        "Qt's 'bool QXmlSimpleReaderPrivate::parseElement()': leans on "
        "'QXmlSimpleReaderPrivate::unexpectedEof(bool "
        "(QXmlSimpleReaderPrivate::*)(), int)', which Qt's source does not "
        "mark for use from outside Qt and has no code for that could be "
        "taken.")

  @staticmethod
  def parseElementDecl(*__, **_) -> Never:
    """
    Qt's 'bool QXmlSimpleReaderPrivate::parseElementDecl()': Qt's library has
    no name for it, and its code in Qt's source does not compile apart from
    its file: use of undeclared identifier 'ItemInitState'.
    """
    raise NotImplementedError(
        "'QXmlSimpleReaderPrivate.parseElementDecl' has no cute function "
        "yet. Qt's 'bool QXmlSimpleReaderPrivate::parseElementDecl()': Qt's "
        "library has no name for it, and its code in Qt's source does not "
        "compile apart from its file: use of undeclared identifier "
        "'ItemInitState'.")

  @staticmethod
  def parseElementFrame(*__, **_) -> Never:
    """
    Qt's 'FrameParseResult QXmlSimpleReaderPrivate::parseElementFrame(int
    &state)': Qt's library has no name for it, and its code in Qt's source
    does not compile apart from its file: use of undeclared identifier
    'ItemInitState'.
    """
    raise NotImplementedError(
        "'QXmlSimpleReaderPrivate.parseElementFrame' has no cute function "
        "yet. Qt's 'FrameParseResult "
        "QXmlSimpleReaderPrivate::parseElementFrame(int &state)': Qt's "
        "library has no name for it, and its code in Qt's source does not "
        "compile apart from its file: use of undeclared identifier "
        "'ItemInitState'.")

  @staticmethod
  def parseEntityDecl(*__, **_) -> Never:
    """
    Qt's 'bool QXmlSimpleReaderPrivate::parseEntityDecl()': Qt's library has
    no name for it, and its code in Qt's source does not compile apart from
    its file: use of undeclared identifier 'ItemInitState'.
    """
    raise NotImplementedError(
        "'QXmlSimpleReaderPrivate.parseEntityDecl' has no cute function "
        "yet. Qt's 'bool QXmlSimpleReaderPrivate::parseEntityDecl()': Qt's "
        "library has no name for it, and its code in Qt's source does not "
        "compile apart from its file: use of undeclared identifier "
        "'ItemInitState'.")

  @staticmethod
  def parseEntityValue(*__, **_) -> Never:
    """
    Qt's 'bool QXmlSimpleReaderPrivate::parseEntityValue()': Qt's library has
    no name for it, and its code in Qt's source does not compile apart from
    its file: use of undeclared identifier 'ItemInitState'.
    """
    raise NotImplementedError(
        "'QXmlSimpleReaderPrivate.parseEntityValue' has no cute function "
        "yet. Qt's 'bool QXmlSimpleReaderPrivate::parseEntityValue()': Qt's "
        "library has no name for it, and its code in Qt's source does not "
        "compile apart from its file: use of undeclared identifier "
        "'ItemInitState'.")

  @staticmethod
  def parseExternalID(*__, **_) -> Never:
    """
    Qt's 'bool QXmlSimpleReaderPrivate::parseExternalID()': Qt's library has
    no name for it, and its code in Qt's source does not compile apart from
    its file: use of undeclared identifier 'ItemInitState'.
    """
    raise NotImplementedError(
        "'QXmlSimpleReaderPrivate.parseExternalID' has no cute function "
        "yet. Qt's 'bool QXmlSimpleReaderPrivate::parseExternalID()': Qt's "
        "library has no name for it, and its code in Qt's source does not "
        "compile apart from its file: use of undeclared identifier "
        "'ItemInitState'.")

  @staticmethod
  def parseFailed(*__, **_) -> Never:
    """
    Qt's 'void QXmlSimpleReaderPrivate::parseFailed(ParseFunction where, int
    state)': takes or gives a type that cannot be passed yet: bool
    (QXmlSimpleReaderPrivate::*)().
    """
    raise NotImplementedError(
        "'QXmlSimpleReaderPrivate.parseFailed' has no cute function yet. "
        "Qt's 'void QXmlSimpleReaderPrivate::parseFailed(ParseFunction "
        "where, int state)': takes or gives a type that cannot be passed "
        "yet: bool (QXmlSimpleReaderPrivate::*)().")

  @staticmethod
  def parseMarkupdecl(*__, **_) -> Never:
    """
    Qt's 'bool QXmlSimpleReaderPrivate::parseMarkupdecl()': Qt's library has
    no name for it, and its code in Qt's source does not compile apart from
    its file: use of undeclared identifier 'ItemInitState'.
    """
    raise NotImplementedError(
        "'QXmlSimpleReaderPrivate.parseMarkupdecl' has no cute function "
        "yet. Qt's 'bool QXmlSimpleReaderPrivate::parseMarkupdecl()': Qt's "
        "library has no name for it, and its code in Qt's source does not "
        "compile apart from its file: use of undeclared identifier "
        "'ItemInitState'.")

  @staticmethod
  def parseMisc(*__, **_) -> Never:
    """
    Qt's 'bool QXmlSimpleReaderPrivate::parseMisc()': Qt's library has no
    name for it, and its code in Qt's source does not compile apart from its
    file: use of undeclared identifier 'ItemInitState'.
    """
    raise NotImplementedError(
        "'QXmlSimpleReaderPrivate.parseMisc' has no cute function yet. Qt's "
        "'bool QXmlSimpleReaderPrivate::parseMisc()': Qt's library has no "
        "name for it, and its code in Qt's source does not compile apart "
        "from its file: use of undeclared identifier 'ItemInitState'.")

  @staticmethod
  def parseName(*__, **_) -> Never:
    """
    Qt's 'bool QXmlSimpleReaderPrivate::parseName()': Qt's library has no
    name for it, and its code in Qt's source does not compile apart from its
    file: use of undeclared identifier 'ItemInitState'.
    """
    raise NotImplementedError(
        "'QXmlSimpleReaderPrivate.parseName' has no cute function yet. Qt's "
        "'bool QXmlSimpleReaderPrivate::parseName()': Qt's library has no "
        "name for it, and its code in Qt's source does not compile apart "
        "from its file: use of undeclared identifier 'ItemInitState'.")

  @staticmethod
  def parseNestedFrames(*__, **_) -> Never:
    """
    Qt's 'bool QXmlSimpleReaderPrivate::parseNestedFrames(FrameType
    outermost)': leans on 'QXmlSimpleReaderPrivate::unexpectedEof(bool
    (QXmlSimpleReaderPrivate::*)(), int)', which Qt's source does not mark
    for use from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QXmlSimpleReaderPrivate.parseNestedFrames' has no cute function "
        "yet. Qt's 'bool "
        "QXmlSimpleReaderPrivate::parseNestedFrames(FrameType outermost)': "
        "leans on 'QXmlSimpleReaderPrivate::unexpectedEof(bool "
        "(QXmlSimpleReaderPrivate::*)(), int)', which Qt's source does not "
        "mark for use from outside Qt and has no code for that could be "
        "taken.")

  @staticmethod
  def parseNmtoken(*__, **_) -> Never:
    """
    Qt's 'bool QXmlSimpleReaderPrivate::parseNmtoken()': Qt's library has no
    name for it, and its code in Qt's source does not compile apart from its
    file: use of undeclared identifier 'ItemInitState'.
    """
    raise NotImplementedError(
        "'QXmlSimpleReaderPrivate.parseNmtoken' has no cute function yet. "
        "Qt's 'bool QXmlSimpleReaderPrivate::parseNmtoken()': Qt's library "
        "has no name for it, and its code in Qt's source does not compile "
        "apart from its file: use of undeclared identifier 'ItemInitState'.")

  @staticmethod
  def parseNotationDecl(*__, **_) -> Never:
    """
    Qt's 'bool QXmlSimpleReaderPrivate::parseNotationDecl()': Qt's library
    has no name for it, and its code in Qt's source does not compile apart
    from its file: use of undeclared identifier 'ItemInitState'.
    """
    raise NotImplementedError(
        "'QXmlSimpleReaderPrivate.parseNotationDecl' has no cute function "
        "yet. Qt's 'bool QXmlSimpleReaderPrivate::parseNotationDecl()': "
        "Qt's library has no name for it, and its code in Qt's source does "
        "not compile apart from its file: use of undeclared identifier "
        "'ItemInitState'.")

  @staticmethod
  def parsePEReference(*__, **_) -> Never:
    """
    Qt's 'bool QXmlSimpleReaderPrivate::parsePEReference()': Qt's library has
    no name for it, and its code in Qt's source does not compile apart from
    its file: use of undeclared identifier 'ItemInitState'.
    """
    raise NotImplementedError(
        "'QXmlSimpleReaderPrivate.parsePEReference' has no cute function "
        "yet. Qt's 'bool QXmlSimpleReaderPrivate::parsePEReference()': Qt's "
        "library has no name for it, and its code in Qt's source does not "
        "compile apart from its file: use of undeclared identifier "
        "'ItemInitState'.")

  @staticmethod
  def parsePI(*__, **_) -> Never:
    """
    Qt's 'bool QXmlSimpleReaderPrivate::parsePI()': Qt's library has no name
    for it, and its code in Qt's source does not compile apart from its file:
    use of undeclared identifier 'ItemInitState'.
    """
    raise NotImplementedError(
        "'QXmlSimpleReaderPrivate.parsePI' has no cute function yet. Qt's "
        "'bool QXmlSimpleReaderPrivate::parsePI()': Qt's library has no "
        "name for it, and its code in Qt's source does not compile apart "
        "from its file: use of undeclared identifier 'ItemInitState'.")

  @staticmethod
  def parseProlog(*__, **_) -> Never:
    """
    Qt's 'bool QXmlSimpleReaderPrivate::parseProlog()': Qt's library has no
    name for it, and its code in Qt's source does not compile apart from its
    file: use of undeclared identifier 'ItemInitState'.
    """
    raise NotImplementedError(
        "'QXmlSimpleReaderPrivate.parseProlog' has no cute function yet. "
        "Qt's 'bool QXmlSimpleReaderPrivate::parseProlog()': Qt's library "
        "has no name for it, and its code in Qt's source does not compile "
        "apart from its file: use of undeclared identifier 'ItemInitState'.")

  @staticmethod
  def parseReference(*__, **_) -> Never:
    """
    Qt's 'bool QXmlSimpleReaderPrivate::parseReference()': Qt's library has
    no name for it, and its code in Qt's source does not compile apart from
    its file: use of undeclared identifier 'ItemInitState'.
    """
    raise NotImplementedError(
        "'QXmlSimpleReaderPrivate.parseReference' has no cute function yet. "
        "Qt's 'bool QXmlSimpleReaderPrivate::parseReference()': Qt's "
        "library has no name for it, and its code in Qt's source does not "
        "compile apart from its file: use of undeclared identifier "
        "'ItemInitState'.")

  @staticmethod
  def parseString(*__, **_) -> Never:
    """
    Qt's 'bool QXmlSimpleReaderPrivate::parseString()': leans on
    'QXmlSimpleReaderPrivate::unexpectedEof(bool
    (QXmlSimpleReaderPrivate::*)(), int)', which Qt's source does not mark
    for use from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QXmlSimpleReaderPrivate.parseString' has no cute function yet. "
        "Qt's 'bool QXmlSimpleReaderPrivate::parseString()': leans on "
        "'QXmlSimpleReaderPrivate::unexpectedEof(bool "
        "(QXmlSimpleReaderPrivate::*)(), int)', which Qt's source does not "
        "mark for use from outside Qt and has no code for that could be "
        "taken.")

  @staticmethod
  def processElementETagBegin2(*__, **_) -> Never:
    """
    Qt's 'bool QXmlSimpleReaderPrivate::processElementETagBegin2()': Qt's
    library has no name for it, and its code in Qt's source does not compile
    apart from its file: use of undeclared identifier 'prefixesAfter'.
    """
    raise NotImplementedError(
        "'QXmlSimpleReaderPrivate.processElementETagBegin2' has no cute "
        "function yet. Qt's 'bool "
        "QXmlSimpleReaderPrivate::processElementETagBegin2()': Qt's library "
        "has no name for it, and its code in Qt's source does not compile "
        "apart from its file: use of undeclared identifier 'prefixesAfter'.")

  @staticmethod
  def pushParseState(*__, **_) -> Never:
    """
    Qt's 'void QXmlSimpleReaderPrivate::pushParseState(ParseFunction
    function, int state)': takes or gives a type that cannot be passed yet:
    bool (QXmlSimpleReaderPrivate::*)().
    """
    raise NotImplementedError(
        "'QXmlSimpleReaderPrivate.pushParseState' has no cute function yet. "
        "Qt's 'void QXmlSimpleReaderPrivate::pushParseState(ParseFunction "
        "function, int state)': takes or gives a type that cannot be passed "
        "yet: bool (QXmlSimpleReaderPrivate::*)().")

  @staticmethod
  def ref(*__, **_) -> Never:
    """
    Qt's 'const QString &QXmlSimpleReaderPrivate::ref()': Qt's library has no
    name for it, and its code in Qt's source does not compile apart from its
    file: use of undeclared identifier 'updateValue'.
    """
    raise NotImplementedError(
        "'QXmlSimpleReaderPrivate.ref' has no cute function yet. Qt's "
        "'const QString &QXmlSimpleReaderPrivate::ref()': Qt's library has "
        "no name for it, and its code in Qt's source does not compile apart "
        "from its file: use of undeclared identifier 'updateValue'.")

  @staticmethod
  def resumeSuspendedCall(*__, **_) -> Never:
    """
    Qt's 'bool QXmlSimpleReaderPrivate::resumeSuspendedCall()': leans on
    'QXmlSimpleReaderPrivate::unexpectedEof(bool
    (QXmlSimpleReaderPrivate::*)(), int)', which Qt's source does not mark
    for use from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QXmlSimpleReaderPrivate.resumeSuspendedCall' has no cute function "
        "yet. Qt's 'bool QXmlSimpleReaderPrivate::resumeSuspendedCall()': "
        "leans on 'QXmlSimpleReaderPrivate::unexpectedEof(bool "
        "(QXmlSimpleReaderPrivate::*)(), int)', which Qt's source does not "
        "mark for use from outside Qt and has no code for that could be "
        "taken.")

  @staticmethod
  def tryUnwindParseStack(*__, **_) -> Never:
    """
    Qt's 'int
    QXmlSimpleReaderPrivate::tryUnwindParseStack(ParseState::ParseFunction
    func)': takes or gives a type that cannot be passed yet: bool
    (QXmlSimpleReaderPrivate::*)().
    """
    raise NotImplementedError(
        "'QXmlSimpleReaderPrivate.tryUnwindParseStack' has no cute function "
        "yet. Qt's 'int "
        "QXmlSimpleReaderPrivate::tryUnwindParseStack(ParseState::ParseFunct"
        "ion func)': takes or gives a type that cannot be passed yet: bool "
        "(QXmlSimpleReaderPrivate::*)().")

  @staticmethod
  def unexpectedEof(*__, **_) -> Never:
    """
    Qt's 'void QXmlSimpleReaderPrivate::unexpectedEof(ParseFunction where,
    int state)': takes or gives a type that cannot be passed yet: bool
    (QXmlSimpleReaderPrivate::*)().
    """
    raise NotImplementedError(
        "'QXmlSimpleReaderPrivate.unexpectedEof' has no cute function yet. "
        "Qt's 'void QXmlSimpleReaderPrivate::unexpectedEof(ParseFunction "
        "where, int state)': takes or gives a type that cannot be passed "
        "yet: bool (QXmlSimpleReaderPrivate::*)().")
