"""
QDomParser binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtXml/6.12.0/QtXml/private/qdomhelpers_p.h, Qt 6.12.0. Changes made here
#  are lost.
#
#  Qt means QDomParser to be private: it declares the class in a header it
#  calls private. cutienator does not care. Qt hands objects of the class out
#  all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals
from . import QDomDocument

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from ..QtCore import QXmlStreamReader
  from . import QDomDocumentPrivate
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QDomDocumentPrivate = WAIT['QDomDocumentPrivate']
  QXmlStreamReader = WAIT['QXmlStreamReader']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QDomParser(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QDomParser: a plain Python object standing in front
  of one C++ QDomParser.

  C++ hands a QDomParser around as a copy, so every C++ QDomParser behind a
  cute one is Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QDomParser that has a ritual and that Python can
  call so far, 2 names in all: 'tr', 'result'. It can be made from Python, in
  2 ways; see '__init__'. The data members of Qt's QDomParser that Python can
  read are attributes, 2 in all: 'reader', 'domBuilder'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QDomParser::~QDomParser()': the destructor: Python removes its C++
    QDomParser by it, and has no other use for it.

  What has no ritual
  ------------------

  4 of the 9 functions Qt declares: 4 leans on 'QDomNodePrivate.

  What to expect
  --------------

  - The C++ QDomParser is created at the first use, not by 'QDomParser(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QDomParser back gives a copy the ritual made for
    Python, in a new cute QDomParser.
  - Each name of Qt's QDomParser that has no cute function yet, 'parse',
    'parseBody', 'parseMarkupDecl', 'parseProlog', holds a function that
    raises 'NotImplementedError', and its docstring says why.
  """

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
  def tr(
      sourceText: Optional[str],
      disambiguation: Optional[str] = None,
      n: int = -1,
  ) -> str:
    """
    Calls Qt's 'QString QDomParser::tr(const char *sourceText, const char
    *disambiguation, int n)'.

    Qt's own words: https://doc.qt.io/qt-6/qdomparser.html#tr

    Parameters
    ----------

    sourceText : Optional[str]
      Passed on as the bytes of the text. None is passed on as no text.

    disambiguation : Optional[str]
      Passed on as the bytes of the text. None is passed on as no text. May
      be left out, as in Qt: it is then None.

    n : int
      Passed on as it is. May be left out, as in Qt: it is then -1.

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QDomParser::tr(const char *sourceText, const char
    #      *disambiguation, int n)
    return Rituals.call(
        'ritual_ZN10QDomParser2trEPKcS1_i',
        CuteMixin._bytesOf(sourceText), CuteMixin._bytesOf(disambiguation),
        n,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QDomParser'

  #  Qt's '~QDomParser()'. Naming it makes this a value class: Python owns
  #  every C++ QDomParser behind a cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN10QDomParserD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QDomParser, each read and written by rituals of
  #  its own. A member that is a value of a class is read in place: what
  #  reading it gives stands for the member itself, so a change made through
  #  it changes this object, as in C++. One that cannot be changed has no
  #  function writing it, and writing it is refused.
  reader = Field()
  domBuilder = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @reader.GET
  def _getReader(self) -> Optional[QXmlStreamReader]:
    """
    Reads Qt's data member 'QXmlStreamReader * QDomParser::reader'.
    """
    #  reads the data member QXmlStreamReader * QDomParser::reader
    address = self.uglySide.call('ritual_get_10QDomParser6reader')
    from ..QtCore import QXmlStreamReader
    return QXmlStreamReader._cuteAt(address)

  @domBuilder.GET
  def _getDomBuilder(self) -> QDomBuilder:
    """
    Reads Qt's data member 'QDomBuilder QDomParser::domBuilder' in place:
    what it gives stands for the member itself, and a change made through it
    changes this QDomParser. It keeps this object alive while it is held.
    """
    #  reads the data member QDomBuilder QDomParser::domBuilder
    address = self.uglySide.call('ritual_get_10QDomParser10domBuilder')
    from . import QDomBuilder
    return QDomBuilder._cuteInside(address, self)

  def result(self) -> QDomDocument.ParseResult:
    """
    Calls Qt's 'QDomDocument::ParseResult QDomParser::result() const'.

    Qt's own words: https://doc.qt.io/qt-6/qdomparser.html#result

    Returns
    -------

    QDomDocument.ParseResult
      A new cute QDomDocument::ParseResult around the copy Qt gave back.
      Python owns it.
    """
    #  QDomDocument::ParseResult QDomParser::result() const
    address = self.uglySide.call('ritual_ZNK10QDomParser6resultEv')
    return QDomDocument.ParseResult._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @reader.SET
  def _setReader(self, value: QXmlStreamReader) -> None:
    """
    Writes Qt's data member 'QXmlStreamReader * QDomParser::reader'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QXmlStreamReader
    if not isinstance(value, (QXmlStreamReader, NoneType)):
      raise TypeException('reader', value, QXmlStreamReader, NoneType)
    #  writes the data member QXmlStreamReader * QDomParser::reader
    self.uglySide.call(
        'ritual_set_10QDomParser6reader', self._addressOf(value),
    )

  @domBuilder.SET
  def _setDomBuilder(self, value: QDomBuilder) -> None:
    """
    Writes Qt's data member 'QDomBuilder QDomParser::domBuilder'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    from . import QDomBuilder
    if not isinstance(value, QDomBuilder):
      raise TypeException('domBuilder', value, QDomBuilder)
    #  writes the data member QDomBuilder QDomParser::domBuilder
    self.uglySide.call(
        'ritual_set_10QDomParser10domBuilder', self._valueOf(value),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QDomParser:
    """
    Gives a new QDomParser made by Qt's copy constructor: a C++ QDomParser of
    its own, which Python owns, holding what this one holds.
    """
    return QDomParser(self)

  def __deepcopy__(self, memo: dict) -> QDomParser:
    """As '__copy__': C++ copies a QDomParser whole."""
    return QDomParser(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(QDomDocumentPrivate, QXmlStreamReader, QDomDocument.ParseOptions)
  @overload(QDomDocumentPrivate, NoneType, QDomDocument.ParseOptions)
  @overload(NoneType, QXmlStreamReader, QDomDocument.ParseOptions)
  @overload(NoneType, NoneType, QDomDocument.ParseOptions)
  def __init__(
      self,
      d: Optional[QDomDocumentPrivate],
      r: Optional[QXmlStreamReader],
      options: QDomDocument.ParseOptions,
  ) -> None:
    """
    Notes what was given, for Qt's
    'QDomParser::QDomParser(QDomDocumentPrivate *d, QXmlStreamReader *r,
    QDomDocument::ParseOptions options)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qdomparser.html#QDomParser

    Parameters
    ----------

    d : Optional[QDomDocumentPrivate]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    r : Optional[QXmlStreamReader]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    options : QDomDocument.ParseOptions
      Passed on as its number.
    """
    #  QDomParser::QDomParser(QDomDocumentPrivate *d, QXmlStreamReader *r,
    #      QDomDocument::ParseOptions options)
    self._noteCreation(QDomParser, lambda: Rituals.call(
        'ritual_ZN10QDomParserC1EP19QDomDocumentPrivateP16QXmlStreamReader6'
        'QFlagsIN12QDomDocument11ParseOptionEE',
        self._addressOf(d), self._addressOf(r), options.value,
    ))

  @overload(THIS)
  def __init__(self, other: QDomParser) -> None:
    """
    Notes what was given, for Qt's 'QDomParser::QDomParser(const QDomParser
    &other)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qdomparser.html#QDomParser

    Parameters
    ----------

    other : QDomParser
      Passed on as a value: Qt reads the C++ QDomParser, which stays Python's
      own.
    """
    #  QDomParser::QDomParser(const QDomParser &other)
    self._noteCreation(QDomParser, lambda: Rituals.call(
        'ritual_ZN10QDomParserC1ERKS_', self._valueOf(other),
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

  @staticmethod
  def parse(*__, **_) -> Never:
    """
    Qt's 'bool QDomParser::parse()': leans on
    'QDomNodePrivate::QDomNodePrivate(QDomDocumentPrivate*,
    QDomNodePrivate*)', which Qt's source does not mark for use from outside
    Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QDomParser.parse' has no cute function yet. Qt's 'bool "
        "QDomParser::parse()': leans on "
        "'QDomNodePrivate::QDomNodePrivate(QDomDocumentPrivate*, "
        "QDomNodePrivate*)', which Qt's source does not mark for use from "
        "outside Qt and has no code for that could be taken.")

  @staticmethod
  def parseBody(*__, **_) -> Never:
    """
    Qt's 'bool QDomParser::parseBody()': leans on
    'QDomNodePrivate::QDomNodePrivate(QDomDocumentPrivate*,
    QDomNodePrivate*)', which Qt's source does not mark for use from outside
    Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QDomParser.parseBody' has no cute function yet. Qt's 'bool "
        "QDomParser::parseBody()': leans on "
        "'QDomNodePrivate::QDomNodePrivate(QDomDocumentPrivate*, "
        "QDomNodePrivate*)', which Qt's source does not mark for use from "
        "outside Qt and has no code for that could be taken.")

  @staticmethod
  def parseMarkupDecl(*__, **_) -> Never:
    """
    Qt's 'bool QDomParser::parseMarkupDecl()': leans on
    'QDomNodePrivate::QDomNodePrivate(QDomDocumentPrivate*,
    QDomNodePrivate*)', which Qt's source does not mark for use from outside
    Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QDomParser.parseMarkupDecl' has no cute function yet. Qt's 'bool "
        "QDomParser::parseMarkupDecl()': leans on "
        "'QDomNodePrivate::QDomNodePrivate(QDomDocumentPrivate*, "
        "QDomNodePrivate*)', which Qt's source does not mark for use from "
        "outside Qt and has no code for that could be taken.")

  @staticmethod
  def parseProlog(*__, **_) -> Never:
    """
    Qt's 'bool QDomParser::parseProlog()': leans on
    'QDomNodePrivate::QDomNodePrivate(QDomDocumentPrivate*,
    QDomNodePrivate*)', which Qt's source does not mark for use from outside
    Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QDomParser.parseProlog' has no cute function yet. Qt's 'bool "
        "QDomParser::parseProlog()': leans on "
        "'QDomNodePrivate::QDomNodePrivate(QDomDocumentPrivate*, "
        "QDomNodePrivate*)', which Qt's source does not mark for use from "
        "outside Qt and has no code for that could be taken.")
