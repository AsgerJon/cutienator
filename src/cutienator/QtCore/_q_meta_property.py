"""
QMetaProperty binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCore/qmetaobject.h, Qt 6.12.0. Changes made here are lost.
from __future__ import annotations

import ctypes
from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals
from . import QHash, QVariant

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from . import QMetaEnum, QMetaMethod, QMetaObject, QMetaType, QObject
  from . import QUntypedBindable
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QMetaObject = WAIT['QMetaObject']
  QObject = WAIT['QObject']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QMetaProperty(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QMetaProperty: a plain Python object standing in
  front of one C++ QMetaProperty.

  C++ hands a QMetaProperty around as a copy, so every C++ QMetaProperty
  behind a cute one is Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QMetaProperty that has a ritual and that Python can
  call so far, 41 names in all: 'name', 'typeName', 'type', 'userType',
  'typeId', 'metaType', 'propertyIndex', 'relativePropertyIndex',
  'isReadable', 'isWritable', 'isResettable', 'isDesignable', 'isScriptable',
  'isStored', 'isUser', 'isConstant', 'isFinal', 'isVirtual', 'isOverride',
  'isRequired', 'isBindable', 'isFlagType', 'isEnumType', 'enumerator',
  'hasNotifySignal', 'notifySignal', 'notifySignalIndex', 'revision', 'read',
  'write', 'reset', 'bindable', 'readOnGadget', 'writeOnGadget',
  'resetOnGadget', 'hasStdCppSet', 'isAlias', 'isValid',
  'enclosingMetaObject', 'registerPropertyType', 'getMetaPropertyData'. It
  can be made from Python, in 3 ways; see '__init__'. The data members of
  Qt's QMetaProperty that Python can read are attributes, 3 in all: 'mobj',
  'data', 'menum'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'bool QMetaProperty::write(QObject *obj, QVariant &&value) const':
    takes a type Python has no way to hand over yet.
  - Qt's 'bool QMetaProperty::writeOnGadget(void *gadget, QVariant &&value)
    const': takes a type Python has no way to hand over yet.
  - Qt's 'QMetaProperty::~QMetaProperty()': the destructor: Python removes
    its C++ QMetaProperty by it, and has no other use for it.

  What to expect
  --------------

  - The C++ QMetaProperty is created at the first use, not by
    'QMetaProperty(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QMetaProperty back gives a copy the ritual made for
    Python, in a new cute QMetaProperty.
  """

  #  The classes Qt writes inside QMetaProperty, each a class in here as in
  #  C++.

  class Data(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QMetaProperty::Data: a plain Python object standing
    in front of one C++ QMetaProperty::Data.

    C++ hands a QMetaProperty::Data around as a copy, so every C++
    QMetaProperty::Data behind a cute one is Python's own: it is removed, by
    the ritual named in '__delete_ritual__', when the cute object goes.

    What exists
    -----------

    Every function of Qt's QMetaProperty::Data that has a ritual and that
    Python can call so far, 6 names in all: 'name', 'type', 'flags',
    'notifyIndex', 'revision', 'index'. It can be made from Python, in 2
    ways; see '__init__'. The data members of Qt's QMetaProperty::Data that
    Python can read are attributes, 1 in all: 'd'; see the section
    'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QMetaProperty::Data::~Data()': the destructor: Python removes its
      C++ QMetaProperty::Data by it, and has no other use for it.
    - Qt's 'writes the data member const uint * QMetaProperty::Data::d': a
      data member of a type Python has no way to hand over yet.

    What to expect
    --------------

    - The C++ QMetaProperty::Data is created at the first use, not by
      'QMetaProperty::Data(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QMetaProperty::Data back gives a copy the ritual
      made for Python, in a new cute QMetaProperty::Data.
    """

    #  The cute classes this class names and is not built on. Each waits
    #  until it is made; see 'WAIT'. A type checker reads the imports at the
    #  top of the file instead.
    if not TYPE_CHECKING:
      QMetaObject = WAIT['QMetaObject']

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QMetaProperty::Data'

    #  Qt's '~QMetaProperty::Data()'. Naming it makes this a value class:
    #  Python owns every C++ QMetaProperty::Data behind a cute one, and
    #  removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN13QMetaProperty4DataD1Ev'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QMetaProperty::Data, each read and written by
    #  rituals of its own. A member that is a value of a class is read in
    #  place: what reading it gives stands for the member itself, so a change
    #  made through it changes this object, as in C++. One that cannot be
    #  changed has no function writing it, and writing it is refused.
    d = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @d.GET
    def _getD(self) -> Optional[int]:
      """
      Reads Qt's data member 'const uint * QMetaProperty::Data::d'.
      """
      #  reads the data member const uint * QMetaProperty::Data::d
      return self.uglySide.call('ritual_get_13QMetaProperty4Data1d')

    def name(self) -> int:
      """
      Calls Qt's 'uint QMetaProperty::Data::name() const'.

      Qt's own words: https://doc.qt.io/qt-6/qmetaproperty-data.html#name
      """
      #  uint QMetaProperty::Data::name() const
      return self.uglySide.call('ritual_ZNK13QMetaProperty4Data4nameEv')

    def type(self) -> int:
      """
      Calls Qt's 'uint QMetaProperty::Data::type() const'.

      Qt's own words: https://doc.qt.io/qt-6/qmetaproperty-data.html#type
      """
      #  uint QMetaProperty::Data::type() const
      return self.uglySide.call('ritual_ZNK13QMetaProperty4Data4typeEv')

    def flags(self) -> int:
      """
      Calls Qt's 'uint QMetaProperty::Data::flags() const'.

      Qt's own words: https://doc.qt.io/qt-6/qmetaproperty-data.html#flags
      """
      #  uint QMetaProperty::Data::flags() const
      return self.uglySide.call('ritual_ZNK13QMetaProperty4Data5flagsEv')

    def notifyIndex(self) -> int:
      """
      Calls Qt's 'uint QMetaProperty::Data::notifyIndex() const'.

      Qt's own words:
      https://doc.qt.io/qt-6/qmetaproperty-data.html#notifyIndex
      """
      #  uint QMetaProperty::Data::notifyIndex() const
      return self.uglySide.call(
          'ritual_ZNK13QMetaProperty4Data11notifyIndexEv',
      )

    def revision(self) -> int:
      """
      Calls Qt's 'uint QMetaProperty::Data::revision() const'.

      Qt's own words: https://doc.qt.io/qt-6/qmetaproperty-data.html#revision
      """
      #  uint QMetaProperty::Data::revision() const
      return self.uglySide.call('ritual_ZNK13QMetaProperty4Data8revisionEv')

    @overload(QMetaObject)
    @overload(NoneType)
    def index(self, mobj: Optional[QMetaObject]) -> int:
      """
      Calls Qt's 'int QMetaProperty::Data::index(const QMetaObject *mobj)
      const'.

      Qt's own words: https://doc.qt.io/qt-6/qmetaproperty-data.html#index

      Parameters
      ----------

      mobj : Optional[QMetaObject]
        Passed on as the address of its C++ object. None is passed on as no
        object.
      """
      #  int QMetaProperty::Data::index(const QMetaObject *mobj) const
      return self.uglySide.call(
          'ritual_ZNK13QMetaProperty4Data5indexEPK11QMetaObject',
          self._addressOf(mobj, 'QMetaObject'),
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> Data:
      """
      Gives a new QMetaProperty::Data made by Qt's copy constructor: a C++
      QMetaProperty::Data of its own, which Python owns, holding what this
      one holds.
      """
      return QMetaProperty.Data(self)

    def __deepcopy__(self, memo: dict) -> Data:
      """As '__copy__': C++ copies a QMetaProperty::Data whole."""
      return QMetaProperty.Data(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's 'QMetaProperty::Data::Data()', which is
      called at the first use.

      Qt's own words: https://doc.qt.io/qt-6/qmetaproperty-data.html#Data
      """
      #  QMetaProperty::Data::Data()
      self._noteCreation(QMetaProperty.Data, lambda: Rituals.callFrom(
          'QtCore', 'ritual_ZN13QMetaProperty4DataC1Ev',
      ))

    @overload(THIS)
    def __init__(self, other: QMetaProperty.Data) -> None:
      """
      Notes what was given, for Qt's 'QMetaProperty::Data::Data(const
      QMetaProperty::Data &other)', which is called at the first use.

      Qt's own words: https://doc.qt.io/qt-6/qmetaproperty-data.html#Data

      Parameters
      ----------

      other : QMetaProperty.Data
        Passed on as a value: Qt reads the C++ QMetaProperty::Data, which
        stays Python's own.
      """
      #  QMetaProperty::Data::Data(const QMetaProperty::Data &other)
      self._noteCreation(QMetaProperty.Data, lambda: Rituals.callFrom(
          'QtCore', 'ritual_ZN13QMetaProperty4DataC1ERKS0_',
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
  @overload(QMetaObject, int)
  @overload(NoneType, int)
  def getMetaPropertyData(mobj: Optional[QMetaObject], index: int) -> Data:
    """
    Calls Qt's 'Data QMetaProperty::getMetaPropertyData(const QMetaObject
    *mobj, int index)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qmetaproperty.html#getMetaPropertyData

    Parameters
    ----------

    mobj : Optional[QMetaObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    index : int
      Passed on as it is.

    Returns
    -------

    Data
      A new cute QMetaProperty::Data around the copy Qt gave back. Python
      owns it.
    """
    #  Data QMetaProperty::getMetaPropertyData(const QMetaObject *mobj, int
    #      index)
    address = Rituals.callFrom(
        'QtCore',
        'ritual_ZN13QMetaProperty19getMetaPropertyDataEPK11QMetaObjecti',
        CuteMixin._addressOf(mobj, 'QMetaObject'), index,
    )
    return QMetaProperty.Data._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QMetaProperty'

  #  Qt's '~QMetaProperty()'. Naming it makes this a value class: Python owns
  #  every C++ QMetaProperty behind a cute one, and removes it by this
  #  ritual.
  __delete_ritual__ = 'ritual_ZN13QMetaPropertyD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QMetaProperty, each read and written by rituals
  #  of its own. A member that is a value of a class is read in place: what
  #  reading it gives stands for the member itself, so a change made through
  #  it changes this object, as in C++. One that cannot be changed has no
  #  function writing it, and writing it is refused.
  mobj = Field()
  data = Field()
  menum = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @mobj.GET
  def _getMobj(self) -> Optional[QMetaObject]:
    """
    Reads Qt's data member 'const QMetaObject * QMetaProperty::mobj'.
    """
    #  reads the data member const QMetaObject * QMetaProperty::mobj
    address = self.uglySide.call('ritual_get_13QMetaProperty4mobj')
    from . import QMetaObject
    return QMetaObject._cuteAt(address)

  @data.GET
  def _getData(self) -> Data:
    """
    Reads Qt's data member 'QMetaProperty::Data QMetaProperty::data' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QMetaProperty. It keeps this object alive while
    it is held.
    """
    #  reads the data member Data QMetaProperty::data
    address = self.uglySide.call('ritual_get_13QMetaProperty4data')
    return QMetaProperty.Data._cuteInside(address, self)

  @menum.GET
  def _getMenum(self) -> QMetaEnum:
    """
    Reads Qt's data member 'QMetaEnum QMetaProperty::menum' in place: what it
    gives stands for the member itself, and a change made through it changes
    this QMetaProperty. It keeps this object alive while it is held.
    """
    #  reads the data member QMetaEnum QMetaProperty::menum
    address = self.uglySide.call('ritual_get_13QMetaProperty5menum')
    from . import QMetaEnum
    return QMetaEnum._cuteInside(address, self)

  def name(self) -> Optional[str]:
    """
    Calls Qt's 'const char *QMetaProperty::name() const'.

    Qt's own words: https://doc.qt.io/qt-6/qmetaproperty.html#name

    Returns
    -------

    Optional[str]
      The text Qt gave back. None when Qt gave back no text.
    """
    #  const char *QMetaProperty::name() const
    chars = self.uglySide.call('ritual_ZNK13QMetaProperty4nameEv')
    return None if not chars else ctypes.string_at(chars).decode()

  def typeName(self) -> Optional[str]:
    """
    Calls Qt's 'const char *QMetaProperty::typeName() const'.

    Qt's own words: https://doc.qt.io/qt-6/qmetaproperty.html#typeName

    Returns
    -------

    Optional[str]
      The text Qt gave back. None when Qt gave back no text.
    """
    #  const char *QMetaProperty::typeName() const
    chars = self.uglySide.call('ritual_ZNK13QMetaProperty8typeNameEv')
    return None if not chars else ctypes.string_at(chars).decode()

  def type(self) -> QVariant.Type:
    """
    Calls Qt's 'QVariant::Type QMetaProperty::type() const'.

    Qt's own words: https://doc.qt.io/qt-6/qmetaproperty.html#type

    Returns
    -------

    QVariant.Type
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that 'QVariant.Type(number)'
      gives.
    """
    #  QVariant::Type QMetaProperty::type() const
    return QVariant.Type(self.uglySide.call(
        'ritual_ZNK13QMetaProperty4typeEv',
    ))

  def userType(self) -> int:
    """
    Calls Qt's 'int QMetaProperty::userType() const'.

    Qt's own words: https://doc.qt.io/qt-6/qmetaproperty.html#userType
    """
    #  int QMetaProperty::userType() const
    return self.uglySide.call('ritual_ZNK13QMetaProperty8userTypeEv')

  def typeId(self) -> int:
    """
    Calls Qt's 'int QMetaProperty::typeId() const'.

    Qt's own words: https://doc.qt.io/qt-6/qmetaproperty.html#typeId
    """
    #  int QMetaProperty::typeId() const
    return self.uglySide.call('ritual_ZNK13QMetaProperty6typeIdEv')

  def metaType(self) -> QMetaType:
    """
    Calls Qt's 'QMetaType QMetaProperty::metaType() const'.

    Qt's own words: https://doc.qt.io/qt-6/qmetaproperty.html#metaType

    Returns
    -------

    QMetaType
      A new cute QMetaType around the copy Qt gave back. Python owns it.
    """
    #  QMetaType QMetaProperty::metaType() const
    address = self.uglySide.call('ritual_ZNK13QMetaProperty8metaTypeEv')
    from . import QMetaType
    return QMetaType._cuteOwning(address)

  def propertyIndex(self) -> int:
    """
    Calls Qt's 'int QMetaProperty::propertyIndex() const'.

    Qt's own words: https://doc.qt.io/qt-6/qmetaproperty.html#propertyIndex
    """
    #  int QMetaProperty::propertyIndex() const
    return self.uglySide.call('ritual_ZNK13QMetaProperty13propertyIndexEv')

  def relativePropertyIndex(self) -> int:
    """
    Calls Qt's 'int QMetaProperty::relativePropertyIndex() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qmetaproperty.html#relativePropertyIndex
    """
    #  int QMetaProperty::relativePropertyIndex() const
    return self.uglySide.call(
        'ritual_ZNK13QMetaProperty21relativePropertyIndexEv',
    )

  def isReadable(self) -> bool:
    """
    Calls Qt's 'bool QMetaProperty::isReadable() const'.

    Qt's own words: https://doc.qt.io/qt-6/qmetaproperty.html#isReadable
    """
    #  bool QMetaProperty::isReadable() const
    return self.uglySide.call('ritual_ZNK13QMetaProperty10isReadableEv')

  def isWritable(self) -> bool:
    """
    Calls Qt's 'bool QMetaProperty::isWritable() const'.

    Qt's own words: https://doc.qt.io/qt-6/qmetaproperty.html#isWritable
    """
    #  bool QMetaProperty::isWritable() const
    return self.uglySide.call('ritual_ZNK13QMetaProperty10isWritableEv')

  def isResettable(self) -> bool:
    """
    Calls Qt's 'bool QMetaProperty::isResettable() const'.

    Qt's own words: https://doc.qt.io/qt-6/qmetaproperty.html#isResettable
    """
    #  bool QMetaProperty::isResettable() const
    return self.uglySide.call('ritual_ZNK13QMetaProperty12isResettableEv')

  def isDesignable(self) -> bool:
    """
    Calls Qt's 'bool QMetaProperty::isDesignable() const'.

    Qt's own words: https://doc.qt.io/qt-6/qmetaproperty.html#isDesignable
    """
    #  bool QMetaProperty::isDesignable() const
    return self.uglySide.call('ritual_ZNK13QMetaProperty12isDesignableEv')

  def isScriptable(self) -> bool:
    """
    Calls Qt's 'bool QMetaProperty::isScriptable() const'.

    Qt's own words: https://doc.qt.io/qt-6/qmetaproperty.html#isScriptable
    """
    #  bool QMetaProperty::isScriptable() const
    return self.uglySide.call('ritual_ZNK13QMetaProperty12isScriptableEv')

  def isStored(self) -> bool:
    """
    Calls Qt's 'bool QMetaProperty::isStored() const'.

    Qt's own words: https://doc.qt.io/qt-6/qmetaproperty.html#isStored
    """
    #  bool QMetaProperty::isStored() const
    return self.uglySide.call('ritual_ZNK13QMetaProperty8isStoredEv')

  def isUser(self) -> bool:
    """
    Calls Qt's 'bool QMetaProperty::isUser() const'.

    Qt's own words: https://doc.qt.io/qt-6/qmetaproperty.html#isUser
    """
    #  bool QMetaProperty::isUser() const
    return self.uglySide.call('ritual_ZNK13QMetaProperty6isUserEv')

  def isConstant(self) -> bool:
    """
    Calls Qt's 'bool QMetaProperty::isConstant() const'.

    Qt's own words: https://doc.qt.io/qt-6/qmetaproperty.html#isConstant
    """
    #  bool QMetaProperty::isConstant() const
    return self.uglySide.call('ritual_ZNK13QMetaProperty10isConstantEv')

  def isFinal(self) -> bool:
    """
    Calls Qt's 'bool QMetaProperty::isFinal() const'.

    Qt's own words: https://doc.qt.io/qt-6/qmetaproperty.html#isFinal
    """
    #  bool QMetaProperty::isFinal() const
    return self.uglySide.call('ritual_ZNK13QMetaProperty7isFinalEv')

  def isVirtual(self) -> bool:
    """
    Calls Qt's 'bool QMetaProperty::isVirtual() const'.

    Qt's own words: https://doc.qt.io/qt-6/qmetaproperty.html#isVirtual
    """
    #  bool QMetaProperty::isVirtual() const
    return self.uglySide.call('ritual_ZNK13QMetaProperty9isVirtualEv')

  def isOverride(self) -> bool:
    """
    Calls Qt's 'bool QMetaProperty::isOverride() const'.

    Qt's own words: https://doc.qt.io/qt-6/qmetaproperty.html#isOverride
    """
    #  bool QMetaProperty::isOverride() const
    return self.uglySide.call('ritual_ZNK13QMetaProperty10isOverrideEv')

  def isRequired(self) -> bool:
    """
    Calls Qt's 'bool QMetaProperty::isRequired() const'.

    Qt's own words: https://doc.qt.io/qt-6/qmetaproperty.html#isRequired
    """
    #  bool QMetaProperty::isRequired() const
    return self.uglySide.call('ritual_ZNK13QMetaProperty10isRequiredEv')

  def isBindable(self) -> bool:
    """
    Calls Qt's 'bool QMetaProperty::isBindable() const'.

    Qt's own words: https://doc.qt.io/qt-6/qmetaproperty.html#isBindable
    """
    #  bool QMetaProperty::isBindable() const
    return self.uglySide.call('ritual_ZNK13QMetaProperty10isBindableEv')

  def isFlagType(self) -> bool:
    """
    Calls Qt's 'bool QMetaProperty::isFlagType() const'.

    Qt's own words: https://doc.qt.io/qt-6/qmetaproperty.html#isFlagType
    """
    #  bool QMetaProperty::isFlagType() const
    return self.uglySide.call('ritual_ZNK13QMetaProperty10isFlagTypeEv')

  def isEnumType(self) -> bool:
    """
    Calls Qt's 'bool QMetaProperty::isEnumType() const'.

    Qt's own words: https://doc.qt.io/qt-6/qmetaproperty.html#isEnumType
    """
    #  bool QMetaProperty::isEnumType() const
    return self.uglySide.call('ritual_ZNK13QMetaProperty10isEnumTypeEv')

  def enumerator(self) -> QMetaEnum:
    """
    Calls Qt's 'QMetaEnum QMetaProperty::enumerator() const'.

    Qt's own words: https://doc.qt.io/qt-6/qmetaproperty.html#enumerator

    Returns
    -------

    QMetaEnum
      A new cute QMetaEnum around the copy Qt gave back. Python owns it.
    """
    #  QMetaEnum QMetaProperty::enumerator() const
    address = self.uglySide.call('ritual_ZNK13QMetaProperty10enumeratorEv')
    from . import QMetaEnum
    return QMetaEnum._cuteOwning(address)

  def hasNotifySignal(self) -> bool:
    """
    Calls Qt's 'bool QMetaProperty::hasNotifySignal() const'.

    Qt's own words: https://doc.qt.io/qt-6/qmetaproperty.html#hasNotifySignal
    """
    #  bool QMetaProperty::hasNotifySignal() const
    return self.uglySide.call('ritual_ZNK13QMetaProperty15hasNotifySignalEv')

  def notifySignal(self) -> QMetaMethod:
    """
    Calls Qt's 'QMetaMethod QMetaProperty::notifySignal() const'.

    Qt's own words: https://doc.qt.io/qt-6/qmetaproperty.html#notifySignal

    Returns
    -------

    QMetaMethod
      A new cute QMetaMethod around the copy Qt gave back. Python owns it.
    """
    #  QMetaMethod QMetaProperty::notifySignal() const
    address = self.uglySide.call('ritual_ZNK13QMetaProperty12notifySignalEv')
    from . import QMetaMethod
    return QMetaMethod._cuteOwning(address)

  def notifySignalIndex(self) -> int:
    """
    Calls Qt's 'int QMetaProperty::notifySignalIndex() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qmetaproperty.html#notifySignalIndex
    """
    #  int QMetaProperty::notifySignalIndex() const
    return self.uglySide.call(
        'ritual_ZNK13QMetaProperty17notifySignalIndexEv',
    )

  def revision(self) -> int:
    """
    Calls Qt's 'int QMetaProperty::revision() const'.

    Qt's own words: https://doc.qt.io/qt-6/qmetaproperty.html#revision
    """
    #  int QMetaProperty::revision() const
    return self.uglySide.call('ritual_ZNK13QMetaProperty8revisionEv')

  @overload(QObject)
  @overload(NoneType)
  def read(self, obj: Optional[QObject]) -> QVariant:
    """
    Calls Qt's 'QVariant QMetaProperty::read(const QObject *obj) const'.

    Qt's own words: https://doc.qt.io/qt-6/qmetaproperty.html#read

    Parameters
    ----------

    obj : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    QVariant
      A new cute QVariant around the copy Qt gave back. Python owns it.
    """
    #  QVariant QMetaProperty::read(const QObject *obj) const
    address = self.uglySide.call(
        'ritual_ZNK13QMetaProperty4readEPK7QObject',
        self._addressOf(obj, 'QObject'),
    )
    return QVariant._cuteOwning(address)

  @overload(QObject, QVariant)
  @overload(NoneType, QVariant)
  def write(self, obj: Optional[QObject], value: QVariant) -> bool:
    """
    Calls Qt's 'bool QMetaProperty::write(QObject *obj, const QVariant
    &value) const'.

    Qt's own words: https://doc.qt.io/qt-6/qmetaproperty.html#write

    Parameters
    ----------

    obj : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    value : QVariant
      Passed on as a value: Qt reads the C++ QVariant, which stays Python's
      own.
    """
    #  bool QMetaProperty::write(QObject *obj, const QVariant &value) const
    return self.uglySide.call(
        'ritual_ZNK13QMetaProperty5writeEP7QObjectRK8QVariant',
        self._addressOf(obj, 'QObject'), self._valueOf(value),
    )

  @overload(QObject)
  @overload(NoneType)
  def reset(self, obj: Optional[QObject]) -> bool:
    """
    Calls Qt's 'bool QMetaProperty::reset(QObject *obj) const'.

    Qt's own words: https://doc.qt.io/qt-6/qmetaproperty.html#reset

    Parameters
    ----------

    obj : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  bool QMetaProperty::reset(QObject *obj) const
    return self.uglySide.call(
        'ritual_ZNK13QMetaProperty5resetEP7QObject',
        self._addressOf(obj, 'QObject'),
    )

  @overload(QObject)
  @overload(NoneType)
  def bindable(self, object: Optional[QObject]) -> QUntypedBindable:
    """
    Calls Qt's 'QUntypedBindable QMetaProperty::bindable(QObject *object)
    const'.

    Qt's own words: https://doc.qt.io/qt-6/qmetaproperty.html#bindable

    Parameters
    ----------

    object : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    QUntypedBindable
      A new cute QUntypedBindable around the copy Qt gave back. Python owns
      it.
    """
    #  QUntypedBindable QMetaProperty::bindable(QObject *object) const
    address = self.uglySide.call(
        'ritual_ZNK13QMetaProperty8bindableEP7QObject',
        self._addressOf(object, 'QObject'),
    )
    from . import QUntypedBindable
    return QUntypedBindable._cuteOwning(address)

  @overload(object)
  def readOnGadget(self, gadget: object) -> QVariant:
    """
    Calls Qt's 'QVariant QMetaProperty::readOnGadget(const void *gadget)
    const'.

    Qt's own words: https://doc.qt.io/qt-6/qmetaproperty.html#readOnGadget

    Parameters
    ----------

    gadget : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. An int is taken as an address
      and passed on as it is, and None as no address.

    Returns
    -------

    QVariant
      A new cute QVariant around the copy Qt gave back. Python owns it.
    """
    #  QVariant QMetaProperty::readOnGadget(const void *gadget) const
    gadget = self._memoryOf(gadget, None, False)
    address = self.uglySide.call(
        'ritual_ZNK13QMetaProperty12readOnGadgetEPKv', gadget[0],
    )
    return QVariant._cuteOwning(address)

  @overload(object, QVariant)
  def writeOnGadget(self, gadget: object, value: QVariant) -> bool:
    """
    Calls Qt's 'bool QMetaProperty::writeOnGadget(void *gadget, const
    QVariant &value) const'.

    Qt's own words: https://doc.qt.io/qt-6/qmetaproperty.html#writeOnGadget

    Parameters
    ----------

    gadget : object
      Memory Qt writes: a writable object with the buffer protocol, as a
      bytearray, a writable memoryview or an array.array, as large as Qt
      needs: Python cannot know how much Qt writes there. Qt is handed where
      it begins. An int is taken as an address and passed on as it is, and
      None as no address.

    value : QVariant
      Passed on as a value: Qt reads the C++ QVariant, which stays Python's
      own.
    """
    #  bool QMetaProperty::writeOnGadget(void *gadget, const QVariant &value)
    #      const
    gadget = self._memoryOf(gadget, None, True)
    return self.uglySide.call(
        'ritual_ZNK13QMetaProperty13writeOnGadgetEPvRK8QVariant',
        gadget[0], self._valueOf(value),
    )

  @overload(object)
  def resetOnGadget(self, gadget: object) -> bool:
    """
    Calls Qt's 'bool QMetaProperty::resetOnGadget(void *gadget) const'.

    Qt's own words: https://doc.qt.io/qt-6/qmetaproperty.html#resetOnGadget

    Parameters
    ----------

    gadget : object
      Memory Qt writes: a writable object with the buffer protocol, as a
      bytearray, a writable memoryview or an array.array, as large as Qt
      needs: Python cannot know how much Qt writes there. Qt is handed where
      it begins. An int is taken as an address and passed on as it is, and
      None as no address.
    """
    #  bool QMetaProperty::resetOnGadget(void *gadget) const
    gadget = self._memoryOf(gadget, None, True)
    return self.uglySide.call(
        'ritual_ZNK13QMetaProperty13resetOnGadgetEPv', gadget[0],
    )

  def hasStdCppSet(self) -> bool:
    """
    Calls Qt's 'bool QMetaProperty::hasStdCppSet() const'.

    Qt's own words: https://doc.qt.io/qt-6/qmetaproperty.html#hasStdCppSet
    """
    #  bool QMetaProperty::hasStdCppSet() const
    return self.uglySide.call('ritual_ZNK13QMetaProperty12hasStdCppSetEv')

  def isAlias(self) -> bool:
    """
    Calls Qt's 'bool QMetaProperty::isAlias() const'.

    Qt's own words: https://doc.qt.io/qt-6/qmetaproperty.html#isAlias
    """
    #  bool QMetaProperty::isAlias() const
    return self.uglySide.call('ritual_ZNK13QMetaProperty7isAliasEv')

  def isValid(self) -> bool:
    """
    Calls Qt's 'bool QMetaProperty::isValid() const'.

    Qt's own words: https://doc.qt.io/qt-6/qmetaproperty.html#isValid
    """
    #  bool QMetaProperty::isValid() const
    return self.uglySide.call('ritual_ZNK13QMetaProperty7isValidEv')

  def enclosingMetaObject(self) -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject *QMetaProperty::enclosingMetaObject()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qmetaproperty.html#enclosingMetaObject

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *QMetaProperty::enclosingMetaObject() const
    address = self.uglySide.call(
        'ritual_ZNK13QMetaProperty19enclosingMetaObjectEv',
    )
    from . import QMetaObject
    return QMetaObject._cuteAt(address)

  def registerPropertyType(self) -> int:
    """
    Calls Qt's 'int QMetaProperty::registerPropertyType() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qmetaproperty.html#registerPropertyType
    """
    #  int QMetaProperty::registerPropertyType() const
    return self.uglySide.call(
        'ritual_ZNK13QMetaProperty20registerPropertyTypeEv',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @mobj.SET
  def _setMobj(self, value: QMetaObject) -> None:
    """
    Writes Qt's data member 'const QMetaObject * QMetaProperty::mobj'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from . import QMetaObject
    if not isinstance(value, (QMetaObject, NoneType)):
      raise TypeException('mobj', value, QMetaObject, NoneType)
    #  writes the data member const QMetaObject * QMetaProperty::mobj
    self.uglySide.call(
        'ritual_set_13QMetaProperty4mobj',
        self._addressOf(value, 'QMetaObject'),
    )

  @data.SET
  def _setData(self, value: Data) -> None:
    """
    Writes Qt's data member 'QMetaProperty::Data QMetaProperty::data'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, QMetaProperty.Data):
      raise TypeException('data', value, QMetaProperty.Data)
    #  writes the data member Data QMetaProperty::data
    self.uglySide.call(
        'ritual_set_13QMetaProperty4data', self._valueOf(value),
    )

  @menum.SET
  def _setMenum(self, value: QMetaEnum) -> None:
    """
    Writes Qt's data member 'QMetaEnum QMetaProperty::menum'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    from . import QMetaEnum
    if not isinstance(value, QMetaEnum):
      raise TypeException('menum', value, QMetaEnum)
    #  writes the data member QMetaEnum QMetaProperty::menum
    self.uglySide.call(
        'ritual_set_13QMetaProperty5menum', self._valueOf(value),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QMetaProperty:
    """
    Gives a new QMetaProperty made by Qt's copy constructor: a C++
    QMetaProperty of its own, which Python owns, holding what this one holds.
    """
    return QMetaProperty(self)

  def __deepcopy__(self, memo: dict) -> QMetaProperty:
    """As '__copy__': C++ copies a QMetaProperty whole."""
    return QMetaProperty(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'QMetaProperty::QMetaProperty()', which is
    called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qmetaproperty.html#QMetaProperty
    """
    #  QMetaProperty::QMetaProperty()
    self._noteCreation(QMetaProperty, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN13QMetaPropertyC1Ev',
    ))

  @overload(QMetaObject, int)
  @overload(NoneType, int)
  def __init__(self, mobj: Optional[QMetaObject], index: int) -> None:
    """
    Notes what was given, for Qt's 'QMetaProperty::QMetaProperty(const
    QMetaObject *mobj, int index)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qmetaproperty.html#QMetaProperty

    Parameters
    ----------

    mobj : Optional[QMetaObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    index : int
      Passed on as it is.
    """
    #  QMetaProperty::QMetaProperty(const QMetaObject *mobj, int index)
    self._noteCreation(QMetaProperty, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN13QMetaPropertyC1EPK11QMetaObjecti',
        self._addressOf(mobj, 'QMetaObject'), index,
    ))

  @overload(THIS)
  def __init__(self, other: QMetaProperty) -> None:
    """
    Notes what was given, for Qt's 'QMetaProperty::QMetaProperty(const
    QMetaProperty &other)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qmetaproperty.html#QMetaProperty

    Parameters
    ----------

    other : QMetaProperty
      Passed on as a value: Qt reads the C++ QMetaProperty, which stays
      Python's own.
    """
    #  QMetaProperty::QMetaProperty(const QMetaProperty &other)
    self._noteCreation(QMetaProperty, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN13QMetaPropertyC1ERKS_', self._valueOf(other),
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


#  Qt's 'QHash<int, QMetaProperty>', which 'QHash[int, QMetaProperty]' gives.
#  It is completed here, in the file of the class whose rituals it has.
QHash.createSpecialization(
    int, QMetaProperty, 'value',
    make='ritual_map_make_QHash_int_QMetaProperty',
    put='ritual_map_put_QHash_int_QMetaProperty',
    size='ritual_map_size_QHash_int_QMetaProperty',
    key='ritual_map_key_QHash_int_QMetaProperty',
    value='ritual_map_value_QHash_int_QMetaProperty',
    has='ritual_map_has_QHash_int_QMetaProperty',
    get='ritual_map_get_QHash_int_QMetaProperty',
    drop='ritual_map_drop_QHash_int_QMetaProperty',
)
