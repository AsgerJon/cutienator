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

import ctypes
from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.keenum import Kee
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, CuteNum, MetaCute, WAIT
from ..occult import Rituals
from ..QtCore import QMap

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional, Tuple

  from ..QtCore import QChar, QString
  from . import QXmlInputSource, QXmlSimpleReader
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QChar = WAIT['QChar']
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
  Python can call so far, 55 names in all: 'initIncrementalParsing',
  'resumeSuspendedCall', 'string', 'stringClear', 'stringAddC', 'name',
  'nameClear', 'nameAddC', 'ref', 'refClear', 'refAddC', 'eat_ws',
  'next_eat_ws', 'next', 'atEnd', 'init', 'initData', 'entityExist',
  'parseBeginOrContinue', 'parseNestedFrames', 'parseElementFrame',
  'parseContentFrame', 'parseChoiceSeqFrame', 'parseProlog', 'parseElement',
  'processElementEmptyTag', 'processElementETagBegin2',
  'processElementAttribute', 'parseMisc', 'parseContent', 'parsePI',
  'parseDoctype', 'parseComment', 'parseName', 'parseNmtoken',
  'parseAttribute', 'parseReference', 'processReference', 'parseExternalID',
  'parsePEReference', 'parseMarkupdecl', 'parseAttlistDecl', 'parseAttType',
  'parseAttValue', 'parseElementDecl', 'parseNotationDecl', 'parseChoiceSeq',
  'parseEntityDecl', 'parseEntityValue', 'parseString', 'insertXmlRef',
  'reportEndEntities', 'reportParseError', 'isExpandedEntityValueTooLarge',
  'q_func'. It can be made from Python, in 1 way; see '__init__'. The data
  members of Qt's QXmlSimpleReaderPrivate that Python can read are
  attributes, 53 in all: 'parameterEntities', 'entities', 'doctype',
  'xmlVersion', 'encoding', 'standalone', 'publicId', 'systemId',
  'thisPublicId', 'thisSystemId', 'attDeclEName', 'attDeclAName',
  'useNamespaces', 'useNamespacePrefixes', 'reportWhitespaceCharData',
  'reportEntities', 'attList', 'contentCharDataRead',
  'skipped_entity_in_content', 'error', 'parsePI_xmldecl',
  'parseName_useRef', 'parseReference_charDataRead',
  'parseReference_context', 'parseExternalID_allowPublicID',
  'parsePEReference_context', 'parseString_s', 'parseStack',
  'xmldecl_possible', 'doctype_read', 'startDTDwasReported', 'Done',
  'contentHnd', 'errorHnd', 'dtdHnd', 'entityRes', 'lexicalHnd', 'declHnd',
  'inputSource', 'c', 'lineNr', 'columnNr', 'nameValue', 'nameArrayPos',
  'nameValueLen', 'refValue', 'refArrayPos', 'refValueLen', 'stringValue',
  'stringArrayPos', 'stringValueLen', 'emptyStr', 'q_ptr'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QXmlSimpleReaderPrivate::~QXmlSimpleReaderPrivate()': the
    destructor: Python never removes a C++ QXmlSimpleReaderPrivate.
  - Qt's 'const QXmlSimpleReader *QXmlSimpleReaderPrivate::q_func() const':
    takes in Python what 'QXmlSimpleReader
    *QXmlSimpleReaderPrivate::q_func()' takes.
  - Qt's 'writes the data member QStack<ParseState> *
    QXmlSimpleReaderPrivate::parseStack': a data member of a type Python has
    no way to hand over yet.

  What has no ritual
  ------------------

  4 of the 65 functions Qt declares: 4 takes or gives a type that cannot be
  passed yet.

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
    'parseFailed', 'pushParseState', 'tryUnwindParseStack', 'unexpectedEof',
    holds a function that raises 'NotImplementedError', and its docstring
    says why.
  """

  #  The enums Qt writes inside QXmlSimpleReaderPrivate, each a class in here
  #  as in C++, and the names Qt has for the combinations of its flags enums.

  class EntityRecognitionContext(CuteNum):
    """
    The enum 'QXmlSimpleReaderPrivate::EntityRecognitionContext' of Qt, with
    the 4 names Qt gives in it.
    """

    InContent = Kee[int](0)
    InAttributeValue = Kee[int](1)
    InEntityValue = Kee[int](2)
    InDTD = Kee[int](3)

  class FrameParseResult(CuteNum, scoped=True):
    """
    The enum 'QXmlSimpleReaderPrivate::FrameParseResult' of Qt, with the 5
    names Qt gives in it. C++ keeps these names inside the enum, so the class
    that holds the enum does not have them.
    """

    Done = Kee[int](0)
    Failed = Kee[int](1)
    EnterElement = Kee[int](2)
    EnterContent = Kee[int](3)
    EnterChoiceSeq = Kee[int](4)

  class FrameType(CuteNum, scoped=True):
    """
    The enum 'QXmlSimpleReaderPrivate::FrameType' of Qt, with the 3 names Qt
    gives in it. C++ keeps these names inside the enum, so the class that
    holds the enum does not have them.
    """

    Element = Kee[int](0)
    Content = Kee[int](1)
    ChoiceSeq = Kee[int](2)

  class Standalone(CuteNum):
    """
    The enum 'QXmlSimpleReaderPrivate::Standalone' of Qt, with the 3 names Qt
    gives in it.
    """

    Yes = Kee[int](0)
    No = Kee[int](1)
    Unknown = Kee[int](2)

  #  The classes Qt writes inside QXmlSimpleReaderPrivate, each a class in
  #  here as in C++.

  class ExternEntity(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QXmlSimpleReaderPrivate::ExternEntity: a plain
    Python object standing in front of one C++
    QXmlSimpleReaderPrivate::ExternEntity.

    C++ hands a QXmlSimpleReaderPrivate::ExternEntity around as a copy, so
    every C++ QXmlSimpleReaderPrivate::ExternEntity behind a cute one is
    Python's own: it is removed, by the ritual named in '__delete_ritual__',
    when the cute object goes.

    What exists
    -----------

    No function of Qt's QXmlSimpleReaderPrivate::ExternEntity yet. It can be
    made from Python, in 3 ways; see '__init__'. The data members of Qt's
    QXmlSimpleReaderPrivate::ExternEntity that Python can read are
    attributes, 3 in all: 'publicId', 'systemId', 'notation'; see the section
    'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QXmlSimpleReaderPrivate::ExternEntity::~ExternEntity()': the
      destructor: Python removes its C++
      QXmlSimpleReaderPrivate::ExternEntity by it, and has no other use for
      it.

    What to expect
    --------------

    - The C++ QXmlSimpleReaderPrivate::ExternEntity is created at the first
      use, not by 'QXmlSimpleReaderPrivate::ExternEntity(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QXmlSimpleReaderPrivate::ExternEntity back gives a
      copy the ritual made for Python, in a new cute
      QXmlSimpleReaderPrivate::ExternEntity.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QXmlSimpleReaderPrivate::ExternEntity'

    #  Qt's '~QXmlSimpleReaderPrivate::ExternEntity()'. Naming it makes this
    #  a value class: Python owns every C++
    #  QXmlSimpleReaderPrivate::ExternEntity behind a cute one, and removes
    #  it by this ritual.
    __delete_ritual__ = (
        'ritual_ZN23QXmlSimpleReaderPrivate12ExternEntityD1Ev')

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QXmlSimpleReaderPrivate::ExternEntity, each
    #  read and written by rituals of its own. A member that is a value of a
    #  class is read in place: what reading it gives stands for the member
    #  itself, so a change made through it changes this object, as in C++.
    #  One that cannot be changed has no function writing it, and writing it
    #  is refused.
    publicId = Field()
    systemId = Field()
    notation = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @publicId.GET
    def _getPublicId(self) -> str:
      """
      Reads Qt's data member 'QString
      QXmlSimpleReaderPrivate::ExternEntity::publicId'.
      """
      #  reads the data member QString
      #      QXmlSimpleReaderPrivate::ExternEntity::publicId
      return self.uglySide.call(
          'ritual_get_23QXmlSimpleReaderPrivate12ExternEntity8publicId',
      )

    @systemId.GET
    def _getSystemId(self) -> str:
      """
      Reads Qt's data member 'QString
      QXmlSimpleReaderPrivate::ExternEntity::systemId'.
      """
      #  reads the data member QString
      #      QXmlSimpleReaderPrivate::ExternEntity::systemId
      return self.uglySide.call(
          'ritual_get_23QXmlSimpleReaderPrivate12ExternEntity8systemId',
      )

    @notation.GET
    def _getNotation(self) -> str:
      """
      Reads Qt's data member 'QString
      QXmlSimpleReaderPrivate::ExternEntity::notation'.
      """
      #  reads the data member QString
      #      QXmlSimpleReaderPrivate::ExternEntity::notation
      return self.uglySide.call(
          'ritual_get_23QXmlSimpleReaderPrivate12ExternEntity8notation',
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @publicId.SET
    def _setPublicId(self, value: str) -> None:
      """
      Writes Qt's data member 'QString
      QXmlSimpleReaderPrivate::ExternEntity::publicId'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      if not isinstance(value, str):
        raise TypeException('publicId', value, str)
      #  writes the data member QString
      #      QXmlSimpleReaderPrivate::ExternEntity::publicId
      self.uglySide.call(
          'ritual_set_23QXmlSimpleReaderPrivate12ExternEntity8publicId',
          value,
      )

    @systemId.SET
    def _setSystemId(self, value: str) -> None:
      """
      Writes Qt's data member 'QString
      QXmlSimpleReaderPrivate::ExternEntity::systemId'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      if not isinstance(value, str):
        raise TypeException('systemId', value, str)
      #  writes the data member QString
      #      QXmlSimpleReaderPrivate::ExternEntity::systemId
      self.uglySide.call(
          'ritual_set_23QXmlSimpleReaderPrivate12ExternEntity8systemId',
          value,
      )

    @notation.SET
    def _setNotation(self, value: str) -> None:
      """
      Writes Qt's data member 'QString
      QXmlSimpleReaderPrivate::ExternEntity::notation'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      if not isinstance(value, str):
        raise TypeException('notation', value, str)
      #  writes the data member QString
      #      QXmlSimpleReaderPrivate::ExternEntity::notation
      self.uglySide.call(
          'ritual_set_23QXmlSimpleReaderPrivate12ExternEntity8notation',
          value,
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> ExternEntity:
      """
      Gives a new QXmlSimpleReaderPrivate::ExternEntity made by Qt's copy
      constructor: a C++ QXmlSimpleReaderPrivate::ExternEntity of its own,
      which Python owns, holding what this one holds.
      """
      return QXmlSimpleReaderPrivate.ExternEntity(self)

    def __deepcopy__(self, memo: dict) -> ExternEntity:
      """As '__copy__': C++ copies a QXmlSimpleReaderPrivate::ExternEntity whole."""
      return QXmlSimpleReaderPrivate.ExternEntity(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QXmlSimpleReaderPrivate::ExternEntity::ExternEntity()', which is
      called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qxmlsimplereaderprivate-externentity.html
      """
      #  QXmlSimpleReaderPrivate::ExternEntity::ExternEntity()
      self._noteCreation(
          QXmlSimpleReaderPrivate.ExternEntity, lambda: Rituals.callFrom(
              'QtCore5Compat',
              'ritual_ZN23QXmlSimpleReaderPrivate12ExternEntityC1Ev',
          ))

    @overload(str, str, str)
    def __init__(self, p: str, s: str, n: str) -> None:
      """
      Notes what was given, for Qt's
      'QXmlSimpleReaderPrivate::ExternEntity::ExternEntity(const QString &p,
      const QString &s, const QString &n)', which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qxmlsimplereaderprivate-externentity.html

      Parameters
      ----------

      p : str
        Passed on as it is: a QString is made of it for the call.

      s : str
        Passed on as it is: a QString is made of it for the call.

      n : str
        Passed on as it is: a QString is made of it for the call.
      """
      #  QXmlSimpleReaderPrivate::ExternEntity::ExternEntity(const QString
      #      &p, const QString &s, const QString &n)
      self._noteCreation(
          QXmlSimpleReaderPrivate.ExternEntity, lambda: Rituals.callFrom(
              'QtCore5Compat',
              'ritual_ZN23QXmlSimpleReaderPrivate12ExternEntityC1ERK7QStrin'
              'gS3_S3_',
              p, s, n,
          ))

    @overload(THIS)
    def __init__(self, other: QXmlSimpleReaderPrivate.ExternEntity) -> None:
      """
      Notes what was given, for Qt's
      'QXmlSimpleReaderPrivate::ExternEntity::ExternEntity(const
      QXmlSimpleReaderPrivate::ExternEntity &other)', which is called at the
      first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qxmlsimplereaderprivate-externentity.html

      Parameters
      ----------

      other : QXmlSimpleReaderPrivate.ExternEntity
        Passed on as a value: Qt reads the C++
        QXmlSimpleReaderPrivate::ExternEntity, which stays Python's own.
      """
      #  QXmlSimpleReaderPrivate::ExternEntity::ExternEntity(const
      #      QXmlSimpleReaderPrivate::ExternEntity &other)
      self._noteCreation(
          QXmlSimpleReaderPrivate.ExternEntity, lambda: Rituals.callFrom(
              'QtCore5Compat',
              'ritual_ZN23QXmlSimpleReaderPrivate12ExternEntityC1ERKS0_',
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

  class ExternParameterEntity(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QXmlSimpleReaderPrivate::ExternParameterEntity: a
    plain Python object standing in front of one C++
    QXmlSimpleReaderPrivate::ExternParameterEntity.

    C++ hands a QXmlSimpleReaderPrivate::ExternParameterEntity around as a
    copy, so every C++ QXmlSimpleReaderPrivate::ExternParameterEntity behind
    a cute one is Python's own: it is removed, by the ritual named in
    '__delete_ritual__', when the cute object goes.

    What exists
    -----------

    No function of Qt's QXmlSimpleReaderPrivate::ExternParameterEntity yet.
    It can be made from Python, in 3 ways; see '__init__'. The data members
    of Qt's QXmlSimpleReaderPrivate::ExternParameterEntity that Python can
    read are attributes, 2 in all: 'publicId', 'systemId'; see the section
    'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QXmlSimpleReaderPrivate::ExternParameterEntity::
      ~ExternParameterEntity()': the destructor: Python removes its C++
      QXmlSimpleReaderPrivate::ExternParameterEntity by it, and has no other
      use for it.

    What to expect
    --------------

    - The C++ QXmlSimpleReaderPrivate::ExternParameterEntity is created at
      the first use, not by
      'QXmlSimpleReaderPrivate::ExternParameterEntity(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QXmlSimpleReaderPrivate::ExternParameterEntity back
      gives a copy the ritual made for Python, in a new cute
      QXmlSimpleReaderPrivate::ExternParameterEntity.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QXmlSimpleReaderPrivate::ExternParameterEntity'

    #  Qt's '~QXmlSimpleReaderPrivate::ExternParameterEntity()'. Naming it
    #  makes this a value class: Python owns every C++
    #  QXmlSimpleReaderPrivate::ExternParameterEntity behind a cute one, and
    #  removes it by this ritual.
    __delete_ritual__ = (
        'ritual_ZN23QXmlSimpleReaderPrivate21ExternParameterEntityD1Ev')

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's
    #  QXmlSimpleReaderPrivate::ExternParameterEntity, each read and written
    #  by rituals of its own. A member that is a value of a class is read in
    #  place: what reading it gives stands for the member itself, so a change
    #  made through it changes this object, as in C++. One that cannot be
    #  changed has no function writing it, and writing it is refused.
    publicId = Field()
    systemId = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @publicId.GET
    def _getPublicId(self) -> str:
      """
      Reads Qt's data member 'QString
      QXmlSimpleReaderPrivate::ExternParameterEntity::publicId'.
      """
      #  reads the data member QString
      #      QXmlSimpleReaderPrivate::ExternParameterEntity::publicId
      return self.uglySide.call(
          'ritual_get_23QXmlSimpleReaderPrivate21ExternParameterEntity8publ'
          'icId',
      )

    @systemId.GET
    def _getSystemId(self) -> str:
      """
      Reads Qt's data member 'QString
      QXmlSimpleReaderPrivate::ExternParameterEntity::systemId'.
      """
      #  reads the data member QString
      #      QXmlSimpleReaderPrivate::ExternParameterEntity::systemId
      return self.uglySide.call(
          'ritual_get_23QXmlSimpleReaderPrivate21ExternParameterEntity8syst'
          'emId',
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @publicId.SET
    def _setPublicId(self, value: str) -> None:
      """
      Writes Qt's data member 'QString
      QXmlSimpleReaderPrivate::ExternParameterEntity::publicId'. Anything but
      what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, str):
        raise TypeException('publicId', value, str)
      #  writes the data member QString
      #      QXmlSimpleReaderPrivate::ExternParameterEntity::publicId
      self.uglySide.call(
          'ritual_set_23QXmlSimpleReaderPrivate21ExternParameterEntity8publ'
          'icId',
          value,
      )

    @systemId.SET
    def _setSystemId(self, value: str) -> None:
      """
      Writes Qt's data member 'QString
      QXmlSimpleReaderPrivate::ExternParameterEntity::systemId'. Anything but
      what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, str):
        raise TypeException('systemId', value, str)
      #  writes the data member QString
      #      QXmlSimpleReaderPrivate::ExternParameterEntity::systemId
      self.uglySide.call(
          'ritual_set_23QXmlSimpleReaderPrivate21ExternParameterEntity8syst'
          'emId',
          value,
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> ExternParameterEntity:
      """
      Gives a new QXmlSimpleReaderPrivate::ExternParameterEntity made by Qt's
      copy constructor: a C++ QXmlSimpleReaderPrivate::ExternParameterEntity
      of its own, which Python owns, holding what this one holds.
      """
      return QXmlSimpleReaderPrivate.ExternParameterEntity(self)

    def __deepcopy__(self, memo: dict) -> ExternParameterEntity:
      """As '__copy__': C++ copies a QXmlSimpleReaderPrivate::ExternParameterEntity whole."""
      return QXmlSimpleReaderPrivate.ExternParameterEntity(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QXmlSimpleReaderPrivate::ExternParameterEntity::ExternParameterEntity(
      )', which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qxmlsimplereaderprivate-externparameterentity.html
      """
      #  QXmlSimpleReaderPrivate::ExternParameterEntity::
      #      ExternParameterEntity()
      self._noteCreation(
          QXmlSimpleReaderPrivate.ExternParameterEntity,
          lambda: Rituals.callFrom(
              'QtCore5Compat',
              'ritual_ZN23QXmlSimpleReaderPrivate21ExternParameterEntityC1E'
              'v',
          ))

    @overload(str, str)
    def __init__(self, p: str, s: str) -> None:
      """
      Notes what was given, for Qt's
      'QXmlSimpleReaderPrivate::ExternParameterEntity::ExternParameterEntity(
      const QString &p, const QString &s)', which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qxmlsimplereaderprivate-externparameterentity.html

      Parameters
      ----------

      p : str
        Passed on as it is: a QString is made of it for the call.

      s : str
        Passed on as it is: a QString is made of it for the call.
      """
      #  QXmlSimpleReaderPrivate::ExternParameterEntity::
      #      ExternParameterEntity(const QString &p, const QString &s)
      self._noteCreation(
          QXmlSimpleReaderPrivate.ExternParameterEntity,
          lambda: Rituals.callFrom(
              'QtCore5Compat',
              'ritual_ZN23QXmlSimpleReaderPrivate21ExternParameterEntityC1E'
              'RK7QStringS3_',
              p, s,
          ))

    @overload(THIS)
    def __init__(
        self,
        other: QXmlSimpleReaderPrivate.ExternParameterEntity,
    ) -> None:
      """
      Notes what was given, for Qt's
      'QXmlSimpleReaderPrivate::ExternParameterEntity::ExternParameterEntity(
      const QXmlSimpleReaderPrivate::ExternParameterEntity &other)', which is
      called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qxmlsimplereaderprivate-externparameterentity.html

      Parameters
      ----------

      other : QXmlSimpleReaderPrivate.ExternParameterEntity
        Passed on as a value: Qt reads the C++
        QXmlSimpleReaderPrivate::ExternParameterEntity, which stays Python's
        own.
      """
      #  QXmlSimpleReaderPrivate::ExternParameterEntity::
      #      ExternParameterEntity(const
      #      QXmlSimpleReaderPrivate::ExternParameterEntity &other)
      self._noteCreation(
          QXmlSimpleReaderPrivate.ExternParameterEntity,
          lambda: Rituals.callFrom(
              'QtCore5Compat',
              'ritual_ZN23QXmlSimpleReaderPrivate21ExternParameterEntityC1E'
              'RKS0_',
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

  class FrameState(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QXmlSimpleReaderPrivate::FrameState: a plain Python
    object standing in front of one C++ QXmlSimpleReaderPrivate::FrameState.

    C++ hands a QXmlSimpleReaderPrivate::FrameState around as a copy, so
    every C++ QXmlSimpleReaderPrivate::FrameState behind a cute one is
    Python's own: it is removed, by the ritual named in '__delete_ritual__',
    when the cute object goes.

    What exists
    -----------

    No function of Qt's QXmlSimpleReaderPrivate::FrameState yet. It can be
    made from Python, in 2 ways; see '__init__'. The data members of Qt's
    QXmlSimpleReaderPrivate::FrameState that Python can read are attributes,
    1 in all: 'state'; see the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QXmlSimpleReaderPrivate::FrameState::~FrameState()': the
      destructor: Python removes its C++ QXmlSimpleReaderPrivate::FrameState
      by it, and has no other use for it.
    - Qt's 'reads the data member FrameType
      QXmlSimpleReaderPrivate::FrameState::frame': gives the enum
      'QXmlSimpleReaderPrivate::FrameType', whose class cannot be named here.

    What to expect
    --------------

    - The C++ QXmlSimpleReaderPrivate::FrameState is created at the first
      use, not by 'QXmlSimpleReaderPrivate::FrameState(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QXmlSimpleReaderPrivate::FrameState back gives a
      copy the ritual made for Python, in a new cute
      QXmlSimpleReaderPrivate::FrameState.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QXmlSimpleReaderPrivate::FrameState'

    #  Qt's '~QXmlSimpleReaderPrivate::FrameState()'. Naming it makes this a
    #  value class: Python owns every C++ QXmlSimpleReaderPrivate::FrameState
    #  behind a cute one, and removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN23QXmlSimpleReaderPrivate10FrameStateD1Ev'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QXmlSimpleReaderPrivate::FrameState, each
    #  read and written by rituals of its own. A member that is a value of a
    #  class is read in place: what reading it gives stands for the member
    #  itself, so a change made through it changes this object, as in C++.
    #  One that cannot be changed has no function writing it, and writing it
    #  is refused.
    state = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @state.GET
    def _getState(self) -> int:
      """
      Reads Qt's data member 'int
      QXmlSimpleReaderPrivate::FrameState::state'.
      """
      #  reads the data member int QXmlSimpleReaderPrivate::FrameState::state
      return self.uglySide.call(
          'ritual_get_23QXmlSimpleReaderPrivate10FrameState5state',
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @state.SET
    def _setState(self, value: int) -> None:
      """
      Writes Qt's data member 'int
      QXmlSimpleReaderPrivate::FrameState::state'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('state', value, int)
      #  writes the data member int
      #      QXmlSimpleReaderPrivate::FrameState::state
      self.uglySide.call(
          'ritual_set_23QXmlSimpleReaderPrivate10FrameState5state', value,
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> FrameState:
      """
      Gives a new QXmlSimpleReaderPrivate::FrameState made by Qt's copy
      constructor: a C++ QXmlSimpleReaderPrivate::FrameState of its own,
      which Python owns, holding what this one holds.
      """
      return QXmlSimpleReaderPrivate.FrameState(self)

    def __deepcopy__(self, memo: dict) -> FrameState:
      """As '__copy__': C++ copies a QXmlSimpleReaderPrivate::FrameState whole."""
      return QXmlSimpleReaderPrivate.FrameState(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QXmlSimpleReaderPrivate::FrameState::FrameState()', which is called at
      the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qxmlsimplereaderprivate-framestate.html
      """
      #  QXmlSimpleReaderPrivate::FrameState::FrameState()
      self._noteCreation(
          QXmlSimpleReaderPrivate.FrameState, lambda: Rituals.callFrom(
              'QtCore5Compat',
              'ritual_ZN23QXmlSimpleReaderPrivate10FrameStateC1Ev',
          ))

    @overload(THIS)
    def __init__(self, other: QXmlSimpleReaderPrivate.FrameState) -> None:
      """
      Notes what was given, for Qt's
      'QXmlSimpleReaderPrivate::FrameState::FrameState(const
      QXmlSimpleReaderPrivate::FrameState &other)', which is called at the
      first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qxmlsimplereaderprivate-framestate.html

      Parameters
      ----------

      other : QXmlSimpleReaderPrivate.FrameState
        Passed on as a value: Qt reads the C++
        QXmlSimpleReaderPrivate::FrameState, which stays Python's own.
      """
      #  QXmlSimpleReaderPrivate::FrameState::FrameState(const
      #      QXmlSimpleReaderPrivate::FrameState &other)
      self._noteCreation(
          QXmlSimpleReaderPrivate.FrameState, lambda: Rituals.callFrom(
              'QtCore5Compat',
              'ritual_ZN23QXmlSimpleReaderPrivate10FrameStateC1ERKS0_',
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

  class ParseState(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QXmlSimpleReaderPrivate::ParseState: a plain Python
    object standing in front of one C++ QXmlSimpleReaderPrivate::ParseState.

    C++ hands a QXmlSimpleReaderPrivate::ParseState around as a copy, so
    every C++ QXmlSimpleReaderPrivate::ParseState behind a cute one is
    Python's own: it is removed, by the ritual named in '__delete_ritual__',
    when the cute object goes.

    What exists
    -----------

    No function of Qt's QXmlSimpleReaderPrivate::ParseState yet. It can be
    made from Python, in 2 ways; see '__init__'. The data members of Qt's
    QXmlSimpleReaderPrivate::ParseState that Python can read are attributes,
    1 in all: 'state'; see the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QXmlSimpleReaderPrivate::ParseState::~ParseState()': the
      destructor: Python removes its C++ QXmlSimpleReaderPrivate::ParseState
      by it, and has no other use for it.

    What to expect
    --------------

    - The C++ QXmlSimpleReaderPrivate::ParseState is created at the first
      use, not by 'QXmlSimpleReaderPrivate::ParseState(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QXmlSimpleReaderPrivate::ParseState back gives a
      copy the ritual made for Python, in a new cute
      QXmlSimpleReaderPrivate::ParseState.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QXmlSimpleReaderPrivate::ParseState'

    #  Qt's '~QXmlSimpleReaderPrivate::ParseState()'. Naming it makes this a
    #  value class: Python owns every C++ QXmlSimpleReaderPrivate::ParseState
    #  behind a cute one, and removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN23QXmlSimpleReaderPrivate10ParseStateD1Ev'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QXmlSimpleReaderPrivate::ParseState, each
    #  read and written by rituals of its own. A member that is a value of a
    #  class is read in place: what reading it gives stands for the member
    #  itself, so a change made through it changes this object, as in C++.
    #  One that cannot be changed has no function writing it, and writing it
    #  is refused.
    state = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @state.GET
    def _getState(self) -> int:
      """
      Reads Qt's data member 'int
      QXmlSimpleReaderPrivate::ParseState::state'.
      """
      #  reads the data member int QXmlSimpleReaderPrivate::ParseState::state
      return self.uglySide.call(
          'ritual_get_23QXmlSimpleReaderPrivate10ParseState5state',
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @state.SET
    def _setState(self, value: int) -> None:
      """
      Writes Qt's data member 'int
      QXmlSimpleReaderPrivate::ParseState::state'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('state', value, int)
      #  writes the data member int
      #      QXmlSimpleReaderPrivate::ParseState::state
      self.uglySide.call(
          'ritual_set_23QXmlSimpleReaderPrivate10ParseState5state', value,
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> ParseState:
      """
      Gives a new QXmlSimpleReaderPrivate::ParseState made by Qt's copy
      constructor: a C++ QXmlSimpleReaderPrivate::ParseState of its own,
      which Python owns, holding what this one holds.
      """
      return QXmlSimpleReaderPrivate.ParseState(self)

    def __deepcopy__(self, memo: dict) -> ParseState:
      """As '__copy__': C++ copies a QXmlSimpleReaderPrivate::ParseState whole."""
      return QXmlSimpleReaderPrivate.ParseState(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QXmlSimpleReaderPrivate::ParseState::ParseState()', which is called at
      the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qxmlsimplereaderprivate-parsestate.html
      """
      #  QXmlSimpleReaderPrivate::ParseState::ParseState()
      self._noteCreation(
          QXmlSimpleReaderPrivate.ParseState, lambda: Rituals.callFrom(
              'QtCore5Compat',
              'ritual_ZN23QXmlSimpleReaderPrivate10ParseStateC1Ev',
          ))

    @overload(THIS)
    def __init__(self, other: QXmlSimpleReaderPrivate.ParseState) -> None:
      """
      Notes what was given, for Qt's
      'QXmlSimpleReaderPrivate::ParseState::ParseState(const
      QXmlSimpleReaderPrivate::ParseState &other)', which is called at the
      first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qxmlsimplereaderprivate-parsestate.html

      Parameters
      ----------

      other : QXmlSimpleReaderPrivate.ParseState
        Passed on as a value: Qt reads the C++
        QXmlSimpleReaderPrivate::ParseState, which stays Python's own.
      """
      #  QXmlSimpleReaderPrivate::ParseState::ParseState(const
      #      QXmlSimpleReaderPrivate::ParseState &other)
      self._noteCreation(
          QXmlSimpleReaderPrivate.ParseState, lambda: Rituals.callFrom(
              'QtCore5Compat',
              'ritual_ZN23QXmlSimpleReaderPrivate10ParseStateC1ERKS0_',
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

  class XmlRef(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QXmlSimpleReaderPrivate::XmlRef: a plain Python
    object standing in front of one C++ QXmlSimpleReaderPrivate::XmlRef.

    C++ hands a QXmlSimpleReaderPrivate::XmlRef around as a copy, so every
    C++ QXmlSimpleReaderPrivate::XmlRef behind a cute one is Python's own: it
    is removed, by the ritual named in '__delete_ritual__', when the cute
    object goes.

    What exists
    -----------

    Every function of Qt's QXmlSimpleReaderPrivate::XmlRef that has a ritual
    and that Python can call so far, 2 names in all: 'isEmpty', 'next'. It
    can be made from Python, in 3 ways; see '__init__'. The data members of
    Qt's QXmlSimpleReaderPrivate::XmlRef that Python can read are attributes,
    3 in all: 'name', 'value', 'index'; see the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QXmlSimpleReaderPrivate::XmlRef::~XmlRef()': the destructor:
      Python removes its C++ QXmlSimpleReaderPrivate::XmlRef by it, and has
      no other use for it.

    What to expect
    --------------

    - The C++ QXmlSimpleReaderPrivate::XmlRef is created at the first use,
      not by 'QXmlSimpleReaderPrivate::XmlRef(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QXmlSimpleReaderPrivate::XmlRef back gives a copy
      the ritual made for Python, in a new cute
      QXmlSimpleReaderPrivate::XmlRef.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QXmlSimpleReaderPrivate::XmlRef'

    #  Qt's '~QXmlSimpleReaderPrivate::XmlRef()'. Naming it makes this a
    #  value class: Python owns every C++ QXmlSimpleReaderPrivate::XmlRef
    #  behind a cute one, and removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN23QXmlSimpleReaderPrivate6XmlRefD1Ev'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QXmlSimpleReaderPrivate::XmlRef, each read
    #  and written by rituals of its own. A member that is a value of a class
    #  is read in place: what reading it gives stands for the member itself,
    #  so a change made through it changes this object, as in C++. One that
    #  cannot be changed has no function writing it, and writing it is
    #  refused.
    name = Field()
    value = Field()
    index = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @name.GET
    def _getName(self) -> str:
      """
      Reads Qt's data member 'QString QXmlSimpleReaderPrivate::XmlRef::name'.
      """
      #  reads the data member QString QXmlSimpleReaderPrivate::XmlRef::name
      return self.uglySide.call(
          'ritual_get_23QXmlSimpleReaderPrivate6XmlRef4name',
      )

    @value.GET
    def _getValue(self) -> str:
      """
      Reads Qt's data member 'QString
      QXmlSimpleReaderPrivate::XmlRef::value'.
      """
      #  reads the data member QString QXmlSimpleReaderPrivate::XmlRef::value
      return self.uglySide.call(
          'ritual_get_23QXmlSimpleReaderPrivate6XmlRef5value',
      )

    @index.GET
    def _getIndex(self) -> int:
      """
      Reads Qt's data member 'int QXmlSimpleReaderPrivate::XmlRef::index'.
      """
      #  reads the data member int QXmlSimpleReaderPrivate::XmlRef::index
      return self.uglySide.call(
          'ritual_get_23QXmlSimpleReaderPrivate6XmlRef5index',
      )

    def isEmpty(self) -> bool:
      """
      Calls Qt's 'bool QXmlSimpleReaderPrivate::XmlRef::isEmpty() const'.

      Qt's own words:
      https://doc.qt.io/qt-6/qxmlsimplereaderprivate-xmlref.html#isEmpty
      """
      #  bool QXmlSimpleReaderPrivate::XmlRef::isEmpty() const
      return self.uglySide.call(
          'ritual_ZNK23QXmlSimpleReaderPrivate6XmlRef7isEmptyEv',
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @name.SET
    def _setName(self, value: str) -> None:
      """
      Writes Qt's data member 'QString
      QXmlSimpleReaderPrivate::XmlRef::name'. Anything but what the member
      holds is refused with 'TypeException'.
      """
      if not isinstance(value, str):
        raise TypeException('name', value, str)
      #  writes the data member QString QXmlSimpleReaderPrivate::XmlRef::name
      self.uglySide.call(
          'ritual_set_23QXmlSimpleReaderPrivate6XmlRef4name', value,
      )

    @value.SET
    def _setValue(self, value: str) -> None:
      """
      Writes Qt's data member 'QString
      QXmlSimpleReaderPrivate::XmlRef::value'. Anything but what the member
      holds is refused with 'TypeException'.
      """
      if not isinstance(value, str):
        raise TypeException('value', value, str)
      #  writes the data member QString
      #      QXmlSimpleReaderPrivate::XmlRef::value
      self.uglySide.call(
          'ritual_set_23QXmlSimpleReaderPrivate6XmlRef5value', value,
      )

    @index.SET
    def _setIndex(self, value: int) -> None:
      """
      Writes Qt's data member 'int QXmlSimpleReaderPrivate::XmlRef::index'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('index', value, int)
      #  writes the data member int QXmlSimpleReaderPrivate::XmlRef::index
      self.uglySide.call(
          'ritual_set_23QXmlSimpleReaderPrivate6XmlRef5index', value,
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> XmlRef:
      """
      Gives a new QXmlSimpleReaderPrivate::XmlRef made by Qt's copy
      constructor: a C++ QXmlSimpleReaderPrivate::XmlRef of its own, which
      Python owns, holding what this one holds.
      """
      return QXmlSimpleReaderPrivate.XmlRef(self)

    def __deepcopy__(self, memo: dict) -> XmlRef:
      """As '__copy__': C++ copies a QXmlSimpleReaderPrivate::XmlRef whole."""
      return QXmlSimpleReaderPrivate.XmlRef(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QXmlSimpleReaderPrivate::XmlRef::XmlRef()', which is called at the
      first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qxmlsimplereaderprivate-xmlref.html#XmlRef
      """
      #  QXmlSimpleReaderPrivate::XmlRef::XmlRef()
      self._noteCreation(
          QXmlSimpleReaderPrivate.XmlRef, lambda: Rituals.callFrom(
              'QtCore5Compat',
              'ritual_ZN23QXmlSimpleReaderPrivate6XmlRefC1Ev',
          ))

    @overload(str, str)
    def __init__(self, _name: str, _value: str) -> None:
      """
      Notes what was given, for Qt's
      'QXmlSimpleReaderPrivate::XmlRef::XmlRef(const QString &_name, const
      QString &_value)', which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qxmlsimplereaderprivate-xmlref.html#XmlRef

      Parameters
      ----------

      _name : str
        Passed on as it is: a QString is made of it for the call.

      _value : str
        Passed on as it is: a QString is made of it for the call.
      """
      #  QXmlSimpleReaderPrivate::XmlRef::XmlRef(const QString &_name, const
      #      QString &_value)
      self._noteCreation(
          QXmlSimpleReaderPrivate.XmlRef, lambda: Rituals.callFrom(
              'QtCore5Compat',
              'ritual_ZN23QXmlSimpleReaderPrivate6XmlRefC1ERK7QStringS3_',
              _name, _value,
          ))

    @overload(THIS)
    def __init__(self, other: QXmlSimpleReaderPrivate.XmlRef) -> None:
      """
      Notes what was given, for Qt's
      'QXmlSimpleReaderPrivate::XmlRef::XmlRef(const
      QXmlSimpleReaderPrivate::XmlRef &other)', which is called at the first
      use.

      Qt's own words:
      https://doc.qt.io/qt-6/qxmlsimplereaderprivate-xmlref.html#XmlRef

      Parameters
      ----------

      other : QXmlSimpleReaderPrivate.XmlRef
        Passed on as a value: Qt reads the C++
        QXmlSimpleReaderPrivate::XmlRef, which stays Python's own.
      """
      #  QXmlSimpleReaderPrivate::XmlRef::XmlRef(const
      #      QXmlSimpleReaderPrivate::XmlRef &other)
      self._noteCreation(
          QXmlSimpleReaderPrivate.XmlRef, lambda: Rituals.callFrom(
              'QtCore5Compat',
              'ritual_ZN23QXmlSimpleReaderPrivate6XmlRefC1ERKS0_',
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

    def next(self) -> QChar:
      """
      Calls Qt's 'QChar QXmlSimpleReaderPrivate::XmlRef::next()'.

      Qt's own words:
      https://doc.qt.io/qt-6/qxmlsimplereaderprivate-xmlref.html#next

      Returns
      -------

      QChar
        A new cute QChar around the copy Qt gave back. Python owns it.
      """
      #  QChar QXmlSimpleReaderPrivate::XmlRef::next()
      address = self.uglySide.call(
          'ritual_ZN23QXmlSimpleReaderPrivate6XmlRef4nextEv',
      )
      from ..QtCore import QChar
      return QChar._cuteOwning(address)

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
  parameterEntities = Field()
  entities = Field()
  doctype = Field()
  xmlVersion = Field()
  encoding = Field()
  standalone = Field()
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
  parseReference_context = Field()
  parseExternalID_allowPublicID = Field()
  parsePEReference_context = Field()
  parseString_s = Field()
  parseStack = Field()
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

  @parameterEntities.GET
  def _getParameterEntities(self) -> QMap[str, str]:
    """
    Reads Qt's data member 'QMap<QString, QString>
    QXmlSimpleReaderPrivate::parameterEntities' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QXmlSimpleReaderPrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QMap<QString, QString>
    #      QXmlSimpleReaderPrivate::parameterEntities
    address = self.uglySide.call(
        'ritual_get_23QXmlSimpleReaderPrivate17parameterEntities',
    )
    return QMap[str, str]._cuteInside(address, self)

  @entities.GET
  def _getEntities(self) -> QMap[str, str]:
    """
    Reads Qt's data member 'QMap<QString, QString>
    QXmlSimpleReaderPrivate::entities' in place: what it gives stands for the
    member itself, and a change made through it changes this
    QXmlSimpleReaderPrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QMap<QString, QString>
    #      QXmlSimpleReaderPrivate::entities
    address = self.uglySide.call(
        'ritual_get_23QXmlSimpleReaderPrivate8entities',
    )
    return QMap[str, str]._cuteInside(address, self)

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

  @standalone.GET
  def _getStandalone(self) -> Standalone:
    """
    Reads Qt's data member 'QXmlSimpleReaderPrivate::Standalone
    QXmlSimpleReaderPrivate::standalone'.
    """
    #  reads the data member Standalone QXmlSimpleReaderPrivate::standalone
    return QXmlSimpleReaderPrivate.Standalone(self.uglySide.call(
        'ritual_get_23QXmlSimpleReaderPrivate10standalone',
    ))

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

  @parseReference_context.GET
  def _getParseReference_context(self) -> EntityRecognitionContext:
    """
    Reads Qt's data member 'QXmlSimpleReaderPrivate::EntityRecognitionContext
    QXmlSimpleReaderPrivate::parseReference_context'.
    """
    #  reads the data member EntityRecognitionContext
    #      QXmlSimpleReaderPrivate::parseReference_context
    return QXmlSimpleReaderPrivate.EntityRecognitionContext(
        self.uglySide.call(
            'ritual_get_23QXmlSimpleReaderPrivate22parseReference_context',
        ))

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

  @parsePEReference_context.GET
  def _getParsePEReference_context(self) -> EntityRecognitionContext:
    """
    Reads Qt's data member 'QXmlSimpleReaderPrivate::EntityRecognitionContext
    QXmlSimpleReaderPrivate::parsePEReference_context'.
    """
    #  reads the data member EntityRecognitionContext
    #      QXmlSimpleReaderPrivate::parsePEReference_context
    return QXmlSimpleReaderPrivate.EntityRecognitionContext(
        self.uglySide.call(
            'ritual_get_23QXmlSimpleReaderPrivate24parsePEReference_context',
        ))

  @parseString_s.GET
  def _getParseString_s(self) -> str:
    """
    Reads Qt's data member 'QString QXmlSimpleReaderPrivate::parseString_s'.
    """
    #  reads the data member QString QXmlSimpleReaderPrivate::parseString_s
    return self.uglySide.call(
        'ritual_get_23QXmlSimpleReaderPrivate13parseString_s',
    )

  @parseStack.GET
  def _getParseStack(self) -> Optional[int]:
    """
    Reads Qt's data member 'QStack<QXmlSimpleReaderPrivate::ParseState> *
    QXmlSimpleReaderPrivate::parseStack'.
    """
    #  reads the data member QStack<ParseState> *
    #      QXmlSimpleReaderPrivate::parseStack
    return self.uglySide.call(
        'ritual_get_23QXmlSimpleReaderPrivate10parseStack',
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

  @parameterEntities.SET
  def _setParameterEntities(self, value: QMap[str, str]) -> None:
    """
    Writes Qt's data member 'QMap<QString, QString>
    QXmlSimpleReaderPrivate::parameterEntities'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QMap[str, str](value)
    if not isinstance(value, QMap[str, str]):
      raise TypeException('parameterEntities', value, QMap[str, str])
    #  writes the data member QMap<QString, QString>
    #      QXmlSimpleReaderPrivate::parameterEntities
    self.uglySide.call(
        'ritual_set_23QXmlSimpleReaderPrivate17parameterEntities',
        self._valueOf(value),
    )

  @entities.SET
  def _setEntities(self, value: QMap[str, str]) -> None:
    """
    Writes Qt's data member 'QMap<QString, QString>
    QXmlSimpleReaderPrivate::entities'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QMap[str, str](value)
    if not isinstance(value, QMap[str, str]):
      raise TypeException('entities', value, QMap[str, str])
    #  writes the data member QMap<QString, QString>
    #      QXmlSimpleReaderPrivate::entities
    self.uglySide.call(
        'ritual_set_23QXmlSimpleReaderPrivate8entities',
        self._valueOf(value),
    )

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

  @standalone.SET
  def _setStandalone(self, value: Standalone) -> None:
    """
    Writes Qt's data member 'QXmlSimpleReaderPrivate::Standalone
    QXmlSimpleReaderPrivate::standalone'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    if not isinstance(value, QXmlSimpleReaderPrivate.Standalone):
      raise TypeException(
          'standalone', value, QXmlSimpleReaderPrivate.Standalone)
    #  writes the data member Standalone QXmlSimpleReaderPrivate::standalone
    self.uglySide.call(
        'ritual_set_23QXmlSimpleReaderPrivate10standalone', value.value,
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

  @parseReference_context.SET
  def _setParseReference_context(
      self,
      value: EntityRecognitionContext,
  ) -> None:
    """
    Writes Qt's data member
    'QXmlSimpleReaderPrivate::EntityRecognitionContext
    QXmlSimpleReaderPrivate::parseReference_context'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, QXmlSimpleReaderPrivate.EntityRecognitionContext):
      raise TypeException(
          'parseReference_context', value, QXmlSimpleReaderPrivate.EntityRecognitionContext)
    #  writes the data member EntityRecognitionContext
    #      QXmlSimpleReaderPrivate::parseReference_context
    self.uglySide.call(
        'ritual_set_23QXmlSimpleReaderPrivate22parseReference_context',
        value.value,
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

  @parsePEReference_context.SET
  def _setParsePEReference_context(
      self,
      value: EntityRecognitionContext,
  ) -> None:
    """
    Writes Qt's data member
    'QXmlSimpleReaderPrivate::EntityRecognitionContext
    QXmlSimpleReaderPrivate::parsePEReference_context'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, QXmlSimpleReaderPrivate.EntityRecognitionContext):
      raise TypeException(
          'parsePEReference_context', value, QXmlSimpleReaderPrivate.EntityRecognitionContext)
    #  writes the data member EntityRecognitionContext
    #      QXmlSimpleReaderPrivate::parsePEReference_context
    self.uglySide.call(
        'ritual_set_23QXmlSimpleReaderPrivate24parsePEReference_context',
        value.value,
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
    self._noteCreation(QXmlSimpleReaderPrivate, lambda: Rituals.callFrom(
        'QtCore5Compat',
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

  def resumeSuspendedCall(self) -> bool:
    """
    Calls Qt's 'bool QXmlSimpleReaderPrivate::resumeSuspendedCall()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qxmlsimplereaderprivate.html#resumeSuspendedCall
    """
    #  bool QXmlSimpleReaderPrivate::resumeSuspendedCall()
    return self.uglySide.call(
        'ritual_ZN23QXmlSimpleReaderPrivate19resumeSuspendedCallEv',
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

  @overload(QChar)
  def stringAddC(self, ch: QChar) -> None:
    """
    Calls Qt's 'void QXmlSimpleReaderPrivate::stringAddC(QChar a0)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qxmlsimplereaderprivate.html#stringAddC

    Parameters
    ----------

    ch : QChar
      Passed on as a value: Qt reads the C++ QChar, which stays Python's own.
    """
    #  void QXmlSimpleReaderPrivate::stringAddC(QChar a0)
    self.uglySide.call(
        'ritual_ZN23QXmlSimpleReaderPrivate10stringAddCE5QChar',
        self._valueOf(ch),
    )

  @overload()
  def stringAddC(self) -> None:
    """
    Calls Qt's 'void QXmlSimpleReaderPrivate::stringAddC()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qxmlsimplereaderprivate.html#stringAddC
    """
    #  void QXmlSimpleReaderPrivate::stringAddC()
    self.uglySide.call('ritual_ZN23QXmlSimpleReaderPrivate10stringAddCEv')

  def name(self) -> str:
    """
    Calls Qt's 'const QString &QXmlSimpleReaderPrivate::name()'.

    Qt's own words: https://doc.qt.io/qt-6/qxmlsimplereaderprivate.html#name

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  const QString &QXmlSimpleReaderPrivate::name()
    return self.uglySide.call('ritual_ZN23QXmlSimpleReaderPrivate4nameEv')

  def nameClear(self) -> None:
    """
    Calls Qt's 'void QXmlSimpleReaderPrivate::nameClear()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qxmlsimplereaderprivate.html#nameClear
    """
    #  void QXmlSimpleReaderPrivate::nameClear()
    self.uglySide.call('ritual_ZN23QXmlSimpleReaderPrivate9nameClearEv')

  @overload(QChar)
  def nameAddC(self, ch: QChar) -> None:
    """
    Calls Qt's 'void QXmlSimpleReaderPrivate::nameAddC(QChar a0)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qxmlsimplereaderprivate.html#nameAddC

    Parameters
    ----------

    ch : QChar
      Passed on as a value: Qt reads the C++ QChar, which stays Python's own.
    """
    #  void QXmlSimpleReaderPrivate::nameAddC(QChar a0)
    self.uglySide.call(
        'ritual_ZN23QXmlSimpleReaderPrivate8nameAddCE5QChar',
        self._valueOf(ch),
    )

  @overload()
  def nameAddC(self) -> None:
    """
    Calls Qt's 'void QXmlSimpleReaderPrivate::nameAddC()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qxmlsimplereaderprivate.html#nameAddC
    """
    #  void QXmlSimpleReaderPrivate::nameAddC()
    self.uglySide.call('ritual_ZN23QXmlSimpleReaderPrivate8nameAddCEv')

  def ref(self) -> str:
    """
    Calls Qt's 'const QString &QXmlSimpleReaderPrivate::ref()'.

    Qt's own words: https://doc.qt.io/qt-6/qxmlsimplereaderprivate.html#ref

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  const QString &QXmlSimpleReaderPrivate::ref()
    return self.uglySide.call('ritual_ZN23QXmlSimpleReaderPrivate3refEv')

  def refClear(self) -> None:
    """
    Calls Qt's 'void QXmlSimpleReaderPrivate::refClear()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qxmlsimplereaderprivate.html#refClear
    """
    #  void QXmlSimpleReaderPrivate::refClear()
    self.uglySide.call('ritual_ZN23QXmlSimpleReaderPrivate8refClearEv')

  @overload(QChar)
  def refAddC(self, ch: QChar) -> None:
    """
    Calls Qt's 'void QXmlSimpleReaderPrivate::refAddC(QChar a0)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qxmlsimplereaderprivate.html#refAddC

    Parameters
    ----------

    ch : QChar
      Passed on as a value: Qt reads the C++ QChar, which stays Python's own.
    """
    #  void QXmlSimpleReaderPrivate::refAddC(QChar a0)
    self.uglySide.call(
        'ritual_ZN23QXmlSimpleReaderPrivate7refAddCE5QChar',
        self._valueOf(ch),
    )

  @overload()
  def refAddC(self) -> None:
    """
    Calls Qt's 'void QXmlSimpleReaderPrivate::refAddC()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qxmlsimplereaderprivate.html#refAddC
    """
    #  void QXmlSimpleReaderPrivate::refAddC()
    self.uglySide.call('ritual_ZN23QXmlSimpleReaderPrivate7refAddCEv')

  def eat_ws(self) -> bool:
    """
    Calls Qt's 'bool QXmlSimpleReaderPrivate::eat_ws()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qxmlsimplereaderprivate.html#eat_ws
    """
    #  bool QXmlSimpleReaderPrivate::eat_ws()
    return self.uglySide.call('ritual_ZN23QXmlSimpleReaderPrivate6eat_wsEv')

  def next_eat_ws(self) -> bool:
    """
    Calls Qt's 'bool QXmlSimpleReaderPrivate::next_eat_ws()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qxmlsimplereaderprivate.html#next_eat_ws
    """
    #  bool QXmlSimpleReaderPrivate::next_eat_ws()
    return self.uglySide.call(
        'ritual_ZN23QXmlSimpleReaderPrivate11next_eat_wsEv',
    )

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

  @overload(int, bool)
  def parseBeginOrContinue(self, state: int, incremental: bool) -> bool:
    """
    Calls Qt's 'bool QXmlSimpleReaderPrivate::parseBeginOrContinue(int state,
    bool incremental)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qxmlsimplereaderprivate.html#parseBeginOrContinue

    Parameters
    ----------

    state : int
      Passed on as it is.

    incremental : bool
      Passed on as it is.
    """
    #  bool QXmlSimpleReaderPrivate::parseBeginOrContinue(int state, bool
    #      incremental)
    return self.uglySide.call(
        'ritual_ZN23QXmlSimpleReaderPrivate20parseBeginOrContinueEib',
        state, incremental,
    )

  @overload(FrameType)
  def parseNestedFrames(self, outermost: FrameType) -> bool:
    """
    Calls Qt's 'bool QXmlSimpleReaderPrivate::parseNestedFrames(FrameType
    outermost)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qxmlsimplereaderprivate.html#parseNestedFrames

    Parameters
    ----------

    outermost : FrameType
      Passed on as its number.
    """
    #  bool QXmlSimpleReaderPrivate::parseNestedFrames(FrameType outermost)
    return self.uglySide.call(
        'ritual_ZN23QXmlSimpleReaderPrivate17parseNestedFramesENS_9FrameTyp'
        'eE',
        outermost.value,
    )

  @overload(int)
  def parseElementFrame(self, state: int) -> Tuple[FrameParseResult, int]:
    """
    Calls Qt's 'FrameParseResult
    QXmlSimpleReaderPrivate::parseElementFrame(int &state)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qxmlsimplereaderprivate.html#parseElementFrame

    Parameters
    ----------

    state : int
      Qt reads it and may change it: the number as Qt left it is given back
      after the result.

    Returns
    -------

    Tuple[FrameParseResult, int]
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that 'FrameParseResult(number)'
      gives. Then what Qt left in 'state'.
    """
    #  FrameParseResult QXmlSimpleReaderPrivate::parseElementFrame(int
    #      &state)
    state = ctypes.c_int(state)
    given = QXmlSimpleReaderPrivate.FrameParseResult(self.uglySide.call(
        'ritual_ZN23QXmlSimpleReaderPrivate17parseElementFrameERi',
        ctypes.addressof(state),
    ))
    return given, state.value

  @overload(int)
  def parseContentFrame(self, state: int) -> Tuple[FrameParseResult, int]:
    """
    Calls Qt's 'FrameParseResult
    QXmlSimpleReaderPrivate::parseContentFrame(int &state)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qxmlsimplereaderprivate.html#parseContentFrame

    Parameters
    ----------

    state : int
      Qt reads it and may change it: the number as Qt left it is given back
      after the result.

    Returns
    -------

    Tuple[FrameParseResult, int]
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that 'FrameParseResult(number)'
      gives. Then what Qt left in 'state'.
    """
    #  FrameParseResult QXmlSimpleReaderPrivate::parseContentFrame(int
    #      &state)
    state = ctypes.c_int(state)
    given = QXmlSimpleReaderPrivate.FrameParseResult(self.uglySide.call(
        'ritual_ZN23QXmlSimpleReaderPrivate17parseContentFrameERi',
        ctypes.addressof(state),
    ))
    return given, state.value

  @overload(int)
  def parseChoiceSeqFrame(self, state: int) -> Tuple[FrameParseResult, int]:
    """
    Calls Qt's 'FrameParseResult
    QXmlSimpleReaderPrivate::parseChoiceSeqFrame(int &state)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qxmlsimplereaderprivate.html#parseChoiceSeqFrame

    Parameters
    ----------

    state : int
      Qt reads it and may change it: the number as Qt left it is given back
      after the result.

    Returns
    -------

    Tuple[FrameParseResult, int]
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that 'FrameParseResult(number)'
      gives. Then what Qt left in 'state'.
    """
    #  FrameParseResult QXmlSimpleReaderPrivate::parseChoiceSeqFrame(int
    #      &state)
    state = ctypes.c_int(state)
    given = QXmlSimpleReaderPrivate.FrameParseResult(self.uglySide.call(
        'ritual_ZN23QXmlSimpleReaderPrivate19parseChoiceSeqFrameERi',
        ctypes.addressof(state),
    ))
    return given, state.value

  def parseProlog(self) -> bool:
    """
    Calls Qt's 'bool QXmlSimpleReaderPrivate::parseProlog()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qxmlsimplereaderprivate.html#parseProlog
    """
    #  bool QXmlSimpleReaderPrivate::parseProlog()
    return self.uglySide.call(
        'ritual_ZN23QXmlSimpleReaderPrivate11parsePrologEv',
    )

  def parseElement(self) -> bool:
    """
    Calls Qt's 'bool QXmlSimpleReaderPrivate::parseElement()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qxmlsimplereaderprivate.html#parseElement
    """
    #  bool QXmlSimpleReaderPrivate::parseElement()
    return self.uglySide.call(
        'ritual_ZN23QXmlSimpleReaderPrivate12parseElementEv',
    )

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

  def processElementETagBegin2(self) -> bool:
    """
    Calls Qt's 'bool QXmlSimpleReaderPrivate::processElementETagBegin2()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qxmlsimplereaderprivate.html
    """
    #  bool QXmlSimpleReaderPrivate::processElementETagBegin2()
    return self.uglySide.call(
        'ritual_ZN23QXmlSimpleReaderPrivate24processElementETagBegin2Ev',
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

  def parseMisc(self) -> bool:
    """
    Calls Qt's 'bool QXmlSimpleReaderPrivate::parseMisc()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qxmlsimplereaderprivate.html#parseMisc
    """
    #  bool QXmlSimpleReaderPrivate::parseMisc()
    return self.uglySide.call(
        'ritual_ZN23QXmlSimpleReaderPrivate9parseMiscEv',
    )

  def parseContent(self) -> bool:
    """
    Calls Qt's 'bool QXmlSimpleReaderPrivate::parseContent()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qxmlsimplereaderprivate.html#parseContent
    """
    #  bool QXmlSimpleReaderPrivate::parseContent()
    return self.uglySide.call(
        'ritual_ZN23QXmlSimpleReaderPrivate12parseContentEv',
    )

  def parsePI(self) -> bool:
    """
    Calls Qt's 'bool QXmlSimpleReaderPrivate::parsePI()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qxmlsimplereaderprivate.html#parsePI
    """
    #  bool QXmlSimpleReaderPrivate::parsePI()
    return self.uglySide.call('ritual_ZN23QXmlSimpleReaderPrivate7parsePIEv')

  def parseDoctype(self) -> bool:
    """
    Calls Qt's 'bool QXmlSimpleReaderPrivate::parseDoctype()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qxmlsimplereaderprivate.html#parseDoctype
    """
    #  bool QXmlSimpleReaderPrivate::parseDoctype()
    return self.uglySide.call(
        'ritual_ZN23QXmlSimpleReaderPrivate12parseDoctypeEv',
    )

  def parseComment(self) -> bool:
    """
    Calls Qt's 'bool QXmlSimpleReaderPrivate::parseComment()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qxmlsimplereaderprivate.html#parseComment
    """
    #  bool QXmlSimpleReaderPrivate::parseComment()
    return self.uglySide.call(
        'ritual_ZN23QXmlSimpleReaderPrivate12parseCommentEv',
    )

  def parseName(self) -> bool:
    """
    Calls Qt's 'bool QXmlSimpleReaderPrivate::parseName()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qxmlsimplereaderprivate.html#parseName
    """
    #  bool QXmlSimpleReaderPrivate::parseName()
    return self.uglySide.call(
        'ritual_ZN23QXmlSimpleReaderPrivate9parseNameEv',
    )

  def parseNmtoken(self) -> bool:
    """
    Calls Qt's 'bool QXmlSimpleReaderPrivate::parseNmtoken()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qxmlsimplereaderprivate.html#parseNmtoken
    """
    #  bool QXmlSimpleReaderPrivate::parseNmtoken()
    return self.uglySide.call(
        'ritual_ZN23QXmlSimpleReaderPrivate12parseNmtokenEv',
    )

  def parseAttribute(self) -> bool:
    """
    Calls Qt's 'bool QXmlSimpleReaderPrivate::parseAttribute()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qxmlsimplereaderprivate.html#parseAttribute
    """
    #  bool QXmlSimpleReaderPrivate::parseAttribute()
    return self.uglySide.call(
        'ritual_ZN23QXmlSimpleReaderPrivate14parseAttributeEv',
    )

  def parseReference(self) -> bool:
    """
    Calls Qt's 'bool QXmlSimpleReaderPrivate::parseReference()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qxmlsimplereaderprivate.html#parseReference
    """
    #  bool QXmlSimpleReaderPrivate::parseReference()
    return self.uglySide.call(
        'ritual_ZN23QXmlSimpleReaderPrivate14parseReferenceEv',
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

  def parseExternalID(self) -> bool:
    """
    Calls Qt's 'bool QXmlSimpleReaderPrivate::parseExternalID()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qxmlsimplereaderprivate.html#parseExternalID
    """
    #  bool QXmlSimpleReaderPrivate::parseExternalID()
    return self.uglySide.call(
        'ritual_ZN23QXmlSimpleReaderPrivate15parseExternalIDEv',
    )

  def parsePEReference(self) -> bool:
    """
    Calls Qt's 'bool QXmlSimpleReaderPrivate::parsePEReference()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qxmlsimplereaderprivate.html#parsePEReference
    """
    #  bool QXmlSimpleReaderPrivate::parsePEReference()
    return self.uglySide.call(
        'ritual_ZN23QXmlSimpleReaderPrivate16parsePEReferenceEv',
    )

  def parseMarkupdecl(self) -> bool:
    """
    Calls Qt's 'bool QXmlSimpleReaderPrivate::parseMarkupdecl()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qxmlsimplereaderprivate.html#parseMarkupdecl
    """
    #  bool QXmlSimpleReaderPrivate::parseMarkupdecl()
    return self.uglySide.call(
        'ritual_ZN23QXmlSimpleReaderPrivate15parseMarkupdeclEv',
    )

  def parseAttlistDecl(self) -> bool:
    """
    Calls Qt's 'bool QXmlSimpleReaderPrivate::parseAttlistDecl()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qxmlsimplereaderprivate.html#parseAttlistDecl
    """
    #  bool QXmlSimpleReaderPrivate::parseAttlistDecl()
    return self.uglySide.call(
        'ritual_ZN23QXmlSimpleReaderPrivate16parseAttlistDeclEv',
    )

  def parseAttType(self) -> bool:
    """
    Calls Qt's 'bool QXmlSimpleReaderPrivate::parseAttType()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qxmlsimplereaderprivate.html#parseAttType
    """
    #  bool QXmlSimpleReaderPrivate::parseAttType()
    return self.uglySide.call(
        'ritual_ZN23QXmlSimpleReaderPrivate12parseAttTypeEv',
    )

  def parseAttValue(self) -> bool:
    """
    Calls Qt's 'bool QXmlSimpleReaderPrivate::parseAttValue()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qxmlsimplereaderprivate.html#parseAttValue
    """
    #  bool QXmlSimpleReaderPrivate::parseAttValue()
    return self.uglySide.call(
        'ritual_ZN23QXmlSimpleReaderPrivate13parseAttValueEv',
    )

  def parseElementDecl(self) -> bool:
    """
    Calls Qt's 'bool QXmlSimpleReaderPrivate::parseElementDecl()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qxmlsimplereaderprivate.html#parseElementDecl
    """
    #  bool QXmlSimpleReaderPrivate::parseElementDecl()
    return self.uglySide.call(
        'ritual_ZN23QXmlSimpleReaderPrivate16parseElementDeclEv',
    )

  def parseNotationDecl(self) -> bool:
    """
    Calls Qt's 'bool QXmlSimpleReaderPrivate::parseNotationDecl()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qxmlsimplereaderprivate.html#parseNotationDecl
    """
    #  bool QXmlSimpleReaderPrivate::parseNotationDecl()
    return self.uglySide.call(
        'ritual_ZN23QXmlSimpleReaderPrivate17parseNotationDeclEv',
    )

  def parseChoiceSeq(self) -> bool:
    """
    Calls Qt's 'bool QXmlSimpleReaderPrivate::parseChoiceSeq()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qxmlsimplereaderprivate.html#parseChoiceSeq
    """
    #  bool QXmlSimpleReaderPrivate::parseChoiceSeq()
    return self.uglySide.call(
        'ritual_ZN23QXmlSimpleReaderPrivate14parseChoiceSeqEv',
    )

  def parseEntityDecl(self) -> bool:
    """
    Calls Qt's 'bool QXmlSimpleReaderPrivate::parseEntityDecl()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qxmlsimplereaderprivate.html#parseEntityDecl
    """
    #  bool QXmlSimpleReaderPrivate::parseEntityDecl()
    return self.uglySide.call(
        'ritual_ZN23QXmlSimpleReaderPrivate15parseEntityDeclEv',
    )

  def parseEntityValue(self) -> bool:
    """
    Calls Qt's 'bool QXmlSimpleReaderPrivate::parseEntityValue()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qxmlsimplereaderprivate.html#parseEntityValue
    """
    #  bool QXmlSimpleReaderPrivate::parseEntityValue()
    return self.uglySide.call(
        'ritual_ZN23QXmlSimpleReaderPrivate16parseEntityValueEv',
    )

  def parseString(self) -> bool:
    """
    Calls Qt's 'bool QXmlSimpleReaderPrivate::parseString()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qxmlsimplereaderprivate.html#parseString
    """
    #  bool QXmlSimpleReaderPrivate::parseString()
    return self.uglySide.call(
        'ritual_ZN23QXmlSimpleReaderPrivate11parseStringEv',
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
