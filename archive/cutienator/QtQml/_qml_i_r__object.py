"""
QmlIR::Object binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQml/6.12.0/QtQml/private/qqmlirbuilder_p.h, Qt 6.12.0. Changes made here
#  are lost.
#
#  Qt means QmlIR::Object to be private: it declares the class in a header it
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
from ..QtCore import QList
from . import QQmlJS, QV4, QmlIR

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class Object(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QmlIR::Object: a plain Python object standing in
  front of one C++ QmlIR::Object.

  C++ hands a QmlIR::Object around as a copy, so every C++ QmlIR::Object
  behind a cute one is Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QmlIR::Object that has a ritual and that Python can
  call so far, 37 names in all: 'tr', 'firstProperty', 'propertyCount',
  'firstAlias', 'aliasCount', 'firstEnum', 'enumCount', 'firstSignal',
  'signalCount', 'firstBinding', 'bindingCount', 'firstFunction',
  'functionCount', 'inlineComponent', 'inlineComponentCount',
  'requiredPropertyExtraData', 'requiredPropertyExtraDataCount',
  'simplifyRequiredProperties', 'sortAliasDependencies', 'init',
  'appendEnum', 'appendSignal', 'appendProperty', 'appendAlias',
  'setFirstAlias', 'appendFunction', 'appendInlineComponent',
  'appendRequiredPropertyExtraData', 'appendBinding', 'findBinding',
  'unlinkBinding', 'bindingAsString', 'namedObjectsInComponentCount',
  'namedObjectsInComponentTable', 'hasFlag', 'objectId',
  'hasAliasAsDefaultProperty'. It can be made from Python, in 2 ways; see
  '__init__'. The data members of Qt's QmlIR::Object that Python can read are
  attributes, 9 in all: 'inheritedTypeNameIndex', 'idNameIndex', 'id',
  'indexOfDefaultPropertyOrAlias', 'defaultPropertyIsAlias', 'flags',
  'location', 'locationOfIdProperty', 'declarationsOverride'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QmlIR::Object::~Object()': the destructor: Python removes its C++
    QmlIR::Object by it, and has no other use for it.

  What has no ritual
  ------------------

  16 of the 56 functions Qt declares: 16 the compiler refuses its ritual as
  it would be written here.

  What to expect
  --------------

  - The C++ QmlIR::Object is created at the first use, not by
    'QmlIR::Object(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QmlIR::Object back gives a copy the ritual made for
    Python, in a new cute QmlIR::Object.
  - Each name of Qt's QmlIR::Object that has no cute function yet,
    'aliasesBegin', 'aliasesEnd', 'bindingsBegin', 'bindingsEnd',
    'enumsBegin', 'enumsEnd', 'functionsBegin', 'functionsEnd',
    'inlineComponentsBegin', 'inlineComponentsEnd', 'propertiesBegin',
    'propertiesEnd', 'requiredPropertyExtraDataBegin',
    'requiredPropertyExtraDataEnd', 'signalsBegin', 'signalsEnd', holds a
    function that raises 'NotImplementedError', and its docstring says why.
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
    Calls Qt's 'QString QmlIR::Object::tr(const char *sourceText, const char
    *disambiguation, int n)'.

    Qt's own words: https://doc.qt.io/qt-6/qmlir-object.html#tr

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
    #  QString QmlIR::Object::tr(const char *sourceText, const char
    #      *disambiguation, int n)
    return Rituals.callFrom(
        'QtQml', 'ritual_ZN5QmlIR6Object2trEPKcS2_i',
        CuteMixin._bytesOf(sourceText), CuteMixin._bytesOf(disambiguation),
        n,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QmlIR::Object'

  #  Qt's '~QmlIR::Object()'. Naming it makes this a value class: Python owns
  #  every C++ QmlIR::Object behind a cute one, and removes it by this
  #  ritual.
  __delete_ritual__ = 'ritual_ZN5QmlIR6ObjectD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QmlIR::Object, each read and written by rituals
  #  of its own. A member that is a value of a class is read in place: what
  #  reading it gives stands for the member itself, so a change made through
  #  it changes this object, as in C++. One that cannot be changed has no
  #  function writing it, and writing it is refused.
  inheritedTypeNameIndex = Field()
  idNameIndex = Field()
  id = Field()
  indexOfDefaultPropertyOrAlias = Field()
  defaultPropertyIsAlias = Field()
  flags = Field()
  location = Field()
  locationOfIdProperty = Field()
  declarationsOverride = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @inheritedTypeNameIndex.GET
  def _getInheritedTypeNameIndex(self) -> int:
    """
    Reads Qt's data member 'quint32 QmlIR::Object::inheritedTypeNameIndex'.
    """
    #  reads the data member quint32 QmlIR::Object::inheritedTypeNameIndex
    return self.uglySide.call(
        'ritual_get_5QmlIR6Object22inheritedTypeNameIndex',
    )

  @idNameIndex.GET
  def _getIdNameIndex(self) -> int:
    """
    Reads Qt's data member 'quint32 QmlIR::Object::idNameIndex'.
    """
    #  reads the data member quint32 QmlIR::Object::idNameIndex
    return self.uglySide.call('ritual_get_5QmlIR6Object11idNameIndex')

  @id.GET
  def _getId(self) -> int:
    """
    Reads Qt's data member 'int QmlIR::Object::id'.
    """
    #  reads the data member int QmlIR::Object::id
    return self.uglySide.call('ritual_get_5QmlIR6Object2id')

  @indexOfDefaultPropertyOrAlias.GET
  def _getIndexOfDefaultPropertyOrAlias(self) -> int:
    """
    Reads Qt's data member 'int
    QmlIR::Object::indexOfDefaultPropertyOrAlias'.
    """
    #  reads the data member int QmlIR::Object::indexOfDefaultPropertyOrAlias
    return self.uglySide.call(
        'ritual_get_5QmlIR6Object29indexOfDefaultPropertyOrAlias',
    )

  @defaultPropertyIsAlias.GET
  def _getDefaultPropertyIsAlias(self) -> bool:
    """
    Reads Qt's data member 'bool QmlIR::Object::defaultPropertyIsAlias'.
    """
    #  reads the data member bool QmlIR::Object::defaultPropertyIsAlias
    return self.uglySide.call(
        'ritual_get_5QmlIR6Object22defaultPropertyIsAlias',
    )

  @flags.GET
  def _getFlags(self) -> int:
    """
    Reads Qt's data member 'quint32 QmlIR::Object::flags'.
    """
    #  reads the data member quint32 QmlIR::Object::flags
    return self.uglySide.call('ritual_get_5QmlIR6Object5flags')

  @location.GET
  def _getLocation(self) -> QV4.CompiledData.Location:
    """
    Reads Qt's data member 'QV4::CompiledData::Location
    QmlIR::Object::location' in place: what it gives stands for the member
    itself, and a change made through it changes this QmlIR::Object. It keeps
    this object alive while it is held.
    """
    #  reads the data member QV4::CompiledData::Location
    #      QmlIR::Object::location
    address = self.uglySide.call('ritual_get_5QmlIR6Object8location')
    return QV4.CompiledData.Location._cuteInside(address, self)

  @locationOfIdProperty.GET
  def _getLocationOfIdProperty(self) -> QV4.CompiledData.Location:
    """
    Reads Qt's data member 'QV4::CompiledData::Location
    QmlIR::Object::locationOfIdProperty' in place: what it gives stands for
    the member itself, and a change made through it changes this
    QmlIR::Object. It keeps this object alive while it is held.
    """
    #  reads the data member QV4::CompiledData::Location
    #      QmlIR::Object::locationOfIdProperty
    address = self.uglySide.call(
        'ritual_get_5QmlIR6Object20locationOfIdProperty',
    )
    return QV4.CompiledData.Location._cuteInside(address, self)

  @declarationsOverride.GET
  def _getDeclarationsOverride(self) -> Optional[Object]:
    """
    Reads Qt's data member 'QmlIR::Object *
    QmlIR::Object::declarationsOverride'.
    """
    #  reads the data member Object * QmlIR::Object::declarationsOverride
    address = self.uglySide.call(
        'ritual_get_5QmlIR6Object20declarationsOverride',
    )
    return Object._cuteAt(address)

  def firstProperty(self) -> Optional[QmlIR.Property]:
    """
    Calls Qt's 'const Property *QmlIR::Object::firstProperty() const'.

    Qt's own words: https://doc.qt.io/qt-6/qmlir-object.html#firstProperty

    Returns
    -------

    Optional[QmlIR.Property]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const Property *QmlIR::Object::firstProperty() const
    address = self.uglySide.call('ritual_ZNK5QmlIR6Object13firstPropertyEv')
    return QmlIR.Property._cuteAt(address)

  def propertyCount(self) -> int:
    """
    Calls Qt's 'int QmlIR::Object::propertyCount() const'.

    Qt's own words: https://doc.qt.io/qt-6/qmlir-object.html#propertyCount
    """
    #  int QmlIR::Object::propertyCount() const
    return self.uglySide.call('ritual_ZNK5QmlIR6Object13propertyCountEv')

  def firstAlias(self) -> Optional[QmlIR.Alias]:
    """
    Calls Qt's 'Alias *QmlIR::Object::firstAlias() const'.

    Qt's own words: https://doc.qt.io/qt-6/qmlir-object.html#firstAlias

    Returns
    -------

    Optional[QmlIR.Alias]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  Alias *QmlIR::Object::firstAlias() const
    address = self.uglySide.call('ritual_ZNK5QmlIR6Object10firstAliasEv')
    return QmlIR.Alias._cuteAt(address)

  def aliasCount(self) -> int:
    """
    Calls Qt's 'int QmlIR::Object::aliasCount() const'.

    Qt's own words: https://doc.qt.io/qt-6/qmlir-object.html#aliasCount
    """
    #  int QmlIR::Object::aliasCount() const
    return self.uglySide.call('ritual_ZNK5QmlIR6Object10aliasCountEv')

  def firstEnum(self) -> Optional[QmlIR.Enum]:
    """
    Calls Qt's 'const Enum *QmlIR::Object::firstEnum() const'.

    Qt's own words: https://doc.qt.io/qt-6/qmlir-object.html#firstEnum

    Returns
    -------

    Optional[QmlIR.Enum]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const Enum *QmlIR::Object::firstEnum() const
    address = self.uglySide.call('ritual_ZNK5QmlIR6Object9firstEnumEv')
    return QmlIR.Enum._cuteAt(address)

  def enumCount(self) -> int:
    """
    Calls Qt's 'int QmlIR::Object::enumCount() const'.

    Qt's own words: https://doc.qt.io/qt-6/qmlir-object.html#enumCount
    """
    #  int QmlIR::Object::enumCount() const
    return self.uglySide.call('ritual_ZNK5QmlIR6Object9enumCountEv')

  def firstSignal(self) -> Optional[QmlIR.Signal]:
    """
    Calls Qt's 'const Signal *QmlIR::Object::firstSignal() const'.

    Qt's own words: https://doc.qt.io/qt-6/qmlir-object.html#firstSignal

    Returns
    -------

    Optional[QmlIR.Signal]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const Signal *QmlIR::Object::firstSignal() const
    address = self.uglySide.call('ritual_ZNK5QmlIR6Object11firstSignalEv')
    return QmlIR.Signal._cuteAt(address)

  def signalCount(self) -> int:
    """
    Calls Qt's 'int QmlIR::Object::signalCount() const'.

    Qt's own words: https://doc.qt.io/qt-6/qmlir-object.html#signalCount
    """
    #  int QmlIR::Object::signalCount() const
    return self.uglySide.call('ritual_ZNK5QmlIR6Object11signalCountEv')

  def firstBinding(self) -> Optional[QmlIR.Binding]:
    """
    Calls Qt's 'Binding *QmlIR::Object::firstBinding() const'.

    Qt's own words: https://doc.qt.io/qt-6/qmlir-object.html#firstBinding

    Returns
    -------

    Optional[QmlIR.Binding]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  Binding *QmlIR::Object::firstBinding() const
    address = self.uglySide.call('ritual_ZNK5QmlIR6Object12firstBindingEv')
    return QmlIR.Binding._cuteAt(address)

  def bindingCount(self) -> int:
    """
    Calls Qt's 'int QmlIR::Object::bindingCount() const'.

    Qt's own words: https://doc.qt.io/qt-6/qmlir-object.html#bindingCount
    """
    #  int QmlIR::Object::bindingCount() const
    return self.uglySide.call('ritual_ZNK5QmlIR6Object12bindingCountEv')

  def firstFunction(self) -> Optional[QmlIR.Function]:
    """
    Calls Qt's 'const Function *QmlIR::Object::firstFunction() const'.

    Qt's own words: https://doc.qt.io/qt-6/qmlir-object.html#firstFunction

    Returns
    -------

    Optional[QmlIR.Function]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const Function *QmlIR::Object::firstFunction() const
    address = self.uglySide.call('ritual_ZNK5QmlIR6Object13firstFunctionEv')
    return QmlIR.Function._cuteAt(address)

  def functionCount(self) -> int:
    """
    Calls Qt's 'int QmlIR::Object::functionCount() const'.

    Qt's own words: https://doc.qt.io/qt-6/qmlir-object.html#functionCount
    """
    #  int QmlIR::Object::functionCount() const
    return self.uglySide.call('ritual_ZNK5QmlIR6Object13functionCountEv')

  def inlineComponent(self) -> Optional[QmlIR.InlineComponent]:
    """
    Calls Qt's 'const InlineComponent *QmlIR::Object::inlineComponent()
    const'.

    Qt's own words: https://doc.qt.io/qt-6/qmlir-object.html#inlineComponent

    Returns
    -------

    Optional[QmlIR.InlineComponent]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const InlineComponent *QmlIR::Object::inlineComponent() const
    address = self.uglySide.call(
        'ritual_ZNK5QmlIR6Object15inlineComponentEv',
    )
    return QmlIR.InlineComponent._cuteAt(address)

  def inlineComponentCount(self) -> int:
    """
    Calls Qt's 'int QmlIR::Object::inlineComponentCount() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qmlir-object.html#inlineComponentCount
    """
    #  int QmlIR::Object::inlineComponentCount() const
    return self.uglySide.call(
        'ritual_ZNK5QmlIR6Object20inlineComponentCountEv',
    )

  def requiredPropertyExtraData(
      self,
  ) -> Optional[QmlIR.RequiredPropertyExtraData]:
    """
    Calls Qt's 'const RequiredPropertyExtraData
    *QmlIR::Object::requiredPropertyExtraData() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qmlir-object.html#requiredPropertyExtraData

    Returns
    -------

    Optional[QmlIR.RequiredPropertyExtraData]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const RequiredPropertyExtraData
    #      *QmlIR::Object::requiredPropertyExtraData() const
    address = self.uglySide.call(
        'ritual_ZNK5QmlIR6Object25requiredPropertyExtraDataEv',
    )
    return QmlIR.RequiredPropertyExtraData._cuteAt(address)

  def requiredPropertyExtraDataCount(self) -> int:
    """
    Calls Qt's 'int QmlIR::Object::requiredPropertyExtraDataCount() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qmlir-object.html#requiredPropertyExtraDataCount
    """
    #  int QmlIR::Object::requiredPropertyExtraDataCount() const
    return self.uglySide.call(
        'ritual_ZNK5QmlIR6Object30requiredPropertyExtraDataCountEv',
    )

  @overload(int)
  def findBinding(self, nameIndex: int) -> Optional[QmlIR.Binding]:
    """
    Calls Qt's 'Binding *QmlIR::Object::findBinding(quint32 nameIndex)
    const'.

    Qt's own words: https://doc.qt.io/qt-6/qmlir-object.html#findBinding

    Parameters
    ----------

    nameIndex : int
      Passed on as it is.

    Returns
    -------

    Optional[QmlIR.Binding]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  Binding *QmlIR::Object::findBinding(quint32 nameIndex) const
    address = self.uglySide.call(
        'ritual_ZNK5QmlIR6Object11findBindingEj', nameIndex,
    )
    return QmlIR.Binding._cuteAt(address)

  @overload(WAIT['QmlIR.Document'], int)
  @overload(NoneType, int)
  def bindingAsString(
      self,
      doc: Optional[QmlIR.Document],
      scriptIndex: int,
  ) -> str:
    """
    Calls Qt's 'QString QmlIR::Object::bindingAsString(Document *doc, int
    scriptIndex) const'.

    Qt's own words: https://doc.qt.io/qt-6/qmlir-object.html#bindingAsString

    Parameters
    ----------

    doc : Optional[QmlIR.Document]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    scriptIndex : int
      Passed on as it is.

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QmlIR::Object::bindingAsString(Document *doc, int scriptIndex)
    #      const
    return self.uglySide.call(
        'ritual_ZNK5QmlIR6Object15bindingAsStringEPNS_8DocumentEi',
        self._addressOf(doc), scriptIndex,
    )

  def namedObjectsInComponentCount(self) -> int:
    """
    Calls Qt's 'int QmlIR::Object::namedObjectsInComponentCount() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qmlir-object.html#namedObjectsInComponentCount
    """
    #  int QmlIR::Object::namedObjectsInComponentCount() const
    return self.uglySide.call(
        'ritual_ZNK5QmlIR6Object28namedObjectsInComponentCountEv',
    )

  def namedObjectsInComponentTable(self) -> Optional[int]:
    """
    Calls Qt's 'const quint32 *QmlIR::Object::namedObjectsInComponentTable()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qmlir-object.html#namedObjectsInComponentTable

    Returns
    -------

    Optional[int]
      The address Qt gave back, a 'const quint32 *', as a number; None when
      Qt gave back no address.
    """
    #  const quint32 *QmlIR::Object::namedObjectsInComponentTable() const
    return self.uglySide.call(
        'ritual_ZNK5QmlIR6Object28namedObjectsInComponentTableEv',
    )

  @overload(QV4.CompiledData.Object.Flag)
  def hasFlag(self, flag: QV4.CompiledData.Object.Flag) -> bool:
    """
    Calls Qt's 'bool QmlIR::Object::hasFlag(QV4::CompiledData::Object::Flag
    flag) const'.

    Qt's own words: https://doc.qt.io/qt-6/qmlir-object.html#hasFlag

    Parameters
    ----------

    flag : QV4.CompiledData.Object.Flag
      Passed on as its number.
    """
    #  bool QmlIR::Object::hasFlag(QV4::CompiledData::Object::Flag flag)
    #      const
    return self.uglySide.call(
        'ritual_ZNK5QmlIR6Object7hasFlagEN3QV412CompiledData6Object4FlagE',
        flag.value,
    )

  def objectId(self) -> int:
    """
    Calls Qt's 'qint32 QmlIR::Object::objectId() const'.

    Qt's own words: https://doc.qt.io/qt-6/qmlir-object.html#objectId
    """
    #  qint32 QmlIR::Object::objectId() const
    return self.uglySide.call('ritual_ZNK5QmlIR6Object8objectIdEv')

  def hasAliasAsDefaultProperty(self) -> bool:
    """
    Calls Qt's 'bool QmlIR::Object::hasAliasAsDefaultProperty() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qmlir-object.html#hasAliasAsDefaultProperty
    """
    #  bool QmlIR::Object::hasAliasAsDefaultProperty() const
    return self.uglySide.call(
        'ritual_ZNK5QmlIR6Object25hasAliasAsDefaultPropertyEv',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @inheritedTypeNameIndex.SET
  def _setInheritedTypeNameIndex(self, value: int) -> None:
    """
    Writes Qt's data member 'quint32 QmlIR::Object::inheritedTypeNameIndex'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('inheritedTypeNameIndex', value, int)
    #  writes the data member quint32 QmlIR::Object::inheritedTypeNameIndex
    self.uglySide.call(
        'ritual_set_5QmlIR6Object22inheritedTypeNameIndex', value,
    )

  @idNameIndex.SET
  def _setIdNameIndex(self, value: int) -> None:
    """
    Writes Qt's data member 'quint32 QmlIR::Object::idNameIndex'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('idNameIndex', value, int)
    #  writes the data member quint32 QmlIR::Object::idNameIndex
    self.uglySide.call('ritual_set_5QmlIR6Object11idNameIndex', value)

  @id.SET
  def _setId(self, value: int) -> None:
    """
    Writes Qt's data member 'int QmlIR::Object::id'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('id', value, int)
    #  writes the data member int QmlIR::Object::id
    self.uglySide.call('ritual_set_5QmlIR6Object2id', value)

  @indexOfDefaultPropertyOrAlias.SET
  def _setIndexOfDefaultPropertyOrAlias(self, value: int) -> None:
    """
    Writes Qt's data member 'int
    QmlIR::Object::indexOfDefaultPropertyOrAlias'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('indexOfDefaultPropertyOrAlias', value, int)
    #  writes the data member int
    #      QmlIR::Object::indexOfDefaultPropertyOrAlias
    self.uglySide.call(
        'ritual_set_5QmlIR6Object29indexOfDefaultPropertyOrAlias', value,
    )

  @defaultPropertyIsAlias.SET
  def _setDefaultPropertyIsAlias(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QmlIR::Object::defaultPropertyIsAlias'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('defaultPropertyIsAlias', value, bool)
    #  writes the data member bool QmlIR::Object::defaultPropertyIsAlias
    self.uglySide.call(
        'ritual_set_5QmlIR6Object22defaultPropertyIsAlias', value,
    )

  @flags.SET
  def _setFlags(self, value: int) -> None:
    """
    Writes Qt's data member 'quint32 QmlIR::Object::flags'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('flags', value, int)
    #  writes the data member quint32 QmlIR::Object::flags
    self.uglySide.call('ritual_set_5QmlIR6Object5flags', value)

  @location.SET
  def _setLocation(self, value: QV4.CompiledData.Location) -> None:
    """
    Writes Qt's data member 'QV4::CompiledData::Location
    QmlIR::Object::location'. Anything but what the member holds is refused
    with 'TypeException'.
    """
    if not isinstance(value, QV4.CompiledData.Location):
      raise TypeException('location', value, QV4.CompiledData.Location)
    #  writes the data member QV4::CompiledData::Location
    #      QmlIR::Object::location
    self.uglySide.call(
        'ritual_set_5QmlIR6Object8location', self._valueOf(value),
    )

  @locationOfIdProperty.SET
  def _setLocationOfIdProperty(
      self,
      value: QV4.CompiledData.Location,
  ) -> None:
    """
    Writes Qt's data member 'QV4::CompiledData::Location
    QmlIR::Object::locationOfIdProperty'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    if not isinstance(value, QV4.CompiledData.Location):
      raise TypeException(
          'locationOfIdProperty', value, QV4.CompiledData.Location)
    #  writes the data member QV4::CompiledData::Location
    #      QmlIR::Object::locationOfIdProperty
    self.uglySide.call(
        'ritual_set_5QmlIR6Object20locationOfIdProperty',
        self._valueOf(value),
    )

  @declarationsOverride.SET
  def _setDeclarationsOverride(self, value: Object) -> None:
    """
    Writes Qt's data member 'QmlIR::Object *
    QmlIR::Object::declarationsOverride'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    if not isinstance(value, (Object, NoneType)):
      raise TypeException('declarationsOverride', value, Object, NoneType)
    #  writes the data member Object * QmlIR::Object::declarationsOverride
    self.uglySide.call(
        'ritual_set_5QmlIR6Object20declarationsOverride',
        self._addressOf(value),
    )

  @overload(WAIT['QmlIR.Alias'])
  @overload(NoneType)
  def setFirstAlias(self, alias: Optional[QmlIR.Alias]) -> None:
    """
    Calls Qt's 'void QmlIR::Object::setFirstAlias(Alias *alias)'.

    Qt's own words: https://doc.qt.io/qt-6/qmlir-object.html#setFirstAlias

    Parameters
    ----------

    alias : Optional[QmlIR.Alias]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QmlIR::Object::setFirstAlias(Alias *alias)
    self.uglySide.call(
        'ritual_ZN5QmlIR6Object13setFirstAliasEPNS_5AliasE',
        self._addressOf(alias),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> Object:
    """
    Gives a new QmlIR::Object made by Qt's copy constructor: a C++
    QmlIR::Object of its own, which Python owns, holding what this one holds.
    """
    return Object(self)

  def __deepcopy__(self, memo: dict) -> Object:
    """As '__copy__': C++ copies a QmlIR::Object whole."""
    return Object(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'QmlIR::Object::Object()', which is called
    at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qmlir-object.html#Object
    """
    #  QmlIR::Object::Object()
    self._noteCreation(Object, lambda: Rituals.callFrom(
        'QtQml', 'ritual_ZN5QmlIR6ObjectC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: Object) -> None:
    """
    Notes what was given, for Qt's 'QmlIR::Object::Object(const QmlIR::Object
    &other)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qmlir-object.html#Object

    Parameters
    ----------

    other : Object
      Passed on as a value: Qt reads the C++ QmlIR::Object, which stays
      Python's own.
    """
    #  QmlIR::Object::Object(const QmlIR::Object &other)
    self._noteCreation(Object, lambda: Rituals.callFrom(
        'QtQml', 'ritual_ZN5QmlIR6ObjectC1ERKS0_', self._valueOf(other),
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

  def simplifyRequiredProperties(self) -> None:
    """
    Calls Qt's 'void QmlIR::Object::simplifyRequiredProperties()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qmlir-object.html#simplifyRequiredProperties
    """
    #  void QmlIR::Object::simplifyRequiredProperties()
    self.uglySide.call(
        'ritual_ZN5QmlIR6Object26simplifyRequiredPropertiesEv',
    )

  @overload(WAIT['QmlIR.Document'], int)
  @overload(WAIT['QmlIR.Document'], NoneType)
  @overload(NoneType, int)
  @overload(NoneType, NoneType)
  def sortAliasDependencies(
      self,
      doc: Optional[QmlIR.Document],
      errors: Optional[int],
  ) -> None:
    """
    Calls Qt's 'void QmlIR::Object::sortAliasDependencies(const Document
    *doc, QList<QQmlJS::DiagnosticMessage> *errors)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qmlir-object.html#sortAliasDependencies

    Parameters
    ----------

    doc : Optional[QmlIR.Document]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    errors : Optional[int]
      The address of a 'QList<QQmlJS::DiagnosticMessage>', which no cute
      class stands for, as a number: an int, passed on as it is. None is
      passed on as no address.
    """
    #  void QmlIR::Object::sortAliasDependencies(const Document *doc,
    #      QList<QQmlJS::DiagnosticMessage> *errors)
    self.uglySide.call(
        'ritual_ZN5QmlIR6Object21sortAliasDependenciesEPKNS_8DocumentEP5QLi'
        'stIN6QQmlJS17DiagnosticMessageEE',
        self._addressOf(doc), errors,
    )

  @overload(
      WAIT['QQmlJS.MemoryPool'], int, int, WAIT['QV4.CompiledData.Location'],
  )
  @overload(NoneType, int, int, WAIT['QV4.CompiledData.Location'])
  def init(
      self,
      pool: Optional[QQmlJS.MemoryPool],
      typeNameIndex: int,
      idIndex: int,
      location: QV4.CompiledData.Location,
  ) -> None:
    """
    Calls Qt's 'void QmlIR::Object::init(QQmlJS::MemoryPool *pool, int
    typeNameIndex, int idIndex, const QV4::CompiledData::Location
    &location)'.

    Qt's own words: https://doc.qt.io/qt-6/qmlir-object.html#init

    Parameters
    ----------

    pool : Optional[QQmlJS.MemoryPool]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    typeNameIndex : int
      Passed on as it is.

    idIndex : int
      Passed on as it is.

    location : QV4.CompiledData.Location
      Passed on as a value: Qt reads the C++ QV4::CompiledData::Location,
      which stays Python's own.
    """
    #  void QmlIR::Object::init(QQmlJS::MemoryPool *pool, int typeNameIndex,
    #      int idIndex, const QV4::CompiledData::Location &location)
    self.uglySide.call(
        'ritual_ZN5QmlIR6Object4initEPN6QQmlJS10MemoryPoolEiiRKN3QV412Compi'
        'ledData8LocationE',
        self._addressOf(pool), typeNameIndex, idIndex,
        self._valueOf(location),
    )

  @overload(WAIT['QmlIR.Enum'])
  @overload(NoneType)
  def appendEnum(self, enumeration: Optional[QmlIR.Enum]) -> str:
    """
    Calls Qt's 'QString QmlIR::Object::appendEnum(Enum *enumeration)'.

    Qt's own words: https://doc.qt.io/qt-6/qmlir-object.html#appendEnum

    Parameters
    ----------

    enumeration : Optional[QmlIR.Enum]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QmlIR::Object::appendEnum(Enum *enumeration)
    return self.uglySide.call(
        'ritual_ZN5QmlIR6Object10appendEnumEPNS_4EnumE',
        self._addressOf(enumeration),
    )

  @overload(WAIT['QmlIR.Signal'])
  @overload(NoneType)
  def appendSignal(self, signal: Optional[QmlIR.Signal]) -> str:
    """
    Calls Qt's 'QString QmlIR::Object::appendSignal(Signal *signal)'.

    Qt's own words: https://doc.qt.io/qt-6/qmlir-object.html#appendSignal

    Parameters
    ----------

    signal : Optional[QmlIR.Signal]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QmlIR::Object::appendSignal(Signal *signal)
    return self.uglySide.call(
        'ritual_ZN5QmlIR6Object12appendSignalEPNS_6SignalE',
        self._addressOf(signal),
    )

  @overload(
      WAIT['QmlIR.Property'], str, bool, WAIT['QQmlJS.SourceLocation'],
      WAIT['QQmlJS.SourceLocation'],
  )
  @overload(
      WAIT['QmlIR.Property'], str, bool, WAIT['QQmlJS.SourceLocation'],
      NoneType,
  )
  @overload(
      NoneType, str, bool, WAIT['QQmlJS.SourceLocation'],
      WAIT['QQmlJS.SourceLocation'],
  )
  @overload(NoneType, str, bool, WAIT['QQmlJS.SourceLocation'], NoneType)
  def appendProperty(
      self,
      prop: Optional[QmlIR.Property],
      propertyName: str,
      isDefaultProperty: bool,
      defaultToken: QQmlJS.SourceLocation,
      errorLocation: Optional[QQmlJS.SourceLocation],
  ) -> str:
    """
    Calls Qt's 'QString QmlIR::Object::appendProperty(Property *prop, const
    QString &propertyName, bool isDefaultProperty, const
    QQmlJS::SourceLocation &defaultToken, QQmlJS::SourceLocation
    *errorLocation)'.

    Qt's own words: https://doc.qt.io/qt-6/qmlir-object.html#appendProperty

    Parameters
    ----------

    prop : Optional[QmlIR.Property]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    propertyName : str
      Passed on as it is: a QString is made of it for the call.

    isDefaultProperty : bool
      Passed on as it is.

    defaultToken : QQmlJS.SourceLocation
      Passed on as a value: Qt reads the C++ QQmlJS::SourceLocation, which
      stays Python's own.

    errorLocation : Optional[QQmlJS.SourceLocation]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QmlIR::Object::appendProperty(Property *prop, const QString
    #      &propertyName, bool isDefaultProperty, const
    #      QQmlJS::SourceLocation &defaultToken, QQmlJS::SourceLocation
    #      *errorLocation)
    return self.uglySide.call(
        'ritual_ZN5QmlIR6Object14appendPropertyEPNS_8PropertyERK7QStringbRK'
        'N6QQmlJS14SourceLocationEPS7_',
        self._addressOf(prop), propertyName, isDefaultProperty,
        self._valueOf(defaultToken), self._addressOf(errorLocation),
    )

  @overload(
      WAIT['QmlIR.Alias'], str, bool, WAIT['QQmlJS.SourceLocation'],
      WAIT['QQmlJS.SourceLocation'],
  )
  @overload(
      WAIT['QmlIR.Alias'], str, bool, WAIT['QQmlJS.SourceLocation'],
      NoneType,
  )
  @overload(
      NoneType, str, bool, WAIT['QQmlJS.SourceLocation'],
      WAIT['QQmlJS.SourceLocation'],
  )
  @overload(NoneType, str, bool, WAIT['QQmlJS.SourceLocation'], NoneType)
  def appendAlias(
      self,
      prop: Optional[QmlIR.Alias],
      aliasName: str,
      isDefaultProperty: bool,
      defaultToken: QQmlJS.SourceLocation,
      errorLocation: Optional[QQmlJS.SourceLocation],
  ) -> str:
    """
    Calls Qt's 'QString QmlIR::Object::appendAlias(Alias *prop, const QString
    &aliasName, bool isDefaultProperty, const QQmlJS::SourceLocation
    &defaultToken, QQmlJS::SourceLocation *errorLocation)'.

    Qt's own words: https://doc.qt.io/qt-6/qmlir-object.html#appendAlias

    Parameters
    ----------

    prop : Optional[QmlIR.Alias]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    aliasName : str
      Passed on as it is: a QString is made of it for the call.

    isDefaultProperty : bool
      Passed on as it is.

    defaultToken : QQmlJS.SourceLocation
      Passed on as a value: Qt reads the C++ QQmlJS::SourceLocation, which
      stays Python's own.

    errorLocation : Optional[QQmlJS.SourceLocation]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QmlIR::Object::appendAlias(Alias *prop, const QString
    #      &aliasName, bool isDefaultProperty, const QQmlJS::SourceLocation
    #      &defaultToken, QQmlJS::SourceLocation *errorLocation)
    return self.uglySide.call(
        'ritual_ZN5QmlIR6Object11appendAliasEPNS_5AliasERK7QStringbRKN6QQml'
        'JS14SourceLocationEPS7_',
        self._addressOf(prop), aliasName, isDefaultProperty,
        self._valueOf(defaultToken), self._addressOf(errorLocation),
    )

  @overload(WAIT['QmlIR.Function'])
  @overload(NoneType)
  def appendFunction(self, f: Optional[QmlIR.Function]) -> None:
    """
    Calls Qt's 'void QmlIR::Object::appendFunction(QmlIR::Function *f)'.

    Qt's own words: https://doc.qt.io/qt-6/qmlir-object.html#appendFunction

    Parameters
    ----------

    f : Optional[QmlIR.Function]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QmlIR::Object::appendFunction(QmlIR::Function *f)
    self.uglySide.call(
        'ritual_ZN5QmlIR6Object14appendFunctionEPNS_8FunctionE',
        self._addressOf(f),
    )

  @overload(WAIT['QmlIR.InlineComponent'])
  @overload(NoneType)
  def appendInlineComponent(
      self,
      ic: Optional[QmlIR.InlineComponent],
  ) -> None:
    """
    Calls Qt's 'void QmlIR::Object::appendInlineComponent(InlineComponent
    *ic)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qmlir-object.html#appendInlineComponent

    Parameters
    ----------

    ic : Optional[QmlIR.InlineComponent]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QmlIR::Object::appendInlineComponent(InlineComponent *ic)
    self.uglySide.call(
        'ritual_ZN5QmlIR6Object21appendInlineComponentEPNS_15InlineComponen'
        'tE',
        self._addressOf(ic),
    )

  @overload(WAIT['QmlIR.RequiredPropertyExtraData'])
  @overload(NoneType)
  def appendRequiredPropertyExtraData(
      self,
      extraData: Optional[QmlIR.RequiredPropertyExtraData],
  ) -> None:
    """
    Calls Qt's 'void
    QmlIR::Object::appendRequiredPropertyExtraData(RequiredPropertyExtraData
    *extraData)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qmlir-object.html#appendRequiredPropertyExtraData

    Parameters
    ----------

    extraData : Optional[QmlIR.RequiredPropertyExtraData]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QmlIR::Object::appendRequiredPropertyExtraData(
    #      RequiredPropertyExtraData *extraData)
    self.uglySide.call(
        'ritual_ZN5QmlIR6Object31appendRequiredPropertyExtraDataEPNS_25Requ'
        'iredPropertyExtraDataE',
        self._addressOf(extraData),
    )

  @overload(WAIT['QmlIR.Binding'], bool)
  @overload(NoneType, bool)
  def appendBinding(
      self,
      b: Optional[QmlIR.Binding],
      isListBinding: bool,
  ) -> str:
    """
    Calls Qt's 'QString QmlIR::Object::appendBinding(Binding *b, bool
    isListBinding)'.

    Qt's own words: https://doc.qt.io/qt-6/qmlir-object.html#appendBinding

    Parameters
    ----------

    b : Optional[QmlIR.Binding]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    isListBinding : bool
      Passed on as it is.

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QmlIR::Object::appendBinding(Binding *b, bool isListBinding)
    return self.uglySide.call(
        'ritual_ZN5QmlIR6Object13appendBindingEPNS_7BindingEb',
        self._addressOf(b), isListBinding,
    )

  @overload(WAIT['QmlIR.Binding'], WAIT['QmlIR.Binding'])
  @overload(WAIT['QmlIR.Binding'], NoneType)
  @overload(NoneType, WAIT['QmlIR.Binding'])
  @overload(NoneType, NoneType)
  def unlinkBinding(
      self,
      before: Optional[QmlIR.Binding],
      binding: Optional[QmlIR.Binding],
  ) -> Optional[QmlIR.Binding]:
    """
    Calls Qt's 'Binding *QmlIR::Object::unlinkBinding(Binding *before,
    Binding *binding)'.

    Qt's own words: https://doc.qt.io/qt-6/qmlir-object.html#unlinkBinding

    Parameters
    ----------

    before : Optional[QmlIR.Binding]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    binding : Optional[QmlIR.Binding]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    Optional[QmlIR.Binding]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  Binding *QmlIR::Object::unlinkBinding(Binding *before, Binding
    #      *binding)
    address = self.uglySide.call(
        'ritual_ZN5QmlIR6Object13unlinkBindingEPNS_7BindingES2_',
        self._addressOf(before), self._addressOf(binding),
    )
    return QmlIR.Binding._cuteAt(address)

  @staticmethod
  def aliasesBegin(*__, **_) -> Never:
    """
    Qt's 'PoolList<Alias>::Iterator QmlIR::Object::aliasesBegin() const': the
    compiler refuses its ritual as it would be written here: no template
    named 'PoolList'; did you mean 'QmlIR::PoolList'?.
    """
    raise NotImplementedError(
        "'QmlIR.Object.aliasesBegin' has no cute function yet. Qt's "
        "'PoolList<Alias>::Iterator QmlIR::Object::aliasesBegin() const': "
        "the compiler refuses its ritual as it would be written here: no "
        "template named 'PoolList'; did you mean 'QmlIR::PoolList'?.")

  @staticmethod
  def aliasesEnd(*__, **_) -> Never:
    """
    Qt's 'PoolList<Alias>::Iterator QmlIR::Object::aliasesEnd() const': the
    compiler refuses its ritual as it would be written here: no template
    named 'PoolList'; did you mean 'QmlIR::PoolList'?.
    """
    raise NotImplementedError(
        "'QmlIR.Object.aliasesEnd' has no cute function yet. Qt's "
        "'PoolList<Alias>::Iterator QmlIR::Object::aliasesEnd() const': the "
        "compiler refuses its ritual as it would be written here: no "
        "template named 'PoolList'; did you mean 'QmlIR::PoolList'?.")

  @staticmethod
  def bindingsBegin(*__, **_) -> Never:
    """
    Qt's 'PoolList<Binding>::Iterator QmlIR::Object::bindingsBegin() const':
    the compiler refuses its ritual as it would be written here: no template
    named 'PoolList'; did you mean 'QmlIR::PoolList'?.
    """
    raise NotImplementedError(
        "'QmlIR.Object.bindingsBegin' has no cute function yet. Qt's "
        "'PoolList<Binding>::Iterator QmlIR::Object::bindingsBegin() "
        "const': the compiler refuses its ritual as it would be written "
        "here: no template named 'PoolList'; did you mean "
        "'QmlIR::PoolList'?.")

  @staticmethod
  def bindingsEnd(*__, **_) -> Never:
    """
    Qt's 'PoolList<Binding>::Iterator QmlIR::Object::bindingsEnd() const':
    the compiler refuses its ritual as it would be written here: no template
    named 'PoolList'; did you mean 'QmlIR::PoolList'?.
    """
    raise NotImplementedError(
        "'QmlIR.Object.bindingsEnd' has no cute function yet. Qt's "
        "'PoolList<Binding>::Iterator QmlIR::Object::bindingsEnd() const': "
        "the compiler refuses its ritual as it would be written here: no "
        "template named 'PoolList'; did you mean 'QmlIR::PoolList'?.")

  @staticmethod
  def enumsBegin(*__, **_) -> Never:
    """
    Qt's 'PoolList<Enum>::Iterator QmlIR::Object::enumsBegin() const': the
    compiler refuses its ritual as it would be written here: no template
    named 'PoolList'; did you mean 'QmlIR::PoolList'?.
    """
    raise NotImplementedError(
        "'QmlIR.Object.enumsBegin' has no cute function yet. Qt's "
        "'PoolList<Enum>::Iterator QmlIR::Object::enumsBegin() const': the "
        "compiler refuses its ritual as it would be written here: no "
        "template named 'PoolList'; did you mean 'QmlIR::PoolList'?.")

  @staticmethod
  def enumsEnd(*__, **_) -> Never:
    """
    Qt's 'PoolList<Enum>::Iterator QmlIR::Object::enumsEnd() const': the
    compiler refuses its ritual as it would be written here: no template
    named 'PoolList'; did you mean 'QmlIR::PoolList'?.
    """
    raise NotImplementedError(
        "'QmlIR.Object.enumsEnd' has no cute function yet. Qt's "
        "'PoolList<Enum>::Iterator QmlIR::Object::enumsEnd() const': the "
        "compiler refuses its ritual as it would be written here: no "
        "template named 'PoolList'; did you mean 'QmlIR::PoolList'?.")

  @staticmethod
  def functionsBegin(*__, **_) -> Never:
    """
    Qt's 'PoolList<Function>::Iterator QmlIR::Object::functionsBegin()
    const': the compiler refuses its ritual as it would be written here: no
    template named 'PoolList'; did you mean 'QmlIR::PoolList'?.
    """
    raise NotImplementedError(
        "'QmlIR.Object.functionsBegin' has no cute function yet. Qt's "
        "'PoolList<Function>::Iterator QmlIR::Object::functionsBegin() "
        "const': the compiler refuses its ritual as it would be written "
        "here: no template named 'PoolList'; did you mean "
        "'QmlIR::PoolList'?.")

  @staticmethod
  def functionsEnd(*__, **_) -> Never:
    """
    Qt's 'PoolList<Function>::Iterator QmlIR::Object::functionsEnd() const':
    the compiler refuses its ritual as it would be written here: no template
    named 'PoolList'; did you mean 'QmlIR::PoolList'?.
    """
    raise NotImplementedError(
        "'QmlIR.Object.functionsEnd' has no cute function yet. Qt's "
        "'PoolList<Function>::Iterator QmlIR::Object::functionsEnd() "
        "const': the compiler refuses its ritual as it would be written "
        "here: no template named 'PoolList'; did you mean "
        "'QmlIR::PoolList'?.")

  @staticmethod
  def inlineComponentsBegin(*__, **_) -> Never:
    """
    Qt's 'PoolList<InlineComponent>::Iterator
    QmlIR::Object::inlineComponentsBegin() const': the compiler refuses its
    ritual as it would be written here: no template named 'PoolList'; did you
    mean 'QmlIR::PoolList'?.
    """
    raise NotImplementedError(
        "'QmlIR.Object.inlineComponentsBegin' has no cute function yet. "
        "Qt's 'PoolList<InlineComponent>::Iterator "
        "QmlIR::Object::inlineComponentsBegin() const': the compiler "
        "refuses its ritual as it would be written here: no template named "
        "'PoolList'; did you mean 'QmlIR::PoolList'?.")

  @staticmethod
  def inlineComponentsEnd(*__, **_) -> Never:
    """
    Qt's 'PoolList<InlineComponent>::Iterator
    QmlIR::Object::inlineComponentsEnd() const': the compiler refuses its
    ritual as it would be written here: no template named 'PoolList'; did you
    mean 'QmlIR::PoolList'?.
    """
    raise NotImplementedError(
        "'QmlIR.Object.inlineComponentsEnd' has no cute function yet. Qt's "
        "'PoolList<InlineComponent>::Iterator "
        "QmlIR::Object::inlineComponentsEnd() const': the compiler refuses "
        "its ritual as it would be written here: no template named "
        "'PoolList'; did you mean 'QmlIR::PoolList'?.")

  @staticmethod
  def propertiesBegin(*__, **_) -> Never:
    """
    Qt's 'PoolList<Property>::Iterator QmlIR::Object::propertiesBegin()
    const': the compiler refuses its ritual as it would be written here: no
    template named 'PoolList'; did you mean 'QmlIR::PoolList'?.
    """
    raise NotImplementedError(
        "'QmlIR.Object.propertiesBegin' has no cute function yet. Qt's "
        "'PoolList<Property>::Iterator QmlIR::Object::propertiesBegin() "
        "const': the compiler refuses its ritual as it would be written "
        "here: no template named 'PoolList'; did you mean "
        "'QmlIR::PoolList'?.")

  @staticmethod
  def propertiesEnd(*__, **_) -> Never:
    """
    Qt's 'PoolList<Property>::Iterator QmlIR::Object::propertiesEnd() const':
    the compiler refuses its ritual as it would be written here: no template
    named 'PoolList'; did you mean 'QmlIR::PoolList'?.
    """
    raise NotImplementedError(
        "'QmlIR.Object.propertiesEnd' has no cute function yet. Qt's "
        "'PoolList<Property>::Iterator QmlIR::Object::propertiesEnd() "
        "const': the compiler refuses its ritual as it would be written "
        "here: no template named 'PoolList'; did you mean "
        "'QmlIR::PoolList'?.")

  @staticmethod
  def requiredPropertyExtraDataBegin(*__, **_) -> Never:
    """
    Qt's 'PoolList<RequiredPropertyExtraData>::Iterator
    QmlIR::Object::requiredPropertyExtraDataBegin() const': the compiler
    refuses its ritual as it would be written here: no template named
    'PoolList'; did you mean 'QmlIR::PoolList'?.
    """
    raise NotImplementedError(
        "'QmlIR.Object.requiredPropertyExtraDataBegin' has no cute function "
        "yet. Qt's 'PoolList<RequiredPropertyExtraData>::Iterator "
        "QmlIR::Object::requiredPropertyExtraDataBegin() const': the "
        "compiler refuses its ritual as it would be written here: no "
        "template named 'PoolList'; did you mean 'QmlIR::PoolList'?.")

  @staticmethod
  def requiredPropertyExtraDataEnd(*__, **_) -> Never:
    """
    Qt's 'PoolList<RequiredPropertyExtraData>::Iterator
    QmlIR::Object::requiredPropertyExtraDataEnd() const': the compiler
    refuses its ritual as it would be written here: no template named
    'PoolList'; did you mean 'QmlIR::PoolList'?.
    """
    raise NotImplementedError(
        "'QmlIR.Object.requiredPropertyExtraDataEnd' has no cute function "
        "yet. Qt's 'PoolList<RequiredPropertyExtraData>::Iterator "
        "QmlIR::Object::requiredPropertyExtraDataEnd() const': the compiler "
        "refuses its ritual as it would be written here: no template named "
        "'PoolList'; did you mean 'QmlIR::PoolList'?.")

  @staticmethod
  def signalsBegin(*__, **_) -> Never:
    """
    Qt's 'PoolList<Signal>::Iterator QmlIR::Object::signalsBegin() const':
    the compiler refuses its ritual as it would be written here: no template
    named 'PoolList'; did you mean 'QmlIR::PoolList'?.
    """
    raise NotImplementedError(
        "'QmlIR.Object.signalsBegin' has no cute function yet. Qt's "
        "'PoolList<Signal>::Iterator QmlIR::Object::signalsBegin() const': "
        "the compiler refuses its ritual as it would be written here: no "
        "template named 'PoolList'; did you mean 'QmlIR::PoolList'?.")

  @staticmethod
  def signalsEnd(*__, **_) -> Never:
    """
    Qt's 'PoolList<Signal>::Iterator QmlIR::Object::signalsEnd() const': the
    compiler refuses its ritual as it would be written here: no template
    named 'PoolList'; did you mean 'QmlIR::PoolList'?.
    """
    raise NotImplementedError(
        "'QmlIR.Object.signalsEnd' has no cute function yet. Qt's "
        "'PoolList<Signal>::Iterator QmlIR::Object::signalsEnd() const': "
        "the compiler refuses its ritual as it would be written here: no "
        "template named 'PoolList'; did you mean 'QmlIR::PoolList'?.")


#  Qt's 'QList<QmlIR::Object *>': the list of QmlIR::Object, which
#  'QList[Object]' gives. It is made here, so that there is one as soon as
#  there can be a QmlIR::Object.
QList.createSpecialization(
    Object, 'address',
    make='ritual_list_make_QmlIR__Object_ptr',
    add='ritual_list_add_QmlIR__Object_ptr',
    size='ritual_list_size_QmlIR__Object_ptr',
    at='ritual_list_at_QmlIR__Object_ptr',
    drop='ritual_list_drop_QmlIR__Object_ptr',
)
