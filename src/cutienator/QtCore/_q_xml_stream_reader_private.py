"""
QXmlStreamReaderPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCore/6.12.0/QtCore/private/qxmlstream_p.h, Qt 6.12.0. Changes made here
#  are lost.
#
#  Qt means QXmlStreamReaderPrivate to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

import ctypes
from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.keenum import Kee
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, CuteNum, MetaCute, WAIT
from ..occult import Rituals
from . import QList, QStringConverter, QXmlStreamGrammar
from . import QXmlStreamPrivateTagStack, QXmlStreamReader, QtPrivate

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from . import QByteArray, QChar, QLatin1String
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QByteArray = WAIT['QByteArray']
  QChar = WAIT['QChar']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QXmlStreamReaderPrivate(QXmlStreamGrammar, QXmlStreamPrivateTagStack):
  """
  The cute side of Qt's QXmlStreamReaderPrivate: a plain Python object
  standing in front of one C++ QXmlStreamReaderPrivate.

  It is built on the cute 'QXmlStreamGrammar', as Qt's
  QXmlStreamReaderPrivate is built on Qt's QXmlStreamGrammar, and has
  everything that class has. It is built on the cute
  'QXmlStreamPrivateTagStack' as well, as Qt's QXmlStreamReaderPrivate is
  built on Qt's QXmlStreamPrivateTagStack too, and has everything that class
  has.

  What exists
  -----------

  Every function of Qt's QXmlStreamReaderPrivate that has a ritual and that
  Python can call so far, 40 names in all: 'q_func', 'init',
  'appendDataWithEncoding', 'referenceEntity', 'isValidToken',
  'resolvePublicNamespaces', 'resolveDtd', 'resolveCharRef', 'startDocument',
  'resume', 'entitiesMustBeDeclared', 'reallocateStack', 'sym',
  'clearTextBuffer', 'symString', 'symView', 'symName', 'symPrefix',
  'clearSym', 'filterCarriageReturn', 'getChar', 'peekChar', 'putChar',
  'putString', 'putStringLiteral', 'putReplacement',
  'putReplacementInAttributeValue', 'getChar_helper', 'scanUntil',
  'scanString', 'injectToken', 'resolveUndeclaredEntity',
  'fastScanLiteralContent', 'fastScanSpace', 'fastScanContentCharList',
  'fastScanName', 'fastScanNMTOKEN', 'raiseError', 'raiseWellFormedError',
  'raiseNamePrefixTooLongError'. It can be made from Python, in 1 way; see
  '__init__'. The data members of Qt's QXmlStreamReaderPrivate that Python
  can read are attributes, 61 in all: 'q_ptr', 'dataInfo', 'rawReadBuffer',
  'nbytesread', 'readBuffer', 'readBufferPos', 'entityExpansionLimit',
  'entityLength', 'device', 'deleteDevice', 'atEnd', 'currentContext',
  'foundDTD', 'type', 'error', 'errorString', 'unresolvedEntity',
  'lineNumber', 'lastLineStart', 'characterOffset', 'attributes', 'scanDtd',
  'lastAttributeValue', 'lastAttributeIsCData', 'publicNotationDeclarations',
  'publicNamespaceDeclarations', 'publicEntityDeclarations', 'text',
  'prefix', 'namespaceUri', 'qualifiedName', 'name',
  'processingInstructionTarget', 'processingInstructionData', 'dtdName',
  'dtdPublicId', 'dtdSystemId', 'documentVersion', 'documentEncoding',
  'isEmptyElement', 'isWhitespace', 'isCDATA', 'standalone',
  'hasCheckedStartDocument', 'normalizeLiterals', 'hasSeenTag',
  'inParseEntity', 'referenceToUnparsedEntityDetected',
  'referenceToParameterEntityDetected', 'hasExternalDtdSubset',
  'lockEncoding', 'namespaceProcessing', 'hasStandalone', 'resumeReduction',
  'tos', 'stack_size', 'sym_stack', 'textBuffer', 'token', 'token_char',
  'entityResolver'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'const QXmlStreamReader *QXmlStreamReaderPrivate::q_func() const':
    takes in Python what 'QXmlStreamReader
    *QXmlStreamReaderPrivate::q_func()' takes.
  - Qt's 'QXmlStreamReaderPrivate::~QXmlStreamReaderPrivate()': the
    destructor: Python never removes a C++ QXmlStreamReaderPrivate.
  - Qt's 'void QXmlStreamReaderPrivate::setType(const
    QXmlStreamReader::TokenType t)': takes a type Python has no way to hand
    over yet.

  What has no ritual
  ------------------

  17 of the 65 functions Qt declares: 9 leans on 'QXmlStreamGrammar; 3 cannot
  be called and cannot be called through the meta-object and cannot be
  copied; 3 Qt's library has no name for it, and its code in Qt's source does
  not compile apart from its file; 1 the compiler refuses its ritual as it
  would be written here; 1 leans on 'QXmlStreamReaderPrivate.

  What to expect
  --------------

  - The C++ QXmlStreamReaderPrivate is created at the first use, not by
    'QXmlStreamReaderPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QXmlStreamReaderPrivate.
  - Each name of Qt's QXmlStreamReaderPrivate that has no cute function yet,
    'checkPublicLiteral', 'checkStartDocument', 'checkToken', 'consumeRule',
    'namespaceForPrefix', 'parse', 'parseEntity', 'parseError', 'resolveTag',
    'scanAfterDefaultDecl', 'scanAfterLangleBang', 'scanAttType',
    'scanNData', 'scanPublicOrSystem', 'setType', 'symQName', 'write', holds
    a function that raises 'NotImplementedError', and its docstring says why.
  """

  #  The enums Qt writes inside QXmlStreamReaderPrivate, each a class in here
  #  as in C++, and the names Qt has for the combinations of its flags enums.

  class XmlContext(CuteNum, scoped=True):
    """
    The enum 'QXmlStreamReaderPrivate::XmlContext' of Qt, with the 2 names Qt
    gives in it. C++ keeps these names inside the enum, so the class that
    holds the enum does not have them.
    """

    Prolog = Kee[int](0)
    Body = Kee[int](1)

  #  The classes Qt writes inside QXmlStreamReaderPrivate, each a class in
  #  here as in C++.

  class Attribute(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QXmlStreamReaderPrivate::Attribute: a plain Python
    object standing in front of one C++ QXmlStreamReaderPrivate::Attribute.

    C++ hands a QXmlStreamReaderPrivate::Attribute around as a copy, so every
    C++ QXmlStreamReaderPrivate::Attribute behind a cute one is Python's own:
    it is removed, by the ritual named in '__delete_ritual__', when the cute
    object goes.

    What exists
    -----------

    No function of Qt's QXmlStreamReaderPrivate::Attribute yet. It can be
    made from Python, in 2 ways; see '__init__'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QXmlStreamReaderPrivate::Attribute::~Attribute()': the
      destructor: Python removes its C++ QXmlStreamReaderPrivate::Attribute
      by it, and has no other use for it.
    - Qt's 'reads the data member Value
      QXmlStreamReaderPrivate::Attribute::key': names
      'QXmlStreamReaderPrivate::Value', which stands beside this class inside
      'QXmlStreamReaderPrivate' and cannot be named from here.
    - Qt's 'reads the data member Value
      QXmlStreamReaderPrivate::Attribute::value': names
      'QXmlStreamReaderPrivate::Value', which stands beside this class inside
      'QXmlStreamReaderPrivate' and cannot be named from here.

    What to expect
    --------------

    - The C++ QXmlStreamReaderPrivate::Attribute is created at the first use,
      not by 'QXmlStreamReaderPrivate::Attribute(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QXmlStreamReaderPrivate::Attribute back gives a
      copy the ritual made for Python, in a new cute
      QXmlStreamReaderPrivate::Attribute.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QXmlStreamReaderPrivate::Attribute'

    #  Qt's '~QXmlStreamReaderPrivate::Attribute()'. Naming it makes this a
    #  value class: Python owns every C++ QXmlStreamReaderPrivate::Attribute
    #  behind a cute one, and removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN23QXmlStreamReaderPrivate9AttributeD1Ev'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> Attribute:
      """
      Gives a new QXmlStreamReaderPrivate::Attribute made by Qt's copy
      constructor: a C++ QXmlStreamReaderPrivate::Attribute of its own, which
      Python owns, holding what this one holds.
      """
      return QXmlStreamReaderPrivate.Attribute(self)

    def __deepcopy__(self, memo: dict) -> Attribute:
      """As '__copy__': C++ copies a QXmlStreamReaderPrivate::Attribute whole."""
      return QXmlStreamReaderPrivate.Attribute(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QXmlStreamReaderPrivate::Attribute::Attribute()', which is called at
      the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qxmlstreamreaderprivate-attribute.html#Attribute
      """
      #  QXmlStreamReaderPrivate::Attribute::Attribute()
      self._noteCreation(
          QXmlStreamReaderPrivate.Attribute, lambda: Rituals.callFrom(
              'QtCore', 'ritual_ZN23QXmlStreamReaderPrivate9AttributeC1Ev',
          ))

    @overload(THIS)
    def __init__(self, other: QXmlStreamReaderPrivate.Attribute) -> None:
      """
      Notes what was given, for Qt's
      'QXmlStreamReaderPrivate::Attribute::Attribute(const
      QXmlStreamReaderPrivate::Attribute &other)', which is called at the
      first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qxmlstreamreaderprivate-attribute.html#Attribute

      Parameters
      ----------

      other : QXmlStreamReaderPrivate.Attribute
        Passed on as a value: Qt reads the C++
        QXmlStreamReaderPrivate::Attribute, which stays Python's own.
      """
      #  QXmlStreamReaderPrivate::Attribute::Attribute(const
      #      QXmlStreamReaderPrivate::Attribute &other)
      self._noteCreation(
          QXmlStreamReaderPrivate.Attribute, lambda: Rituals.callFrom(
              'QtCore',
              'ritual_ZN23QXmlStreamReaderPrivate9AttributeC1ERKS0_',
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

  class BufferAndEncoding(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QXmlStreamReaderPrivate::BufferAndEncoding: a plain
    Python object standing in front of one C++
    QXmlStreamReaderPrivate::BufferAndEncoding.

    C++ hands a QXmlStreamReaderPrivate::BufferAndEncoding around as a copy,
    so every C++ QXmlStreamReaderPrivate::BufferAndEncoding behind a cute one
    is Python's own: it is removed, by the ritual named in
    '__delete_ritual__', when the cute object goes.

    What exists
    -----------

    No function of Qt's QXmlStreamReaderPrivate::BufferAndEncoding yet. It
    can be made from Python, in 3 ways; see '__init__'. The data members of
    Qt's QXmlStreamReaderPrivate::BufferAndEncoding that Python can read are
    attributes, 2 in all: 'buffer', 'encoding'; see the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's
      'QXmlStreamReaderPrivate::BufferAndEncoding::~BufferAndEncoding()': the
      destructor: Python removes its C++
      QXmlStreamReaderPrivate::BufferAndEncoding by it, and has no other use
      for it.
    - Qt's 'writes the data member QStringDecoder::Encoding
      QXmlStreamReaderPrivate::BufferAndEncoding::encoding': names the enum
      'QStringDecoder::Encoding', whose class cannot be named here.

    What to expect
    --------------

    - The C++ QXmlStreamReaderPrivate::BufferAndEncoding is created at the
      first use, not by 'QXmlStreamReaderPrivate::BufferAndEncoding(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QXmlStreamReaderPrivate::BufferAndEncoding back
      gives a copy the ritual made for Python, in a new cute
      QXmlStreamReaderPrivate::BufferAndEncoding.
    """

    #  The cute classes this class names and is not built on. Each waits
    #  until it is made; see 'WAIT'. A type checker reads the imports at the
    #  top of the file instead.
    if not TYPE_CHECKING:
      QByteArray = WAIT['QByteArray']

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QXmlStreamReaderPrivate::BufferAndEncoding'

    #  Qt's '~QXmlStreamReaderPrivate::BufferAndEncoding()'. Naming it makes
    #  this a value class: Python owns every C++
    #  QXmlStreamReaderPrivate::BufferAndEncoding behind a cute one, and
    #  removes it by this ritual.
    __delete_ritual__ = (
        'ritual_ZN23QXmlStreamReaderPrivate17BufferAndEncodingD1Ev')

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QXmlStreamReaderPrivate::BufferAndEncoding,
    #  each read and written by rituals of its own. A member that is a value
    #  of a class is read in place: what reading it gives stands for the
    #  member itself, so a change made through it changes this object, as in
    #  C++. One that cannot be changed has no function writing it, and
    #  writing it is refused.
    buffer = Field()
    encoding = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @buffer.GET
    def _getBuffer(self) -> QByteArray:
      """
      Reads Qt's data member 'QByteArray
      QXmlStreamReaderPrivate::BufferAndEncoding::buffer' in place: what it
      gives stands for the member itself, and a change made through it
      changes this QXmlStreamReaderPrivate::BufferAndEncoding. It keeps this
      object alive while it is held.
      """
      #  reads the data member QByteArray
      #      QXmlStreamReaderPrivate::BufferAndEncoding::buffer
      address = self.uglySide.call(
          'ritual_get_23QXmlStreamReaderPrivate17BufferAndEncoding6buffer',
      )
      from . import QByteArray
      return QByteArray._cuteInside(address, self)

    @encoding.GET
    def _getEncoding(self) -> QStringConverter.Encoding:
      """
      Reads Qt's data member 'QStringDecoder::Encoding
      QXmlStreamReaderPrivate::BufferAndEncoding::encoding'.
      """
      #  reads the data member QStringDecoder::Encoding
      #      QXmlStreamReaderPrivate::BufferAndEncoding::encoding
      return QStringConverter.Encoding(self.uglySide.call(
          'ritual_get_23QXmlStreamReaderPrivate17BufferAndEncoding8encoding',
      ))

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @buffer.SET
    def _setBuffer(self, value: QByteArray) -> None:
      """
      Writes Qt's data member 'QByteArray
      QXmlStreamReaderPrivate::BufferAndEncoding::buffer'. Anything but what
      the member holds is refused with 'TypeException'.
      """
      from . import QByteArray
      if not isinstance(value, QByteArray):
        raise TypeException('buffer', value, QByteArray)
      #  writes the data member QByteArray
      #      QXmlStreamReaderPrivate::BufferAndEncoding::buffer
      self.uglySide.call(
          'ritual_set_23QXmlStreamReaderPrivate17BufferAndEncoding6buffer',
          self._valueOf(value),
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> BufferAndEncoding:
      """
      Gives a new QXmlStreamReaderPrivate::BufferAndEncoding made by Qt's
      copy constructor: a C++ QXmlStreamReaderPrivate::BufferAndEncoding of
      its own, which Python owns, holding what this one holds.
      """
      return QXmlStreamReaderPrivate.BufferAndEncoding(self)

    def __deepcopy__(self, memo: dict) -> BufferAndEncoding:
      """As '__copy__': C++ copies a QXmlStreamReaderPrivate::BufferAndEncoding whole."""
      return QXmlStreamReaderPrivate.BufferAndEncoding(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QXmlStreamReaderPrivate::BufferAndEncoding::BufferAndEncoding()',
      which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qxmlstreamreaderprivate-bufferandencoding.html
      """
      #  QXmlStreamReaderPrivate::BufferAndEncoding::BufferAndEncoding()
      self._noteCreation(
          QXmlStreamReaderPrivate.BufferAndEncoding,
          lambda: Rituals.callFrom(
              'QtCore',
              'ritual_ZN23QXmlStreamReaderPrivate17BufferAndEncodingC1Ev',
          ))

    @overload(QByteArray, QStringConverter.Encoding)
    def __init__(self, b: QByteArray, e: QStringConverter.Encoding) -> None:
      """
      Notes what was given, for Qt's
      'QXmlStreamReaderPrivate::BufferAndEncoding::BufferAndEncoding(const
      QByteArray &b, QStringDecoder::Encoding e)', which is called at the
      first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qxmlstreamreaderprivate-bufferandencoding.html

      Parameters
      ----------

      b : QByteArray
        Passed on as a value: Qt reads the C++ QByteArray, which stays
        Python's own.

      e : QStringConverter.Encoding
        Passed on as its number.
      """
      #  QXmlStreamReaderPrivate::BufferAndEncoding::BufferAndEncoding(const
      #      QByteArray &b, QStringDecoder::Encoding e)
      self._noteCreation(
          QXmlStreamReaderPrivate.BufferAndEncoding,
          lambda: Rituals.callFrom(
              'QtCore',
              'ritual_ZN23QXmlStreamReaderPrivate17BufferAndEncodingC1ERK10'
              'QByteArrayN16QStringConverter8EncodingE',
              self._valueOf(b), e.value,
          ))

    @overload(THIS)
    def __init__(
        self,
        other: QXmlStreamReaderPrivate.BufferAndEncoding,
    ) -> None:
      """
      Notes what was given, for Qt's
      'QXmlStreamReaderPrivate::BufferAndEncoding::BufferAndEncoding(const
      QXmlStreamReaderPrivate::BufferAndEncoding &other)', which is called at
      the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qxmlstreamreaderprivate-bufferandencoding.html

      Parameters
      ----------

      other : QXmlStreamReaderPrivate.BufferAndEncoding
        Passed on as a value: Qt reads the C++
        QXmlStreamReaderPrivate::BufferAndEncoding, which stays Python's own.
      """
      #  QXmlStreamReaderPrivate::BufferAndEncoding::BufferAndEncoding(const
      #      QXmlStreamReaderPrivate::BufferAndEncoding &other)
      self._noteCreation(
          QXmlStreamReaderPrivate.BufferAndEncoding,
          lambda: Rituals.callFrom(
              'QtCore',
              'ritual_ZN23QXmlStreamReaderPrivate17BufferAndEncodingC1ERKS0'
              '_',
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

  #  Qt's 'QList<QXmlStreamReaderPrivate::BufferAndEncoding>': the list of
  #  QXmlStreamReaderPrivate::BufferAndEncoding, which
  #  'QList[BufferAndEncoding]' gives. It is made here, so that there is one
  #  as soon as there can be a QXmlStreamReaderPrivate::BufferAndEncoding.
  QList.createSpecialization(
      BufferAndEncoding, 'value',
      make='ritual_list_make_QXmlStreamReaderPrivate__BufferAndEncoding',
      add='ritual_list_add_QXmlStreamReaderPrivate__BufferAndEncoding',
      size='ritual_list_size_QXmlStreamReaderPrivate__BufferAndEncoding',
      at='ritual_list_at_QXmlStreamReaderPrivate__BufferAndEncoding',
      drop='ritual_list_drop_QXmlStreamReaderPrivate__BufferAndEncoding',
  )

  class DtdAttribute(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QXmlStreamReaderPrivate::DtdAttribute: a plain
    Python object standing in front of one C++
    QXmlStreamReaderPrivate::DtdAttribute.

    C++ hands a QXmlStreamReaderPrivate::DtdAttribute around as a copy, so
    every C++ QXmlStreamReaderPrivate::DtdAttribute behind a cute one is
    Python's own: it is removed, by the ritual named in '__delete_ritual__',
    when the cute object goes.

    What exists
    -----------

    No function of Qt's QXmlStreamReaderPrivate::DtdAttribute yet. It can be
    made from Python, in 2 ways; see '__init__'. The data members of Qt's
    QXmlStreamReaderPrivate::DtdAttribute that Python can read are
    attributes, 7 in all: 'tagName', 'attributeQualifiedName',
    'attributePrefix', 'attributeName', 'defaultValue', 'isCDATA',
    'isNamespaceAttribute'; see the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QXmlStreamReaderPrivate::DtdAttribute::~DtdAttribute()': the
      destructor: Python removes its C++
      QXmlStreamReaderPrivate::DtdAttribute by it, and has no other use for
      it.

    What to expect
    --------------

    - The C++ QXmlStreamReaderPrivate::DtdAttribute is created at the first
      use, not by 'QXmlStreamReaderPrivate::DtdAttribute(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QXmlStreamReaderPrivate::DtdAttribute back gives a
      copy the ritual made for Python, in a new cute
      QXmlStreamReaderPrivate::DtdAttribute.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QXmlStreamReaderPrivate::DtdAttribute'

    #  Qt's '~QXmlStreamReaderPrivate::DtdAttribute()'. Naming it makes this
    #  a value class: Python owns every C++
    #  QXmlStreamReaderPrivate::DtdAttribute behind a cute one, and removes
    #  it by this ritual.
    __delete_ritual__ = (
        'ritual_ZN23QXmlStreamReaderPrivate12DtdAttributeD1Ev')

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QXmlStreamReaderPrivate::DtdAttribute, each
    #  read and written by rituals of its own. A member that is a value of a
    #  class is read in place: what reading it gives stands for the member
    #  itself, so a change made through it changes this object, as in C++.
    #  One that cannot be changed has no function writing it, and writing it
    #  is refused.
    tagName = Field()
    attributeQualifiedName = Field()
    attributePrefix = Field()
    attributeName = Field()
    defaultValue = Field()
    isCDATA = Field()
    isNamespaceAttribute = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @tagName.GET
    def _getTagName(self) -> QtPrivate.XmlStringRef:
      """
      Reads Qt's data member 'QXmlStreamReaderPrivate::XmlStringRef
      QXmlStreamReaderPrivate::DtdAttribute::tagName' in place: what it gives
      stands for the member itself, and a change made through it changes this
      QXmlStreamReaderPrivate::DtdAttribute. It keeps this object alive while
      it is held.
      """
      #  reads the data member XmlStringRef
      #      QXmlStreamReaderPrivate::DtdAttribute::tagName
      address = self.uglySide.call(
          'ritual_get_23QXmlStreamReaderPrivate12DtdAttribute7tagName',
      )
      return QtPrivate.XmlStringRef._cuteInside(address, self)

    @attributeQualifiedName.GET
    def _getAttributeQualifiedName(self) -> QtPrivate.XmlStringRef:
      """
      Reads Qt's data member 'QXmlStreamReaderPrivate::XmlStringRef
      QXmlStreamReaderPrivate::DtdAttribute::attributeQualifiedName' in
      place: what it gives stands for the member itself, and a change made
      through it changes this QXmlStreamReaderPrivate::DtdAttribute. It keeps
      this object alive while it is held.
      """
      #  reads the data member XmlStringRef
      #      QXmlStreamReaderPrivate::DtdAttribute::attributeQualifiedName
      address = self.uglySide.call(
          'ritual_get_23QXmlStreamReaderPrivate12DtdAttribute22attributeQua'
          'lifiedName',
      )
      return QtPrivate.XmlStringRef._cuteInside(address, self)

    @attributePrefix.GET
    def _getAttributePrefix(self) -> QtPrivate.XmlStringRef:
      """
      Reads Qt's data member 'QXmlStreamReaderPrivate::XmlStringRef
      QXmlStreamReaderPrivate::DtdAttribute::attributePrefix' in place: what
      it gives stands for the member itself, and a change made through it
      changes this QXmlStreamReaderPrivate::DtdAttribute. It keeps this
      object alive while it is held.
      """
      #  reads the data member XmlStringRef
      #      QXmlStreamReaderPrivate::DtdAttribute::attributePrefix
      address = self.uglySide.call(
          'ritual_get_23QXmlStreamReaderPrivate12DtdAttribute15attributePre'
          'fix',
      )
      return QtPrivate.XmlStringRef._cuteInside(address, self)

    @attributeName.GET
    def _getAttributeName(self) -> QtPrivate.XmlStringRef:
      """
      Reads Qt's data member 'QXmlStreamReaderPrivate::XmlStringRef
      QXmlStreamReaderPrivate::DtdAttribute::attributeName' in place: what it
      gives stands for the member itself, and a change made through it
      changes this QXmlStreamReaderPrivate::DtdAttribute. It keeps this
      object alive while it is held.
      """
      #  reads the data member XmlStringRef
      #      QXmlStreamReaderPrivate::DtdAttribute::attributeName
      address = self.uglySide.call(
          'ritual_get_23QXmlStreamReaderPrivate12DtdAttribute13attributeNam'
          'e',
      )
      return QtPrivate.XmlStringRef._cuteInside(address, self)

    @defaultValue.GET
    def _getDefaultValue(self) -> QtPrivate.XmlStringRef:
      """
      Reads Qt's data member 'QXmlStreamReaderPrivate::XmlStringRef
      QXmlStreamReaderPrivate::DtdAttribute::defaultValue' in place: what it
      gives stands for the member itself, and a change made through it
      changes this QXmlStreamReaderPrivate::DtdAttribute. It keeps this
      object alive while it is held.
      """
      #  reads the data member XmlStringRef
      #      QXmlStreamReaderPrivate::DtdAttribute::defaultValue
      address = self.uglySide.call(
          'ritual_get_23QXmlStreamReaderPrivate12DtdAttribute12defaultValue',
      )
      return QtPrivate.XmlStringRef._cuteInside(address, self)

    @isCDATA.GET
    def _getIsCDATA(self) -> bool:
      """
      Reads Qt's data member 'bool
      QXmlStreamReaderPrivate::DtdAttribute::isCDATA'.
      """
      #  reads the data member bool
      #      QXmlStreamReaderPrivate::DtdAttribute::isCDATA
      return self.uglySide.call(
          'ritual_get_23QXmlStreamReaderPrivate12DtdAttribute7isCDATA',
      )

    @isNamespaceAttribute.GET
    def _getIsNamespaceAttribute(self) -> bool:
      """
      Reads Qt's data member 'bool
      QXmlStreamReaderPrivate::DtdAttribute::isNamespaceAttribute'.
      """
      #  reads the data member bool
      #      QXmlStreamReaderPrivate::DtdAttribute::isNamespaceAttribute
      return self.uglySide.call(
          'ritual_get_23QXmlStreamReaderPrivate12DtdAttribute20isNamespaceA'
          'ttribute',
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @tagName.SET
    def _setTagName(self, value: QtPrivate.XmlStringRef) -> None:
      """
      Writes Qt's data member 'QXmlStreamReaderPrivate::XmlStringRef
      QXmlStreamReaderPrivate::DtdAttribute::tagName'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      if not isinstance(value, QtPrivate.XmlStringRef):
        raise TypeException('tagName', value, QtPrivate.XmlStringRef)
      #  writes the data member XmlStringRef
      #      QXmlStreamReaderPrivate::DtdAttribute::tagName
      self.uglySide.call(
          'ritual_set_23QXmlStreamReaderPrivate12DtdAttribute7tagName',
          self._valueOf(value),
      )

    @attributeQualifiedName.SET
    def _setAttributeQualifiedName(
        self,
        value: QtPrivate.XmlStringRef,
    ) -> None:
      """
      Writes Qt's data member 'QXmlStreamReaderPrivate::XmlStringRef
      QXmlStreamReaderPrivate::DtdAttribute::attributeQualifiedName'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, QtPrivate.XmlStringRef):
        raise TypeException(
            'attributeQualifiedName', value, QtPrivate.XmlStringRef)
      #  writes the data member XmlStringRef
      #      QXmlStreamReaderPrivate::DtdAttribute::attributeQualifiedName
      self.uglySide.call(
          'ritual_set_23QXmlStreamReaderPrivate12DtdAttribute22attributeQua'
          'lifiedName',
          self._valueOf(value),
      )

    @attributePrefix.SET
    def _setAttributePrefix(self, value: QtPrivate.XmlStringRef) -> None:
      """
      Writes Qt's data member 'QXmlStreamReaderPrivate::XmlStringRef
      QXmlStreamReaderPrivate::DtdAttribute::attributePrefix'. Anything but
      what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, QtPrivate.XmlStringRef):
        raise TypeException('attributePrefix', value, QtPrivate.XmlStringRef)
      #  writes the data member XmlStringRef
      #      QXmlStreamReaderPrivate::DtdAttribute::attributePrefix
      self.uglySide.call(
          'ritual_set_23QXmlStreamReaderPrivate12DtdAttribute15attributePre'
          'fix',
          self._valueOf(value),
      )

    @attributeName.SET
    def _setAttributeName(self, value: QtPrivate.XmlStringRef) -> None:
      """
      Writes Qt's data member 'QXmlStreamReaderPrivate::XmlStringRef
      QXmlStreamReaderPrivate::DtdAttribute::attributeName'. Anything but
      what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, QtPrivate.XmlStringRef):
        raise TypeException('attributeName', value, QtPrivate.XmlStringRef)
      #  writes the data member XmlStringRef
      #      QXmlStreamReaderPrivate::DtdAttribute::attributeName
      self.uglySide.call(
          'ritual_set_23QXmlStreamReaderPrivate12DtdAttribute13attributeNam'
          'e',
          self._valueOf(value),
      )

    @defaultValue.SET
    def _setDefaultValue(self, value: QtPrivate.XmlStringRef) -> None:
      """
      Writes Qt's data member 'QXmlStreamReaderPrivate::XmlStringRef
      QXmlStreamReaderPrivate::DtdAttribute::defaultValue'. Anything but what
      the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, QtPrivate.XmlStringRef):
        raise TypeException('defaultValue', value, QtPrivate.XmlStringRef)
      #  writes the data member XmlStringRef
      #      QXmlStreamReaderPrivate::DtdAttribute::defaultValue
      self.uglySide.call(
          'ritual_set_23QXmlStreamReaderPrivate12DtdAttribute12defaultValue',
          self._valueOf(value),
      )

    @isCDATA.SET
    def _setIsCDATA(self, value: bool) -> None:
      """
      Writes Qt's data member 'bool
      QXmlStreamReaderPrivate::DtdAttribute::isCDATA'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      if not isinstance(value, bool):
        raise TypeException('isCDATA', value, bool)
      #  writes the data member bool
      #      QXmlStreamReaderPrivate::DtdAttribute::isCDATA
      self.uglySide.call(
          'ritual_set_23QXmlStreamReaderPrivate12DtdAttribute7isCDATA',
          value,
      )

    @isNamespaceAttribute.SET
    def _setIsNamespaceAttribute(self, value: bool) -> None:
      """
      Writes Qt's data member 'bool
      QXmlStreamReaderPrivate::DtdAttribute::isNamespaceAttribute'. Anything
      but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, bool):
        raise TypeException('isNamespaceAttribute', value, bool)
      #  writes the data member bool
      #      QXmlStreamReaderPrivate::DtdAttribute::isNamespaceAttribute
      self.uglySide.call(
          'ritual_set_23QXmlStreamReaderPrivate12DtdAttribute20isNamespaceA'
          'ttribute',
          value,
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> DtdAttribute:
      """
      Gives a new QXmlStreamReaderPrivate::DtdAttribute made by Qt's copy
      constructor: a C++ QXmlStreamReaderPrivate::DtdAttribute of its own,
      which Python owns, holding what this one holds.
      """
      return QXmlStreamReaderPrivate.DtdAttribute(self)

    def __deepcopy__(self, memo: dict) -> DtdAttribute:
      """As '__copy__': C++ copies a QXmlStreamReaderPrivate::DtdAttribute whole."""
      return QXmlStreamReaderPrivate.DtdAttribute(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QXmlStreamReaderPrivate::DtdAttribute::DtdAttribute()', which is
      called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qxmlstreamreaderprivate-dtdattribute.html
      """
      #  QXmlStreamReaderPrivate::DtdAttribute::DtdAttribute()
      self._noteCreation(
          QXmlStreamReaderPrivate.DtdAttribute, lambda: Rituals.callFrom(
              'QtCore',
              'ritual_ZN23QXmlStreamReaderPrivate12DtdAttributeC1Ev',
          ))

    @overload(THIS)
    def __init__(self, other: QXmlStreamReaderPrivate.DtdAttribute) -> None:
      """
      Notes what was given, for Qt's
      'QXmlStreamReaderPrivate::DtdAttribute::DtdAttribute(const
      QXmlStreamReaderPrivate::DtdAttribute &other)', which is called at the
      first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qxmlstreamreaderprivate-dtdattribute.html

      Parameters
      ----------

      other : QXmlStreamReaderPrivate.DtdAttribute
        Passed on as a value: Qt reads the C++
        QXmlStreamReaderPrivate::DtdAttribute, which stays Python's own.
      """
      #  QXmlStreamReaderPrivate::DtdAttribute::DtdAttribute(const
      #      QXmlStreamReaderPrivate::DtdAttribute &other)
      self._noteCreation(
          QXmlStreamReaderPrivate.DtdAttribute, lambda: Rituals.callFrom(
              'QtCore',
              'ritual_ZN23QXmlStreamReaderPrivate12DtdAttributeC1ERKS0_',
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

  class Entity(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QXmlStreamReaderPrivate::Entity: a plain Python
    object standing in front of one C++ QXmlStreamReaderPrivate::Entity.

    C++ hands a QXmlStreamReaderPrivate::Entity around as a copy, so every
    C++ QXmlStreamReaderPrivate::Entity behind a cute one is Python's own: it
    is removed, by the ritual named in '__delete_ritual__', when the cute
    object goes.

    What exists
    -----------

    Every function of Qt's QXmlStreamReaderPrivate::Entity that has a ritual
    and that Python can call so far, 1 name in all: 'createLiteral'. It can
    be made from Python, in 3 ways; see '__init__'. The data members of Qt's
    QXmlStreamReaderPrivate::Entity that Python can read are attributes, 7 in
    all: 'name', 'value', 'external', 'unparsed', 'literal', 'hasBeenParsed',
    'isCurrentlyReferenced'; see the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QXmlStreamReaderPrivate::Entity::~Entity()': the destructor:
      Python removes its C++ QXmlStreamReaderPrivate::Entity by it, and has
      no other use for it.

    What to expect
    --------------

    - The C++ QXmlStreamReaderPrivate::Entity is created at the first use,
      not by 'QXmlStreamReaderPrivate::Entity(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QXmlStreamReaderPrivate::Entity back gives a copy
      the ritual made for Python, in a new cute
      QXmlStreamReaderPrivate::Entity.
    """

    #  The cute classes this class names and is not built on. Each waits
    #  until it is made; see 'WAIT'. A type checker reads the imports at the
    #  top of the file instead.
    if not TYPE_CHECKING:
      QLatin1String = WAIT['QLatin1String']

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @staticmethod
    @overload(QLatin1String, QLatin1String)
    def createLiteral(
        name: QLatin1String,
        value: QLatin1String,
    ) -> QXmlStreamReaderPrivate.Entity:
      """
      Calls Qt's 'Entity
      QXmlStreamReaderPrivate::Entity::createLiteral(QLatin1StringView name,
      QLatin1StringView value)'.

      Qt's own words:
      https://doc.qt.io/qt-6/qxmlstreamreaderprivate-entity.html

      Parameters
      ----------

      name : QLatin1String
        Passed on as a value: Qt reads the C++ QLatin1String, which stays
        Python's own.

      value : QLatin1String
        Passed on as a value: Qt reads the C++ QLatin1String, which stays
        Python's own.

      Returns
      -------

      QXmlStreamReaderPrivate.Entity
        A new cute QXmlStreamReaderPrivate::Entity around the copy Qt gave
        back. Python owns it.
      """
      #  Entity
      #      QXmlStreamReaderPrivate::Entity::createLiteral(QLatin1StringView
      #      name, QLatin1StringView value)
      address = Rituals.callFrom(
          'QtCore',
          'ritual_ZN23QXmlStreamReaderPrivate6Entity13createLiteralE13QLati'
          'n1StringS1_',
          CuteMixin._valueOf(name), CuteMixin._valueOf(value),
      )
      return QXmlStreamReaderPrivate.Entity._cuteOwning(address)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QXmlStreamReaderPrivate::Entity'

    #  Qt's '~QXmlStreamReaderPrivate::Entity()'. Naming it makes this a
    #  value class: Python owns every C++ QXmlStreamReaderPrivate::Entity
    #  behind a cute one, and removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN23QXmlStreamReaderPrivate6EntityD1Ev'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QXmlStreamReaderPrivate::Entity, each read
    #  and written by rituals of its own. A member that is a value of a class
    #  is read in place: what reading it gives stands for the member itself,
    #  so a change made through it changes this object, as in C++. One that
    #  cannot be changed has no function writing it, and writing it is
    #  refused.
    name = Field()
    value = Field()
    external = Field()
    unparsed = Field()
    literal = Field()
    hasBeenParsed = Field()
    isCurrentlyReferenced = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @name.GET
    def _getName(self) -> str:
      """
      Reads Qt's data member 'QString QXmlStreamReaderPrivate::Entity::name'.
      """
      #  reads the data member QString QXmlStreamReaderPrivate::Entity::name
      return self.uglySide.call(
          'ritual_get_23QXmlStreamReaderPrivate6Entity4name',
      )

    @value.GET
    def _getValue(self) -> str:
      """
      Reads Qt's data member 'QString
      QXmlStreamReaderPrivate::Entity::value'.
      """
      #  reads the data member QString QXmlStreamReaderPrivate::Entity::value
      return self.uglySide.call(
          'ritual_get_23QXmlStreamReaderPrivate6Entity5value',
      )

    @external.GET
    def _getExternal(self) -> int:
      """
      Reads Qt's data member 'uint
      QXmlStreamReaderPrivate::Entity::external'.
      """
      #  reads the data member uint QXmlStreamReaderPrivate::Entity::external
      return self.uglySide.call(
          'ritual_get_23QXmlStreamReaderPrivate6Entity8external',
      )

    @unparsed.GET
    def _getUnparsed(self) -> int:
      """
      Reads Qt's data member 'uint
      QXmlStreamReaderPrivate::Entity::unparsed'.
      """
      #  reads the data member uint QXmlStreamReaderPrivate::Entity::unparsed
      return self.uglySide.call(
          'ritual_get_23QXmlStreamReaderPrivate6Entity8unparsed',
      )

    @literal.GET
    def _getLiteral(self) -> int:
      """
      Reads Qt's data member 'uint QXmlStreamReaderPrivate::Entity::literal'.
      """
      #  reads the data member uint QXmlStreamReaderPrivate::Entity::literal
      return self.uglySide.call(
          'ritual_get_23QXmlStreamReaderPrivate6Entity7literal',
      )

    @hasBeenParsed.GET
    def _getHasBeenParsed(self) -> int:
      """
      Reads Qt's data member 'uint
      QXmlStreamReaderPrivate::Entity::hasBeenParsed'.
      """
      #  reads the data member uint
      #      QXmlStreamReaderPrivate::Entity::hasBeenParsed
      return self.uglySide.call(
          'ritual_get_23QXmlStreamReaderPrivate6Entity13hasBeenParsed',
      )

    @isCurrentlyReferenced.GET
    def _getIsCurrentlyReferenced(self) -> int:
      """
      Reads Qt's data member 'uint
      QXmlStreamReaderPrivate::Entity::isCurrentlyReferenced'.
      """
      #  reads the data member uint
      #      QXmlStreamReaderPrivate::Entity::isCurrentlyReferenced
      return self.uglySide.call(
          'ritual_get_23QXmlStreamReaderPrivate6Entity21isCurrentlyReferenc'
          'ed',
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @name.SET
    def _setName(self, value: str) -> None:
      """
      Writes Qt's data member 'QString
      QXmlStreamReaderPrivate::Entity::name'. Anything but what the member
      holds is refused with 'TypeException'.
      """
      if not isinstance(value, str):
        raise TypeException('name', value, str)
      #  writes the data member QString QXmlStreamReaderPrivate::Entity::name
      self.uglySide.call(
          'ritual_set_23QXmlStreamReaderPrivate6Entity4name', value,
      )

    @value.SET
    def _setValue(self, value: str) -> None:
      """
      Writes Qt's data member 'QString
      QXmlStreamReaderPrivate::Entity::value'. Anything but what the member
      holds is refused with 'TypeException'.
      """
      if not isinstance(value, str):
        raise TypeException('value', value, str)
      #  writes the data member QString
      #      QXmlStreamReaderPrivate::Entity::value
      self.uglySide.call(
          'ritual_set_23QXmlStreamReaderPrivate6Entity5value', value,
      )

    @external.SET
    def _setExternal(self, value: int) -> None:
      """
      Writes Qt's data member 'uint
      QXmlStreamReaderPrivate::Entity::external'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('external', value, int)
      #  writes the data member uint
      #      QXmlStreamReaderPrivate::Entity::external
      self.uglySide.call(
          'ritual_set_23QXmlStreamReaderPrivate6Entity8external', value,
      )

    @unparsed.SET
    def _setUnparsed(self, value: int) -> None:
      """
      Writes Qt's data member 'uint
      QXmlStreamReaderPrivate::Entity::unparsed'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('unparsed', value, int)
      #  writes the data member uint
      #      QXmlStreamReaderPrivate::Entity::unparsed
      self.uglySide.call(
          'ritual_set_23QXmlStreamReaderPrivate6Entity8unparsed', value,
      )

    @literal.SET
    def _setLiteral(self, value: int) -> None:
      """
      Writes Qt's data member 'uint
      QXmlStreamReaderPrivate::Entity::literal'. Anything but what the member
      holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('literal', value, int)
      #  writes the data member uint QXmlStreamReaderPrivate::Entity::literal
      self.uglySide.call(
          'ritual_set_23QXmlStreamReaderPrivate6Entity7literal', value,
      )

    @hasBeenParsed.SET
    def _setHasBeenParsed(self, value: int) -> None:
      """
      Writes Qt's data member 'uint
      QXmlStreamReaderPrivate::Entity::hasBeenParsed'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('hasBeenParsed', value, int)
      #  writes the data member uint
      #      QXmlStreamReaderPrivate::Entity::hasBeenParsed
      self.uglySide.call(
          'ritual_set_23QXmlStreamReaderPrivate6Entity13hasBeenParsed',
          value,
      )

    @isCurrentlyReferenced.SET
    def _setIsCurrentlyReferenced(self, value: int) -> None:
      """
      Writes Qt's data member 'uint
      QXmlStreamReaderPrivate::Entity::isCurrentlyReferenced'. Anything but
      what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('isCurrentlyReferenced', value, int)
      #  writes the data member uint
      #      QXmlStreamReaderPrivate::Entity::isCurrentlyReferenced
      self.uglySide.call(
          'ritual_set_23QXmlStreamReaderPrivate6Entity21isCurrentlyReferenc'
          'ed',
          value,
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> Entity:
      """
      Gives a new QXmlStreamReaderPrivate::Entity made by Qt's copy
      constructor: a C++ QXmlStreamReaderPrivate::Entity of its own, which
      Python owns, holding what this one holds.
      """
      return QXmlStreamReaderPrivate.Entity(self)

    def __deepcopy__(self, memo: dict) -> Entity:
      """As '__copy__': C++ copies a QXmlStreamReaderPrivate::Entity whole."""
      return QXmlStreamReaderPrivate.Entity(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QXmlStreamReaderPrivate::Entity::Entity()', which is called at the
      first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qxmlstreamreaderprivate-entity.html#Entity
      """
      #  QXmlStreamReaderPrivate::Entity::Entity()
      self._noteCreation(
          QXmlStreamReaderPrivate.Entity, lambda: Rituals.callFrom(
              'QtCore', 'ritual_ZN23QXmlStreamReaderPrivate6EntityC1Ev',
          ))

    @overload(str, str)
    def __init__(self, name: str, value: str) -> None:
      """
      Notes what was given, for Qt's
      'QXmlStreamReaderPrivate::Entity::Entity(const QString &name, const
      QString &value)', which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qxmlstreamreaderprivate-entity.html#Entity

      Parameters
      ----------

      name : str
        Passed on as it is: a QString is made of it for the call.

      value : str
        Passed on as it is: a QString is made of it for the call.
      """
      #  QXmlStreamReaderPrivate::Entity::Entity(const QString &name, const
      #      QString &value)
      self._noteCreation(
          QXmlStreamReaderPrivate.Entity, lambda: Rituals.callFrom(
              'QtCore',
              'ritual_ZN23QXmlStreamReaderPrivate6EntityC1ERK7QStringS3_',
              name, value,
          ))

    @overload(THIS)
    def __init__(self, other: QXmlStreamReaderPrivate.Entity) -> None:
      """
      Notes what was given, for Qt's
      'QXmlStreamReaderPrivate::Entity::Entity(const
      QXmlStreamReaderPrivate::Entity &other)', which is called at the first
      use.

      Qt's own words:
      https://doc.qt.io/qt-6/qxmlstreamreaderprivate-entity.html#Entity

      Parameters
      ----------

      other : QXmlStreamReaderPrivate.Entity
        Passed on as a value: Qt reads the C++
        QXmlStreamReaderPrivate::Entity, which stays Python's own.
      """
      #  QXmlStreamReaderPrivate::Entity::Entity(const
      #      QXmlStreamReaderPrivate::Entity &other)
      self._noteCreation(
          QXmlStreamReaderPrivate.Entity, lambda: Rituals.callFrom(
              'QtCore', 'ritual_ZN23QXmlStreamReaderPrivate6EntityC1ERKS0_',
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

  class EntityDeclaration(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QXmlStreamReaderPrivate::EntityDeclaration: a plain
    Python object standing in front of one C++
    QXmlStreamReaderPrivate::EntityDeclaration.

    C++ hands a QXmlStreamReaderPrivate::EntityDeclaration around as a copy,
    so every C++ QXmlStreamReaderPrivate::EntityDeclaration behind a cute one
    is Python's own: it is removed, by the ritual named in
    '__delete_ritual__', when the cute object goes.

    What exists
    -----------

    Every function of Qt's QXmlStreamReaderPrivate::EntityDeclaration that
    has a ritual and that Python can call so far, 1 name in all: 'clear'. It
    can be made from Python, in 2 ways; see '__init__'. The data members of
    Qt's QXmlStreamReaderPrivate::EntityDeclaration that Python can read are
    attributes, 7 in all: 'name', 'notationName', 'publicId', 'systemId',
    'value', 'parameter', 'external'; see the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's
      'QXmlStreamReaderPrivate::EntityDeclaration::~EntityDeclaration()': the
      destructor: Python removes its C++
      QXmlStreamReaderPrivate::EntityDeclaration by it, and has no other use
      for it.

    What to expect
    --------------

    - The C++ QXmlStreamReaderPrivate::EntityDeclaration is created at the
      first use, not by 'QXmlStreamReaderPrivate::EntityDeclaration(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QXmlStreamReaderPrivate::EntityDeclaration back
      gives a copy the ritual made for Python, in a new cute
      QXmlStreamReaderPrivate::EntityDeclaration.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QXmlStreamReaderPrivate::EntityDeclaration'

    #  Qt's '~QXmlStreamReaderPrivate::EntityDeclaration()'. Naming it makes
    #  this a value class: Python owns every C++
    #  QXmlStreamReaderPrivate::EntityDeclaration behind a cute one, and
    #  removes it by this ritual.
    __delete_ritual__ = (
        'ritual_ZN23QXmlStreamReaderPrivate17EntityDeclarationD1Ev')

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QXmlStreamReaderPrivate::EntityDeclaration,
    #  each read and written by rituals of its own. A member that is a value
    #  of a class is read in place: what reading it gives stands for the
    #  member itself, so a change made through it changes this object, as in
    #  C++. One that cannot be changed has no function writing it, and
    #  writing it is refused.
    name = Field()
    notationName = Field()
    publicId = Field()
    systemId = Field()
    value = Field()
    parameter = Field()
    external = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @name.GET
    def _getName(self) -> QtPrivate.XmlStringRef:
      """
      Reads Qt's data member 'QXmlStreamReaderPrivate::XmlStringRef
      QXmlStreamReaderPrivate::EntityDeclaration::name' in place: what it
      gives stands for the member itself, and a change made through it
      changes this QXmlStreamReaderPrivate::EntityDeclaration. It keeps this
      object alive while it is held.
      """
      #  reads the data member XmlStringRef
      #      QXmlStreamReaderPrivate::EntityDeclaration::name
      address = self.uglySide.call(
          'ritual_get_23QXmlStreamReaderPrivate17EntityDeclaration4name',
      )
      return QtPrivate.XmlStringRef._cuteInside(address, self)

    @notationName.GET
    def _getNotationName(self) -> QtPrivate.XmlStringRef:
      """
      Reads Qt's data member 'QXmlStreamReaderPrivate::XmlStringRef
      QXmlStreamReaderPrivate::EntityDeclaration::notationName' in place:
      what it gives stands for the member itself, and a change made through
      it changes this QXmlStreamReaderPrivate::EntityDeclaration. It keeps
      this object alive while it is held.
      """
      #  reads the data member XmlStringRef
      #      QXmlStreamReaderPrivate::EntityDeclaration::notationName
      address = self.uglySide.call(
          'ritual_get_23QXmlStreamReaderPrivate17EntityDeclaration12notatio'
          'nName',
      )
      return QtPrivate.XmlStringRef._cuteInside(address, self)

    @publicId.GET
    def _getPublicId(self) -> QtPrivate.XmlStringRef:
      """
      Reads Qt's data member 'QXmlStreamReaderPrivate::XmlStringRef
      QXmlStreamReaderPrivate::EntityDeclaration::publicId' in place: what it
      gives stands for the member itself, and a change made through it
      changes this QXmlStreamReaderPrivate::EntityDeclaration. It keeps this
      object alive while it is held.
      """
      #  reads the data member XmlStringRef
      #      QXmlStreamReaderPrivate::EntityDeclaration::publicId
      address = self.uglySide.call(
          'ritual_get_23QXmlStreamReaderPrivate17EntityDeclaration8publicId',
      )
      return QtPrivate.XmlStringRef._cuteInside(address, self)

    @systemId.GET
    def _getSystemId(self) -> QtPrivate.XmlStringRef:
      """
      Reads Qt's data member 'QXmlStreamReaderPrivate::XmlStringRef
      QXmlStreamReaderPrivate::EntityDeclaration::systemId' in place: what it
      gives stands for the member itself, and a change made through it
      changes this QXmlStreamReaderPrivate::EntityDeclaration. It keeps this
      object alive while it is held.
      """
      #  reads the data member XmlStringRef
      #      QXmlStreamReaderPrivate::EntityDeclaration::systemId
      address = self.uglySide.call(
          'ritual_get_23QXmlStreamReaderPrivate17EntityDeclaration8systemId',
      )
      return QtPrivate.XmlStringRef._cuteInside(address, self)

    @value.GET
    def _getValue(self) -> QtPrivate.XmlStringRef:
      """
      Reads Qt's data member 'QXmlStreamReaderPrivate::XmlStringRef
      QXmlStreamReaderPrivate::EntityDeclaration::value' in place: what it
      gives stands for the member itself, and a change made through it
      changes this QXmlStreamReaderPrivate::EntityDeclaration. It keeps this
      object alive while it is held.
      """
      #  reads the data member XmlStringRef
      #      QXmlStreamReaderPrivate::EntityDeclaration::value
      address = self.uglySide.call(
          'ritual_get_23QXmlStreamReaderPrivate17EntityDeclaration5value',
      )
      return QtPrivate.XmlStringRef._cuteInside(address, self)

    @parameter.GET
    def _getParameter(self) -> bool:
      """
      Reads Qt's data member 'bool
      QXmlStreamReaderPrivate::EntityDeclaration::parameter'.
      """
      #  reads the data member bool
      #      QXmlStreamReaderPrivate::EntityDeclaration::parameter
      return self.uglySide.call(
          'ritual_get_23QXmlStreamReaderPrivate17EntityDeclaration9paramete'
          'r',
      )

    @external.GET
    def _getExternal(self) -> bool:
      """
      Reads Qt's data member 'bool
      QXmlStreamReaderPrivate::EntityDeclaration::external'.
      """
      #  reads the data member bool
      #      QXmlStreamReaderPrivate::EntityDeclaration::external
      return self.uglySide.call(
          'ritual_get_23QXmlStreamReaderPrivate17EntityDeclaration8external',
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @name.SET
    def _setName(self, value: QtPrivate.XmlStringRef) -> None:
      """
      Writes Qt's data member 'QXmlStreamReaderPrivate::XmlStringRef
      QXmlStreamReaderPrivate::EntityDeclaration::name'. Anything but what
      the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, QtPrivate.XmlStringRef):
        raise TypeException('name', value, QtPrivate.XmlStringRef)
      #  writes the data member XmlStringRef
      #      QXmlStreamReaderPrivate::EntityDeclaration::name
      self.uglySide.call(
          'ritual_set_23QXmlStreamReaderPrivate17EntityDeclaration4name',
          self._valueOf(value),
      )

    @notationName.SET
    def _setNotationName(self, value: QtPrivate.XmlStringRef) -> None:
      """
      Writes Qt's data member 'QXmlStreamReaderPrivate::XmlStringRef
      QXmlStreamReaderPrivate::EntityDeclaration::notationName'. Anything but
      what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, QtPrivate.XmlStringRef):
        raise TypeException('notationName', value, QtPrivate.XmlStringRef)
      #  writes the data member XmlStringRef
      #      QXmlStreamReaderPrivate::EntityDeclaration::notationName
      self.uglySide.call(
          'ritual_set_23QXmlStreamReaderPrivate17EntityDeclaration12notatio'
          'nName',
          self._valueOf(value),
      )

    @publicId.SET
    def _setPublicId(self, value: QtPrivate.XmlStringRef) -> None:
      """
      Writes Qt's data member 'QXmlStreamReaderPrivate::XmlStringRef
      QXmlStreamReaderPrivate::EntityDeclaration::publicId'. Anything but
      what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, QtPrivate.XmlStringRef):
        raise TypeException('publicId', value, QtPrivate.XmlStringRef)
      #  writes the data member XmlStringRef
      #      QXmlStreamReaderPrivate::EntityDeclaration::publicId
      self.uglySide.call(
          'ritual_set_23QXmlStreamReaderPrivate17EntityDeclaration8publicId',
          self._valueOf(value),
      )

    @systemId.SET
    def _setSystemId(self, value: QtPrivate.XmlStringRef) -> None:
      """
      Writes Qt's data member 'QXmlStreamReaderPrivate::XmlStringRef
      QXmlStreamReaderPrivate::EntityDeclaration::systemId'. Anything but
      what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, QtPrivate.XmlStringRef):
        raise TypeException('systemId', value, QtPrivate.XmlStringRef)
      #  writes the data member XmlStringRef
      #      QXmlStreamReaderPrivate::EntityDeclaration::systemId
      self.uglySide.call(
          'ritual_set_23QXmlStreamReaderPrivate17EntityDeclaration8systemId',
          self._valueOf(value),
      )

    @value.SET
    def _setValue(self, value: QtPrivate.XmlStringRef) -> None:
      """
      Writes Qt's data member 'QXmlStreamReaderPrivate::XmlStringRef
      QXmlStreamReaderPrivate::EntityDeclaration::value'. Anything but what
      the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, QtPrivate.XmlStringRef):
        raise TypeException('value', value, QtPrivate.XmlStringRef)
      #  writes the data member XmlStringRef
      #      QXmlStreamReaderPrivate::EntityDeclaration::value
      self.uglySide.call(
          'ritual_set_23QXmlStreamReaderPrivate17EntityDeclaration5value',
          self._valueOf(value),
      )

    @parameter.SET
    def _setParameter(self, value: bool) -> None:
      """
      Writes Qt's data member 'bool
      QXmlStreamReaderPrivate::EntityDeclaration::parameter'. Anything but
      what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, bool):
        raise TypeException('parameter', value, bool)
      #  writes the data member bool
      #      QXmlStreamReaderPrivate::EntityDeclaration::parameter
      self.uglySide.call(
          'ritual_set_23QXmlStreamReaderPrivate17EntityDeclaration9paramete'
          'r',
          value,
      )

    @external.SET
    def _setExternal(self, value: bool) -> None:
      """
      Writes Qt's data member 'bool
      QXmlStreamReaderPrivate::EntityDeclaration::external'. Anything but
      what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, bool):
        raise TypeException('external', value, bool)
      #  writes the data member bool
      #      QXmlStreamReaderPrivate::EntityDeclaration::external
      self.uglySide.call(
          'ritual_set_23QXmlStreamReaderPrivate17EntityDeclaration8external',
          value,
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> EntityDeclaration:
      """
      Gives a new QXmlStreamReaderPrivate::EntityDeclaration made by Qt's
      copy constructor: a C++ QXmlStreamReaderPrivate::EntityDeclaration of
      its own, which Python owns, holding what this one holds.
      """
      return QXmlStreamReaderPrivate.EntityDeclaration(self)

    def __deepcopy__(self, memo: dict) -> EntityDeclaration:
      """As '__copy__': C++ copies a QXmlStreamReaderPrivate::EntityDeclaration whole."""
      return QXmlStreamReaderPrivate.EntityDeclaration(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QXmlStreamReaderPrivate::EntityDeclaration::EntityDeclaration()',
      which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qxmlstreamreaderprivate-entitydeclaration.html
      """
      #  QXmlStreamReaderPrivate::EntityDeclaration::EntityDeclaration()
      self._noteCreation(
          QXmlStreamReaderPrivate.EntityDeclaration,
          lambda: Rituals.callFrom(
              'QtCore',
              'ritual_ZN23QXmlStreamReaderPrivate17EntityDeclarationC1Ev',
          ))

    @overload(THIS)
    def __init__(
        self,
        other: QXmlStreamReaderPrivate.EntityDeclaration,
    ) -> None:
      """
      Notes what was given, for Qt's
      'QXmlStreamReaderPrivate::EntityDeclaration::EntityDeclaration(const
      QXmlStreamReaderPrivate::EntityDeclaration &other)', which is called at
      the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qxmlstreamreaderprivate-entitydeclaration.html

      Parameters
      ----------

      other : QXmlStreamReaderPrivate.EntityDeclaration
        Passed on as a value: Qt reads the C++
        QXmlStreamReaderPrivate::EntityDeclaration, which stays Python's own.
      """
      #  QXmlStreamReaderPrivate::EntityDeclaration::EntityDeclaration(const
      #      QXmlStreamReaderPrivate::EntityDeclaration &other)
      self._noteCreation(
          QXmlStreamReaderPrivate.EntityDeclaration,
          lambda: Rituals.callFrom(
              'QtCore',
              'ritual_ZN23QXmlStreamReaderPrivate17EntityDeclarationC1ERKS0'
              '_',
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

    def clear(self) -> None:
      """
      Calls Qt's 'void QXmlStreamReaderPrivate::EntityDeclaration::clear()'.

      Qt's own words:
      https://doc.qt.io/qt-6/qxmlstreamreaderprivate-entitydeclaration.html
      """
      #  void QXmlStreamReaderPrivate::EntityDeclaration::clear()
      self.uglySide.call(
          'ritual_ZN23QXmlStreamReaderPrivate17EntityDeclaration5clearEv',
      )

  class NotationDeclaration(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QXmlStreamReaderPrivate::NotationDeclaration: a
    plain Python object standing in front of one C++
    QXmlStreamReaderPrivate::NotationDeclaration.

    C++ hands a QXmlStreamReaderPrivate::NotationDeclaration around as a
    copy, so every C++ QXmlStreamReaderPrivate::NotationDeclaration behind a
    cute one is Python's own: it is removed, by the ritual named in
    '__delete_ritual__', when the cute object goes.

    What exists
    -----------

    No function of Qt's QXmlStreamReaderPrivate::NotationDeclaration yet. It
    can be made from Python, in 2 ways; see '__init__'. The data members of
    Qt's QXmlStreamReaderPrivate::NotationDeclaration that Python can read
    are attributes, 3 in all: 'name', 'publicId', 'systemId'; see the section
    'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's
      'QXmlStreamReaderPrivate::NotationDeclaration::~NotationDeclaration()':
      the destructor: Python removes its C++
      QXmlStreamReaderPrivate::NotationDeclaration by it, and has no other
      use for it.

    What to expect
    --------------

    - The C++ QXmlStreamReaderPrivate::NotationDeclaration is created at the
      first use, not by 'QXmlStreamReaderPrivate::NotationDeclaration(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QXmlStreamReaderPrivate::NotationDeclaration back
      gives a copy the ritual made for Python, in a new cute
      QXmlStreamReaderPrivate::NotationDeclaration.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QXmlStreamReaderPrivate::NotationDeclaration'

    #  Qt's '~QXmlStreamReaderPrivate::NotationDeclaration()'. Naming it
    #  makes this a value class: Python owns every C++
    #  QXmlStreamReaderPrivate::NotationDeclaration behind a cute one, and
    #  removes it by this ritual.
    __delete_ritual__ = (
        'ritual_ZN23QXmlStreamReaderPrivate19NotationDeclarationD1Ev')

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QXmlStreamReaderPrivate::NotationDeclaration,
    #  each read and written by rituals of its own. A member that is a value
    #  of a class is read in place: what reading it gives stands for the
    #  member itself, so a change made through it changes this object, as in
    #  C++. One that cannot be changed has no function writing it, and
    #  writing it is refused.
    name = Field()
    publicId = Field()
    systemId = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @name.GET
    def _getName(self) -> QtPrivate.XmlStringRef:
      """
      Reads Qt's data member 'QXmlStreamReaderPrivate::XmlStringRef
      QXmlStreamReaderPrivate::NotationDeclaration::name' in place: what it
      gives stands for the member itself, and a change made through it
      changes this QXmlStreamReaderPrivate::NotationDeclaration. It keeps
      this object alive while it is held.
      """
      #  reads the data member XmlStringRef
      #      QXmlStreamReaderPrivate::NotationDeclaration::name
      address = self.uglySide.call(
          'ritual_get_23QXmlStreamReaderPrivate19NotationDeclaration4name',
      )
      return QtPrivate.XmlStringRef._cuteInside(address, self)

    @publicId.GET
    def _getPublicId(self) -> QtPrivate.XmlStringRef:
      """
      Reads Qt's data member 'QXmlStreamReaderPrivate::XmlStringRef
      QXmlStreamReaderPrivate::NotationDeclaration::publicId' in place: what
      it gives stands for the member itself, and a change made through it
      changes this QXmlStreamReaderPrivate::NotationDeclaration. It keeps
      this object alive while it is held.
      """
      #  reads the data member XmlStringRef
      #      QXmlStreamReaderPrivate::NotationDeclaration::publicId
      address = self.uglySide.call(
          'ritual_get_23QXmlStreamReaderPrivate19NotationDeclaration8public'
          'Id',
      )
      return QtPrivate.XmlStringRef._cuteInside(address, self)

    @systemId.GET
    def _getSystemId(self) -> QtPrivate.XmlStringRef:
      """
      Reads Qt's data member 'QXmlStreamReaderPrivate::XmlStringRef
      QXmlStreamReaderPrivate::NotationDeclaration::systemId' in place: what
      it gives stands for the member itself, and a change made through it
      changes this QXmlStreamReaderPrivate::NotationDeclaration. It keeps
      this object alive while it is held.
      """
      #  reads the data member XmlStringRef
      #      QXmlStreamReaderPrivate::NotationDeclaration::systemId
      address = self.uglySide.call(
          'ritual_get_23QXmlStreamReaderPrivate19NotationDeclaration8system'
          'Id',
      )
      return QtPrivate.XmlStringRef._cuteInside(address, self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @name.SET
    def _setName(self, value: QtPrivate.XmlStringRef) -> None:
      """
      Writes Qt's data member 'QXmlStreamReaderPrivate::XmlStringRef
      QXmlStreamReaderPrivate::NotationDeclaration::name'. Anything but what
      the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, QtPrivate.XmlStringRef):
        raise TypeException('name', value, QtPrivate.XmlStringRef)
      #  writes the data member XmlStringRef
      #      QXmlStreamReaderPrivate::NotationDeclaration::name
      self.uglySide.call(
          'ritual_set_23QXmlStreamReaderPrivate19NotationDeclaration4name',
          self._valueOf(value),
      )

    @publicId.SET
    def _setPublicId(self, value: QtPrivate.XmlStringRef) -> None:
      """
      Writes Qt's data member 'QXmlStreamReaderPrivate::XmlStringRef
      QXmlStreamReaderPrivate::NotationDeclaration::publicId'. Anything but
      what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, QtPrivate.XmlStringRef):
        raise TypeException('publicId', value, QtPrivate.XmlStringRef)
      #  writes the data member XmlStringRef
      #      QXmlStreamReaderPrivate::NotationDeclaration::publicId
      self.uglySide.call(
          'ritual_set_23QXmlStreamReaderPrivate19NotationDeclaration8public'
          'Id',
          self._valueOf(value),
      )

    @systemId.SET
    def _setSystemId(self, value: QtPrivate.XmlStringRef) -> None:
      """
      Writes Qt's data member 'QXmlStreamReaderPrivate::XmlStringRef
      QXmlStreamReaderPrivate::NotationDeclaration::systemId'. Anything but
      what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, QtPrivate.XmlStringRef):
        raise TypeException('systemId', value, QtPrivate.XmlStringRef)
      #  writes the data member XmlStringRef
      #      QXmlStreamReaderPrivate::NotationDeclaration::systemId
      self.uglySide.call(
          'ritual_set_23QXmlStreamReaderPrivate19NotationDeclaration8system'
          'Id',
          self._valueOf(value),
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> NotationDeclaration:
      """
      Gives a new QXmlStreamReaderPrivate::NotationDeclaration made by Qt's
      copy constructor: a C++ QXmlStreamReaderPrivate::NotationDeclaration of
      its own, which Python owns, holding what this one holds.
      """
      return QXmlStreamReaderPrivate.NotationDeclaration(self)

    def __deepcopy__(self, memo: dict) -> NotationDeclaration:
      """As '__copy__': C++ copies a QXmlStreamReaderPrivate::NotationDeclaration whole."""
      return QXmlStreamReaderPrivate.NotationDeclaration(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QXmlStreamReaderPrivate::NotationDeclaration::NotationDeclaration()',
      which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qxmlstreamreaderprivate-notationdeclaration.html
      """
      #  QXmlStreamReaderPrivate::NotationDeclaration::NotationDeclaration()
      self._noteCreation(
          QXmlStreamReaderPrivate.NotationDeclaration,
          lambda: Rituals.callFrom(
              'QtCore',
              'ritual_ZN23QXmlStreamReaderPrivate19NotationDeclarationC1Ev',
          ))

    @overload(THIS)
    def __init__(
        self,
        other: QXmlStreamReaderPrivate.NotationDeclaration,
    ) -> None:
      """
      Notes what was given, for Qt's
      'QXmlStreamReaderPrivate::NotationDeclaration::NotationDeclaration(
      const QXmlStreamReaderPrivate::NotationDeclaration &other)', which is
      called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qxmlstreamreaderprivate-notationdeclaration.html

      Parameters
      ----------

      other : QXmlStreamReaderPrivate.NotationDeclaration
        Passed on as a value: Qt reads the C++
        QXmlStreamReaderPrivate::NotationDeclaration, which stays Python's
        own.
      """
      #  QXmlStreamReaderPrivate::NotationDeclaration::
      #      NotationDeclaration(const
      #      QXmlStreamReaderPrivate::NotationDeclaration &other)
      self._noteCreation(
          QXmlStreamReaderPrivate.NotationDeclaration,
          lambda: Rituals.callFrom(
              'QtCore',
              'ritual_ZN23QXmlStreamReaderPrivate19NotationDeclarationC1ERK'
              'S0_',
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

  class QEntityReference(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QXmlStreamReaderPrivate::QEntityReference: a plain
    Python object standing in front of one C++
    QXmlStreamReaderPrivate::QEntityReference.

    C++ hands a QXmlStreamReaderPrivate::QEntityReference around as a copy,
    so every C++ QXmlStreamReaderPrivate::QEntityReference behind a cute one
    is Python's own: it is removed, by the ritual named in
    '__delete_ritual__', when the cute object goes.

    What exists
    -----------

    No function of Qt's QXmlStreamReaderPrivate::QEntityReference yet. It can
    be made from Python, in 2 ways; see '__init__'. The data members of Qt's
    QXmlStreamReaderPrivate::QEntityReference that Python can read are
    attributes, 2 in all: 'hash', 'name'; see the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QXmlStreamReaderPrivate::QEntityReference::~QEntityReference()':
      the destructor: Python removes its C++
      QXmlStreamReaderPrivate::QEntityReference by it, and has no other use
      for it.
    - Qt's 'writes the data member QHash<QStringView, Entity> *
      QXmlStreamReaderPrivate::QEntityReference::hash': a data member of a
      type Python has no way to hand over yet.

    What to expect
    --------------

    - The C++ QXmlStreamReaderPrivate::QEntityReference is created at the
      first use, not by 'QXmlStreamReaderPrivate::QEntityReference(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QXmlStreamReaderPrivate::QEntityReference back
      gives a copy the ritual made for Python, in a new cute
      QXmlStreamReaderPrivate::QEntityReference.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QXmlStreamReaderPrivate::QEntityReference'

    #  Qt's '~QXmlStreamReaderPrivate::QEntityReference()'. Naming it makes
    #  this a value class: Python owns every C++
    #  QXmlStreamReaderPrivate::QEntityReference behind a cute one, and
    #  removes it by this ritual.
    __delete_ritual__ = (
        'ritual_ZN23QXmlStreamReaderPrivate16QEntityReferenceD1Ev')

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QXmlStreamReaderPrivate::QEntityReference,
    #  each read and written by rituals of its own. A member that is a value
    #  of a class is read in place: what reading it gives stands for the
    #  member itself, so a change made through it changes this object, as in
    #  C++. One that cannot be changed has no function writing it, and
    #  writing it is refused.
    hash = Field()
    name = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @hash.GET
    def _getHash(self) -> Optional[int]:
      """
      Reads Qt's data member 'QHash<QStringView,
      QXmlStreamReaderPrivate::Entity> *
      QXmlStreamReaderPrivate::QEntityReference::hash'.
      """
      #  reads the data member QHash<QStringView, Entity> *
      #      QXmlStreamReaderPrivate::QEntityReference::hash
      return self.uglySide.call(
          'ritual_get_23QXmlStreamReaderPrivate16QEntityReference4hash',
      )

    @name.GET
    def _getName(self) -> str:
      """
      Reads Qt's data member 'QStringView
      QXmlStreamReaderPrivate::QEntityReference::name'.
      """
      #  reads the data member QStringView
      #      QXmlStreamReaderPrivate::QEntityReference::name
      return self.uglySide.call(
          'ritual_get_23QXmlStreamReaderPrivate16QEntityReference4name',
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @name.SET
    def _setName(self, value: str) -> None:
      """
      Writes Qt's data member 'QStringView
      QXmlStreamReaderPrivate::QEntityReference::name'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      if not isinstance(value, str):
        raise TypeException('name', value, str)
      #  writes the data member QStringView
      #      QXmlStreamReaderPrivate::QEntityReference::name
      self.uglySide.call(
          'ritual_set_23QXmlStreamReaderPrivate16QEntityReference4name',
          value,
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> QEntityReference:
      """
      Gives a new QXmlStreamReaderPrivate::QEntityReference made by Qt's copy
      constructor: a C++ QXmlStreamReaderPrivate::QEntityReference of its
      own, which Python owns, holding what this one holds.
      """
      return QXmlStreamReaderPrivate.QEntityReference(self)

    def __deepcopy__(self, memo: dict) -> QEntityReference:
      """As '__copy__': C++ copies a QXmlStreamReaderPrivate::QEntityReference whole."""
      return QXmlStreamReaderPrivate.QEntityReference(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QXmlStreamReaderPrivate::QEntityReference::QEntityReference()', which
      is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qxmlstreamreaderprivate-qentityreference.html
      """
      #  QXmlStreamReaderPrivate::QEntityReference::QEntityReference()
      self._noteCreation(
          QXmlStreamReaderPrivate.QEntityReference, lambda: Rituals.callFrom(
              'QtCore',
              'ritual_ZN23QXmlStreamReaderPrivate16QEntityReferenceC1Ev',
          ))

    @overload(THIS)
    def __init__(
        self,
        other: QXmlStreamReaderPrivate.QEntityReference,
    ) -> None:
      """
      Notes what was given, for Qt's
      'QXmlStreamReaderPrivate::QEntityReference::QEntityReference(const
      QXmlStreamReaderPrivate::QEntityReference &other)', which is called at
      the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qxmlstreamreaderprivate-qentityreference.html

      Parameters
      ----------

      other : QXmlStreamReaderPrivate.QEntityReference
        Passed on as a value: Qt reads the C++
        QXmlStreamReaderPrivate::QEntityReference, which stays Python's own.
      """
      #  QXmlStreamReaderPrivate::QEntityReference::QEntityReference(const
      #      QXmlStreamReaderPrivate::QEntityReference &other)
      self._noteCreation(
          QXmlStreamReaderPrivate.QEntityReference, lambda: Rituals.callFrom(
              'QtCore',
              'ritual_ZN23QXmlStreamReaderPrivate16QEntityReferenceC1ERKS0_',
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

  class Value(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QXmlStreamReaderPrivate::Value: a plain Python
    object standing in front of one C++ QXmlStreamReaderPrivate::Value.

    C++ hands a QXmlStreamReaderPrivate::Value around as a copy, so every C++
    QXmlStreamReaderPrivate::Value behind a cute one is Python's own: it is
    removed, by the ritual named in '__delete_ritual__', when the cute object
    goes.

    What exists
    -----------

    No function of Qt's QXmlStreamReaderPrivate::Value yet. It can be made
    from Python, in 2 ways; see '__init__'. The data members of Qt's
    QXmlStreamReaderPrivate::Value that Python can read are attributes, 4 in
    all: 'pos', 'len', 'prefix', 'c'; see the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QXmlStreamReaderPrivate::Value::~Value()': the destructor: Python
      removes its C++ QXmlStreamReaderPrivate::Value by it, and has no other
      use for it.

    What to expect
    --------------

    - The C++ QXmlStreamReaderPrivate::Value is created at the first use, not
      by 'QXmlStreamReaderPrivate::Value(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QXmlStreamReaderPrivate::Value back gives a copy
      the ritual made for Python, in a new cute
      QXmlStreamReaderPrivate::Value.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QXmlStreamReaderPrivate::Value'

    #  Qt's '~QXmlStreamReaderPrivate::Value()'. Naming it makes this a value
    #  class: Python owns every C++ QXmlStreamReaderPrivate::Value behind a
    #  cute one, and removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN23QXmlStreamReaderPrivate5ValueD1Ev'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QXmlStreamReaderPrivate::Value, each read and
    #  written by rituals of its own. A member that is a value of a class is
    #  read in place: what reading it gives stands for the member itself, so
    #  a change made through it changes this object, as in C++. One that
    #  cannot be changed has no function writing it, and writing it is
    #  refused.
    pos = Field()
    len = Field()
    prefix = Field()
    c = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @pos.GET
    def _getPos(self) -> int:
      """
      Reads Qt's data member 'qsizetype QXmlStreamReaderPrivate::Value::pos'.
      """
      #  reads the data member qsizetype QXmlStreamReaderPrivate::Value::pos
      return self.uglySide.call(
          'ritual_get_23QXmlStreamReaderPrivate5Value3pos',
      )

    @len.GET
    def _getLen(self) -> int:
      """
      Reads Qt's data member 'qsizetype QXmlStreamReaderPrivate::Value::len'.
      """
      #  reads the data member qsizetype QXmlStreamReaderPrivate::Value::len
      return self.uglySide.call(
          'ritual_get_23QXmlStreamReaderPrivate5Value3len',
      )

    @prefix.GET
    def _getPrefix(self) -> int:
      """
      Reads Qt's data member 'qint16 QXmlStreamReaderPrivate::Value::prefix'.
      """
      #  reads the data member qint16 QXmlStreamReaderPrivate::Value::prefix
      return self.uglySide.call(
          'ritual_get_23QXmlStreamReaderPrivate5Value6prefix',
      )

    @c.GET
    def _getC(self) -> int:
      """
      Reads Qt's data member 'ushort QXmlStreamReaderPrivate::Value::c'.
      """
      #  reads the data member ushort QXmlStreamReaderPrivate::Value::c
      return self.uglySide.call(
          'ritual_get_23QXmlStreamReaderPrivate5Value1c',
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @pos.SET
    def _setPos(self, value: int) -> None:
      """
      Writes Qt's data member 'qsizetype
      QXmlStreamReaderPrivate::Value::pos'. Anything but what the member
      holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('pos', value, int)
      #  writes the data member qsizetype QXmlStreamReaderPrivate::Value::pos
      self.uglySide.call(
          'ritual_set_23QXmlStreamReaderPrivate5Value3pos', value,
      )

    @len.SET
    def _setLen(self, value: int) -> None:
      """
      Writes Qt's data member 'qsizetype
      QXmlStreamReaderPrivate::Value::len'. Anything but what the member
      holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('len', value, int)
      #  writes the data member qsizetype QXmlStreamReaderPrivate::Value::len
      self.uglySide.call(
          'ritual_set_23QXmlStreamReaderPrivate5Value3len', value,
      )

    @prefix.SET
    def _setPrefix(self, value: int) -> None:
      """
      Writes Qt's data member 'qint16
      QXmlStreamReaderPrivate::Value::prefix'. Anything but what the member
      holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('prefix', value, int)
      #  writes the data member qint16 QXmlStreamReaderPrivate::Value::prefix
      self.uglySide.call(
          'ritual_set_23QXmlStreamReaderPrivate5Value6prefix', value,
      )

    @c.SET
    def _setC(self, value: int) -> None:
      """
      Writes Qt's data member 'ushort QXmlStreamReaderPrivate::Value::c'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('c', value, int)
      #  writes the data member ushort QXmlStreamReaderPrivate::Value::c
      self.uglySide.call(
          'ritual_set_23QXmlStreamReaderPrivate5Value1c', value,
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> Value:
      """
      Gives a new QXmlStreamReaderPrivate::Value made by Qt's copy
      constructor: a C++ QXmlStreamReaderPrivate::Value of its own, which
      Python owns, holding what this one holds.
      """
      return QXmlStreamReaderPrivate.Value(self)

    def __deepcopy__(self, memo: dict) -> Value:
      """As '__copy__': C++ copies a QXmlStreamReaderPrivate::Value whole."""
      return QXmlStreamReaderPrivate.Value(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QXmlStreamReaderPrivate::Value::Value()', which is called at the first
      use.

      Qt's own words:
      https://doc.qt.io/qt-6/qxmlstreamreaderprivate-value.html#Value
      """
      #  QXmlStreamReaderPrivate::Value::Value()
      self._noteCreation(
          QXmlStreamReaderPrivate.Value, lambda: Rituals.callFrom(
              'QtCore', 'ritual_ZN23QXmlStreamReaderPrivate5ValueC1Ev',
          ))

    @overload(THIS)
    def __init__(self, other: QXmlStreamReaderPrivate.Value) -> None:
      """
      Notes what was given, for Qt's
      'QXmlStreamReaderPrivate::Value::Value(const
      QXmlStreamReaderPrivate::Value &other)', which is called at the first
      use.

      Qt's own words:
      https://doc.qt.io/qt-6/qxmlstreamreaderprivate-value.html#Value

      Parameters
      ----------

      other : QXmlStreamReaderPrivate.Value
        Passed on as a value: Qt reads the C++
        QXmlStreamReaderPrivate::Value, which stays Python's own.
      """
      #  QXmlStreamReaderPrivate::Value::Value(const
      #      QXmlStreamReaderPrivate::Value &other)
      self._noteCreation(
          QXmlStreamReaderPrivate.Value, lambda: Rituals.callFrom(
              'QtCore', 'ritual_ZN23QXmlStreamReaderPrivate5ValueC1ERKS0_',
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
  __qt_class__ = 'QXmlStreamReaderPrivate'

  #  Qt's QXmlStreamReaderPrivate is built on more than one class. The part
  #  of a C++ QXmlStreamReaderPrivate that belongs to a class after the first
  #  begins somewhere inside the object, and the ritual named for that class
  #  gives where; see 'CuteMixin._addressAs'.
  __cast_rituals__ = {
      'QXmlStreamPrivateTagStack':
          'ritual_cast_QXmlStreamReaderPrivate_QXmlStreamPrivateTagStack',
  }

  #  What C++ makes a QXmlStreamReaderPrivate of, unasked, where a
  #  QXmlStreamReaderPrivate is taken: the one argument of each constructor
  #  Qt does not declare 'explicit'. A call given one of these where a
  #  QXmlStreamReaderPrivate is taken makes one of it; see 'CuteSpace'.
  __implicit_from__ = ('QXmlStreamReader',)

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QXmlStreamReaderPrivate, each read and written
  #  by rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  q_ptr = Field()
  dataInfo = Field()
  rawReadBuffer = Field()
  nbytesread = Field()
  readBuffer = Field()
  readBufferPos = Field()
  entityExpansionLimit = Field()
  entityLength = Field()
  device = Field()
  deleteDevice = Field()
  atEnd = Field()
  currentContext = Field()
  foundDTD = Field()
  type = Field()
  error = Field()
  errorString = Field()
  unresolvedEntity = Field()
  lineNumber = Field()
  lastLineStart = Field()
  characterOffset = Field()
  attributes = Field()
  scanDtd = Field()
  lastAttributeValue = Field()
  lastAttributeIsCData = Field()
  publicNotationDeclarations = Field()
  publicNamespaceDeclarations = Field()
  publicEntityDeclarations = Field()
  text = Field()
  prefix = Field()
  namespaceUri = Field()
  qualifiedName = Field()
  name = Field()
  processingInstructionTarget = Field()
  processingInstructionData = Field()
  dtdName = Field()
  dtdPublicId = Field()
  dtdSystemId = Field()
  documentVersion = Field()
  documentEncoding = Field()
  isEmptyElement = Field()
  isWhitespace = Field()
  isCDATA = Field()
  standalone = Field()
  hasCheckedStartDocument = Field()
  normalizeLiterals = Field()
  hasSeenTag = Field()
  inParseEntity = Field()
  referenceToUnparsedEntityDetected = Field()
  referenceToParameterEntityDetected = Field()
  hasExternalDtdSubset = Field()
  lockEncoding = Field()
  namespaceProcessing = Field()
  hasStandalone = Field()
  resumeReduction = Field()
  tos = Field()
  stack_size = Field()
  sym_stack = Field()
  textBuffer = Field()
  token = Field()
  token_char = Field()
  entityResolver = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @q_ptr.GET
  def _getQ_ptr(self) -> Optional[QXmlStreamReader]:
    """
    Reads Qt's data member 'QXmlStreamReader *
    QXmlStreamReaderPrivate::q_ptr'.
    """
    #  reads the data member QXmlStreamReader *
    #      QXmlStreamReaderPrivate::q_ptr
    address = self.uglySide.call(
        'ritual_get_23QXmlStreamReaderPrivate5q_ptr',
    )
    return QXmlStreamReader._cuteAt(address)

  @dataInfo.GET
  def _getDataInfo(self) -> QList[BufferAndEncoding]:
    """
    Reads Qt's data member 'QList<QXmlStreamReaderPrivate::BufferAndEncoding>
    QXmlStreamReaderPrivate::dataInfo' in place: what it gives stands for the
    member itself, and a change made through it changes this
    QXmlStreamReaderPrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QList<BufferAndEncoding>
    #      QXmlStreamReaderPrivate::dataInfo
    address = self.uglySide.call(
        'ritual_get_23QXmlStreamReaderPrivate8dataInfo',
    )
    return QList[QXmlStreamReaderPrivate.BufferAndEncoding]._cuteInside(address, self)

  @rawReadBuffer.GET
  def _getRawReadBuffer(self) -> QByteArray:
    """
    Reads Qt's data member 'QByteArray
    QXmlStreamReaderPrivate::rawReadBuffer' in place: what it gives stands
    for the member itself, and a change made through it changes this
    QXmlStreamReaderPrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QByteArray
    #      QXmlStreamReaderPrivate::rawReadBuffer
    address = self.uglySide.call(
        'ritual_get_23QXmlStreamReaderPrivate13rawReadBuffer',
    )
    from . import QByteArray
    return QByteArray._cuteInside(address, self)

  @nbytesread.GET
  def _getNbytesread(self) -> int:
    """
    Reads Qt's data member 'qint64 QXmlStreamReaderPrivate::nbytesread'.
    """
    #  reads the data member qint64 QXmlStreamReaderPrivate::nbytesread
    return self.uglySide.call(
        'ritual_get_23QXmlStreamReaderPrivate10nbytesread',
    )

  @readBuffer.GET
  def _getReadBuffer(self) -> str:
    """
    Reads Qt's data member 'QString QXmlStreamReaderPrivate::readBuffer'.
    """
    #  reads the data member QString QXmlStreamReaderPrivate::readBuffer
    return self.uglySide.call(
        'ritual_get_23QXmlStreamReaderPrivate10readBuffer',
    )

  @readBufferPos.GET
  def _getReadBufferPos(self) -> int:
    """
    Reads Qt's data member 'qsizetype
    QXmlStreamReaderPrivate::readBufferPos'.
    """
    #  reads the data member qsizetype QXmlStreamReaderPrivate::readBufferPos
    return self.uglySide.call(
        'ritual_get_23QXmlStreamReaderPrivate13readBufferPos',
    )

  @entityExpansionLimit.GET
  def _getEntityExpansionLimit(self) -> int:
    """
    Reads Qt's data member 'int
    QXmlStreamReaderPrivate::entityExpansionLimit'.
    """
    #  reads the data member int
    #      QXmlStreamReaderPrivate::entityExpansionLimit
    return self.uglySide.call(
        'ritual_get_23QXmlStreamReaderPrivate20entityExpansionLimit',
    )

  @entityLength.GET
  def _getEntityLength(self) -> int:
    """
    Reads Qt's data member 'qsizetype QXmlStreamReaderPrivate::entityLength'.
    """
    #  reads the data member qsizetype QXmlStreamReaderPrivate::entityLength
    return self.uglySide.call(
        'ritual_get_23QXmlStreamReaderPrivate12entityLength',
    )

  @device.GET
  def _getDevice(self) -> Optional[QIODevice]:
    """
    Reads Qt's data member 'QIODevice * QXmlStreamReaderPrivate::device'.
    """
    #  reads the data member QIODevice * QXmlStreamReaderPrivate::device
    address = self.uglySide.call(
        'ritual_get_23QXmlStreamReaderPrivate6device',
    )
    from . import QIODevice
    return QIODevice._cuteAt(address)

  @deleteDevice.GET
  def _getDeleteDevice(self) -> bool:
    """
    Reads Qt's data member 'bool QXmlStreamReaderPrivate::deleteDevice'.
    """
    #  reads the data member bool QXmlStreamReaderPrivate::deleteDevice
    return self.uglySide.call(
        'ritual_get_23QXmlStreamReaderPrivate12deleteDevice',
    )

  @atEnd.GET
  def _getAtEnd(self) -> bool:
    """
    Reads Qt's data member 'bool QXmlStreamReaderPrivate::atEnd'.
    """
    #  reads the data member bool QXmlStreamReaderPrivate::atEnd
    return self.uglySide.call('ritual_get_23QXmlStreamReaderPrivate5atEnd')

  @currentContext.GET
  def _getCurrentContext(self) -> XmlContext:
    """
    Reads Qt's data member 'QXmlStreamReaderPrivate::XmlContext
    QXmlStreamReaderPrivate::currentContext'.
    """
    #  reads the data member XmlContext
    #      QXmlStreamReaderPrivate::currentContext
    return QXmlStreamReaderPrivate.XmlContext(self.uglySide.call(
        'ritual_get_23QXmlStreamReaderPrivate14currentContext',
    ))

  @foundDTD.GET
  def _getFoundDTD(self) -> bool:
    """
    Reads Qt's data member 'bool QXmlStreamReaderPrivate::foundDTD'.
    """
    #  reads the data member bool QXmlStreamReaderPrivate::foundDTD
    return self.uglySide.call(
        'ritual_get_23QXmlStreamReaderPrivate8foundDTD',
    )

  @type.GET
  def _getType(self) -> QXmlStreamReader.TokenType:
    """
    Reads Qt's data member 'QXmlStreamReader::TokenType
    QXmlStreamReaderPrivate::type'.
    """
    #  reads the data member QXmlStreamReader::TokenType
    #      QXmlStreamReaderPrivate::type
    return QXmlStreamReader.TokenType(self.uglySide.call(
        'ritual_get_23QXmlStreamReaderPrivate4type',
    ))

  @error.GET
  def _getError(self) -> QXmlStreamReader.Error:
    """
    Reads Qt's data member 'QXmlStreamReader::Error
    QXmlStreamReaderPrivate::error'.
    """
    #  reads the data member QXmlStreamReader::Error
    #      QXmlStreamReaderPrivate::error
    return QXmlStreamReader.Error(self.uglySide.call(
        'ritual_get_23QXmlStreamReaderPrivate5error',
    ))

  @errorString.GET
  def _getErrorString(self) -> str:
    """
    Reads Qt's data member 'QString QXmlStreamReaderPrivate::errorString'.
    """
    #  reads the data member QString QXmlStreamReaderPrivate::errorString
    return self.uglySide.call(
        'ritual_get_23QXmlStreamReaderPrivate11errorString',
    )

  @unresolvedEntity.GET
  def _getUnresolvedEntity(self) -> str:
    """
    Reads Qt's data member 'QString
    QXmlStreamReaderPrivate::unresolvedEntity'.
    """
    #  reads the data member QString
    #      QXmlStreamReaderPrivate::unresolvedEntity
    return self.uglySide.call(
        'ritual_get_23QXmlStreamReaderPrivate16unresolvedEntity',
    )

  @lineNumber.GET
  def _getLineNumber(self) -> int:
    """
    Reads Qt's data member 'qint64 QXmlStreamReaderPrivate::lineNumber'.
    """
    #  reads the data member qint64 QXmlStreamReaderPrivate::lineNumber
    return self.uglySide.call(
        'ritual_get_23QXmlStreamReaderPrivate10lineNumber',
    )

  @lastLineStart.GET
  def _getLastLineStart(self) -> int:
    """
    Reads Qt's data member 'qint64 QXmlStreamReaderPrivate::lastLineStart'.
    """
    #  reads the data member qint64 QXmlStreamReaderPrivate::lastLineStart
    return self.uglySide.call(
        'ritual_get_23QXmlStreamReaderPrivate13lastLineStart',
    )

  @characterOffset.GET
  def _getCharacterOffset(self) -> int:
    """
    Reads Qt's data member 'qint64 QXmlStreamReaderPrivate::characterOffset'.
    """
    #  reads the data member qint64 QXmlStreamReaderPrivate::characterOffset
    return self.uglySide.call(
        'ritual_get_23QXmlStreamReaderPrivate15characterOffset',
    )

  @attributes.GET
  def _getAttributes(self) -> QXmlStreamAttributes:
    """
    Reads Qt's data member 'QXmlStreamAttributes
    QXmlStreamReaderPrivate::attributes' in place: what it gives stands for
    the member itself, and a change made through it changes this
    QXmlStreamReaderPrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QXmlStreamAttributes
    #      QXmlStreamReaderPrivate::attributes
    address = self.uglySide.call(
        'ritual_get_23QXmlStreamReaderPrivate10attributes',
    )
    from . import QXmlStreamAttributes
    return QXmlStreamAttributes._cuteInside(address, self)

  @scanDtd.GET
  def _getScanDtd(self) -> bool:
    """
    Reads Qt's data member 'bool QXmlStreamReaderPrivate::scanDtd'.
    """
    #  reads the data member bool QXmlStreamReaderPrivate::scanDtd
    return self.uglySide.call('ritual_get_23QXmlStreamReaderPrivate7scanDtd')

  @lastAttributeValue.GET
  def _getLastAttributeValue(self) -> QtPrivate.XmlStringRef:
    """
    Reads Qt's data member 'QXmlStreamReaderPrivate::XmlStringRef
    QXmlStreamReaderPrivate::lastAttributeValue' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QXmlStreamReaderPrivate. It keeps this object alive while it is held.
    """
    #  reads the data member XmlStringRef
    #      QXmlStreamReaderPrivate::lastAttributeValue
    address = self.uglySide.call(
        'ritual_get_23QXmlStreamReaderPrivate18lastAttributeValue',
    )
    return QtPrivate.XmlStringRef._cuteInside(address, self)

  @lastAttributeIsCData.GET
  def _getLastAttributeIsCData(self) -> bool:
    """
    Reads Qt's data member 'bool
    QXmlStreamReaderPrivate::lastAttributeIsCData'.
    """
    #  reads the data member bool
    #      QXmlStreamReaderPrivate::lastAttributeIsCData
    return self.uglySide.call(
        'ritual_get_23QXmlStreamReaderPrivate20lastAttributeIsCData',
    )

  @publicNotationDeclarations.GET
  def _getPublicNotationDeclarations(
      self,
  ) -> QList[QXmlStreamNotationDeclaration]:
    """
    Reads Qt's data member 'QXmlStreamNotationDeclarations
    QXmlStreamReaderPrivate::publicNotationDeclarations' in place: what it
    gives stands for the member itself, and a change made through it changes
    this QXmlStreamReaderPrivate. It keeps this object alive while it is
    held.
    """
    #  reads the data member QXmlStreamNotationDeclarations
    #      QXmlStreamReaderPrivate::publicNotationDeclarations
    address = self.uglySide.call(
        'ritual_get_23QXmlStreamReaderPrivate26publicNotationDeclarations',
    )
    from . import QXmlStreamNotationDeclaration
    return QList[QXmlStreamNotationDeclaration]._cuteInside(address, self)

  @publicNamespaceDeclarations.GET
  def _getPublicNamespaceDeclarations(
      self,
  ) -> QList[QXmlStreamNamespaceDeclaration]:
    """
    Reads Qt's data member 'QXmlStreamNamespaceDeclarations
    QXmlStreamReaderPrivate::publicNamespaceDeclarations' in place: what it
    gives stands for the member itself, and a change made through it changes
    this QXmlStreamReaderPrivate. It keeps this object alive while it is
    held.
    """
    #  reads the data member QXmlStreamNamespaceDeclarations
    #      QXmlStreamReaderPrivate::publicNamespaceDeclarations
    address = self.uglySide.call(
        'ritual_get_23QXmlStreamReaderPrivate27publicNamespaceDeclarations',
    )
    from . import QXmlStreamNamespaceDeclaration
    return QList[QXmlStreamNamespaceDeclaration]._cuteInside(address, self)

  @publicEntityDeclarations.GET
  def _getPublicEntityDeclarations(
      self,
  ) -> QList[QXmlStreamEntityDeclaration]:
    """
    Reads Qt's data member 'QXmlStreamEntityDeclarations
    QXmlStreamReaderPrivate::publicEntityDeclarations' in place: what it
    gives stands for the member itself, and a change made through it changes
    this QXmlStreamReaderPrivate. It keeps this object alive while it is
    held.
    """
    #  reads the data member QXmlStreamEntityDeclarations
    #      QXmlStreamReaderPrivate::publicEntityDeclarations
    address = self.uglySide.call(
        'ritual_get_23QXmlStreamReaderPrivate24publicEntityDeclarations',
    )
    from . import QXmlStreamEntityDeclaration
    return QList[QXmlStreamEntityDeclaration]._cuteInside(address, self)

  @text.GET
  def _getText(self) -> QtPrivate.XmlStringRef:
    """
    Reads Qt's data member 'QXmlStreamReaderPrivate::XmlStringRef
    QXmlStreamReaderPrivate::text' in place: what it gives stands for the
    member itself, and a change made through it changes this
    QXmlStreamReaderPrivate. It keeps this object alive while it is held.
    """
    #  reads the data member XmlStringRef QXmlStreamReaderPrivate::text
    address = self.uglySide.call('ritual_get_23QXmlStreamReaderPrivate4text')
    return QtPrivate.XmlStringRef._cuteInside(address, self)

  @prefix.GET
  def _getPrefix(self) -> QtPrivate.XmlStringRef:
    """
    Reads Qt's data member 'QXmlStreamReaderPrivate::XmlStringRef
    QXmlStreamReaderPrivate::prefix' in place: what it gives stands for the
    member itself, and a change made through it changes this
    QXmlStreamReaderPrivate. It keeps this object alive while it is held.
    """
    #  reads the data member XmlStringRef QXmlStreamReaderPrivate::prefix
    address = self.uglySide.call(
        'ritual_get_23QXmlStreamReaderPrivate6prefix',
    )
    return QtPrivate.XmlStringRef._cuteInside(address, self)

  @namespaceUri.GET
  def _getNamespaceUri(self) -> QtPrivate.XmlStringRef:
    """
    Reads Qt's data member 'QXmlStreamReaderPrivate::XmlStringRef
    QXmlStreamReaderPrivate::namespaceUri' in place: what it gives stands for
    the member itself, and a change made through it changes this
    QXmlStreamReaderPrivate. It keeps this object alive while it is held.
    """
    #  reads the data member XmlStringRef
    #      QXmlStreamReaderPrivate::namespaceUri
    address = self.uglySide.call(
        'ritual_get_23QXmlStreamReaderPrivate12namespaceUri',
    )
    return QtPrivate.XmlStringRef._cuteInside(address, self)

  @qualifiedName.GET
  def _getQualifiedName(self) -> QtPrivate.XmlStringRef:
    """
    Reads Qt's data member 'QXmlStreamReaderPrivate::XmlStringRef
    QXmlStreamReaderPrivate::qualifiedName' in place: what it gives stands
    for the member itself, and a change made through it changes this
    QXmlStreamReaderPrivate. It keeps this object alive while it is held.
    """
    #  reads the data member XmlStringRef
    #      QXmlStreamReaderPrivate::qualifiedName
    address = self.uglySide.call(
        'ritual_get_23QXmlStreamReaderPrivate13qualifiedName',
    )
    return QtPrivate.XmlStringRef._cuteInside(address, self)

  @name.GET
  def _getName(self) -> QtPrivate.XmlStringRef:
    """
    Reads Qt's data member 'QXmlStreamReaderPrivate::XmlStringRef
    QXmlStreamReaderPrivate::name' in place: what it gives stands for the
    member itself, and a change made through it changes this
    QXmlStreamReaderPrivate. It keeps this object alive while it is held.
    """
    #  reads the data member XmlStringRef QXmlStreamReaderPrivate::name
    address = self.uglySide.call('ritual_get_23QXmlStreamReaderPrivate4name')
    return QtPrivate.XmlStringRef._cuteInside(address, self)

  @processingInstructionTarget.GET
  def _getProcessingInstructionTarget(self) -> QtPrivate.XmlStringRef:
    """
    Reads Qt's data member 'QXmlStreamReaderPrivate::XmlStringRef
    QXmlStreamReaderPrivate::processingInstructionTarget' in place: what it
    gives stands for the member itself, and a change made through it changes
    this QXmlStreamReaderPrivate. It keeps this object alive while it is
    held.
    """
    #  reads the data member XmlStringRef
    #      QXmlStreamReaderPrivate::processingInstructionTarget
    address = self.uglySide.call(
        'ritual_get_23QXmlStreamReaderPrivate27processingInstructionTarget',
    )
    return QtPrivate.XmlStringRef._cuteInside(address, self)

  @processingInstructionData.GET
  def _getProcessingInstructionData(self) -> QtPrivate.XmlStringRef:
    """
    Reads Qt's data member 'QXmlStreamReaderPrivate::XmlStringRef
    QXmlStreamReaderPrivate::processingInstructionData' in place: what it
    gives stands for the member itself, and a change made through it changes
    this QXmlStreamReaderPrivate. It keeps this object alive while it is
    held.
    """
    #  reads the data member XmlStringRef
    #      QXmlStreamReaderPrivate::processingInstructionData
    address = self.uglySide.call(
        'ritual_get_23QXmlStreamReaderPrivate25processingInstructionData',
    )
    return QtPrivate.XmlStringRef._cuteInside(address, self)

  @dtdName.GET
  def _getDtdName(self) -> QtPrivate.XmlStringRef:
    """
    Reads Qt's data member 'QXmlStreamReaderPrivate::XmlStringRef
    QXmlStreamReaderPrivate::dtdName' in place: what it gives stands for the
    member itself, and a change made through it changes this
    QXmlStreamReaderPrivate. It keeps this object alive while it is held.
    """
    #  reads the data member XmlStringRef QXmlStreamReaderPrivate::dtdName
    address = self.uglySide.call(
        'ritual_get_23QXmlStreamReaderPrivate7dtdName',
    )
    return QtPrivate.XmlStringRef._cuteInside(address, self)

  @dtdPublicId.GET
  def _getDtdPublicId(self) -> QtPrivate.XmlStringRef:
    """
    Reads Qt's data member 'QXmlStreamReaderPrivate::XmlStringRef
    QXmlStreamReaderPrivate::dtdPublicId' in place: what it gives stands for
    the member itself, and a change made through it changes this
    QXmlStreamReaderPrivate. It keeps this object alive while it is held.
    """
    #  reads the data member XmlStringRef
    #      QXmlStreamReaderPrivate::dtdPublicId
    address = self.uglySide.call(
        'ritual_get_23QXmlStreamReaderPrivate11dtdPublicId',
    )
    return QtPrivate.XmlStringRef._cuteInside(address, self)

  @dtdSystemId.GET
  def _getDtdSystemId(self) -> QtPrivate.XmlStringRef:
    """
    Reads Qt's data member 'QXmlStreamReaderPrivate::XmlStringRef
    QXmlStreamReaderPrivate::dtdSystemId' in place: what it gives stands for
    the member itself, and a change made through it changes this
    QXmlStreamReaderPrivate. It keeps this object alive while it is held.
    """
    #  reads the data member XmlStringRef
    #      QXmlStreamReaderPrivate::dtdSystemId
    address = self.uglySide.call(
        'ritual_get_23QXmlStreamReaderPrivate11dtdSystemId',
    )
    return QtPrivate.XmlStringRef._cuteInside(address, self)

  @documentVersion.GET
  def _getDocumentVersion(self) -> QtPrivate.XmlStringRef:
    """
    Reads Qt's data member 'QXmlStreamReaderPrivate::XmlStringRef
    QXmlStreamReaderPrivate::documentVersion' in place: what it gives stands
    for the member itself, and a change made through it changes this
    QXmlStreamReaderPrivate. It keeps this object alive while it is held.
    """
    #  reads the data member XmlStringRef
    #      QXmlStreamReaderPrivate::documentVersion
    address = self.uglySide.call(
        'ritual_get_23QXmlStreamReaderPrivate15documentVersion',
    )
    return QtPrivate.XmlStringRef._cuteInside(address, self)

  @documentEncoding.GET
  def _getDocumentEncoding(self) -> QtPrivate.XmlStringRef:
    """
    Reads Qt's data member 'QXmlStreamReaderPrivate::XmlStringRef
    QXmlStreamReaderPrivate::documentEncoding' in place: what it gives stands
    for the member itself, and a change made through it changes this
    QXmlStreamReaderPrivate. It keeps this object alive while it is held.
    """
    #  reads the data member XmlStringRef
    #      QXmlStreamReaderPrivate::documentEncoding
    address = self.uglySide.call(
        'ritual_get_23QXmlStreamReaderPrivate16documentEncoding',
    )
    return QtPrivate.XmlStringRef._cuteInside(address, self)

  @isEmptyElement.GET
  def _getIsEmptyElement(self) -> int:
    """
    Reads Qt's data member 'uint QXmlStreamReaderPrivate::isEmptyElement'.
    """
    #  reads the data member uint QXmlStreamReaderPrivate::isEmptyElement
    return self.uglySide.call(
        'ritual_get_23QXmlStreamReaderPrivate14isEmptyElement',
    )

  @isWhitespace.GET
  def _getIsWhitespace(self) -> int:
    """
    Reads Qt's data member 'uint QXmlStreamReaderPrivate::isWhitespace'.
    """
    #  reads the data member uint QXmlStreamReaderPrivate::isWhitespace
    return self.uglySide.call(
        'ritual_get_23QXmlStreamReaderPrivate12isWhitespace',
    )

  @isCDATA.GET
  def _getIsCDATA(self) -> int:
    """
    Reads Qt's data member 'uint QXmlStreamReaderPrivate::isCDATA'.
    """
    #  reads the data member uint QXmlStreamReaderPrivate::isCDATA
    return self.uglySide.call('ritual_get_23QXmlStreamReaderPrivate7isCDATA')

  @standalone.GET
  def _getStandalone(self) -> int:
    """
    Reads Qt's data member 'uint QXmlStreamReaderPrivate::standalone'.
    """
    #  reads the data member uint QXmlStreamReaderPrivate::standalone
    return self.uglySide.call(
        'ritual_get_23QXmlStreamReaderPrivate10standalone',
    )

  @hasCheckedStartDocument.GET
  def _getHasCheckedStartDocument(self) -> int:
    """
    Reads Qt's data member 'uint
    QXmlStreamReaderPrivate::hasCheckedStartDocument'.
    """
    #  reads the data member uint
    #      QXmlStreamReaderPrivate::hasCheckedStartDocument
    return self.uglySide.call(
        'ritual_get_23QXmlStreamReaderPrivate23hasCheckedStartDocument',
    )

  @normalizeLiterals.GET
  def _getNormalizeLiterals(self) -> int:
    """
    Reads Qt's data member 'uint QXmlStreamReaderPrivate::normalizeLiterals'.
    """
    #  reads the data member uint QXmlStreamReaderPrivate::normalizeLiterals
    return self.uglySide.call(
        'ritual_get_23QXmlStreamReaderPrivate17normalizeLiterals',
    )

  @hasSeenTag.GET
  def _getHasSeenTag(self) -> int:
    """
    Reads Qt's data member 'uint QXmlStreamReaderPrivate::hasSeenTag'.
    """
    #  reads the data member uint QXmlStreamReaderPrivate::hasSeenTag
    return self.uglySide.call(
        'ritual_get_23QXmlStreamReaderPrivate10hasSeenTag',
    )

  @inParseEntity.GET
  def _getInParseEntity(self) -> int:
    """
    Reads Qt's data member 'uint QXmlStreamReaderPrivate::inParseEntity'.
    """
    #  reads the data member uint QXmlStreamReaderPrivate::inParseEntity
    return self.uglySide.call(
        'ritual_get_23QXmlStreamReaderPrivate13inParseEntity',
    )

  @referenceToUnparsedEntityDetected.GET
  def _getReferenceToUnparsedEntityDetected(self) -> int:
    """
    Reads Qt's data member 'uint
    QXmlStreamReaderPrivate::referenceToUnparsedEntityDetected'.
    """
    #  reads the data member uint
    #      QXmlStreamReaderPrivate::referenceToUnparsedEntityDetected
    return self.uglySide.call(
        'ritual_get_23QXmlStreamReaderPrivate33referenceToUnparsedEntityDet'
        'ected',
    )

  @referenceToParameterEntityDetected.GET
  def _getReferenceToParameterEntityDetected(self) -> int:
    """
    Reads Qt's data member 'uint
    QXmlStreamReaderPrivate::referenceToParameterEntityDetected'.
    """
    #  reads the data member uint
    #      QXmlStreamReaderPrivate::referenceToParameterEntityDetected
    return self.uglySide.call(
        'ritual_get_23QXmlStreamReaderPrivate34referenceToParameterEntityDe'
        'tected',
    )

  @hasExternalDtdSubset.GET
  def _getHasExternalDtdSubset(self) -> int:
    """
    Reads Qt's data member 'uint
    QXmlStreamReaderPrivate::hasExternalDtdSubset'.
    """
    #  reads the data member uint
    #      QXmlStreamReaderPrivate::hasExternalDtdSubset
    return self.uglySide.call(
        'ritual_get_23QXmlStreamReaderPrivate20hasExternalDtdSubset',
    )

  @lockEncoding.GET
  def _getLockEncoding(self) -> int:
    """
    Reads Qt's data member 'uint QXmlStreamReaderPrivate::lockEncoding'.
    """
    #  reads the data member uint QXmlStreamReaderPrivate::lockEncoding
    return self.uglySide.call(
        'ritual_get_23QXmlStreamReaderPrivate12lockEncoding',
    )

  @namespaceProcessing.GET
  def _getNamespaceProcessing(self) -> int:
    """
    Reads Qt's data member 'uint
    QXmlStreamReaderPrivate::namespaceProcessing'.
    """
    #  reads the data member uint
    #      QXmlStreamReaderPrivate::namespaceProcessing
    return self.uglySide.call(
        'ritual_get_23QXmlStreamReaderPrivate19namespaceProcessing',
    )

  @hasStandalone.GET
  def _getHasStandalone(self) -> int:
    """
    Reads Qt's data member 'uint QXmlStreamReaderPrivate::hasStandalone'.
    """
    #  reads the data member uint QXmlStreamReaderPrivate::hasStandalone
    return self.uglySide.call(
        'ritual_get_23QXmlStreamReaderPrivate13hasStandalone',
    )

  @resumeReduction.GET
  def _getResumeReduction(self) -> int:
    """
    Reads Qt's data member 'int QXmlStreamReaderPrivate::resumeReduction'.
    """
    #  reads the data member int QXmlStreamReaderPrivate::resumeReduction
    return self.uglySide.call(
        'ritual_get_23QXmlStreamReaderPrivate15resumeReduction',
    )

  @tos.GET
  def _getTos(self) -> int:
    """
    Reads Qt's data member 'qsizetype QXmlStreamReaderPrivate::tos'.
    """
    #  reads the data member qsizetype QXmlStreamReaderPrivate::tos
    return self.uglySide.call('ritual_get_23QXmlStreamReaderPrivate3tos')

  @stack_size.GET
  def _getStack_size(self) -> int:
    """
    Reads Qt's data member 'qsizetype QXmlStreamReaderPrivate::stack_size'.
    """
    #  reads the data member qsizetype QXmlStreamReaderPrivate::stack_size
    return self.uglySide.call(
        'ritual_get_23QXmlStreamReaderPrivate10stack_size',
    )

  @sym_stack.GET
  def _getSym_stack(self) -> Optional[Value]:
    """
    Reads Qt's data member 'QXmlStreamReaderPrivate::Value *
    QXmlStreamReaderPrivate::sym_stack'.
    """
    #  reads the data member Value * QXmlStreamReaderPrivate::sym_stack
    address = self.uglySide.call(
        'ritual_get_23QXmlStreamReaderPrivate9sym_stack',
    )
    return QXmlStreamReaderPrivate.Value._cuteAt(address)

  @textBuffer.GET
  def _getTextBuffer(self) -> str:
    """
    Reads Qt's data member 'QString QXmlStreamReaderPrivate::textBuffer'.
    """
    #  reads the data member QString QXmlStreamReaderPrivate::textBuffer
    return self.uglySide.call(
        'ritual_get_23QXmlStreamReaderPrivate10textBuffer',
    )

  @token.GET
  def _getToken(self) -> int:
    """
    Reads Qt's data member 'short QXmlStreamReaderPrivate::token'.
    """
    #  reads the data member short QXmlStreamReaderPrivate::token
    return self.uglySide.call('ritual_get_23QXmlStreamReaderPrivate5token')

  @token_char.GET
  def _getToken_char(self) -> int:
    """
    Reads Qt's data member 'uint QXmlStreamReaderPrivate::token_char'.
    """
    #  reads the data member uint QXmlStreamReaderPrivate::token_char
    return self.uglySide.call(
        'ritual_get_23QXmlStreamReaderPrivate10token_char',
    )

  @entityResolver.GET
  def _getEntityResolver(self) -> Optional[QXmlStreamEntityResolver]:
    """
    Reads Qt's data member 'QXmlStreamEntityResolver *
    QXmlStreamReaderPrivate::entityResolver'.
    """
    #  reads the data member QXmlStreamEntityResolver *
    #      QXmlStreamReaderPrivate::entityResolver
    address = self.uglySide.call(
        'ritual_get_23QXmlStreamReaderPrivate14entityResolver',
    )
    from . import QXmlStreamEntityResolver
    return QXmlStreamEntityResolver._cuteAt(address)

  def entitiesMustBeDeclared(self) -> bool:
    """
    Calls Qt's 'bool QXmlStreamReaderPrivate::entitiesMustBeDeclared()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qxmlstreamreaderprivate.html
    """
    #  bool QXmlStreamReaderPrivate::entitiesMustBeDeclared() const
    return self.uglySide.call(
        'ritual_ZNK23QXmlStreamReaderPrivate22entitiesMustBeDeclaredEv',
    )

  @overload(int)
  def sym(self, index: int) -> Optional[Value]:
    """
    Calls Qt's 'Value &QXmlStreamReaderPrivate::sym(int index) const'.

    Qt's own words: https://doc.qt.io/qt-6/qxmlstreamreaderprivate.html#sym

    Parameters
    ----------

    index : int
      Passed on as it is.

    Returns
    -------

    Optional[Value]
      The cute object standing for Qt's own object, which Qt keeps owning.
      None when Qt gave back no object.
    """
    #  Value &QXmlStreamReaderPrivate::sym(int index) const
    address = self.uglySide.call(
        'ritual_ZNK23QXmlStreamReaderPrivate3symEi', index,
    )
    return QXmlStreamReaderPrivate.Value._cuteAt(address)

  @overload(int)
  def symView(self, index: int) -> str:
    """
    Calls Qt's 'QStringView QXmlStreamReaderPrivate::symView(int index)
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qxmlstreamreaderprivate.html#symView

    Parameters
    ----------

    index : int
      Passed on as it is.

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QStringView QXmlStreamReaderPrivate::symView(int index) const
    return self.uglySide.call(
        'ritual_ZNK23QXmlStreamReaderPrivate7symViewEi', index,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @q_ptr.SET
  def _setQ_ptr(self, value: QXmlStreamReader) -> None:
    """
    Writes Qt's data member 'QXmlStreamReader *
    QXmlStreamReaderPrivate::q_ptr'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, (QXmlStreamReader, NoneType)):
      raise TypeException('q_ptr', value, QXmlStreamReader, NoneType)
    #  writes the data member QXmlStreamReader *
    #      QXmlStreamReaderPrivate::q_ptr
    self.uglySide.call(
        'ritual_set_23QXmlStreamReaderPrivate5q_ptr', self._addressOf(value),
    )

  @dataInfo.SET
  def _setDataInfo(self, value: QList[BufferAndEncoding]) -> None:
    """
    Writes Qt's data member
    'QList<QXmlStreamReaderPrivate::BufferAndEncoding>
    QXmlStreamReaderPrivate::dataInfo'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList[QXmlStreamReaderPrivate.BufferAndEncoding](value)
    if not isinstance(value, QList[QXmlStreamReaderPrivate.BufferAndEncoding]):
      raise TypeException(
          'dataInfo', value, QList[QXmlStreamReaderPrivate.BufferAndEncoding])
    #  writes the data member QList<BufferAndEncoding>
    #      QXmlStreamReaderPrivate::dataInfo
    self.uglySide.call(
        'ritual_set_23QXmlStreamReaderPrivate8dataInfo',
        self._valueOf(value),
    )

  @rawReadBuffer.SET
  def _setRawReadBuffer(self, value: QByteArray) -> None:
    """
    Writes Qt's data member 'QByteArray
    QXmlStreamReaderPrivate::rawReadBuffer'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from . import QByteArray
    if not isinstance(value, QByteArray):
      raise TypeException('rawReadBuffer', value, QByteArray)
    #  writes the data member QByteArray
    #      QXmlStreamReaderPrivate::rawReadBuffer
    self.uglySide.call(
        'ritual_set_23QXmlStreamReaderPrivate13rawReadBuffer',
        self._valueOf(value),
    )

  @nbytesread.SET
  def _setNbytesread(self, value: int) -> None:
    """
    Writes Qt's data member 'qint64 QXmlStreamReaderPrivate::nbytesread'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('nbytesread', value, int)
    #  writes the data member qint64 QXmlStreamReaderPrivate::nbytesread
    self.uglySide.call(
        'ritual_set_23QXmlStreamReaderPrivate10nbytesread', value,
    )

  @readBuffer.SET
  def _setReadBuffer(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QXmlStreamReaderPrivate::readBuffer'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('readBuffer', value, str)
    #  writes the data member QString QXmlStreamReaderPrivate::readBuffer
    self.uglySide.call(
        'ritual_set_23QXmlStreamReaderPrivate10readBuffer', value,
    )

  @readBufferPos.SET
  def _setReadBufferPos(self, value: int) -> None:
    """
    Writes Qt's data member 'qsizetype
    QXmlStreamReaderPrivate::readBufferPos'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('readBufferPos', value, int)
    #  writes the data member qsizetype
    #      QXmlStreamReaderPrivate::readBufferPos
    self.uglySide.call(
        'ritual_set_23QXmlStreamReaderPrivate13readBufferPos', value,
    )

  @entityExpansionLimit.SET
  def _setEntityExpansionLimit(self, value: int) -> None:
    """
    Writes Qt's data member 'int
    QXmlStreamReaderPrivate::entityExpansionLimit'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('entityExpansionLimit', value, int)
    #  writes the data member int
    #      QXmlStreamReaderPrivate::entityExpansionLimit
    self.uglySide.call(
        'ritual_set_23QXmlStreamReaderPrivate20entityExpansionLimit', value,
    )

  @entityLength.SET
  def _setEntityLength(self, value: int) -> None:
    """
    Writes Qt's data member 'qsizetype
    QXmlStreamReaderPrivate::entityLength'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('entityLength', value, int)
    #  writes the data member qsizetype QXmlStreamReaderPrivate::entityLength
    self.uglySide.call(
        'ritual_set_23QXmlStreamReaderPrivate12entityLength', value,
    )

  @device.SET
  def _setDevice(self, value: QIODevice) -> None:
    """
    Writes Qt's data member 'QIODevice * QXmlStreamReaderPrivate::device'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from . import QIODevice
    if not isinstance(value, (QIODevice, NoneType)):
      raise TypeException('device', value, QIODevice, NoneType)
    #  writes the data member QIODevice * QXmlStreamReaderPrivate::device
    self.uglySide.call(
        'ritual_set_23QXmlStreamReaderPrivate6device',
        self._addressOf(value),
    )

  @deleteDevice.SET
  def _setDeleteDevice(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QXmlStreamReaderPrivate::deleteDevice'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('deleteDevice', value, bool)
    #  writes the data member bool QXmlStreamReaderPrivate::deleteDevice
    self.uglySide.call(
        'ritual_set_23QXmlStreamReaderPrivate12deleteDevice', value,
    )

  @atEnd.SET
  def _setAtEnd(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QXmlStreamReaderPrivate::atEnd'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('atEnd', value, bool)
    #  writes the data member bool QXmlStreamReaderPrivate::atEnd
    self.uglySide.call('ritual_set_23QXmlStreamReaderPrivate5atEnd', value)

  @currentContext.SET
  def _setCurrentContext(self, value: XmlContext) -> None:
    """
    Writes Qt's data member 'QXmlStreamReaderPrivate::XmlContext
    QXmlStreamReaderPrivate::currentContext'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, QXmlStreamReaderPrivate.XmlContext):
      raise TypeException(
          'currentContext', value, QXmlStreamReaderPrivate.XmlContext)
    #  writes the data member XmlContext
    #      QXmlStreamReaderPrivate::currentContext
    self.uglySide.call(
        'ritual_set_23QXmlStreamReaderPrivate14currentContext', value.value,
    )

  @foundDTD.SET
  def _setFoundDTD(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QXmlStreamReaderPrivate::foundDTD'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('foundDTD', value, bool)
    #  writes the data member bool QXmlStreamReaderPrivate::foundDTD
    self.uglySide.call(
        'ritual_set_23QXmlStreamReaderPrivate8foundDTD', value,
    )

  @type.SET
  def _setType(self, value: QXmlStreamReader.TokenType) -> None:
    """
    Writes Qt's data member 'QXmlStreamReader::TokenType
    QXmlStreamReaderPrivate::type'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, QXmlStreamReader.TokenType):
      raise TypeException('type', value, QXmlStreamReader.TokenType)
    #  writes the data member QXmlStreamReader::TokenType
    #      QXmlStreamReaderPrivate::type
    self.uglySide.call(
        'ritual_set_23QXmlStreamReaderPrivate4type', value.value,
    )

  @error.SET
  def _setError(self, value: QXmlStreamReader.Error) -> None:
    """
    Writes Qt's data member 'QXmlStreamReader::Error
    QXmlStreamReaderPrivate::error'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, QXmlStreamReader.Error):
      raise TypeException('error', value, QXmlStreamReader.Error)
    #  writes the data member QXmlStreamReader::Error
    #      QXmlStreamReaderPrivate::error
    self.uglySide.call(
        'ritual_set_23QXmlStreamReaderPrivate5error', value.value,
    )

  @errorString.SET
  def _setErrorString(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QXmlStreamReaderPrivate::errorString'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('errorString', value, str)
    #  writes the data member QString QXmlStreamReaderPrivate::errorString
    self.uglySide.call(
        'ritual_set_23QXmlStreamReaderPrivate11errorString', value,
    )

  @unresolvedEntity.SET
  def _setUnresolvedEntity(self, value: str) -> None:
    """
    Writes Qt's data member 'QString
    QXmlStreamReaderPrivate::unresolvedEntity'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('unresolvedEntity', value, str)
    #  writes the data member QString
    #      QXmlStreamReaderPrivate::unresolvedEntity
    self.uglySide.call(
        'ritual_set_23QXmlStreamReaderPrivate16unresolvedEntity', value,
    )

  @lineNumber.SET
  def _setLineNumber(self, value: int) -> None:
    """
    Writes Qt's data member 'qint64 QXmlStreamReaderPrivate::lineNumber'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('lineNumber', value, int)
    #  writes the data member qint64 QXmlStreamReaderPrivate::lineNumber
    self.uglySide.call(
        'ritual_set_23QXmlStreamReaderPrivate10lineNumber', value,
    )

  @lastLineStart.SET
  def _setLastLineStart(self, value: int) -> None:
    """
    Writes Qt's data member 'qint64 QXmlStreamReaderPrivate::lastLineStart'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('lastLineStart', value, int)
    #  writes the data member qint64 QXmlStreamReaderPrivate::lastLineStart
    self.uglySide.call(
        'ritual_set_23QXmlStreamReaderPrivate13lastLineStart', value,
    )

  @characterOffset.SET
  def _setCharacterOffset(self, value: int) -> None:
    """
    Writes Qt's data member 'qint64
    QXmlStreamReaderPrivate::characterOffset'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('characterOffset', value, int)
    #  writes the data member qint64 QXmlStreamReaderPrivate::characterOffset
    self.uglySide.call(
        'ritual_set_23QXmlStreamReaderPrivate15characterOffset', value,
    )

  @attributes.SET
  def _setAttributes(self, value: QXmlStreamAttributes) -> None:
    """
    Writes Qt's data member 'QXmlStreamAttributes
    QXmlStreamReaderPrivate::attributes'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    from . import QXmlStreamAttributes
    if not isinstance(value, QXmlStreamAttributes):
      raise TypeException('attributes', value, QXmlStreamAttributes)
    #  writes the data member QXmlStreamAttributes
    #      QXmlStreamReaderPrivate::attributes
    self.uglySide.call(
        'ritual_set_23QXmlStreamReaderPrivate10attributes',
        self._valueOf(value),
    )

  @scanDtd.SET
  def _setScanDtd(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QXmlStreamReaderPrivate::scanDtd'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('scanDtd', value, bool)
    #  writes the data member bool QXmlStreamReaderPrivate::scanDtd
    self.uglySide.call('ritual_set_23QXmlStreamReaderPrivate7scanDtd', value)

  @lastAttributeValue.SET
  def _setLastAttributeValue(self, value: QtPrivate.XmlStringRef) -> None:
    """
    Writes Qt's data member 'QXmlStreamReaderPrivate::XmlStringRef
    QXmlStreamReaderPrivate::lastAttributeValue'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, QtPrivate.XmlStringRef):
      raise TypeException(
          'lastAttributeValue', value, QtPrivate.XmlStringRef)
    #  writes the data member XmlStringRef
    #      QXmlStreamReaderPrivate::lastAttributeValue
    self.uglySide.call(
        'ritual_set_23QXmlStreamReaderPrivate18lastAttributeValue',
        self._valueOf(value),
    )

  @lastAttributeIsCData.SET
  def _setLastAttributeIsCData(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QXmlStreamReaderPrivate::lastAttributeIsCData'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('lastAttributeIsCData', value, bool)
    #  writes the data member bool
    #      QXmlStreamReaderPrivate::lastAttributeIsCData
    self.uglySide.call(
        'ritual_set_23QXmlStreamReaderPrivate20lastAttributeIsCData', value,
    )

  @publicNotationDeclarations.SET
  def _setPublicNotationDeclarations(
      self,
      value: QList[QXmlStreamNotationDeclaration],
  ) -> None:
    """
    Writes Qt's data member 'QXmlStreamNotationDeclarations
    QXmlStreamReaderPrivate::publicNotationDeclarations'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    from . import QXmlStreamNotationDeclaration
    if isinstance(value, (list, tuple)):
      value = QList[QXmlStreamNotationDeclaration](value)
    if not isinstance(value, QList[QXmlStreamNotationDeclaration]):
      raise TypeException(
          'publicNotationDeclarations', value, QList[QXmlStreamNotationDeclaration])
    #  writes the data member QXmlStreamNotationDeclarations
    #      QXmlStreamReaderPrivate::publicNotationDeclarations
    self.uglySide.call(
        'ritual_set_23QXmlStreamReaderPrivate26publicNotationDeclarations',
        self._valueOf(value),
    )

  @publicNamespaceDeclarations.SET
  def _setPublicNamespaceDeclarations(
      self,
      value: QList[QXmlStreamNamespaceDeclaration],
  ) -> None:
    """
    Writes Qt's data member 'QXmlStreamNamespaceDeclarations
    QXmlStreamReaderPrivate::publicNamespaceDeclarations'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    from . import QXmlStreamNamespaceDeclaration
    if isinstance(value, (list, tuple)):
      value = QList[QXmlStreamNamespaceDeclaration](value)
    if not isinstance(value, QList[QXmlStreamNamespaceDeclaration]):
      raise TypeException(
          'publicNamespaceDeclarations', value, QList[QXmlStreamNamespaceDeclaration])
    #  writes the data member QXmlStreamNamespaceDeclarations
    #      QXmlStreamReaderPrivate::publicNamespaceDeclarations
    self.uglySide.call(
        'ritual_set_23QXmlStreamReaderPrivate27publicNamespaceDeclarations',
        self._valueOf(value),
    )

  @publicEntityDeclarations.SET
  def _setPublicEntityDeclarations(
      self,
      value: QList[QXmlStreamEntityDeclaration],
  ) -> None:
    """
    Writes Qt's data member 'QXmlStreamEntityDeclarations
    QXmlStreamReaderPrivate::publicEntityDeclarations'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from . import QXmlStreamEntityDeclaration
    if isinstance(value, (list, tuple)):
      value = QList[QXmlStreamEntityDeclaration](value)
    if not isinstance(value, QList[QXmlStreamEntityDeclaration]):
      raise TypeException(
          'publicEntityDeclarations', value, QList[QXmlStreamEntityDeclaration])
    #  writes the data member QXmlStreamEntityDeclarations
    #      QXmlStreamReaderPrivate::publicEntityDeclarations
    self.uglySide.call(
        'ritual_set_23QXmlStreamReaderPrivate24publicEntityDeclarations',
        self._valueOf(value),
    )

  @text.SET
  def _setText(self, value: QtPrivate.XmlStringRef) -> None:
    """
    Writes Qt's data member 'QXmlStreamReaderPrivate::XmlStringRef
    QXmlStreamReaderPrivate::text'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, QtPrivate.XmlStringRef):
      raise TypeException('text', value, QtPrivate.XmlStringRef)
    #  writes the data member XmlStringRef QXmlStreamReaderPrivate::text
    self.uglySide.call(
        'ritual_set_23QXmlStreamReaderPrivate4text', self._valueOf(value),
    )

  @prefix.SET
  def _setPrefix(self, value: QtPrivate.XmlStringRef) -> None:
    """
    Writes Qt's data member 'QXmlStreamReaderPrivate::XmlStringRef
    QXmlStreamReaderPrivate::prefix'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, QtPrivate.XmlStringRef):
      raise TypeException('prefix', value, QtPrivate.XmlStringRef)
    #  writes the data member XmlStringRef QXmlStreamReaderPrivate::prefix
    self.uglySide.call(
        'ritual_set_23QXmlStreamReaderPrivate6prefix', self._valueOf(value),
    )

  @namespaceUri.SET
  def _setNamespaceUri(self, value: QtPrivate.XmlStringRef) -> None:
    """
    Writes Qt's data member 'QXmlStreamReaderPrivate::XmlStringRef
    QXmlStreamReaderPrivate::namespaceUri'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, QtPrivate.XmlStringRef):
      raise TypeException('namespaceUri', value, QtPrivate.XmlStringRef)
    #  writes the data member XmlStringRef
    #      QXmlStreamReaderPrivate::namespaceUri
    self.uglySide.call(
        'ritual_set_23QXmlStreamReaderPrivate12namespaceUri',
        self._valueOf(value),
    )

  @qualifiedName.SET
  def _setQualifiedName(self, value: QtPrivate.XmlStringRef) -> None:
    """
    Writes Qt's data member 'QXmlStreamReaderPrivate::XmlStringRef
    QXmlStreamReaderPrivate::qualifiedName'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, QtPrivate.XmlStringRef):
      raise TypeException('qualifiedName', value, QtPrivate.XmlStringRef)
    #  writes the data member XmlStringRef
    #      QXmlStreamReaderPrivate::qualifiedName
    self.uglySide.call(
        'ritual_set_23QXmlStreamReaderPrivate13qualifiedName',
        self._valueOf(value),
    )

  @name.SET
  def _setName(self, value: QtPrivate.XmlStringRef) -> None:
    """
    Writes Qt's data member 'QXmlStreamReaderPrivate::XmlStringRef
    QXmlStreamReaderPrivate::name'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, QtPrivate.XmlStringRef):
      raise TypeException('name', value, QtPrivate.XmlStringRef)
    #  writes the data member XmlStringRef QXmlStreamReaderPrivate::name
    self.uglySide.call(
        'ritual_set_23QXmlStreamReaderPrivate4name', self._valueOf(value),
    )

  @processingInstructionTarget.SET
  def _setProcessingInstructionTarget(
      self,
      value: QtPrivate.XmlStringRef,
  ) -> None:
    """
    Writes Qt's data member 'QXmlStreamReaderPrivate::XmlStringRef
    QXmlStreamReaderPrivate::processingInstructionTarget'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, QtPrivate.XmlStringRef):
      raise TypeException(
          'processingInstructionTarget', value, QtPrivate.XmlStringRef)
    #  writes the data member XmlStringRef
    #      QXmlStreamReaderPrivate::processingInstructionTarget
    self.uglySide.call(
        'ritual_set_23QXmlStreamReaderPrivate27processingInstructionTarget',
        self._valueOf(value),
    )

  @processingInstructionData.SET
  def _setProcessingInstructionData(
      self,
      value: QtPrivate.XmlStringRef,
  ) -> None:
    """
    Writes Qt's data member 'QXmlStreamReaderPrivate::XmlStringRef
    QXmlStreamReaderPrivate::processingInstructionData'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, QtPrivate.XmlStringRef):
      raise TypeException(
          'processingInstructionData', value, QtPrivate.XmlStringRef)
    #  writes the data member XmlStringRef
    #      QXmlStreamReaderPrivate::processingInstructionData
    self.uglySide.call(
        'ritual_set_23QXmlStreamReaderPrivate25processingInstructionData',
        self._valueOf(value),
    )

  @dtdName.SET
  def _setDtdName(self, value: QtPrivate.XmlStringRef) -> None:
    """
    Writes Qt's data member 'QXmlStreamReaderPrivate::XmlStringRef
    QXmlStreamReaderPrivate::dtdName'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, QtPrivate.XmlStringRef):
      raise TypeException('dtdName', value, QtPrivate.XmlStringRef)
    #  writes the data member XmlStringRef QXmlStreamReaderPrivate::dtdName
    self.uglySide.call(
        'ritual_set_23QXmlStreamReaderPrivate7dtdName', self._valueOf(value),
    )

  @dtdPublicId.SET
  def _setDtdPublicId(self, value: QtPrivate.XmlStringRef) -> None:
    """
    Writes Qt's data member 'QXmlStreamReaderPrivate::XmlStringRef
    QXmlStreamReaderPrivate::dtdPublicId'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    if not isinstance(value, QtPrivate.XmlStringRef):
      raise TypeException('dtdPublicId', value, QtPrivate.XmlStringRef)
    #  writes the data member XmlStringRef
    #      QXmlStreamReaderPrivate::dtdPublicId
    self.uglySide.call(
        'ritual_set_23QXmlStreamReaderPrivate11dtdPublicId',
        self._valueOf(value),
    )

  @dtdSystemId.SET
  def _setDtdSystemId(self, value: QtPrivate.XmlStringRef) -> None:
    """
    Writes Qt's data member 'QXmlStreamReaderPrivate::XmlStringRef
    QXmlStreamReaderPrivate::dtdSystemId'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    if not isinstance(value, QtPrivate.XmlStringRef):
      raise TypeException('dtdSystemId', value, QtPrivate.XmlStringRef)
    #  writes the data member XmlStringRef
    #      QXmlStreamReaderPrivate::dtdSystemId
    self.uglySide.call(
        'ritual_set_23QXmlStreamReaderPrivate11dtdSystemId',
        self._valueOf(value),
    )

  @documentVersion.SET
  def _setDocumentVersion(self, value: QtPrivate.XmlStringRef) -> None:
    """
    Writes Qt's data member 'QXmlStreamReaderPrivate::XmlStringRef
    QXmlStreamReaderPrivate::documentVersion'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, QtPrivate.XmlStringRef):
      raise TypeException('documentVersion', value, QtPrivate.XmlStringRef)
    #  writes the data member XmlStringRef
    #      QXmlStreamReaderPrivate::documentVersion
    self.uglySide.call(
        'ritual_set_23QXmlStreamReaderPrivate15documentVersion',
        self._valueOf(value),
    )

  @documentEncoding.SET
  def _setDocumentEncoding(self, value: QtPrivate.XmlStringRef) -> None:
    """
    Writes Qt's data member 'QXmlStreamReaderPrivate::XmlStringRef
    QXmlStreamReaderPrivate::documentEncoding'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, QtPrivate.XmlStringRef):
      raise TypeException('documentEncoding', value, QtPrivate.XmlStringRef)
    #  writes the data member XmlStringRef
    #      QXmlStreamReaderPrivate::documentEncoding
    self.uglySide.call(
        'ritual_set_23QXmlStreamReaderPrivate16documentEncoding',
        self._valueOf(value),
    )

  @isEmptyElement.SET
  def _setIsEmptyElement(self, value: int) -> None:
    """
    Writes Qt's data member 'uint QXmlStreamReaderPrivate::isEmptyElement'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('isEmptyElement', value, int)
    #  writes the data member uint QXmlStreamReaderPrivate::isEmptyElement
    self.uglySide.call(
        'ritual_set_23QXmlStreamReaderPrivate14isEmptyElement', value,
    )

  @isWhitespace.SET
  def _setIsWhitespace(self, value: int) -> None:
    """
    Writes Qt's data member 'uint QXmlStreamReaderPrivate::isWhitespace'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('isWhitespace', value, int)
    #  writes the data member uint QXmlStreamReaderPrivate::isWhitespace
    self.uglySide.call(
        'ritual_set_23QXmlStreamReaderPrivate12isWhitespace', value,
    )

  @isCDATA.SET
  def _setIsCDATA(self, value: int) -> None:
    """
    Writes Qt's data member 'uint QXmlStreamReaderPrivate::isCDATA'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('isCDATA', value, int)
    #  writes the data member uint QXmlStreamReaderPrivate::isCDATA
    self.uglySide.call('ritual_set_23QXmlStreamReaderPrivate7isCDATA', value)

  @standalone.SET
  def _setStandalone(self, value: int) -> None:
    """
    Writes Qt's data member 'uint QXmlStreamReaderPrivate::standalone'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('standalone', value, int)
    #  writes the data member uint QXmlStreamReaderPrivate::standalone
    self.uglySide.call(
        'ritual_set_23QXmlStreamReaderPrivate10standalone', value,
    )

  @hasCheckedStartDocument.SET
  def _setHasCheckedStartDocument(self, value: int) -> None:
    """
    Writes Qt's data member 'uint
    QXmlStreamReaderPrivate::hasCheckedStartDocument'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('hasCheckedStartDocument', value, int)
    #  writes the data member uint
    #      QXmlStreamReaderPrivate::hasCheckedStartDocument
    self.uglySide.call(
        'ritual_set_23QXmlStreamReaderPrivate23hasCheckedStartDocument',
        value,
    )

  @normalizeLiterals.SET
  def _setNormalizeLiterals(self, value: int) -> None:
    """
    Writes Qt's data member 'uint
    QXmlStreamReaderPrivate::normalizeLiterals'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('normalizeLiterals', value, int)
    #  writes the data member uint QXmlStreamReaderPrivate::normalizeLiterals
    self.uglySide.call(
        'ritual_set_23QXmlStreamReaderPrivate17normalizeLiterals', value,
    )

  @hasSeenTag.SET
  def _setHasSeenTag(self, value: int) -> None:
    """
    Writes Qt's data member 'uint QXmlStreamReaderPrivate::hasSeenTag'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('hasSeenTag', value, int)
    #  writes the data member uint QXmlStreamReaderPrivate::hasSeenTag
    self.uglySide.call(
        'ritual_set_23QXmlStreamReaderPrivate10hasSeenTag', value,
    )

  @inParseEntity.SET
  def _setInParseEntity(self, value: int) -> None:
    """
    Writes Qt's data member 'uint QXmlStreamReaderPrivate::inParseEntity'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('inParseEntity', value, int)
    #  writes the data member uint QXmlStreamReaderPrivate::inParseEntity
    self.uglySide.call(
        'ritual_set_23QXmlStreamReaderPrivate13inParseEntity', value,
    )

  @referenceToUnparsedEntityDetected.SET
  def _setReferenceToUnparsedEntityDetected(self, value: int) -> None:
    """
    Writes Qt's data member 'uint
    QXmlStreamReaderPrivate::referenceToUnparsedEntityDetected'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('referenceToUnparsedEntityDetected', value, int)
    #  writes the data member uint
    #      QXmlStreamReaderPrivate::referenceToUnparsedEntityDetected
    self.uglySide.call(
        'ritual_set_23QXmlStreamReaderPrivate33referenceToUnparsedEntityDet'
        'ected',
        value,
    )

  @referenceToParameterEntityDetected.SET
  def _setReferenceToParameterEntityDetected(self, value: int) -> None:
    """
    Writes Qt's data member 'uint
    QXmlStreamReaderPrivate::referenceToParameterEntityDetected'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('referenceToParameterEntityDetected', value, int)
    #  writes the data member uint
    #      QXmlStreamReaderPrivate::referenceToParameterEntityDetected
    self.uglySide.call(
        'ritual_set_23QXmlStreamReaderPrivate34referenceToParameterEntityDe'
        'tected',
        value,
    )

  @hasExternalDtdSubset.SET
  def _setHasExternalDtdSubset(self, value: int) -> None:
    """
    Writes Qt's data member 'uint
    QXmlStreamReaderPrivate::hasExternalDtdSubset'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('hasExternalDtdSubset', value, int)
    #  writes the data member uint
    #      QXmlStreamReaderPrivate::hasExternalDtdSubset
    self.uglySide.call(
        'ritual_set_23QXmlStreamReaderPrivate20hasExternalDtdSubset', value,
    )

  @lockEncoding.SET
  def _setLockEncoding(self, value: int) -> None:
    """
    Writes Qt's data member 'uint QXmlStreamReaderPrivate::lockEncoding'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('lockEncoding', value, int)
    #  writes the data member uint QXmlStreamReaderPrivate::lockEncoding
    self.uglySide.call(
        'ritual_set_23QXmlStreamReaderPrivate12lockEncoding', value,
    )

  @namespaceProcessing.SET
  def _setNamespaceProcessing(self, value: int) -> None:
    """
    Writes Qt's data member 'uint
    QXmlStreamReaderPrivate::namespaceProcessing'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('namespaceProcessing', value, int)
    #  writes the data member uint
    #      QXmlStreamReaderPrivate::namespaceProcessing
    self.uglySide.call(
        'ritual_set_23QXmlStreamReaderPrivate19namespaceProcessing', value,
    )

  @hasStandalone.SET
  def _setHasStandalone(self, value: int) -> None:
    """
    Writes Qt's data member 'uint QXmlStreamReaderPrivate::hasStandalone'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('hasStandalone', value, int)
    #  writes the data member uint QXmlStreamReaderPrivate::hasStandalone
    self.uglySide.call(
        'ritual_set_23QXmlStreamReaderPrivate13hasStandalone', value,
    )

  @resumeReduction.SET
  def _setResumeReduction(self, value: int) -> None:
    """
    Writes Qt's data member 'int QXmlStreamReaderPrivate::resumeReduction'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('resumeReduction', value, int)
    #  writes the data member int QXmlStreamReaderPrivate::resumeReduction
    self.uglySide.call(
        'ritual_set_23QXmlStreamReaderPrivate15resumeReduction', value,
    )

  @tos.SET
  def _setTos(self, value: int) -> None:
    """
    Writes Qt's data member 'qsizetype QXmlStreamReaderPrivate::tos'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('tos', value, int)
    #  writes the data member qsizetype QXmlStreamReaderPrivate::tos
    self.uglySide.call('ritual_set_23QXmlStreamReaderPrivate3tos', value)

  @stack_size.SET
  def _setStack_size(self, value: int) -> None:
    """
    Writes Qt's data member 'qsizetype QXmlStreamReaderPrivate::stack_size'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('stack_size', value, int)
    #  writes the data member qsizetype QXmlStreamReaderPrivate::stack_size
    self.uglySide.call(
        'ritual_set_23QXmlStreamReaderPrivate10stack_size', value,
    )

  @sym_stack.SET
  def _setSym_stack(self, value: Value) -> None:
    """
    Writes Qt's data member 'QXmlStreamReaderPrivate::Value *
    QXmlStreamReaderPrivate::sym_stack'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    if not isinstance(value, (QXmlStreamReaderPrivate.Value, NoneType)):
      raise TypeException(
          'sym_stack', value, QXmlStreamReaderPrivate.Value, NoneType)
    #  writes the data member Value * QXmlStreamReaderPrivate::sym_stack
    self.uglySide.call(
        'ritual_set_23QXmlStreamReaderPrivate9sym_stack',
        self._addressOf(value),
    )

  @textBuffer.SET
  def _setTextBuffer(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QXmlStreamReaderPrivate::textBuffer'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('textBuffer', value, str)
    #  writes the data member QString QXmlStreamReaderPrivate::textBuffer
    self.uglySide.call(
        'ritual_set_23QXmlStreamReaderPrivate10textBuffer', value,
    )

  @token.SET
  def _setToken(self, value: int) -> None:
    """
    Writes Qt's data member 'short QXmlStreamReaderPrivate::token'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('token', value, int)
    #  writes the data member short QXmlStreamReaderPrivate::token
    self.uglySide.call('ritual_set_23QXmlStreamReaderPrivate5token', value)

  @token_char.SET
  def _setToken_char(self, value: int) -> None:
    """
    Writes Qt's data member 'uint QXmlStreamReaderPrivate::token_char'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('token_char', value, int)
    #  writes the data member uint QXmlStreamReaderPrivate::token_char
    self.uglySide.call(
        'ritual_set_23QXmlStreamReaderPrivate10token_char', value,
    )

  @entityResolver.SET
  def _setEntityResolver(self, value: QXmlStreamEntityResolver) -> None:
    """
    Writes Qt's data member 'QXmlStreamEntityResolver *
    QXmlStreamReaderPrivate::entityResolver'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from . import QXmlStreamEntityResolver
    if not isinstance(value, (QXmlStreamEntityResolver, NoneType)):
      raise TypeException(
          'entityResolver', value, QXmlStreamEntityResolver, NoneType)
    #  writes the data member QXmlStreamEntityResolver *
    #      QXmlStreamReaderPrivate::entityResolver
    self.uglySide.call(
        'ritual_set_23QXmlStreamReaderPrivate14entityResolver',
        self._addressOf(value),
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

  @overload(QXmlStreamReader)
  @overload(NoneType)
  def __init__(self, q: Optional[QXmlStreamReader]) -> None:
    """
    Notes what was given, for Qt's
    'QXmlStreamReaderPrivate::QXmlStreamReaderPrivate(QXmlStreamReader *q)',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qxmlstreamreaderprivate.html

    Parameters
    ----------

    q : Optional[QXmlStreamReader]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  QXmlStreamReaderPrivate::QXmlStreamReaderPrivate(QXmlStreamReader *q)
    self._noteCreation(QXmlStreamReaderPrivate, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN23QXmlStreamReaderPrivateC1EP16QXmlStreamReader',
        self._addressOf(q),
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

  def q_func(self) -> Optional[QXmlStreamReader]:
    """
    Calls Qt's 'QXmlStreamReader *QXmlStreamReaderPrivate::q_func()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qxmlstreamreaderprivate.html#q_func

    Returns
    -------

    Optional[QXmlStreamReader]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QXmlStreamReader *QXmlStreamReaderPrivate::q_func()
    address = self.uglySide.call(
        'ritual_ZN23QXmlStreamReaderPrivate6q_funcEv',
    )
    return QXmlStreamReader._cuteAt(address)

  def init(self) -> None:
    """
    Calls Qt's 'void QXmlStreamReaderPrivate::init()'.

    Qt's own words: https://doc.qt.io/qt-6/qxmlstreamreaderprivate.html#init
    """
    #  void QXmlStreamReaderPrivate::init()
    self.uglySide.call('ritual_ZN23QXmlStreamReaderPrivate4initEv')

  @overload(QByteArray, QStringConverter.Encoding)
  def appendDataWithEncoding(
      self,
      data: QByteArray,
      enc: QStringConverter.Encoding,
  ) -> None:
    """
    Calls Qt's 'void QXmlStreamReaderPrivate::appendDataWithEncoding(const
    QByteArray &data, QStringDecoder::Encoding enc)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qxmlstreamreaderprivate.html

    Parameters
    ----------

    data : QByteArray
      Passed on as a value: Qt reads the C++ QByteArray, which stays Python's
      own.

    enc : QStringConverter.Encoding
      Passed on as its number.
    """
    #  void QXmlStreamReaderPrivate::appendDataWithEncoding(const QByteArray
    #      &data, QStringDecoder::Encoding enc)
    self.uglySide.call(
        'ritual_ZN23QXmlStreamReaderPrivate22appendDataWithEncodingERK10QBy'
        'teArrayN16QStringConverter8EncodingE',
        self._valueOf(data), enc.value,
    )

  @overload(int, Entity)
  @overload(NoneType, Entity)
  def referenceEntity(self, hash: Optional[int], entity: Entity) -> bool:
    """
    Calls Qt's 'bool
    QXmlStreamReaderPrivate::referenceEntity(QHash<QStringView, Entity>
    *hash, Entity &entity)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qxmlstreamreaderprivate.html#referenceEntity

    Parameters
    ----------

    hash : Optional[int]
      The address of a 'QHash<QStringView, QXmlStreamReaderPrivate::Entity>',
      which no cute class stands for, as a number: an int, passed on as it
      is. None is passed on as no address.

    entity : Entity
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.
    """
    #  bool QXmlStreamReaderPrivate::referenceEntity(QHash<QStringView,
    #      Entity> *hash, Entity &entity)
    return self.uglySide.call(
        'ritual_ZN23QXmlStreamReaderPrivate15referenceEntityEP5QHashI11QStr'
        'ingViewNS_6EntityEERS2_',
        hash, self._addressOf(entity),
    )

  @overload(QXmlStreamReader.TokenType)
  def isValidToken(self, type: QXmlStreamReader.TokenType) -> bool:
    """
    Calls Qt's 'bool
    QXmlStreamReaderPrivate::isValidToken(QXmlStreamReader::TokenType type)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qxmlstreamreaderprivate.html#isValidToken

    Parameters
    ----------

    type : QXmlStreamReader.TokenType
      Passed on as its number.
    """
    #  bool QXmlStreamReaderPrivate::isValidToken(QXmlStreamReader::TokenType
    #      type)
    return self.uglySide.call(
        'ritual_ZN23QXmlStreamReaderPrivate12isValidTokenEN16QXmlStreamRead'
        'er9TokenTypeE',
        type.value,
    )

  def resolvePublicNamespaces(self) -> None:
    """
    Calls Qt's 'void QXmlStreamReaderPrivate::resolvePublicNamespaces()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qxmlstreamreaderprivate.html
    """
    #  void QXmlStreamReaderPrivate::resolvePublicNamespaces()
    self.uglySide.call(
        'ritual_ZN23QXmlStreamReaderPrivate23resolvePublicNamespacesEv',
    )

  def resolveDtd(self) -> None:
    """
    Calls Qt's 'void QXmlStreamReaderPrivate::resolveDtd()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qxmlstreamreaderprivate.html#resolveDtd
    """
    #  void QXmlStreamReaderPrivate::resolveDtd()
    self.uglySide.call('ritual_ZN23QXmlStreamReaderPrivate10resolveDtdEv')

  @overload(int)
  def resolveCharRef(self, symbolIndex: int) -> int:
    """
    Calls Qt's 'uint QXmlStreamReaderPrivate::resolveCharRef(int
    symbolIndex)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qxmlstreamreaderprivate.html#resolveCharRef

    Parameters
    ----------

    symbolIndex : int
      Passed on as it is.
    """
    #  uint QXmlStreamReaderPrivate::resolveCharRef(int symbolIndex)
    return self.uglySide.call(
        'ritual_ZN23QXmlStreamReaderPrivate14resolveCharRefEi', symbolIndex,
    )

  def startDocument(self) -> None:
    """
    Calls Qt's 'void QXmlStreamReaderPrivate::startDocument()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qxmlstreamreaderprivate.html#startDocument
    """
    #  void QXmlStreamReaderPrivate::startDocument()
    self.uglySide.call('ritual_ZN23QXmlStreamReaderPrivate13startDocumentEv')

  @overload(int)
  def resume(self, rule: int) -> None:
    """
    Calls Qt's 'void QXmlStreamReaderPrivate::resume(int rule)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qxmlstreamreaderprivate.html#resume

    Parameters
    ----------

    rule : int
      Passed on as it is.
    """
    #  void QXmlStreamReaderPrivate::resume(int rule)
    self.uglySide.call('ritual_ZN23QXmlStreamReaderPrivate6resumeEi', rule)

  def reallocateStack(self) -> None:
    """
    Calls Qt's 'void QXmlStreamReaderPrivate::reallocateStack()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qxmlstreamreaderprivate.html#reallocateStack
    """
    #  void QXmlStreamReaderPrivate::reallocateStack()
    self.uglySide.call(
        'ritual_ZN23QXmlStreamReaderPrivate15reallocateStackEv',
    )

  def clearTextBuffer(self) -> None:
    """
    Calls Qt's 'void QXmlStreamReaderPrivate::clearTextBuffer()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qxmlstreamreaderprivate.html#clearTextBuffer
    """
    #  void QXmlStreamReaderPrivate::clearTextBuffer()
    self.uglySide.call(
        'ritual_ZN23QXmlStreamReaderPrivate15clearTextBufferEv',
    )

  @overload(int)
  def symString(self, index: int) -> QtPrivate.XmlStringRef:
    """
    Calls Qt's 'XmlStringRef QXmlStreamReaderPrivate::symString(int index)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qxmlstreamreaderprivate.html#symString

    Parameters
    ----------

    index : int
      Passed on as it is.

    Returns
    -------

    QtPrivate.XmlStringRef
      A new cute QtPrivate::XmlStringRef around the copy Qt gave back. Python
      owns it.
    """
    #  XmlStringRef QXmlStreamReaderPrivate::symString(int index)
    address = self.uglySide.call(
        'ritual_ZN23QXmlStreamReaderPrivate9symStringEi', index,
    )
    return QtPrivate.XmlStringRef._cuteOwning(address)

  @overload(Value)
  def symString(self, symbol: Value) -> QtPrivate.XmlStringRef:
    """
    Calls Qt's 'XmlStringRef QXmlStreamReaderPrivate::symString(const Value
    &symbol)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qxmlstreamreaderprivate.html#symString

    Parameters
    ----------

    symbol : Value
      Passed on as a value: Qt reads the C++ QXmlStreamReaderPrivate::Value,
      which stays Python's own.

    Returns
    -------

    QtPrivate.XmlStringRef
      A new cute QtPrivate::XmlStringRef around the copy Qt gave back. Python
      owns it.
    """
    #  XmlStringRef QXmlStreamReaderPrivate::symString(const Value &symbol)
    address = self.uglySide.call(
        'ritual_ZN23QXmlStreamReaderPrivate9symStringERKNS_5ValueE',
        self._valueOf(symbol),
    )
    return QtPrivate.XmlStringRef._cuteOwning(address)

  @overload(int)
  def symName(self, index: int) -> QtPrivate.XmlStringRef:
    """
    Calls Qt's 'XmlStringRef QXmlStreamReaderPrivate::symName(int index)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qxmlstreamreaderprivate.html#symName

    Parameters
    ----------

    index : int
      Passed on as it is.

    Returns
    -------

    QtPrivate.XmlStringRef
      A new cute QtPrivate::XmlStringRef around the copy Qt gave back. Python
      owns it.
    """
    #  XmlStringRef QXmlStreamReaderPrivate::symName(int index)
    address = self.uglySide.call(
        'ritual_ZN23QXmlStreamReaderPrivate7symNameEi', index,
    )
    return QtPrivate.XmlStringRef._cuteOwning(address)

  @overload(Value)
  def symName(self, symbol: Value) -> QtPrivate.XmlStringRef:
    """
    Calls Qt's 'XmlStringRef QXmlStreamReaderPrivate::symName(const Value
    &symbol)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qxmlstreamreaderprivate.html#symName

    Parameters
    ----------

    symbol : Value
      Passed on as a value: Qt reads the C++ QXmlStreamReaderPrivate::Value,
      which stays Python's own.

    Returns
    -------

    QtPrivate.XmlStringRef
      A new cute QtPrivate::XmlStringRef around the copy Qt gave back. Python
      owns it.
    """
    #  XmlStringRef QXmlStreamReaderPrivate::symName(const Value &symbol)
    address = self.uglySide.call(
        'ritual_ZN23QXmlStreamReaderPrivate7symNameERKNS_5ValueE',
        self._valueOf(symbol),
    )
    return QtPrivate.XmlStringRef._cuteOwning(address)

  @overload(int)
  def symPrefix(self, index: int) -> QtPrivate.XmlStringRef:
    """
    Calls Qt's 'XmlStringRef QXmlStreamReaderPrivate::symPrefix(int index)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qxmlstreamreaderprivate.html#symPrefix

    Parameters
    ----------

    index : int
      Passed on as it is.

    Returns
    -------

    QtPrivate.XmlStringRef
      A new cute QtPrivate::XmlStringRef around the copy Qt gave back. Python
      owns it.
    """
    #  XmlStringRef QXmlStreamReaderPrivate::symPrefix(int index)
    address = self.uglySide.call(
        'ritual_ZN23QXmlStreamReaderPrivate9symPrefixEi', index,
    )
    return QtPrivate.XmlStringRef._cuteOwning(address)

  @overload(Value)
  def symPrefix(self, symbol: Value) -> QtPrivate.XmlStringRef:
    """
    Calls Qt's 'XmlStringRef QXmlStreamReaderPrivate::symPrefix(const Value
    &symbol)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qxmlstreamreaderprivate.html#symPrefix

    Parameters
    ----------

    symbol : Value
      Passed on as a value: Qt reads the C++ QXmlStreamReaderPrivate::Value,
      which stays Python's own.

    Returns
    -------

    QtPrivate.XmlStringRef
      A new cute QtPrivate::XmlStringRef around the copy Qt gave back. Python
      owns it.
    """
    #  XmlStringRef QXmlStreamReaderPrivate::symPrefix(const Value &symbol)
    address = self.uglySide.call(
        'ritual_ZN23QXmlStreamReaderPrivate9symPrefixERKNS_5ValueE',
        self._valueOf(symbol),
    )
    return QtPrivate.XmlStringRef._cuteOwning(address)

  def clearSym(self) -> None:
    """
    Calls Qt's 'void QXmlStreamReaderPrivate::clearSym()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qxmlstreamreaderprivate.html#clearSym
    """
    #  void QXmlStreamReaderPrivate::clearSym()
    self.uglySide.call('ritual_ZN23QXmlStreamReaderPrivate8clearSymEv')

  def filterCarriageReturn(self) -> int:
    """
    Calls Qt's 'uint QXmlStreamReaderPrivate::filterCarriageReturn()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qxmlstreamreaderprivate.html#filterCarriageReturn
    """
    #  uint QXmlStreamReaderPrivate::filterCarriageReturn()
    return self.uglySide.call(
        'ritual_ZN23QXmlStreamReaderPrivate20filterCarriageReturnEv',
    )

  def getChar(self) -> int:
    """
    Calls Qt's 'uint QXmlStreamReaderPrivate::getChar()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qxmlstreamreaderprivate.html#getChar
    """
    #  uint QXmlStreamReaderPrivate::getChar()
    return self.uglySide.call('ritual_ZN23QXmlStreamReaderPrivate7getCharEv')

  def peekChar(self) -> int:
    """
    Calls Qt's 'uint QXmlStreamReaderPrivate::peekChar()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qxmlstreamreaderprivate.html#peekChar
    """
    #  uint QXmlStreamReaderPrivate::peekChar()
    return self.uglySide.call(
        'ritual_ZN23QXmlStreamReaderPrivate8peekCharEv',
    )

  @overload(int)
  def putChar(self, c: int) -> None:
    """
    Calls Qt's 'void QXmlStreamReaderPrivate::putChar(uint c)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qxmlstreamreaderprivate.html#putChar

    Parameters
    ----------

    c : int
      Passed on as it is.
    """
    #  void QXmlStreamReaderPrivate::putChar(uint c)
    self.uglySide.call('ritual_ZN23QXmlStreamReaderPrivate7putCharEj', c)

  @overload(QChar)
  def putChar(self, c: QChar) -> None:
    """
    Calls Qt's 'void QXmlStreamReaderPrivate::putChar(QChar c)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qxmlstreamreaderprivate.html#putChar

    Parameters
    ----------

    c : QChar
      Passed on as a value: Qt reads the C++ QChar, which stays Python's own.
    """
    #  void QXmlStreamReaderPrivate::putChar(QChar c)
    self.uglySide.call(
        'ritual_ZN23QXmlStreamReaderPrivate7putCharE5QChar',
        self._valueOf(c),
    )

  @overload(str)
  @overload(str, int)
  def putString(self, s: str, from_: int = 0) -> None:
    """
    Calls Qt's 'void QXmlStreamReaderPrivate::putString(QStringView s,
    qsizetype from)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qxmlstreamreaderprivate.html#putString

    Parameters
    ----------

    s : str
      Passed on as it is: a QString is made of it for the call.

    from_ : int
      Passed on as it is. May be left out, as in Qt: it is then 0.
    """
    #  void QXmlStreamReaderPrivate::putString(QStringView s, qsizetype from)
    self.uglySide.call(
        'ritual_ZN23QXmlStreamReaderPrivate9putStringE11QStringViewx',
        s, from_,
    )

  @overload(str)
  def putStringLiteral(self, s: str) -> None:
    """
    Calls Qt's 'void QXmlStreamReaderPrivate::putStringLiteral(QStringView
    s)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qxmlstreamreaderprivate.html#putStringLiteral

    Parameters
    ----------

    s : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void QXmlStreamReaderPrivate::putStringLiteral(QStringView s)
    self.uglySide.call(
        'ritual_ZN23QXmlStreamReaderPrivate16putStringLiteralE11QStringView',
        s,
    )

  @overload(str)
  def putReplacement(self, s: str) -> None:
    """
    Calls Qt's 'void QXmlStreamReaderPrivate::putReplacement(QStringView s)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qxmlstreamreaderprivate.html#putReplacement

    Parameters
    ----------

    s : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void QXmlStreamReaderPrivate::putReplacement(QStringView s)
    self.uglySide.call(
        'ritual_ZN23QXmlStreamReaderPrivate14putReplacementE11QStringView',
        s,
    )

  @overload(str)
  def putReplacementInAttributeValue(self, s: str) -> None:
    """
    Calls Qt's 'void
    QXmlStreamReaderPrivate::putReplacementInAttributeValue(QStringView s)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qxmlstreamreaderprivate.html

    Parameters
    ----------

    s : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void QXmlStreamReaderPrivate::putReplacementInAttributeValue(
    #      QStringView s)
    self.uglySide.call(
        'ritual_ZN23QXmlStreamReaderPrivate30putReplacementInAttributeValue'
        'E11QStringView',
        s,
    )

  def getChar_helper(self) -> int:
    """
    Calls Qt's 'uint QXmlStreamReaderPrivate::getChar_helper()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qxmlstreamreaderprivate.html#getChar_helper
    """
    #  uint QXmlStreamReaderPrivate::getChar_helper()
    return self.uglySide.call(
        'ritual_ZN23QXmlStreamReaderPrivate14getChar_helperEv',
    )

  @overload(str)
  @overload(NoneType)
  @overload(str, int)
  @overload(NoneType, int)
  def scanUntil(self, str: Optional[str], tokenToInject: int = -1) -> bool:
    """
    Calls Qt's 'bool QXmlStreamReaderPrivate::scanUntil(const char *str,
    short tokenToInject)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qxmlstreamreaderprivate.html#scanUntil

    Parameters
    ----------

    str : Optional[str]
      Passed on as the bytes of the text. None is passed on as no text.

    tokenToInject : int
      Passed on as it is. May be left out, as in Qt: it is then -1.
    """
    #  bool QXmlStreamReaderPrivate::scanUntil(const char *str, short
    #      tokenToInject)
    return self.uglySide.call(
        'ritual_ZN23QXmlStreamReaderPrivate9scanUntilEPKcs',
        self._bytesOf(str), tokenToInject,
    )

  @overload(str, int)
  @overload(NoneType, int)
  @overload(str, int, bool)
  @overload(NoneType, int, bool)
  def scanString(
      self,
      str: Optional[str],
      tokenToInject: int,
      requireSpace: bool = True,
  ) -> bool:
    """
    Calls Qt's 'bool QXmlStreamReaderPrivate::scanString(const char *str,
    short tokenToInject, bool requireSpace)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qxmlstreamreaderprivate.html#scanString

    Parameters
    ----------

    str : Optional[str]
      Passed on as the bytes of the text. None is passed on as no text.

    tokenToInject : int
      Passed on as it is.

    requireSpace : bool
      Passed on as it is. May be left out, as in Qt: it is then True.
    """
    #  bool QXmlStreamReaderPrivate::scanString(const char *str, short
    #      tokenToInject, bool requireSpace)
    return self.uglySide.call(
        'ritual_ZN23QXmlStreamReaderPrivate10scanStringEPKcsb',
        self._bytesOf(str), tokenToInject, requireSpace,
    )

  @overload(int)
  def injectToken(self, tokenToInject: int) -> None:
    """
    Calls Qt's 'void QXmlStreamReaderPrivate::injectToken(ushort
    tokenToInject)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qxmlstreamreaderprivate.html#injectToken

    Parameters
    ----------

    tokenToInject : int
      Passed on as it is.
    """
    #  void QXmlStreamReaderPrivate::injectToken(ushort tokenToInject)
    self.uglySide.call(
        'ritual_ZN23QXmlStreamReaderPrivate11injectTokenEt', tokenToInject,
    )

  @overload(str)
  def resolveUndeclaredEntity(self, name: str) -> str:
    """
    Calls Qt's 'QString
    QXmlStreamReaderPrivate::resolveUndeclaredEntity(const QString &name)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qxmlstreamreaderprivate.html

    Parameters
    ----------

    name : str
      Passed on as it is: a QString is made of it for the call.

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QXmlStreamReaderPrivate::resolveUndeclaredEntity(const QString
    #      &name)
    return self.uglySide.call(
        'ritual_ZN23QXmlStreamReaderPrivate23resolveUndeclaredEntityERK7QSt'
        'ring',
        name,
    )

  def fastScanLiteralContent(self) -> int:
    """
    Calls Qt's 'qsizetype QXmlStreamReaderPrivate::fastScanLiteralContent()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qxmlstreamreaderprivate.html
    """
    #  qsizetype QXmlStreamReaderPrivate::fastScanLiteralContent()
    return self.uglySide.call(
        'ritual_ZN23QXmlStreamReaderPrivate22fastScanLiteralContentEv',
    )

  def fastScanSpace(self) -> int:
    """
    Calls Qt's 'qsizetype QXmlStreamReaderPrivate::fastScanSpace()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qxmlstreamreaderprivate.html#fastScanSpace
    """
    #  qsizetype QXmlStreamReaderPrivate::fastScanSpace()
    return self.uglySide.call(
        'ritual_ZN23QXmlStreamReaderPrivate13fastScanSpaceEv',
    )

  def fastScanContentCharList(self) -> int:
    """
    Calls Qt's 'qsizetype
    QXmlStreamReaderPrivate::fastScanContentCharList()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qxmlstreamreaderprivate.html
    """
    #  qsizetype QXmlStreamReaderPrivate::fastScanContentCharList()
    return self.uglySide.call(
        'ritual_ZN23QXmlStreamReaderPrivate23fastScanContentCharListEv',
    )

  @overload()
  @overload(Value)
  @overload(NoneType)
  def fastScanName(self, val: Optional[Value] = None) -> Optional[int]:
    """
    Calls Qt's 'std::optional<qsizetype>
    QXmlStreamReaderPrivate::fastScanName(Value *val)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qxmlstreamreaderprivate.html#fastScanName

    Parameters
    ----------

    val : Optional[Value]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.

    Returns
    -------

    Optional[int]
      What Qt gave back. None where Qt gave back none.
    """
    #  std::optional<qsizetype> QXmlStreamReaderPrivate::fastScanName(Value
    #      *val)
    address = self.uglySide.call(
        'ritual_ZN23QXmlStreamReaderPrivate12fastScanNameEPNS_5ValueE',
        self._addressOf(val),
    )
    if address is None:
      return None
    found = ctypes.c_longlong.from_address(address).value
    return found

  def fastScanNMTOKEN(self) -> int:
    """
    Calls Qt's 'qsizetype QXmlStreamReaderPrivate::fastScanNMTOKEN()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qxmlstreamreaderprivate.html#fastScanNMTOKEN
    """
    #  qsizetype QXmlStreamReaderPrivate::fastScanNMTOKEN()
    return self.uglySide.call(
        'ritual_ZN23QXmlStreamReaderPrivate15fastScanNMTOKENEv',
    )

  @overload(QXmlStreamReader.Error)
  @overload(QXmlStreamReader.Error, str)
  def raiseError(
      self,
      error: QXmlStreamReader.Error,
      message: str = '',
  ) -> None:
    """
    Calls Qt's 'void
    QXmlStreamReaderPrivate::raiseError(QXmlStreamReader::Error error, const
    QString &message)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qxmlstreamreaderprivate.html#raiseError

    Parameters
    ----------

    error : QXmlStreamReader.Error
      Passed on as its number.

    message : str
      Passed on as it is: a QString is made of it for the call. May be left
      out, as in Qt: it is then ''.
    """
    #  void QXmlStreamReaderPrivate::raiseError(QXmlStreamReader::Error
    #      error, const QString &message)
    self.uglySide.call(
        'ritual_ZN23QXmlStreamReaderPrivate10raiseErrorEN16QXmlStreamReader'
        '5ErrorERK7QString',
        error.value, message,
    )

  @overload(str)
  def raiseWellFormedError(self, message: str) -> None:
    """
    Calls Qt's 'void QXmlStreamReaderPrivate::raiseWellFormedError(const
    QString &message)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qxmlstreamreaderprivate.html#raiseWellFormedError

    Parameters
    ----------

    message : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void QXmlStreamReaderPrivate::raiseWellFormedError(const QString
    #      &message)
    self.uglySide.call(
        'ritual_ZN23QXmlStreamReaderPrivate20raiseWellFormedErrorERK7QStrin'
        'g',
        message,
    )

  def raiseNamePrefixTooLongError(self) -> None:
    """
    Calls Qt's 'void QXmlStreamReaderPrivate::raiseNamePrefixTooLongError()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qxmlstreamreaderprivate.html
    """
    #  void QXmlStreamReaderPrivate::raiseNamePrefixTooLongError()
    self.uglySide.call(
        'ritual_ZN23QXmlStreamReaderPrivate27raiseNamePrefixTooLongErrorEv',
    )

  @staticmethod
  def checkPublicLiteral(*__, **_) -> Never:
    """
    Qt's 'void QXmlStreamReaderPrivate::checkPublicLiteral(QStringView
    publicId)': Qt's library has no name for it, and its code in Qt's source
    does not compile apart from its file: use of undeclared identifier
    'isAsciiLetterOrNumber'; did you mean
    'QtMiscUtils::isAsciiLetterOrNumber'?.
    """
    raise NotImplementedError(
        "'QXmlStreamReaderPrivate.checkPublicLiteral' has no cute function "
        "yet. Qt's 'void "
        "QXmlStreamReaderPrivate::checkPublicLiteral(QStringView "
        "publicId)': Qt's library has no name for it, and its code in Qt's "
        "source does not compile apart from its file: use of undeclared "
        "identifier 'isAsciiLetterOrNumber'; did you mean "
        "'QtMiscUtils::isAsciiLetterOrNumber'?.")

  @staticmethod
  def checkStartDocument(*__, **_) -> Never:
    """
    Qt's 'bool QXmlStreamReaderPrivate::checkStartDocument()': leans on
    'QXmlStreamGrammar::spell', which Qt's source does not mark for use from
    outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QXmlStreamReaderPrivate.checkStartDocument' has no cute function "
        "yet. Qt's 'bool QXmlStreamReaderPrivate::checkStartDocument()': "
        "leans on 'QXmlStreamGrammar::spell', which Qt's source does not "
        "mark for use from outside Qt and has no code for that could be "
        "taken.")

  @staticmethod
  def checkToken(*__, **_) -> Never:
    """
    Qt's 'void QXmlStreamReaderPrivate::checkToken()': Qt's library has no
    name for it, and its code in Qt's source does not compile apart from its
    file: use of undeclared identifier 'contextString'.
    """
    raise NotImplementedError(
        "'QXmlStreamReaderPrivate.checkToken' has no cute function yet. "
        "Qt's 'void QXmlStreamReaderPrivate::checkToken()': Qt's library "
        "has no name for it, and its code in Qt's source does not compile "
        "apart from its file: use of undeclared identifier 'contextString'.")

  @staticmethod
  def consumeRule(*__, **_) -> Never:
    """
    Qt's 'void QXmlStreamReaderPrivate::consumeRule(int a0)': cannot be
    called and cannot be called through the meta-object and cannot be copied:
    no header file has its code, Qt's source does not mark it or its class
    for use from outside Qt or writes it 'inline' or nowhere, and it is no
    signal, slot or invokable function giving back nothing, of a class built
    on QObject, and Qt's source has no code for it that could be told from
    the rest.
    """
    raise NotImplementedError(
        "'QXmlStreamReaderPrivate.consumeRule' has no cute function yet. "
        "Qt's 'void QXmlStreamReaderPrivate::consumeRule(int a0)': cannot "
        "be called and cannot be called through the meta-object and cannot "
        "be copied: no header file has its code, Qt's source does not mark "
        "it or its class for use from outside Qt or writes it 'inline' or "
        "nowhere, and it is no signal, slot or invokable function giving "
        "back nothing, of a class built on QObject, and Qt's source has no "
        "code for it that could be told from the rest.")

  @staticmethod
  def namespaceForPrefix(*__, **_) -> Never:
    """
    Qt's 'XmlStringRef
    QXmlStreamReaderPrivate::namespaceForPrefix(QStringView prefix)': Qt's
    library has no name for it, and its code in Qt's source does not compile
    apart from its file: unknown type name 'XmlStringRef'.
    """
    raise NotImplementedError(
        "'QXmlStreamReaderPrivate.namespaceForPrefix' has no cute function "
        "yet. Qt's 'XmlStringRef "
        "QXmlStreamReaderPrivate::namespaceForPrefix(QStringView prefix)': "
        "Qt's library has no name for it, and its code in Qt's source does "
        "not compile apart from its file: unknown type name 'XmlStringRef'.")

  @staticmethod
  def parse(*__, **_) -> Never:
    """
    Qt's 'bool QXmlStreamReaderPrivate::parse()': leans on
    'QXmlStreamGrammar::action_info', which Qt's source does not mark for use
    from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QXmlStreamReaderPrivate.parse' has no cute function yet. Qt's "
        "'bool QXmlStreamReaderPrivate::parse()': leans on "
        "'QXmlStreamGrammar::action_info', which Qt's source does not mark "
        "for use from outside Qt and has no code for that could be taken.")

  @staticmethod
  def parseEntity(*__, **_) -> Never:
    """
    Qt's 'void QXmlStreamReaderPrivate::parseEntity(const QString &value)':
    leans on 'QXmlStreamGrammar::action_info', which Qt's source does not
    mark for use from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QXmlStreamReaderPrivate.parseEntity' has no cute function yet. "
        "Qt's 'void QXmlStreamReaderPrivate::parseEntity(const QString "
        "&value)': leans on 'QXmlStreamGrammar::action_info', which Qt's "
        "source does not mark for use from outside Qt and has no code for "
        "that could be taken.")

  @staticmethod
  def parseError(*__, **_) -> Never:
    """
    Qt's 'void QXmlStreamReaderPrivate::parseError()': leans on
    'QXmlStreamGrammar::action_info', which Qt's source does not mark for use
    from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QXmlStreamReaderPrivate.parseError' has no cute function yet. "
        "Qt's 'void QXmlStreamReaderPrivate::parseError()': leans on "
        "'QXmlStreamGrammar::action_info', which Qt's source does not mark "
        "for use from outside Qt and has no code for that could be taken.")

  @staticmethod
  def resolveTag(*__, **_) -> Never:
    """
    Qt's 'void QXmlStreamReaderPrivate::resolveTag()': leans on
    'QXmlStreamReaderPrivate::namespaceForPrefix(QStringView)', which Qt's
    source does not mark for use from outside Qt and has no code for that
    could be taken.
    """
    raise NotImplementedError(
        "'QXmlStreamReaderPrivate.resolveTag' has no cute function yet. "
        "Qt's 'void QXmlStreamReaderPrivate::resolveTag()': leans on "
        "'QXmlStreamReaderPrivate::namespaceForPrefix(QStringView)', which "
        "Qt's source does not mark for use from outside Qt and has no code "
        "for that could be taken.")

  @staticmethod
  def scanAfterDefaultDecl(*__, **_) -> Never:
    """
    Qt's 'bool QXmlStreamReaderPrivate::scanAfterDefaultDecl()': leans on
    'QXmlStreamGrammar::spell', which Qt's source does not mark for use from
    outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QXmlStreamReaderPrivate.scanAfterDefaultDecl' has no cute "
        "function yet. Qt's 'bool "
        "QXmlStreamReaderPrivate::scanAfterDefaultDecl()': leans on "
        "'QXmlStreamGrammar::spell', which Qt's source does not mark for "
        "use from outside Qt and has no code for that could be taken.")

  @staticmethod
  def scanAfterLangleBang(*__, **_) -> Never:
    """
    Qt's 'bool QXmlStreamReaderPrivate::scanAfterLangleBang()': leans on
    'QXmlStreamGrammar::spell', which Qt's source does not mark for use from
    outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QXmlStreamReaderPrivate.scanAfterLangleBang' has no cute function "
        "yet. Qt's 'bool QXmlStreamReaderPrivate::scanAfterLangleBang()': "
        "leans on 'QXmlStreamGrammar::spell', which Qt's source does not "
        "mark for use from outside Qt and has no code for that could be "
        "taken.")

  @staticmethod
  def scanAttType(*__, **_) -> Never:
    """
    Qt's 'bool QXmlStreamReaderPrivate::scanAttType()': leans on
    'QXmlStreamGrammar::spell', which Qt's source does not mark for use from
    outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QXmlStreamReaderPrivate.scanAttType' has no cute function yet. "
        "Qt's 'bool QXmlStreamReaderPrivate::scanAttType()': leans on "
        "'QXmlStreamGrammar::spell', which Qt's source does not mark for "
        "use from outside Qt and has no code for that could be taken.")

  @staticmethod
  def scanNData(*__, **_) -> Never:
    """
    Qt's 'bool QXmlStreamReaderPrivate::scanNData()': leans on
    'QXmlStreamGrammar::spell', which Qt's source does not mark for use from
    outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QXmlStreamReaderPrivate.scanNData' has no cute function yet. Qt's "
        "'bool QXmlStreamReaderPrivate::scanNData()': leans on "
        "'QXmlStreamGrammar::spell', which Qt's source does not mark for "
        "use from outside Qt and has no code for that could be taken.")

  @staticmethod
  def scanPublicOrSystem(*__, **_) -> Never:
    """
    Qt's 'bool QXmlStreamReaderPrivate::scanPublicOrSystem()': leans on
    'QXmlStreamGrammar::spell', which Qt's source does not mark for use from
    outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QXmlStreamReaderPrivate.scanPublicOrSystem' has no cute function "
        "yet. Qt's 'bool QXmlStreamReaderPrivate::scanPublicOrSystem()': "
        "leans on 'QXmlStreamGrammar::spell', which Qt's source does not "
        "mark for use from outside Qt and has no code for that could be "
        "taken.")

  @staticmethod
  def setType(*__, **_) -> Never:
    """
    Qt's 'void QXmlStreamReaderPrivate::setType(const
    QXmlStreamReader::TokenType t)': takes a type Python has no way to hand
    over yet.
    """
    raise NotImplementedError(
        "'QXmlStreamReaderPrivate.setType' has no cute function yet. Qt's "
        "'void QXmlStreamReaderPrivate::setType(const "
        "QXmlStreamReader::TokenType t)': takes a type Python has no way to "
        "hand over yet.")

  @staticmethod
  def symQName(*__, **_) -> Never:
    """
    Qt's 'R QXmlStreamReaderPrivate::symQName(int index)': the compiler
    refuses its ritual as it would be written here: unknown type name 'R'.
    """
    raise NotImplementedError(
        "'QXmlStreamReaderPrivate.symQName' has no cute function yet. Qt's "
        "'R QXmlStreamReaderPrivate::symQName(int index)': the compiler "
        "refuses its ritual as it would be written here: unknown type name "
        "'R'.")

  @staticmethod
  def write(*__, **_) -> Never:
    """
    - Qt's 'void QXmlStreamReaderPrivate::write(const QString &a0)': cannot
      be called and cannot be called through the meta-object and cannot be
      copied: no header file has its code, Qt's source does not mark it or
      its class for use from outside Qt or writes it 'inline' or nowhere, and
      it is no signal, slot or invokable function giving back nothing, of a
      class built on QObject, and Qt's source has no code for it that could
      be told from the rest.
    - Qt's 'void QXmlStreamReaderPrivate::write(const char *a0)': cannot be
      called and cannot be called through the meta-object and cannot be
      copied: no header file has its code, Qt's source does not mark it or
      its class for use from outside Qt or writes it 'inline' or nowhere, and
      it is no signal, slot or invokable function giving back nothing, of a
      class built on QObject, and Qt's source has no code for it that could
      be told from the rest.
    """
    raise NotImplementedError(
        "'QXmlStreamReaderPrivate.write' has no cute function yet. Qt's "
        "'void QXmlStreamReaderPrivate::write(const QString &a0)': cannot "
        "be called and cannot be called through the meta-object and cannot "
        "be copied: no header file has its code, Qt's source does not mark "
        "it or its class for use from outside Qt or writes it 'inline' or "
        "nowhere, and it is no signal, slot or invokable function giving "
        "back nothing, of a class built on QObject, and Qt's source has no "
        "code for it that could be told from the rest. Qt's 'void "
        "QXmlStreamReaderPrivate::write(const char *a0)': cannot be called "
        "and cannot be called through the meta-object and cannot be copied: "
        "no header file has its code, Qt's source does not mark it or its "
        "class for use from outside Qt or writes it 'inline' or nowhere, "
        "and it is no signal, slot or invokable function giving back "
        "nothing, of a class built on QObject, and Qt's source has no code "
        "for it that could be told from the rest.")
