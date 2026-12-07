"""
QQmlValueType binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQml/6.12.0/QtQml/private/qqmlvaluetype_p.h, Qt 6.12.0. Changes made here
#  are lost.
#
#  Qt means QQmlValueType to be private: it declares the class in a header it
#  calls private. cutienator does not care. Qt hands objects of the class out
#  all the same, and a class we are handed is a class we have.
from __future__ import annotations

import ctypes
from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import WAIT
from ..occult import Rituals
from ..QtCore import QDynamicMetaObjectData, QHash, QMetaObject

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QMetaType, QObject
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QMetaType = WAIT['QMetaType']
  QObject = WAIT['QObject']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QQmlValueType(QDynamicMetaObjectData):
  """
  The cute side of Qt's QQmlValueType: a plain Python object standing in
  front of one C++ QQmlValueType.

  It is built on the cute 'QDynamicMetaObjectData', as Qt's QQmlValueType is
  built on Qt's QDynamicMetaObjectData, and has everything that class has.

  C++ hands a QQmlValueType around as a copy, so every C++ QQmlValueType
  behind a cute one is Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QQmlValueType that has a ritual and that Python can
  call so far, 9 names in all: 'create', 'destroy', 'construct', 'destruct',
  'metaType', 'staticMetaObject', 'toDynamicMetaObject', 'objectDestroyed',
  'metaCall'. It can be made from Python, in 3 ways; see '__init__'. The data
  members of Qt's QQmlValueType that Python can read are attributes, 3 in
  all: 'm_metaType', 'm_staticMetaObject', 'm_dynamicMetaObject'; see the
  section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QQmlValueType::~QQmlValueType()': the destructor: Python removes
    its C++ QQmlValueType by it, and has no other use for it.

  What to expect
  --------------

  - The C++ QQmlValueType is created at the first use, not by
    'QQmlValueType(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QQmlValueType back gives a copy the ritual made for
    Python, in a new cute QQmlValueType.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQmlValueType'

  #  A C++ QQmlValueType Python makes is of a Cute++ class, in which Python
  #  can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QQmlValueType'

  #  Qt's '~QQmlValueType()'. Naming it makes this a value class: Python owns
  #  every C++ QQmlValueType behind a cute one, and removes it by this
  #  ritual.
  __delete_ritual__ = 'ritual_ZN13QQmlValueTypeD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQmlValueType, each read and written by rituals
  #  of its own. A member that is a value of a class is read in place: what
  #  reading it gives stands for the member itself, so a change made through
  #  it changes this object, as in C++. One that cannot be changed has no
  #  function writing it, and writing it is refused.
  m_metaType = Field()
  m_staticMetaObject = Field()
  m_dynamicMetaObject = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_metaType.GET
  def _getM_metaType(self) -> QMetaType:
    """
    Reads Qt's data member 'QMetaType QQmlValueType::m_metaType' in place:
    what it gives stands for the member itself, and a change made through it
    changes this QQmlValueType. It keeps this object alive while it is held.
    """
    #  reads the data member QMetaType QQmlValueType::m_metaType
    address = self.uglySide.call('ritual_get_13QQmlValueType10m_metaType')
    from ..QtCore import QMetaType
    return QMetaType._cuteInside(address, self)

  @m_staticMetaObject.GET
  def _getM_staticMetaObject(self) -> Optional[QMetaObject]:
    """
    Reads Qt's data member 'const QMetaObject *
    QQmlValueType::m_staticMetaObject'.
    """
    #  reads the data member const QMetaObject *
    #      QQmlValueType::m_staticMetaObject
    address = self.uglySide.call(
        'ritual_get_13QQmlValueType18m_staticMetaObject',
    )
    return QMetaObject._cuteAt(address)

  @m_dynamicMetaObject.GET
  def _getM_dynamicMetaObject(self) -> Optional[QMetaObject]:
    """
    Reads Qt's data member 'QMetaObject *
    QQmlValueType::m_dynamicMetaObject'.
    """
    #  reads the data member QMetaObject * QQmlValueType::m_dynamicMetaObject
    address = self.uglySide.call(
        'ritual_get_13QQmlValueType19m_dynamicMetaObject',
    )
    return QMetaObject._cuteAt(address)

  def create(self) -> Optional[int]:
    """
    Calls Qt's 'void *QQmlValueType::create() const'.

    Qt's own words: https://doc.qt.io/qt-6/qqmlvaluetype.html#create

    Returns
    -------

    Optional[int]
      The address Qt gave back, a 'void *', as a number; None when Qt gave
      back no address.
    """
    #  void *QQmlValueType::create() const
    return self.uglySide.call('ritual_ZNK13QQmlValueType6createEv')

  def metaType(self) -> QMetaType:
    """
    Calls Qt's 'QMetaType QQmlValueType::metaType() const'.

    Qt's own words: https://doc.qt.io/qt-6/qqmlvaluetype.html#metaType

    Returns
    -------

    QMetaType
      A new cute QMetaType around the copy Qt gave back. Python owns it.
    """
    #  QMetaType QQmlValueType::metaType() const
    address = self.uglySide.call('ritual_ZNK13QQmlValueType8metaTypeEv')
    from ..QtCore import QMetaType
    return QMetaType._cuteOwning(address)

  def staticMetaObject(self) -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject *QQmlValueType::staticMetaObject() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlvaluetype.html#staticMetaObject

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *QQmlValueType::staticMetaObject() const
    address = self.uglySide.call(
        'ritual_ZNK13QQmlValueType16staticMetaObjectEv',
    )
    return QMetaObject._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_metaType.SET
  def _setM_metaType(self, value: QMetaType) -> None:
    """
    Writes Qt's data member 'QMetaType QQmlValueType::m_metaType'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QMetaType
    if not isinstance(value, QMetaType):
      raise TypeException('m_metaType', value, QMetaType)
    #  writes the data member QMetaType QQmlValueType::m_metaType
    self.uglySide.call(
        'ritual_set_13QQmlValueType10m_metaType', self._valueOf(value),
    )

  @m_staticMetaObject.SET
  def _setM_staticMetaObject(self, value: QMetaObject) -> None:
    """
    Writes Qt's data member 'const QMetaObject *
    QQmlValueType::m_staticMetaObject'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, (QMetaObject, NoneType)):
      raise TypeException('m_staticMetaObject', value, QMetaObject, NoneType)
    #  writes the data member const QMetaObject *
    #      QQmlValueType::m_staticMetaObject
    self.uglySide.call(
        'ritual_set_13QQmlValueType18m_staticMetaObject',
        self._addressOf(value, 'QMetaObject'),
    )

  @m_dynamicMetaObject.SET
  def _setM_dynamicMetaObject(self, value: QMetaObject) -> None:
    """
    Writes Qt's data member 'QMetaObject *
    QQmlValueType::m_dynamicMetaObject'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    if not isinstance(value, (QMetaObject, NoneType)):
      raise TypeException(
          'm_dynamicMetaObject', value, QMetaObject, NoneType)
    #  writes the data member QMetaObject *
    #      QQmlValueType::m_dynamicMetaObject
    self.uglySide.call(
        'ritual_set_13QQmlValueType19m_dynamicMetaObject',
        self._addressOf(value, 'QMetaObject'),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QQmlValueType:
    """
    Gives a new QQmlValueType made by Qt's copy constructor: a C++
    QQmlValueType of its own, which Python owns, holding what this one holds.
    """
    return QQmlValueType(self)

  def __deepcopy__(self, memo: dict) -> QQmlValueType:
    """As '__copy__': C++ copies a QQmlValueType whole."""
    return QQmlValueType(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'QQmlValueType::QQmlValueType()', which is
    called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qqmlvaluetype.html#QQmlValueType
    """
    #  QQmlValueType::QQmlValueType()
    self._noteCreation(QQmlValueType, lambda: Rituals.callFrom(
        'QtQml', 'ritual_ZN13QQmlValueTypeC1Ev',
    ))

  @overload(QMetaType, QMetaObject)
  @overload(QMetaType, NoneType)
  def __init__(
      self,
      type: QMetaType,
      staticMetaObject: Optional[QMetaObject],
  ) -> None:
    """
    Notes what was given, for Qt's 'QQmlValueType::QQmlValueType(QMetaType
    type, const QMetaObject *staticMetaObject)', which is called at the first
    use.

    Qt's own words: https://doc.qt.io/qt-6/qqmlvaluetype.html#QQmlValueType

    Parameters
    ----------

    type : QMetaType
      Passed on as a value: Qt reads the C++ QMetaType, which stays Python's
      own.

    staticMetaObject : Optional[QMetaObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  QQmlValueType::QQmlValueType(QMetaType type, const QMetaObject
    #      *staticMetaObject)
    self._noteCreation(QQmlValueType, lambda: Rituals.callFrom(
        'QtQml', 'ritual_ZN13QQmlValueTypeC1E9QMetaTypePK11QMetaObject',
        self._valueOf(type), self._addressOf(staticMetaObject,
        'QMetaObject'),
    ))

  @overload(THIS)
  def __init__(self, other: QQmlValueType) -> None:
    """
    Notes what was given, for Qt's 'QQmlValueType::QQmlValueType(const
    QQmlValueType &other)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qqmlvaluetype.html#QQmlValueType

    Parameters
    ----------

    other : QQmlValueType
      Passed on as a value: Qt reads the C++ QQmlValueType, which stays
      Python's own.
    """
    #  QQmlValueType::QQmlValueType(const QQmlValueType &other)
    self._noteCreation(QQmlValueType, lambda: Rituals.callFrom(
        'QtQml', 'ritual_ZN13QQmlValueTypeC1ERKS_', self._valueOf(other),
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

  @overload(object)
  def destroy(self, gadgetPtr: object) -> None:
    """
    Calls Qt's 'void QQmlValueType::destroy(void *gadgetPtr) const'.

    Qt's own words: https://doc.qt.io/qt-6/qqmlvaluetype.html#destroy

    Parameters
    ----------

    gadgetPtr : object
      Memory Qt writes: a writable object with the buffer protocol, as a
      bytearray, a writable memoryview or an array.array, as large as Qt
      needs: Python cannot know how much Qt writes there. Qt is handed where
      it begins. An int is taken as an address and passed on as it is, and
      None as no address.
    """
    #  void QQmlValueType::destroy(void *gadgetPtr) const
    gadgetPtr = self._memoryOf(gadgetPtr, None, True)
    self.uglySide.call('ritual_ZNK13QQmlValueType7destroyEPv', gadgetPtr[0])

  @overload(object, object)
  def construct(self, gadgetPtr: object, copy: object) -> None:
    """
    Calls Qt's 'void QQmlValueType::construct(void *gadgetPtr, const void
    *copy) const'.

    Qt's own words: https://doc.qt.io/qt-6/qqmlvaluetype.html#construct

    Parameters
    ----------

    gadgetPtr : object
      Memory Qt writes: a writable object with the buffer protocol, as a
      bytearray, a writable memoryview or an array.array, as large as Qt
      needs: Python cannot know how much Qt writes there. Qt is handed where
      it begins. An int is taken as an address and passed on as it is, and
      None as no address.

    copy : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. An int is taken as an address
      and passed on as it is, and None as no address.
    """
    #  void QQmlValueType::construct(void *gadgetPtr, const void *copy) const
    gadgetPtr = self._memoryOf(gadgetPtr, None, True)
    copy = self._memoryOf(copy, None, False)
    self.uglySide.call(
        'ritual_ZNK13QQmlValueType9constructEPvPKv', gadgetPtr[0], copy[0],
    )

  @overload(object)
  def destruct(self, gadgetPtr: object) -> None:
    """
    Calls Qt's 'void QQmlValueType::destruct(void *gadgetPtr) const'.

    Qt's own words: https://doc.qt.io/qt-6/qqmlvaluetype.html#destruct

    Parameters
    ----------

    gadgetPtr : object
      Memory Qt writes: a writable object with the buffer protocol, as a
      bytearray, a writable memoryview or an array.array, as large as Qt
      needs: Python cannot know how much Qt writes there. Qt is handed where
      it begins. An int is taken as an address and passed on as it is, and
      None as no address.
    """
    #  void QQmlValueType::destruct(void *gadgetPtr) const
    gadgetPtr = self._memoryOf(gadgetPtr, None, True)
    self.uglySide.call('ritual_ZNK13QQmlValueType8destructEPv', gadgetPtr[0])

  @overload(QObject)
  @overload(NoneType)
  def toDynamicMetaObject(
      self,
      a0: Optional[QObject],
  ) -> Optional[QMetaObject]:
    """
    Calls Qt's 'QMetaObject *QQmlValueType::toDynamicMetaObject(QObject
    *a0)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlvaluetype.html#toDynamicMetaObject

    Parameters
    ----------

    a0 : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QMetaObject *QQmlValueType::toDynamicMetaObject(QObject *a0)
    ritual = 'ritual_ZN13QQmlValueType19toDynamicMetaObjectEP7QObject'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN13QQmlValueType19toDynamicMetaObjectEP7QObject'
    address = self.uglySide.call(ritual, self._addressOf(a0, 'QObject'))
    return QMetaObject._cuteAt(address)

  @overload(QObject)
  @overload(NoneType)
  def objectDestroyed(self, a0: Optional[QObject]) -> None:
    """
    Calls Qt's 'void QQmlValueType::objectDestroyed(QObject *a0)'.

    Qt's own words: https://doc.qt.io/qt-6/qqmlvaluetype.html#objectDestroyed

    Parameters
    ----------

    a0 : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQmlValueType::objectDestroyed(QObject *a0)
    ritual = 'ritual_ZN13QQmlValueType15objectDestroyedEP7QObject'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN13QQmlValueType15objectDestroyedEP7QObject'
    self.uglySide.call(ritual, self._addressOf(a0, 'QObject'))

  @overload(QObject, QMetaObject.Call, int, object)
  @overload(NoneType, QMetaObject.Call, int, object)
  def metaCall(
      self,
      obj: Optional[QObject],
      type: QMetaObject.Call,
      _id: int,
      argv: object,
  ) -> int:
    """
    Calls Qt's 'int QQmlValueType::metaCall(QObject *obj, QMetaObject::Call
    type, int _id, void **argv)'.

    Qt's own words: https://doc.qt.io/qt-6/qqmlvaluetype.html#metaCall

    Parameters
    ----------

    obj : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    type : QMetaObject.Call
      Passed on as its number.

    _id : int
      Passed on as it is.

    argv : object
      Memory Qt writes: a writable object with the buffer protocol, as a
      bytearray, a writable memoryview or an array.array, as large as Qt
      needs: Python cannot know how much Qt writes there. Qt is handed where
      it begins. An int is taken as an address and passed on as it is, and
      None as no address.
    """
    #  int QQmlValueType::metaCall(QObject *obj, QMetaObject::Call type, int
    #      _id, void **argv)
    argv = self._memoryOf(argv, ctypes.c_void_p, True)
    ritual = (
        'ritual_ZN13QQmlValueType8metaCallEP7QObjectN11QMetaObject4CallEiPP'
        'v')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN13QQmlValueType8metaCallEP7QObjectN11QMetaObject4Ca'
          'llEiPPv')
    return self.uglySide.call(
        ritual, self._addressOf(obj, 'QObject'), type.value, _id, argv[0],
    )


#  Qt's 'QHash<int, QQmlValueType *>', which 'QHash[int, QQmlValueType]'
#  gives. It is completed here, in the file of the class whose rituals it
#  has.
QHash.createSpecialization(
    int, QQmlValueType, 'address',
    make='ritual_map_make_QHash_int_QQmlValueType_ptr',
    put='ritual_map_put_QHash_int_QQmlValueType_ptr',
    size='ritual_map_size_QHash_int_QQmlValueType_ptr',
    key='ritual_map_key_QHash_int_QQmlValueType_ptr',
    value='ritual_map_value_QHash_int_QQmlValueType_ptr',
    has='ritual_map_has_QHash_int_QQmlValueType_ptr',
    get='ritual_map_get_QHash_int_QQmlValueType_ptr',
    drop='ritual_map_drop_QHash_int_QQmlValueType_ptr',
)
