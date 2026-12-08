"""
QV4::Compiler::JSUnitGenerator binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQml/6.12.0/QtQml/private/qv4compiler_p.h, Qt 6.12.0. Changes made here
#  are lost.
#
#  Qt means QV4::Compiler::JSUnitGenerator to be private: it declares the
#  class in a header it calls private. cutienator does not care. Qt hands
#  objects of the class out all the same, and a class we are handed is a
#  class we have.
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
from ..QtCore import QList, QStringList
from . import QQmlJS, QV4

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional, Tuple

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class JSUnitGenerator(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QV4::Compiler::JSUnitGenerator: a plain Python object
  standing in front of one C++ QV4::Compiler::JSUnitGenerator.

  C++ hands a QV4::Compiler::JSUnitGenerator around as a copy, so every C++
  QV4::Compiler::JSUnitGenerator behind a cute one is Python's own: it is
  removed, by the ritual named in '__delete_ritual__', when the cute object
  goes.

  What exists
  -----------

  Every function of Qt's QV4::Compiler::JSUnitGenerator that has a ritual and
  that Python can call so far, 24 names in all: 'generateUnitChecksum',
  'registerString', 'getStringId', 'hasStringId', 'stringForIndex',
  'registerGetterLookup', 'registerSetterLookup',
  'registerGlobalGetterLookup', 'registerQmlContextPropertyGetterLookup',
  'lookupNameIndex', 'lookupName', 'registerRegExp', 'registerConstant',
  'constant', 'registerJSClass', 'jsClassSize', 'jsClassMember',
  'registerTranslation', 'generateUnit', 'writeFunction', 'writeClass',
  'writeTemplateObject', 'writeBlock', 'generateHeader'. It can be made from
  Python, in 2 ways; see '__init__'. The data members of Qt's
  QV4::Compiler::JSUnitGenerator that Python can read are attributes, 9 in
  all: 'stringTable', 'codeGeneratorName', 'module', 'lookups', 'regexps',
  'constants', 'jsClassData', 'jsClassOffsets', 'translations'; see the
  section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QV4::Compiler::JSUnitGenerator::~JSUnitGenerator()': the
    destructor: Python removes its C++ QV4::Compiler::JSUnitGenerator by it,
    and has no other use for it.

  What to expect
  --------------

  - The C++ QV4::Compiler::JSUnitGenerator is created at the first use, not
    by 'QV4::Compiler::JSUnitGenerator(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QV4::Compiler::JSUnitGenerator back gives a copy the
    ritual made for Python, in a new cute QV4::Compiler::JSUnitGenerator.
  """

  #  The enums Qt writes inside QV4::Compiler::JSUnitGenerator, each a class
  #  in here as in C++, and the names Qt has for the combinations of its
  #  flags enums.

  class GeneratorOption(CuteNum):
    """
    The enum 'QV4::Compiler::JSUnitGenerator::GeneratorOption' of Qt, with
    the 2 names Qt gives in it.
    """

    GenerateWithStringTable = Kee[int](0)
    GenerateWithoutStringTable = Kee[int](1)

  class LookupMode(CuteNum):
    """
    The enum 'QV4::Compiler::JSUnitGenerator::LookupMode' of Qt, with the 2
    names Qt gives in it.
    """

    LookupForStorage = Kee[int](0)
    LookupForCall = Kee[int](1)

  #  The classes Qt writes inside QV4::Compiler::JSUnitGenerator, each a
  #  class in here as in C++.

  class MemberInfo(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QV4::Compiler::JSUnitGenerator::MemberInfo: a plain
    Python object standing in front of one C++
    QV4::Compiler::JSUnitGenerator::MemberInfo.

    C++ hands a QV4::Compiler::JSUnitGenerator::MemberInfo around as a copy,
    so every C++ QV4::Compiler::JSUnitGenerator::MemberInfo behind a cute one
    is Python's own: it is removed, by the ritual named in
    '__delete_ritual__', when the cute object goes.

    What exists
    -----------

    No function of Qt's QV4::Compiler::JSUnitGenerator::MemberInfo yet. It
    can be made from Python, in 2 ways; see '__init__'. The data members of
    Qt's QV4::Compiler::JSUnitGenerator::MemberInfo that Python can read are
    attributes, 2 in all: 'name', 'isAccessor'; see the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QV4::Compiler::JSUnitGenerator::MemberInfo::~MemberInfo()': the
      destructor: Python removes its C++
      QV4::Compiler::JSUnitGenerator::MemberInfo by it, and has no other use
      for it.

    What to expect
    --------------

    - The C++ QV4::Compiler::JSUnitGenerator::MemberInfo is created at the
      first use, not by 'QV4::Compiler::JSUnitGenerator::MemberInfo(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QV4::Compiler::JSUnitGenerator::MemberInfo back
      gives a copy the ritual made for Python, in a new cute
      QV4::Compiler::JSUnitGenerator::MemberInfo.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QV4::Compiler::JSUnitGenerator::MemberInfo'

    #  Qt's '~QV4::Compiler::JSUnitGenerator::MemberInfo()'. Naming it makes
    #  this a value class: Python owns every C++
    #  QV4::Compiler::JSUnitGenerator::MemberInfo behind a cute one, and
    #  removes it by this ritual.
    __delete_ritual__ = (
        'ritual_ZN3QV48Compiler15JSUnitGenerator10MemberInfoD1Ev')

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QV4::Compiler::JSUnitGenerator::MemberInfo,
    #  each read and written by rituals of its own. A member that is a value
    #  of a class is read in place: what reading it gives stands for the
    #  member itself, so a change made through it changes this object, as in
    #  C++. One that cannot be changed has no function writing it, and
    #  writing it is refused.
    name = Field()
    isAccessor = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @name.GET
    def _getName(self) -> str:
      """
      Reads Qt's data member 'QString
      QV4::Compiler::JSUnitGenerator::MemberInfo::name'.
      """
      #  reads the data member QString
      #      QV4::Compiler::JSUnitGenerator::MemberInfo::name
      return self.uglySide.call(
          'ritual_get_3QV48Compiler15JSUnitGenerator10MemberInfo4name',
      )

    @isAccessor.GET
    def _getIsAccessor(self) -> bool:
      """
      Reads Qt's data member 'bool
      QV4::Compiler::JSUnitGenerator::MemberInfo::isAccessor'.
      """
      #  reads the data member bool
      #      QV4::Compiler::JSUnitGenerator::MemberInfo::isAccessor
      return self.uglySide.call(
          'ritual_get_3QV48Compiler15JSUnitGenerator10MemberInfo10isAccesso'
          'r',
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @name.SET
    def _setName(self, value: str) -> None:
      """
      Writes Qt's data member 'QString
      QV4::Compiler::JSUnitGenerator::MemberInfo::name'. Anything but what
      the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, str):
        raise TypeException('name', value, str)
      #  writes the data member QString
      #      QV4::Compiler::JSUnitGenerator::MemberInfo::name
      self.uglySide.call(
          'ritual_set_3QV48Compiler15JSUnitGenerator10MemberInfo4name',
          value,
      )

    @isAccessor.SET
    def _setIsAccessor(self, value: bool) -> None:
      """
      Writes Qt's data member 'bool
      QV4::Compiler::JSUnitGenerator::MemberInfo::isAccessor'. Anything but
      what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, bool):
        raise TypeException('isAccessor', value, bool)
      #  writes the data member bool
      #      QV4::Compiler::JSUnitGenerator::MemberInfo::isAccessor
      self.uglySide.call(
          'ritual_set_3QV48Compiler15JSUnitGenerator10MemberInfo10isAccesso'
          'r',
          value,
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> MemberInfo:
      """
      Gives a new QV4::Compiler::JSUnitGenerator::MemberInfo made by Qt's
      copy constructor: a C++ QV4::Compiler::JSUnitGenerator::MemberInfo of
      its own, which Python owns, holding what this one holds.
      """
      return JSUnitGenerator.MemberInfo(self)

    def __deepcopy__(self, memo: dict) -> MemberInfo:
      """As '__copy__': C++ copies a QV4::Compiler::JSUnitGenerator::MemberInfo whole."""
      return JSUnitGenerator.MemberInfo(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QV4::Compiler::JSUnitGenerator::MemberInfo::MemberInfo()', which is
      called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qv4-compiler-jsunitgenerator-memberinfo.html
      """
      #  QV4::Compiler::JSUnitGenerator::MemberInfo::MemberInfo()
      self._noteCreation(
          JSUnitGenerator.MemberInfo, lambda: Rituals.callFrom(
              'QtQml',
              'ritual_ZN3QV48Compiler15JSUnitGenerator10MemberInfoC1Ev',
          ))

    @overload(THIS)
    def __init__(self, other: JSUnitGenerator.MemberInfo) -> None:
      """
      Notes what was given, for Qt's
      'QV4::Compiler::JSUnitGenerator::MemberInfo::MemberInfo(const
      QV4::Compiler::JSUnitGenerator::MemberInfo &other)', which is called at
      the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qv4-compiler-jsunitgenerator-memberinfo.html

      Parameters
      ----------

      other : JSUnitGenerator.MemberInfo
        Passed on as a value: Qt reads the C++
        QV4::Compiler::JSUnitGenerator::MemberInfo, which stays Python's own.
      """
      #  QV4::Compiler::JSUnitGenerator::MemberInfo::MemberInfo(const
      #      QV4::Compiler::JSUnitGenerator::MemberInfo &other)
      self._noteCreation(
          JSUnitGenerator.MemberInfo, lambda: Rituals.callFrom(
              'QtQml',
              'ritual_ZN3QV48Compiler15JSUnitGenerator10MemberInfoC1ERKS2_',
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

  @staticmethod
  @overload(WAIT['QV4.CompiledData.Unit'])
  @overload(NoneType)
  def generateUnitChecksum(unit: Optional[QV4.CompiledData.Unit]) -> None:
    """
    Calls Qt's 'void
    QV4::Compiler::JSUnitGenerator::generateUnitChecksum(CompiledData::Unit
    *unit)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-compiler-jsunitgenerator.html

    Parameters
    ----------

    unit : Optional[QV4.CompiledData.Unit]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QV4::Compiler::JSUnitGenerator::generateUnitChecksum(
    #      CompiledData::Unit *unit)
    Rituals.callFrom(
        'QtQml',
        'ritual_ZN3QV48Compiler15JSUnitGenerator20generateUnitChecksumEPNS_'
        '12CompiledData4UnitE',
        CuteMixin._addressOf(unit),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QV4::Compiler::JSUnitGenerator'

  #  What C++ makes a QV4::Compiler::JSUnitGenerator of, unasked, where a
  #  QV4::Compiler::JSUnitGenerator is taken: the one argument of each
  #  constructor Qt does not declare 'explicit'. A call given one of these
  #  where a QV4::Compiler::JSUnitGenerator is taken makes one of it; see
  #  'CuteSpace'.
  __implicit_from__ = ('QV4.Compiler.Module',)

  #  Qt's '~QV4::Compiler::JSUnitGenerator()'. Naming it makes this a value
  #  class: Python owns every C++ QV4::Compiler::JSUnitGenerator behind a
  #  cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN3QV48Compiler15JSUnitGeneratorD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QV4::Compiler::JSUnitGenerator, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  stringTable = Field()
  codeGeneratorName = Field()
  module = Field()
  lookups = Field()
  regexps = Field()
  constants = Field()
  jsClassData = Field()
  jsClassOffsets = Field()
  translations = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @stringTable.GET
  def _getStringTable(self) -> QV4.Compiler.StringTableGenerator:
    """
    Reads Qt's data member 'QV4::Compiler::StringTableGenerator
    QV4::Compiler::JSUnitGenerator::stringTable' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QV4::Compiler::JSUnitGenerator. It keeps this object alive while it is
    held.
    """
    #  reads the data member StringTableGenerator
    #      QV4::Compiler::JSUnitGenerator::stringTable
    address = self.uglySide.call(
        'ritual_get_3QV48Compiler15JSUnitGenerator11stringTable',
    )
    return QV4.Compiler.StringTableGenerator._cuteInside(address, self)

  @codeGeneratorName.GET
  def _getCodeGeneratorName(self) -> str:
    """
    Reads Qt's data member 'QString
    QV4::Compiler::JSUnitGenerator::codeGeneratorName'.
    """
    #  reads the data member QString
    #      QV4::Compiler::JSUnitGenerator::codeGeneratorName
    return self.uglySide.call(
        'ritual_get_3QV48Compiler15JSUnitGenerator17codeGeneratorName',
    )

  @module.GET
  def _getModule(self) -> Optional[QV4.Compiler.Module]:
    """
    Reads Qt's data member 'QV4::Compiler::Module *
    QV4::Compiler::JSUnitGenerator::module'.
    """
    #  reads the data member Module * QV4::Compiler::JSUnitGenerator::module
    address = self.uglySide.call(
        'ritual_get_3QV48Compiler15JSUnitGenerator6module',
    )
    return QV4.Compiler.Module._cuteAt(address)

  @lookups.GET
  def _getLookups(self) -> QList[QV4.CompiledData.Lookup]:
    """
    Reads Qt's data member 'QList<QV4::CompiledData::Lookup>
    QV4::Compiler::JSUnitGenerator::lookups' in place: what it gives stands
    for the member itself, and a change made through it changes this
    QV4::Compiler::JSUnitGenerator. It keeps this object alive while it is
    held.
    """
    #  reads the data member QList<CompiledData::Lookup>
    #      QV4::Compiler::JSUnitGenerator::lookups
    address = self.uglySide.call(
        'ritual_get_3QV48Compiler15JSUnitGenerator7lookups',
    )
    return QList[QV4.CompiledData.Lookup]._cuteInside(address, self)

  @regexps.GET
  def _getRegexps(self) -> QList[QV4.CompiledData.RegExp]:
    """
    Reads Qt's data member 'QList<QV4::CompiledData::RegExp>
    QV4::Compiler::JSUnitGenerator::regexps' in place: what it gives stands
    for the member itself, and a change made through it changes this
    QV4::Compiler::JSUnitGenerator. It keeps this object alive while it is
    held.
    """
    #  reads the data member QList<CompiledData::RegExp>
    #      QV4::Compiler::JSUnitGenerator::regexps
    address = self.uglySide.call(
        'ritual_get_3QV48Compiler15JSUnitGenerator7regexps',
    )
    return QList[QV4.CompiledData.RegExp]._cuteInside(address, self)

  @constants.GET
  def _getConstants(self) -> QList['quint64']:
    """
    Reads Qt's data member 'QList<QV4::ReturnedValue>
    QV4::Compiler::JSUnitGenerator::constants' in place: what it gives stands
    for the member itself, and a change made through it changes this
    QV4::Compiler::JSUnitGenerator. It keeps this object alive while it is
    held.
    """
    #  reads the data member QList<ReturnedValue>
    #      QV4::Compiler::JSUnitGenerator::constants
    address = self.uglySide.call(
        'ritual_get_3QV48Compiler15JSUnitGenerator9constants',
    )
    return QList['quint64']._cuteInside(address, self)

  @jsClassData.GET
  def _getJsClassData(self) -> QByteArray:
    """
    Reads Qt's data member 'QByteArray
    QV4::Compiler::JSUnitGenerator::jsClassData' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QV4::Compiler::JSUnitGenerator. It keeps this object alive while it is
    held.
    """
    #  reads the data member QByteArray
    #      QV4::Compiler::JSUnitGenerator::jsClassData
    address = self.uglySide.call(
        'ritual_get_3QV48Compiler15JSUnitGenerator11jsClassData',
    )
    from ..QtCore import QByteArray
    return QByteArray._cuteInside(address, self)

  @jsClassOffsets.GET
  def _getJsClassOffsets(self) -> QList[int]:
    """
    Reads Qt's data member 'QList<int>
    QV4::Compiler::JSUnitGenerator::jsClassOffsets' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QV4::Compiler::JSUnitGenerator. It keeps this object alive while it is
    held.
    """
    #  reads the data member QList<int>
    #      QV4::Compiler::JSUnitGenerator::jsClassOffsets
    address = self.uglySide.call(
        'ritual_get_3QV48Compiler15JSUnitGenerator14jsClassOffsets',
    )
    return QList[int]._cuteInside(address, self)

  @translations.GET
  def _getTranslations(self) -> QList[QV4.CompiledData.TranslationData]:
    """
    Reads Qt's data member 'QList<QV4::CompiledData::TranslationData>
    QV4::Compiler::JSUnitGenerator::translations' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QV4::Compiler::JSUnitGenerator. It keeps this object alive while it is
    held.
    """
    #  reads the data member QList<CompiledData::TranslationData>
    #      QV4::Compiler::JSUnitGenerator::translations
    address = self.uglySide.call(
        'ritual_get_3QV48Compiler15JSUnitGenerator12translations',
    )
    return QList[QV4.CompiledData.TranslationData]._cuteInside(address, self)

  @overload(str)
  def getStringId(self, string: str) -> int:
    """
    Calls Qt's 'int QV4::Compiler::JSUnitGenerator::getStringId(const QString
    &string) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-compiler-jsunitgenerator.html#getStringId

    Parameters
    ----------

    string : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  int QV4::Compiler::JSUnitGenerator::getStringId(const QString &string)
    #      const
    return self.uglySide.call(
        'ritual_ZNK3QV48Compiler15JSUnitGenerator11getStringIdERK7QString',
        string,
    )

  @overload(str)
  def hasStringId(self, string: str) -> bool:
    """
    Calls Qt's 'bool QV4::Compiler::JSUnitGenerator::hasStringId(const
    QString &string) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-compiler-jsunitgenerator.html#hasStringId

    Parameters
    ----------

    string : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  bool QV4::Compiler::JSUnitGenerator::hasStringId(const QString
    #      &string) const
    return self.uglySide.call(
        'ritual_ZNK3QV48Compiler15JSUnitGenerator11hasStringIdERK7QString',
        string,
    )

  @overload(int)
  def stringForIndex(self, index: int) -> str:
    """
    Calls Qt's 'QString QV4::Compiler::JSUnitGenerator::stringForIndex(int
    index) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-compiler-jsunitgenerator.html#stringForIndex

    Parameters
    ----------

    index : int
      Passed on as it is.

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QV4::Compiler::JSUnitGenerator::stringForIndex(int index)
    #      const
    return self.uglySide.call(
        'ritual_ZNK3QV48Compiler15JSUnitGenerator14stringForIndexEi', index,
    )

  @overload(int)
  def lookupNameIndex(self, index: int) -> int:
    """
    Calls Qt's 'int QV4::Compiler::JSUnitGenerator::lookupNameIndex(int
    index) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-compiler-jsunitgenerator.html#lookupNameIndex

    Parameters
    ----------

    index : int
      Passed on as it is.
    """
    #  int QV4::Compiler::JSUnitGenerator::lookupNameIndex(int index) const
    return self.uglySide.call(
        'ritual_ZNK3QV48Compiler15JSUnitGenerator15lookupNameIndexEi', index,
    )

  @overload(int)
  def lookupName(self, index: int) -> str:
    """
    Calls Qt's 'QString QV4::Compiler::JSUnitGenerator::lookupName(int index)
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-compiler-jsunitgenerator.html#lookupName

    Parameters
    ----------

    index : int
      Passed on as it is.

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QV4::Compiler::JSUnitGenerator::lookupName(int index) const
    return self.uglySide.call(
        'ritual_ZNK3QV48Compiler15JSUnitGenerator10lookupNameEi', index,
    )

  @overload(int)
  def constant(self, idx: int) -> int:
    """
    Calls Qt's 'ReturnedValue QV4::Compiler::JSUnitGenerator::constant(int
    idx) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-compiler-jsunitgenerator.html#constant

    Parameters
    ----------

    idx : int
      Passed on as it is.
    """
    #  ReturnedValue QV4::Compiler::JSUnitGenerator::constant(int idx) const
    return self.uglySide.call(
        'ritual_ZNK3QV48Compiler15JSUnitGenerator8constantEi', idx,
    )

  @overload(int)
  def jsClassSize(self, jsClassId: int) -> int:
    """
    Calls Qt's 'int QV4::Compiler::JSUnitGenerator::jsClassSize(int
    jsClassId) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-compiler-jsunitgenerator.html#jsClassSize

    Parameters
    ----------

    jsClassId : int
      Passed on as it is.
    """
    #  int QV4::Compiler::JSUnitGenerator::jsClassSize(int jsClassId) const
    return self.uglySide.call(
        'ritual_ZNK3QV48Compiler15JSUnitGenerator11jsClassSizeEi', jsClassId,
    )

  @overload(int, int)
  def jsClassMember(self, jsClassId: int, member: int) -> str:
    """
    Calls Qt's 'QString QV4::Compiler::JSUnitGenerator::jsClassMember(int
    jsClassId, int member) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-compiler-jsunitgenerator.html#jsClassMember

    Parameters
    ----------

    jsClassId : int
      Passed on as it is.

    member : int
      Passed on as it is.

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QV4::Compiler::JSUnitGenerator::jsClassMember(int jsClassId,
    #      int member) const
    return self.uglySide.call(
        'ritual_ZNK3QV48Compiler15JSUnitGenerator13jsClassMemberEii',
        jsClassId, member,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @stringTable.SET
  def _setStringTable(
      self,
      value: QV4.Compiler.StringTableGenerator,
  ) -> None:
    """
    Writes Qt's data member 'QV4::Compiler::StringTableGenerator
    QV4::Compiler::JSUnitGenerator::stringTable'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, QV4.Compiler.StringTableGenerator):
      raise TypeException(
          'stringTable', value, QV4.Compiler.StringTableGenerator)
    #  writes the data member StringTableGenerator
    #      QV4::Compiler::JSUnitGenerator::stringTable
    self.uglySide.call(
        'ritual_set_3QV48Compiler15JSUnitGenerator11stringTable',
        self._valueOf(value),
    )

  @codeGeneratorName.SET
  def _setCodeGeneratorName(self, value: str) -> None:
    """
    Writes Qt's data member 'QString
    QV4::Compiler::JSUnitGenerator::codeGeneratorName'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('codeGeneratorName', value, str)
    #  writes the data member QString
    #      QV4::Compiler::JSUnitGenerator::codeGeneratorName
    self.uglySide.call(
        'ritual_set_3QV48Compiler15JSUnitGenerator17codeGeneratorName',
        value,
    )

  @module.SET
  def _setModule(self, value: QV4.Compiler.Module) -> None:
    """
    Writes Qt's data member 'QV4::Compiler::Module *
    QV4::Compiler::JSUnitGenerator::module'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, (QV4.Compiler.Module, NoneType)):
      raise TypeException('module', value, QV4.Compiler.Module, NoneType)
    #  writes the data member Module * QV4::Compiler::JSUnitGenerator::module
    self.uglySide.call(
        'ritual_set_3QV48Compiler15JSUnitGenerator6module',
        self._addressOf(value),
    )

  @lookups.SET
  def _setLookups(self, value: QList[QV4.CompiledData.Lookup]) -> None:
    """
    Writes Qt's data member 'QList<QV4::CompiledData::Lookup>
    QV4::Compiler::JSUnitGenerator::lookups'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList[QV4.CompiledData.Lookup](value)
    if not isinstance(value, QList[QV4.CompiledData.Lookup]):
      raise TypeException('lookups', value, QList[QV4.CompiledData.Lookup])
    #  writes the data member QList<CompiledData::Lookup>
    #      QV4::Compiler::JSUnitGenerator::lookups
    self.uglySide.call(
        'ritual_set_3QV48Compiler15JSUnitGenerator7lookups',
        self._valueOf(value),
    )

  @regexps.SET
  def _setRegexps(self, value: QList[QV4.CompiledData.RegExp]) -> None:
    """
    Writes Qt's data member 'QList<QV4::CompiledData::RegExp>
    QV4::Compiler::JSUnitGenerator::regexps'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList[QV4.CompiledData.RegExp](value)
    if not isinstance(value, QList[QV4.CompiledData.RegExp]):
      raise TypeException('regexps', value, QList[QV4.CompiledData.RegExp])
    #  writes the data member QList<CompiledData::RegExp>
    #      QV4::Compiler::JSUnitGenerator::regexps
    self.uglySide.call(
        'ritual_set_3QV48Compiler15JSUnitGenerator7regexps',
        self._valueOf(value),
    )

  @constants.SET
  def _setConstants(self, value: QList['quint64']) -> None:
    """
    Writes Qt's data member 'QList<QV4::ReturnedValue>
    QV4::Compiler::JSUnitGenerator::constants'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList['quint64'](value)
    if not isinstance(value, QList['quint64']):
      raise TypeException('constants', value, QList['quint64'])
    #  writes the data member QList<ReturnedValue>
    #      QV4::Compiler::JSUnitGenerator::constants
    self.uglySide.call(
        'ritual_set_3QV48Compiler15JSUnitGenerator9constants',
        self._valueOf(value),
    )

  @jsClassData.SET
  def _setJsClassData(self, value: QByteArray) -> None:
    """
    Writes Qt's data member 'QByteArray
    QV4::Compiler::JSUnitGenerator::jsClassData'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from ..QtCore import QByteArray
    if not isinstance(value, QByteArray):
      raise TypeException('jsClassData', value, QByteArray)
    #  writes the data member QByteArray
    #      QV4::Compiler::JSUnitGenerator::jsClassData
    self.uglySide.call(
        'ritual_set_3QV48Compiler15JSUnitGenerator11jsClassData',
        self._valueOf(value),
    )

  @jsClassOffsets.SET
  def _setJsClassOffsets(self, value: QList[int]) -> None:
    """
    Writes Qt's data member 'QList<int>
    QV4::Compiler::JSUnitGenerator::jsClassOffsets'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList[int](value)
    if not isinstance(value, QList[int]):
      raise TypeException('jsClassOffsets', value, QList[int])
    #  writes the data member QList<int>
    #      QV4::Compiler::JSUnitGenerator::jsClassOffsets
    self.uglySide.call(
        'ritual_set_3QV48Compiler15JSUnitGenerator14jsClassOffsets',
        self._valueOf(value),
    )

  @translations.SET
  def _setTranslations(
      self,
      value: QList[QV4.CompiledData.TranslationData],
  ) -> None:
    """
    Writes Qt's data member 'QList<QV4::CompiledData::TranslationData>
    QV4::Compiler::JSUnitGenerator::translations'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList[QV4.CompiledData.TranslationData](value)
    if not isinstance(value, QList[QV4.CompiledData.TranslationData]):
      raise TypeException(
          'translations', value, QList[QV4.CompiledData.TranslationData])
    #  writes the data member QList<CompiledData::TranslationData>
    #      QV4::Compiler::JSUnitGenerator::translations
    self.uglySide.call(
        'ritual_set_3QV48Compiler15JSUnitGenerator12translations',
        self._valueOf(value),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> JSUnitGenerator:
    """
    Gives a new QV4::Compiler::JSUnitGenerator made by Qt's copy constructor:
    a C++ QV4::Compiler::JSUnitGenerator of its own, which Python owns,
    holding what this one holds.
    """
    return JSUnitGenerator(self)

  def __deepcopy__(self, memo: dict) -> JSUnitGenerator:
    """As '__copy__': C++ copies a QV4::Compiler::JSUnitGenerator whole."""
    return JSUnitGenerator(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(WAIT['QV4.Compiler.Module'])
  @overload(NoneType)
  def __init__(self, module: Optional[QV4.Compiler.Module]) -> None:
    """
    Notes what was given, for Qt's
    'QV4::Compiler::JSUnitGenerator::JSUnitGenerator(Module *module)', which
    is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-compiler-jsunitgenerator.html#JSUnitGenerator

    Parameters
    ----------

    module : Optional[QV4.Compiler.Module]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  QV4::Compiler::JSUnitGenerator::JSUnitGenerator(Module *module)
    self._noteCreation(JSUnitGenerator, lambda: Rituals.callFrom(
        'QtQml', 'ritual_ZN3QV48Compiler15JSUnitGeneratorC1EPNS0_6ModuleE',
        self._addressOf(module),
    ))

  @overload(THIS)
  def __init__(self, other: JSUnitGenerator) -> None:
    """
    Notes what was given, for Qt's
    'QV4::Compiler::JSUnitGenerator::JSUnitGenerator(const
    QV4::Compiler::JSUnitGenerator &other)', which is called at the first
    use.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-compiler-jsunitgenerator.html#JSUnitGenerator

    Parameters
    ----------

    other : JSUnitGenerator
      Passed on as a value: Qt reads the C++ QV4::Compiler::JSUnitGenerator,
      which stays Python's own.
    """
    #  QV4::Compiler::JSUnitGenerator::JSUnitGenerator(const
    #      QV4::Compiler::JSUnitGenerator &other)
    self._noteCreation(JSUnitGenerator, lambda: Rituals.callFrom(
        'QtQml', 'ritual_ZN3QV48Compiler15JSUnitGeneratorC1ERKS1_',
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
  def registerString(self, str: str) -> int:
    """
    Calls Qt's 'int QV4::Compiler::JSUnitGenerator::registerString(const
    QString &str)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-compiler-jsunitgenerator.html#registerString

    Parameters
    ----------

    str : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  int QV4::Compiler::JSUnitGenerator::registerString(const QString &str)
    return self.uglySide.call(
        'ritual_ZN3QV48Compiler15JSUnitGenerator14registerStringERK7QString',
        str,
    )

  @overload(str, LookupMode)
  def registerGetterLookup(self, name: str, mode: LookupMode) -> int:
    """
    Calls Qt's 'int
    QV4::Compiler::JSUnitGenerator::registerGetterLookup(const QString &name,
    LookupMode mode)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-compiler-jsunitgenerator.html

    Parameters
    ----------

    name : str
      Passed on as it is: a QString is made of it for the call.

    mode : LookupMode
      Passed on as its number.
    """
    #  int QV4::Compiler::JSUnitGenerator::registerGetterLookup(const QString
    #      &name, LookupMode mode)
    return self.uglySide.call(
        'ritual_ZN3QV48Compiler15JSUnitGenerator20registerGetterLookupERK7Q'
        'StringNS1_10LookupModeE',
        name, mode.value,
    )

  @overload(int, LookupMode)
  def registerGetterLookup(self, nameIndex: int, mode: LookupMode) -> int:
    """
    Calls Qt's 'int QV4::Compiler::JSUnitGenerator::registerGetterLookup(int
    nameIndex, LookupMode mode)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-compiler-jsunitgenerator.html

    Parameters
    ----------

    nameIndex : int
      Passed on as it is.

    mode : LookupMode
      Passed on as its number.
    """
    #  int QV4::Compiler::JSUnitGenerator::registerGetterLookup(int
    #      nameIndex, LookupMode mode)
    return self.uglySide.call(
        'ritual_ZN3QV48Compiler15JSUnitGenerator20registerGetterLookupEiNS1'
        '_10LookupModeE',
        nameIndex, mode.value,
    )

  @overload(str)
  def registerSetterLookup(self, name: str) -> int:
    """
    Calls Qt's 'int
    QV4::Compiler::JSUnitGenerator::registerSetterLookup(const QString
    &name)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-compiler-jsunitgenerator.html

    Parameters
    ----------

    name : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  int QV4::Compiler::JSUnitGenerator::registerSetterLookup(const QString
    #      &name)
    return self.uglySide.call(
        'ritual_ZN3QV48Compiler15JSUnitGenerator20registerSetterLookupERK7Q'
        'String',
        name,
    )

  @overload(int)
  def registerSetterLookup(self, nameIndex: int) -> int:
    """
    Calls Qt's 'int QV4::Compiler::JSUnitGenerator::registerSetterLookup(int
    nameIndex)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-compiler-jsunitgenerator.html

    Parameters
    ----------

    nameIndex : int
      Passed on as it is.
    """
    #  int QV4::Compiler::JSUnitGenerator::registerSetterLookup(int
    #      nameIndex)
    return self.uglySide.call(
        'ritual_ZN3QV48Compiler15JSUnitGenerator20registerSetterLookupEi',
        nameIndex,
    )

  @overload(int, LookupMode)
  def registerGlobalGetterLookup(
      self,
      nameIndex: int,
      mode: LookupMode,
  ) -> int:
    """
    Calls Qt's 'int
    QV4::Compiler::JSUnitGenerator::registerGlobalGetterLookup(int nameIndex,
    LookupMode mode)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-compiler-jsunitgenerator.html

    Parameters
    ----------

    nameIndex : int
      Passed on as it is.

    mode : LookupMode
      Passed on as its number.
    """
    #  int QV4::Compiler::JSUnitGenerator::registerGlobalGetterLookup(int
    #      nameIndex, LookupMode mode)
    return self.uglySide.call(
        'ritual_ZN3QV48Compiler15JSUnitGenerator26registerGlobalGetterLooku'
        'pEiNS1_10LookupModeE',
        nameIndex, mode.value,
    )

  @overload(int, LookupMode)
  def registerQmlContextPropertyGetterLookup(
      self,
      nameIndex: int,
      mode: LookupMode,
  ) -> int:
    """
    Calls Qt's 'int
    QV4::Compiler::JSUnitGenerator::registerQmlContextPropertyGetterLookup(
    int nameIndex, LookupMode mode)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-compiler-jsunitgenerator.html

    Parameters
    ----------

    nameIndex : int
      Passed on as it is.

    mode : LookupMode
      Passed on as its number.
    """
    #  int QV4::Compiler::JSUnitGenerator::
    #      registerQmlContextPropertyGetterLookup(int nameIndex, LookupMode
    #      mode)
    return self.uglySide.call(
        'ritual_ZN3QV48Compiler15JSUnitGenerator38registerQmlContextPropert'
        'yGetterLookupEiNS1_10LookupModeE',
        nameIndex, mode.value,
    )

  @overload(WAIT['QQmlJS.AST.RegExpLiteral'])
  @overload(NoneType)
  def registerRegExp(
      self,
      regexp: Optional[QQmlJS.AST.RegExpLiteral],
  ) -> int:
    """
    Calls Qt's 'int
    QV4::Compiler::JSUnitGenerator::registerRegExp(QQmlJS::AST::RegExpLiteral
    *regexp)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-compiler-jsunitgenerator.html#registerRegExp

    Parameters
    ----------

    regexp : Optional[QQmlJS.AST.RegExpLiteral]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  int QV4::Compiler::JSUnitGenerator::registerRegExp(QQmlJS::AST::
    #      RegExpLiteral *regexp)
    return self.uglySide.call(
        'ritual_ZN3QV48Compiler15JSUnitGenerator14registerRegExpEPN6QQmlJS3'
        'AST13RegExpLiteralE',
        self._addressOf(regexp),
    )

  @overload(int)
  def registerConstant(self, v: int) -> int:
    """
    Calls Qt's 'int
    QV4::Compiler::JSUnitGenerator::registerConstant(ReturnedValue v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-compiler-jsunitgenerator.html#registerConstant

    Parameters
    ----------

    v : int
      Passed on as it is.
    """
    #  int QV4::Compiler::JSUnitGenerator::registerConstant(ReturnedValue v)
    return self.uglySide.call(
        'ritual_ZN3QV48Compiler15JSUnitGenerator16registerConstantEy', v,
    )

  @overload(QStringList)
  def registerJSClass(self, members: QStringList) -> int:
    """
    Calls Qt's 'int QV4::Compiler::JSUnitGenerator::registerJSClass(const
    QStringList &members)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-compiler-jsunitgenerator.html#registerJSClass

    Parameters
    ----------

    members : QStringList
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.
    """
    #  int QV4::Compiler::JSUnitGenerator::registerJSClass(const QStringList
    #      &members)
    return self.uglySide.call(
        'ritual_ZN3QV48Compiler15JSUnitGenerator15registerJSClassERK5QListI'
        '7QStringE',
        self._valueOf(members),
    )

  @overload(WAIT['QV4.CompiledData.TranslationData'])
  def registerTranslation(
      self,
      translation: QV4.CompiledData.TranslationData,
  ) -> int:
    """
    Calls Qt's 'int QV4::Compiler::JSUnitGenerator::registerTranslation(const
    CompiledData::TranslationData &translation)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-compiler-jsunitgenerator.html

    Parameters
    ----------

    translation : QV4.CompiledData.TranslationData
      Passed on as a value: Qt reads the C++
      QV4::CompiledData::TranslationData, which stays Python's own.
    """
    #  int QV4::Compiler::JSUnitGenerator::registerTranslation(const
    #      CompiledData::TranslationData &translation)
    return self.uglySide.call(
        'ritual_ZN3QV48Compiler15JSUnitGenerator19registerTranslationERKNS_'
        '12CompiledData15TranslationDataE',
        self._valueOf(translation),
    )

  @overload()
  @overload(GeneratorOption)
  def generateUnit(
      self,
      option: GeneratorOption = GeneratorOption.GenerateWithStringTable,
  ) -> Optional[QV4.CompiledData.Unit]:
    """
    Calls Qt's 'QV4::CompiledData::Unit
    *QV4::Compiler::JSUnitGenerator::generateUnit(GeneratorOption option)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-compiler-jsunitgenerator.html#generateUnit

    Parameters
    ----------

    option : GeneratorOption
      Passed on as its number. May be left out, as in Qt: it is then
      GeneratorOption.GenerateWithStringTable.

    Returns
    -------

    Optional[QV4.CompiledData.Unit]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QV4::CompiledData::Unit
    #      *QV4::Compiler::JSUnitGenerator::generateUnit(GeneratorOption
    #      option)
    address = self.uglySide.call(
        'ritual_ZN3QV48Compiler15JSUnitGenerator12generateUnitENS1_15Genera'
        'torOptionE',
        option.value,
    )
    return QV4.CompiledData.Unit._cuteAt(address)

  @overload(object, WAIT['QV4.Compiler.Context'])
  @overload(object, NoneType)
  def writeFunction(
      self,
      f: object,
      irFunction: Optional[QV4.Compiler.Context],
  ) -> None:
    """
    Calls Qt's 'void QV4::Compiler::JSUnitGenerator::writeFunction(char *f,
    Context *irFunction) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-compiler-jsunitgenerator.html#writeFunction

    Parameters
    ----------

    f : object
      Memory Qt writes: a writable object with the buffer protocol, as a
      bytearray, a writable memoryview or an array.array, as large as Qt
      needs: Python cannot know how much Qt writes there. Qt is handed where
      it begins. An int is taken as an address and passed on as it is, and
      None as no address.

    irFunction : Optional[QV4.Compiler.Context]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QV4::Compiler::JSUnitGenerator::writeFunction(char *f, Context
    #      *irFunction) const
    f = self._memoryOf(f, ctypes.c_char, True)
    self.uglySide.call(
        'ritual_ZNK3QV48Compiler15JSUnitGenerator13writeFunctionEPcPNS0_7Co'
        'ntextE',
        f[0], self._addressOf(irFunction),
    )

  @overload(object, WAIT['QV4.Compiler.Class'])
  def writeClass(self, f: object, c: QV4.Compiler.Class) -> None:
    """
    Calls Qt's 'void QV4::Compiler::JSUnitGenerator::writeClass(char *f,
    const Class &c)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-compiler-jsunitgenerator.html#writeClass

    Parameters
    ----------

    f : object
      Memory Qt writes: a writable object with the buffer protocol, as a
      bytearray, a writable memoryview or an array.array, as large as Qt
      needs: Python cannot know how much Qt writes there. Qt is handed where
      it begins. An int is taken as an address and passed on as it is, and
      None as no address.

    c : QV4.Compiler.Class
      Passed on as a value: Qt reads the C++ QV4::Compiler::Class, which
      stays Python's own.
    """
    #  void QV4::Compiler::JSUnitGenerator::writeClass(char *f, const Class
    #      &c)
    f = self._memoryOf(f, ctypes.c_char, True)
    self.uglySide.call(
        'ritual_ZN3QV48Compiler15JSUnitGenerator10writeClassEPcRKNS0_5Class'
        'E',
        f[0], self._valueOf(c),
    )

  @overload(object, WAIT['QV4.Compiler.TemplateObject'])
  def writeTemplateObject(
      self,
      f: object,
      o: QV4.Compiler.TemplateObject,
  ) -> None:
    """
    Calls Qt's 'void QV4::Compiler::JSUnitGenerator::writeTemplateObject(char
    *f, const TemplateObject &o)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-compiler-jsunitgenerator.html

    Parameters
    ----------

    f : object
      Memory Qt writes: a writable object with the buffer protocol, as a
      bytearray, a writable memoryview or an array.array, as large as Qt
      needs: Python cannot know how much Qt writes there. Qt is handed where
      it begins. An int is taken as an address and passed on as it is, and
      None as no address.

    o : QV4.Compiler.TemplateObject
      Passed on as a value: Qt reads the C++ QV4::Compiler::TemplateObject,
      which stays Python's own.
    """
    #  void QV4::Compiler::JSUnitGenerator::writeTemplateObject(char *f,
    #      const TemplateObject &o)
    f = self._memoryOf(f, ctypes.c_char, True)
    self.uglySide.call(
        'ritual_ZN3QV48Compiler15JSUnitGenerator19writeTemplateObjectEPcRKN'
        'S0_14TemplateObjectE',
        f[0], self._valueOf(o),
    )

  @overload(object, WAIT['QV4.Compiler.Context'])
  @overload(object, NoneType)
  def writeBlock(
      self,
      f: object,
      irBlock: Optional[QV4.Compiler.Context],
  ) -> None:
    """
    Calls Qt's 'void QV4::Compiler::JSUnitGenerator::writeBlock(char *f,
    Context *irBlock) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-compiler-jsunitgenerator.html#writeBlock

    Parameters
    ----------

    f : object
      Memory Qt writes: a writable object with the buffer protocol, as a
      bytearray, a writable memoryview or an array.array, as large as Qt
      needs: Python cannot know how much Qt writes there. Qt is handed where
      it begins. An int is taken as an address and passed on as it is, and
      None as no address.

    irBlock : Optional[QV4.Compiler.Context]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QV4::Compiler::JSUnitGenerator::writeBlock(char *f, Context
    #      *irBlock) const
    f = self._memoryOf(f, ctypes.c_char, True)
    self.uglySide.call(
        'ritual_ZNK3QV48Compiler15JSUnitGenerator10writeBlockEPcPNS0_7Conte'
        'xtE',
        f[0], self._addressOf(irBlock),
    )

  @overload(GeneratorOption, int)
  @overload(GeneratorOption, NoneType)
  def generateHeader(
      self,
      option: GeneratorOption,
      functionOffsets: Optional[int],
  ) -> Tuple[QV4.CompiledData.Unit, int]:
    """
    Calls Qt's 'CompiledData::Unit
    QV4::Compiler::JSUnitGenerator::generateHeader(GeneratorOption option,
    quint32_le *functionOffsets, uint *jsClassDataOffset)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-compiler-jsunitgenerator.html#generateHeader

    Parameters
    ----------

    option : GeneratorOption
      Passed on as its number.

    functionOffsets : Optional[int]
      The address of a 'quint32_le', which no cute class stands for, as a
      number: an int, passed on as it is. None is passed on as no address.

    Returns
    -------

    Tuple[QV4.CompiledData.Unit, int]
      A new cute QV4::CompiledData::Unit around the copy Qt gave back. Python
      owns it. Then what Qt left in 'jsClassDataOffset'.
    """
    #  CompiledData::Unit
    #      QV4::Compiler::JSUnitGenerator::generateHeader(GeneratorOption
    #      option, quint32_le *functionOffsets, uint *jsClassDataOffset)
    jsClassDataOffset = ctypes.c_uint()
    address = self.uglySide.call(
        'ritual_ZN3QV48Compiler15JSUnitGenerator14generateHeaderENS1_15Gene'
        'ratorOptionEP15QSpecialIntegerI24QLittleEndianStorageTypeIjEEPj',
        option.value, functionOffsets, ctypes.addressof(jsClassDataOffset),
    )
    given = QV4.CompiledData.Unit._cuteOwning(address)
    return given, jsClassDataOffset.value
