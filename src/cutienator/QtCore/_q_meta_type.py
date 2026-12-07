"""
QMetaType binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCore/qmetatype.h, Qt 6.12.0. Changes made here are lost, save
#  'fromType', '_findCuteHolder', 'registerConverter', '_convertForQt',
#  'registerMutableView', '_findPlace', '_viewForQt',
#  'unregisterConverterFunction', 'unregisterMutableViewFunction',
#  'registerConverterImpl', 'registerMutableViewImpl', '_createImplCall',
#  written by hand on 2026-12-06, and 'registerNormalizedTypedef', written
#  by hand on 2026-12-07 and kept by hand; see bin/dev_tooling/by_hand.txt.
from __future__ import annotations

import builtins
import ctypes
from collections.abc import Callable
from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.keenum import Kee
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, CuteFlags, CuteNum, MetaCute, WAIT
from ..occult import Rituals
from . import QHash, QList, Qt, QtPrivate

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, Dict, Never, Optional, Tuple

  from . import QByteArrayView, QDataStream, QDebug, QMetaObject
  from . import QPartialOrdering
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QByteArrayView = WAIT['QByteArrayView']
  QDataStream = WAIT['QDataStream']
  QDebug = WAIT['QDebug']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QMetaType(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QMetaType: a plain Python object standing in front of
  one C++ QMetaType.

  C++ hands a QMetaType around as a copy, so every C++ QMetaType behind a
  cute one is Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QMetaType that has a ritual and that Python can call
  so far, 48 names in all: 'type', 'typeName', 'sizeOf', 'typeFlags',
  'metaObjectForType', 'create', 'destroy', 'construct', 'destruct',
  'isRegistered', 'isValid', 'registerType', 'id', 'rawId', 'alignOf',
  'flags', 'metaObject', 'name', 'compare', 'equals',
  'isDefaultConstructible', 'isCopyConstructible', 'isMoveConstructible',
  'isDestructible', 'isEqualityComparable', 'isOrdered', 'save', 'load',
  'hasRegisteredDataStreamOperators', 'underlyingType', 'fromName', '__eq__',
  '__ne__', '__rlshift__', 'debugStream', 'hasRegisteredDebugStreamOperator',
  'convert', 'canConvert', 'view', 'canView',
  'hasRegisteredConverterFunction', 'hasRegisteredMutableViewFunction',
  'unregisterConverterFunction', 'unregisterMutableViewFunction',
  'unregisterMetaType', 'iface', 'registerHelper',
  'registerNormalizedTypedef'. It can be made from Python, in 4 ways; see
  '__init__'. The data members of Qt's QMetaType that Python can read are
  attributes, 1 in all: 'd_ptr'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'int QMetaType::type(const ::QByteArray &typeName)': names
    '::QByteArray', which has no cute class yet.
  - Qt's 'bool QMetaType::registerConverterFunction(const ConverterFunction
    &f, QMetaType from, QMetaType to)': names 'QMetaType::ConverterFunction',
    which has no cute class yet.
  - Qt's 'bool QMetaType::registerMutableViewFunction(const
    MutableViewFunction &f, QMetaType from, QMetaType to)': names
    'QMetaType::MutableViewFunction', which has no cute class yet.
  - Qt's 'const QtPrivate::QMetaTypeInterface *QMetaType::iface() const':
    takes in Python what 'const QtPrivate::QMetaTypeInterface
    *QMetaType::iface()' takes.
  - Qt's 'QMetaType::~QMetaType()': the destructor: Python removes its C++
    QMetaType by it, and has no other use for it.

  What has no ritual
  ------------------

  12 of the 87 functions Qt declares: 12 a template.

  What to expect
  --------------

  - The C++ QMetaType is created at the first use, not by 'QMetaType(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QMetaType back gives a copy the ritual made for
    Python, in a new cute QMetaType.
  - Each name of Qt's QMetaType that has no cute function yet,
    'registerConverterFunction', 'registerMutableViewFunction', holds a
    function that raises 'NotImplementedError', and its docstring says why.
  - Qt's 'registerNormalizedTypedef' is written by hand: its
    '::QByteArray' is the cute 'QByteArray'.
  - Qt's templates choosing a type at the call, 'fromType',
    'registerConverter', are written by hand: the type is an argument, as
    'fromType<QColor>()' is 'fromType(QColor)'.
  - Qt's template taking its types from a function of a class,
    'registerMutableView', is written by hand: the two types are arguments
    before the function, as 'registerConverter' has them, so
    'registerMutableView(From, To, function)'.
  - Qt's templates 'registerConverterImpl' and 'registerMutableViewImpl',
    the inner steps of those two, are written by hand, on their hand
    rituals: the two types first again, then what Qt's takes, so
    'registerConverterImpl(From, To, converter, fromType, toType)'. The
    converter, or the view, is any function of Python taking the two
    addresses Qt hands it and giving True or False; it is held until the
    pair of types is unregistered, and what it raises is raised where
    Python was.
  """

  #  The enums Qt writes inside QMetaType, each a class in here as in C++,
  #  and the names Qt has for the combinations of its flags enums.

  class Type(CuteNum):
    """The enum 'QMetaType::Type' of Qt, with the 92 names Qt gives in it."""

    Bool = Kee[int](1)
    Int = Kee[int](2)
    UInt = Kee[int](3)
    LongLong = Kee[int](4)
    ULongLong = Kee[int](5)
    Double = Kee[int](6)
    Long = Kee[int](32)
    Short = Kee[int](33)
    Char = Kee[int](34)
    Char16 = Kee[int](56)
    Char32 = Kee[int](57)
    ULong = Kee[int](35)
    UShort = Kee[int](36)
    UChar = Kee[int](37)
    Float = Kee[int](38)
    SChar = Kee[int](40)
    Nullptr = Kee[int](51)
    QCborSimpleType = Kee[int](52)
    Void = Kee[int](43)
    VoidStar = Kee[int](31)
    QChar = Kee[int](7)
    QString = Kee[int](10)
    QByteArray = Kee[int](12)
    QBitArray = Kee[int](13)
    QDate = Kee[int](14)
    QTime = Kee[int](15)
    QDateTime = Kee[int](16)
    QUrl = Kee[int](17)
    QLocale = Kee[int](18)
    QRect = Kee[int](19)
    QRectF = Kee[int](20)
    QSize = Kee[int](21)
    QSizeF = Kee[int](22)
    QLine = Kee[int](23)
    QLineF = Kee[int](24)
    QPoint = Kee[int](25)
    QPointF = Kee[int](26)
    QEasingCurve = Kee[int](29)
    QUuid = Kee[int](30)
    QVariant = Kee[int](41)
    QRegularExpression = Kee[int](44)
    QJsonValue = Kee[int](45)
    QJsonObject = Kee[int](46)
    QJsonArray = Kee[int](47)
    QJsonDocument = Kee[int](48)
    QCborValue = Kee[int](53)
    QCborArray = Kee[int](54)
    QCborMap = Kee[int](55)
    Float16 = Kee[int](63)
    QModelIndex = Kee[int](42)
    QPersistentModelIndex = Kee[int](50)
    QObjectStar = Kee[int](39)
    QVariantMap = Kee[int](8)
    QVariantList = Kee[int](9)
    QVariantHash = Kee[int](28)
    QVariantPair = Kee[int](58)
    QByteArrayList = Kee[int](49)
    QStringList = Kee[int](11)
    QFont = Kee[int](4096)
    QPixmap = Kee[int](4097)
    QBrush = Kee[int](4098)
    QColor = Kee[int](4099)
    QPalette = Kee[int](4100)
    QIcon = Kee[int](4101)
    QImage = Kee[int](4102)
    QPolygon = Kee[int](4103)
    QRegion = Kee[int](4104)
    QBitmap = Kee[int](4105)
    QCursor = Kee[int](4106)
    QKeySequence = Kee[int](4107)
    QPen = Kee[int](4108)
    QTextLength = Kee[int](4109)
    QTextFormat = Kee[int](4110)
    QTransform = Kee[int](4112)
    QMatrix4x4 = Kee[int](4113)
    QVector2D = Kee[int](4114)
    QVector3D = Kee[int](4115)
    QVector4D = Kee[int](4116)
    QQuaternion = Kee[int](4117)
    QPolygonF = Kee[int](4118)
    QColorSpace = Kee[int](4119)
    QSizePolicy = Kee[int](8192)
    FirstCoreType = Kee[int](1)
    LastCoreType = Kee[int](63)
    FirstGuiType = Kee[int](4096)
    LastGuiType = Kee[int](4119)
    FirstWidgetsType = Kee[int](8192)
    LastWidgetsType = Kee[int](8192)
    HighestInternalId = Kee[int](8192)
    QReal = Kee[int](6)
    UnknownType = Kee[int](0)
    User = Kee[int](65536)

  class TypeFlag(CuteFlags):
    """
    The flags enum 'QMetaType::TypeFlag' of Qt, with the 17 names Qt gives in
    it. Qt names the type of its combinations 'QMetaType::TypeFlags'.
    """

    NeedsConstruction = 0x1
    NeedsDestruction = 0x2
    RelocatableType = 0x4
    MovableType = 0x4
    PointerToQObject = 0x8
    IsEnumeration = 0x10
    SharedPointerToQObject = 0x20
    WeakPointerToQObject = 0x40
    TrackingPointerToQObject = 0x80
    IsUnsignedEnumeration = 0x100
    IsGadget = 0x200
    PointerToGadget = 0x400
    IsPointer = 0x800
    IsQmlList = 0x1000
    IsConst = 0x2000
    NeedsCopyConstruction = 0x4000
    NeedsMoveConstruction = 0x8000

  TypeFlags = TypeFlag

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(str)
  @overload(NoneType)
  def type(typeName: Optional[str]) -> int:
    """
    Calls Qt's 'int QMetaType::type(const char *typeName)'.

    Qt's own words: https://doc.qt.io/qt-6/qmetatype.html#type

    Parameters
    ----------

    typeName : Optional[str]
      Passed on as the bytes of the text. None is passed on as no text.
    """
    #  int QMetaType::type(const char *typeName)
    return Rituals.callFrom(
        'QtCore', 'ritual_ZN9QMetaType4typeEPKc',
        CuteMixin._bytesOf(typeName),
    )

  @staticmethod
  @overload(int)
  def typeName(type: int) -> Optional[str]:
    """
    Calls Qt's 'const char *QMetaType::typeName(int type)'.

    Qt's own words: https://doc.qt.io/qt-6/qmetatype.html#typeName

    Parameters
    ----------

    type : int
      Passed on as it is.

    Returns
    -------

    Optional[str]
      The text Qt gave back. None when Qt gave back no text.
    """
    #  const char *QMetaType::typeName(int type)
    chars = Rituals.callFrom(
        'QtCore', 'ritual_ZN9QMetaType8typeNameEi', type,
    )
    return None if not chars else ctypes.string_at(chars).decode()

  @staticmethod
  @overload(int)
  def sizeOf(type: int) -> int:
    """
    Calls Qt's 'int QMetaType::sizeOf(int type)'.

    Qt's own words: https://doc.qt.io/qt-6/qmetatype.html#sizeOf

    Parameters
    ----------

    type : int
      Passed on as it is.
    """
    #  int QMetaType::sizeOf(int type)
    return Rituals.callFrom('QtCore', 'ritual_ZN9QMetaType6sizeOfEi', type)

  @overload()
  def sizeOf(self) -> int:
    """
    Calls Qt's 'qsizetype QMetaType::sizeOf() const'.

    Qt's own words: https://doc.qt.io/qt-6/qmetatype.html#sizeOf
    """
    #  qsizetype QMetaType::sizeOf() const
    return self.uglySide.call('ritual_ZNK9QMetaType6sizeOfEv')

  @overload(int)
  def sizeOf(self, *args: object, **kwargs: object) -> int:
    """
    Qt lets a static function be called through an object as well as through
    the class. This is the same call as 'QMetaType.sizeOf(...)', which calls
    Qt's 'static int QMetaType::sizeOf(int type)'.
    """
    return QMetaType.sizeOf(*args, **kwargs)

  @staticmethod
  @overload(int)
  def typeFlags(type: int) -> TypeFlags:
    """
    Calls Qt's 'TypeFlags QMetaType::typeFlags(int type)'.

    Qt's own words: https://doc.qt.io/qt-6/qmetatype.html#typeFlags

    Parameters
    ----------

    type : int
      Passed on as it is.

    Returns
    -------

    TypeFlags
      The value standing for the combination Qt gave back.
    """
    #  TypeFlags QMetaType::typeFlags(int type)
    return QMetaType.TypeFlags(Rituals.callFrom(
        'QtCore', 'ritual_ZN9QMetaType9typeFlagsEi', type,
    ))

  @staticmethod
  @overload(int)
  def metaObjectForType(type: int) -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject *QMetaType::metaObjectForType(int type)'.

    Qt's own words: https://doc.qt.io/qt-6/qmetatype.html#metaObjectForType

    Parameters
    ----------

    type : int
      Passed on as it is.

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *QMetaType::metaObjectForType(int type)
    address = Rituals.callFrom(
        'QtCore', 'ritual_ZN9QMetaType17metaObjectForTypeEi', type,
    )
    from . import QMetaObject
    return QMetaObject._cuteAt(address)

  @staticmethod
  @overload(int)
  @overload(int, object)
  def create(type: int, copy: object = None) -> Optional[int]:
    """
    Calls Qt's 'void *QMetaType::create(int type, const void *copy)'.

    Qt's own words: https://doc.qt.io/qt-6/qmetatype.html#create

    Parameters
    ----------

    type : int
      Passed on as it is.

    copy : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. An int is taken as an address
      and passed on as it is, and None as no address. May be left out, as in
      Qt: it is then None.

    Returns
    -------

    Optional[int]
      The address Qt gave back, a 'void *', as a number; None when Qt gave
      back no address.
    """
    #  void *QMetaType::create(int type, const void *copy)
    copy = CuteMixin._memoryOf(copy, None, False)
    return Rituals.callFrom(
        'QtCore', 'ritual_ZN9QMetaType6createEiPKv', type, copy[0],
    )

  @overload()
  @overload(object)
  def create(self, copy: object = None) -> Optional[int]:
    """
    Calls Qt's 'void *QMetaType::create(const void *copy) const'.

    Qt's own words: https://doc.qt.io/qt-6/qmetatype.html#create

    Parameters
    ----------

    copy : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. An int is taken as an address
      and passed on as it is, and None as no address. May be left out, as in
      Qt: it is then None.

    Returns
    -------

    Optional[int]
      The address Qt gave back, a 'void *', as a number; None when Qt gave
      back no address.
    """
    #  void *QMetaType::create(const void *copy) const
    copy = self._memoryOf(copy, None, False)
    return self.uglySide.call('ritual_ZNK9QMetaType6createEPKv', copy[0])

  @overload(int, object)
  def create(self, *args: object, **kwargs: object) -> Optional[int]:
    """
    Qt lets a static function be called through an object as well as through
    the class. This is the same call as 'QMetaType.create(...)', which calls
    Qt's 'static void *QMetaType::create(int type, const void *copy)'.
    """
    return QMetaType.create(*args, **kwargs)

  @staticmethod
  @overload(int, object)
  def destroy(type: int, data: object) -> None:
    """
    Calls Qt's 'void QMetaType::destroy(int type, void *data)'.

    Qt's own words: https://doc.qt.io/qt-6/qmetatype.html#destroy

    Parameters
    ----------

    type : int
      Passed on as it is.

    data : object
      Memory Qt writes: a writable object with the buffer protocol, as a
      bytearray, a writable memoryview or an array.array, as large as Qt
      needs: Python cannot know how much Qt writes there. Qt is handed where
      it begins. An int is taken as an address and passed on as it is, and
      None as no address.
    """
    #  void QMetaType::destroy(int type, void *data)
    data = CuteMixin._memoryOf(data, None, True)
    Rituals.callFrom(
        'QtCore', 'ritual_ZN9QMetaType7destroyEiPv', type, data[0],
    )

  @overload(object)
  def destroy(self, data: object) -> None:
    """
    Calls Qt's 'void QMetaType::destroy(void *data) const'.

    Qt's own words: https://doc.qt.io/qt-6/qmetatype.html#destroy

    Parameters
    ----------

    data : object
      Memory Qt writes: a writable object with the buffer protocol, as a
      bytearray, a writable memoryview or an array.array, as large as Qt
      needs: Python cannot know how much Qt writes there. Qt is handed where
      it begins. An int is taken as an address and passed on as it is, and
      None as no address.
    """
    #  void QMetaType::destroy(void *data) const
    data = self._memoryOf(data, None, True)
    self.uglySide.call('ritual_ZNK9QMetaType7destroyEPv', data[0])

  @overload(int, object)
  def destroy(self, *args: object, **kwargs: object) -> None:
    """
    Qt lets a static function be called through an object as well as through
    the class. This is the same call as 'QMetaType.destroy(...)', which calls
    Qt's 'static void QMetaType::destroy(int type, void *data)'.
    """
    return QMetaType.destroy(*args, **kwargs)

  @staticmethod
  @overload(int, object, object)
  def construct(type: int, where: object, copy: object) -> Optional[int]:
    """
    Calls Qt's 'void *QMetaType::construct(int type, void *where, const void
    *copy)'.

    Qt's own words: https://doc.qt.io/qt-6/qmetatype.html#construct

    Parameters
    ----------

    type : int
      Passed on as it is.

    where : object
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

    Returns
    -------

    Optional[int]
      The address Qt gave back, a 'void *', as a number; None when Qt gave
      back no address.
    """
    #  void *QMetaType::construct(int type, void *where, const void *copy)
    where = CuteMixin._memoryOf(where, None, True)
    copy = CuteMixin._memoryOf(copy, None, False)
    return Rituals.callFrom(
        'QtCore', 'ritual_ZN9QMetaType9constructEiPvPKv',
        type, where[0], copy[0],
    )

  @overload(object)
  @overload(object, object)
  def construct(self, where: object, copy: object = None) -> Optional[int]:
    """
    Calls Qt's 'void *QMetaType::construct(void *where, const void *copy)
    const'.

    Qt's own words: https://doc.qt.io/qt-6/qmetatype.html#construct

    Parameters
    ----------

    where : object
      Memory Qt writes: a writable object with the buffer protocol, as a
      bytearray, a writable memoryview or an array.array, as large as Qt
      needs: Python cannot know how much Qt writes there. Qt is handed where
      it begins. An int is taken as an address and passed on as it is, and
      None as no address.

    copy : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. An int is taken as an address
      and passed on as it is, and None as no address. May be left out, as in
      Qt: it is then None.

    Returns
    -------

    Optional[int]
      The address Qt gave back, a 'void *', as a number; None when Qt gave
      back no address.
    """
    #  void *QMetaType::construct(void *where, const void *copy) const
    where = self._memoryOf(where, None, True)
    copy = self._memoryOf(copy, None, False)
    return self.uglySide.call(
        'ritual_ZNK9QMetaType9constructEPvPKv', where[0], copy[0],
    )

  @overload(int, object, object)
  def construct(self, *args: object, **kwargs: object) -> Optional[int]:
    """
    Qt lets a static function be called through an object as well as through
    the class. This is the same call as 'QMetaType.construct(...)', which
    calls Qt's 'static void *QMetaType::construct(int type, void *where,
    const void *copy)'.
    """
    return QMetaType.construct(*args, **kwargs)

  @staticmethod
  @overload(int, object)
  def destruct(type: int, where: object) -> None:
    """
    Calls Qt's 'void QMetaType::destruct(int type, void *where)'.

    Qt's own words: https://doc.qt.io/qt-6/qmetatype.html#destruct

    Parameters
    ----------

    type : int
      Passed on as it is.

    where : object
      Memory Qt writes: a writable object with the buffer protocol, as a
      bytearray, a writable memoryview or an array.array, as large as Qt
      needs: Python cannot know how much Qt writes there. Qt is handed where
      it begins. An int is taken as an address and passed on as it is, and
      None as no address.
    """
    #  void QMetaType::destruct(int type, void *where)
    where = CuteMixin._memoryOf(where, None, True)
    Rituals.callFrom(
        'QtCore', 'ritual_ZN9QMetaType8destructEiPv', type, where[0],
    )

  @overload(object)
  def destruct(self, data: object) -> None:
    """
    Calls Qt's 'void QMetaType::destruct(void *data) const'.

    Qt's own words: https://doc.qt.io/qt-6/qmetatype.html#destruct

    Parameters
    ----------

    data : object
      Memory Qt writes: a writable object with the buffer protocol, as a
      bytearray, a writable memoryview or an array.array, as large as Qt
      needs: Python cannot know how much Qt writes there. Qt is handed where
      it begins. An int is taken as an address and passed on as it is, and
      None as no address.
    """
    #  void QMetaType::destruct(void *data) const
    data = self._memoryOf(data, None, True)
    self.uglySide.call('ritual_ZNK9QMetaType8destructEPv', data[0])

  @overload(int, object)
  def destruct(self, *args: object, **kwargs: object) -> None:
    """
    Qt lets a static function be called through an object as well as through
    the class. This is the same call as 'QMetaType.destruct(...)', which
    calls Qt's 'static void QMetaType::destruct(int type, void *where)'.
    """
    return QMetaType.destruct(*args, **kwargs)

  @staticmethod
  @overload(int)
  def isRegistered(type: int) -> bool:
    """
    Calls Qt's 'bool QMetaType::isRegistered(int type)'.

    Qt's own words: https://doc.qt.io/qt-6/qmetatype.html#isRegistered

    Parameters
    ----------

    type : int
      Passed on as it is.
    """
    #  bool QMetaType::isRegistered(int type)
    return Rituals.callFrom(
        'QtCore', 'ritual_ZN9QMetaType12isRegisteredEi', type,
    )

  @overload(WAIT['Qt.Disambiguated_t'])
  def isRegistered(self, type: Qt.Disambiguated_t) -> bool:
    """
    Calls Qt's 'bool QMetaType::isRegistered(Qt::Disambiguated_t a0) const'.

    Qt's own words: https://doc.qt.io/qt-6/qmetatype.html#isRegistered

    Parameters
    ----------

    type : Qt.Disambiguated_t
      Passed on as a value: Qt reads the C++ Qt::Disambiguated_t, which stays
      Python's own.
    """
    #  bool QMetaType::isRegistered(Qt::Disambiguated_t a0) const
    return self.uglySide.call(
        'ritual_ZNK9QMetaType12isRegisteredEN2Qt15Disambiguated_tE',
        self._valueOf(type),
    )

  @overload(int)
  def isRegistered(self, *args: object, **kwargs: object) -> bool:
    """
    Qt lets a static function be called through an object as well as through
    the class. This is the same call as 'QMetaType.isRegistered(...)', which
    calls Qt's 'static bool QMetaType::isRegistered(int type)'.
    """
    return QMetaType.isRegistered(*args, **kwargs)

  @staticmethod
  @overload(QByteArrayView)
  def fromName(name: QByteArrayView) -> QMetaType:
    """
    Calls Qt's 'QMetaType QMetaType::fromName(QByteArrayView name)'.

    Qt's own words: https://doc.qt.io/qt-6/qmetatype.html#fromName

    Parameters
    ----------

    name : QByteArrayView
      Passed on as a value: Qt reads the C++ QByteArrayView, which stays
      Python's own.

    Returns
    -------

    QMetaType
      A new cute QMetaType around the copy Qt gave back. Python owns it.
    """
    #  QMetaType QMetaType::fromName(QByteArrayView name)
    address = Rituals.callFrom(
        'QtCore', 'ritual_ZN9QMetaType8fromNameE14QByteArrayView',
        CuteMixin._valueOf(name),
    )
    return QMetaType._cuteOwning(address)

  @staticmethod
  @overload(THIS, object, THIS, object)
  def convert(
      fromType: QMetaType,
      from_: object,
      toType: QMetaType,
      to: object,
  ) -> bool:
    """
    Calls Qt's 'bool QMetaType::convert(QMetaType fromType, const void *from,
    QMetaType toType, void *to)'.

    Qt's own words: https://doc.qt.io/qt-6/qmetatype.html#convert

    Parameters
    ----------

    fromType : QMetaType
      Passed on as a value: Qt reads the C++ QMetaType, which stays Python's
      own.

    from_ : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. An int is taken as an address
      and passed on as it is, and None as no address.

    toType : QMetaType
      Passed on as a value: Qt reads the C++ QMetaType, which stays Python's
      own.

    to : object
      Memory Qt writes: a writable object with the buffer protocol, as a
      bytearray, a writable memoryview or an array.array, as large as Qt
      needs: Python cannot know how much Qt writes there. Qt is handed where
      it begins. An int is taken as an address and passed on as it is, and
      None as no address.
    """
    #  bool QMetaType::convert(QMetaType fromType, const void *from,
    #      QMetaType toType, void *to)
    from_ = CuteMixin._memoryOf(from_, None, False)
    to = CuteMixin._memoryOf(to, None, True)
    return Rituals.callFrom(
        'QtCore', 'ritual_ZN9QMetaType7convertES_PKvS_Pv',
        CuteMixin._valueOf(fromType), from_[0], CuteMixin._valueOf(toType),
        to[0],
    )

  @staticmethod
  @overload(object, int, object, int)
  def convert(
      from_: object,
      fromTypeId: int,
      to: object,
      toTypeId: int,
  ) -> bool:
    """
    Calls Qt's 'bool QMetaType::convert(const void *from, int fromTypeId,
    void *to, int toTypeId)'.

    Qt's own words: https://doc.qt.io/qt-6/qmetatype.html#convert

    Parameters
    ----------

    from_ : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. An int is taken as an address
      and passed on as it is, and None as no address.

    fromTypeId : int
      Passed on as it is.

    to : object
      Memory Qt writes: a writable object with the buffer protocol, as a
      bytearray, a writable memoryview or an array.array, as large as Qt
      needs: Python cannot know how much Qt writes there. Qt is handed where
      it begins. An int is taken as an address and passed on as it is, and
      None as no address.

    toTypeId : int
      Passed on as it is.
    """
    #  bool QMetaType::convert(const void *from, int fromTypeId, void *to,
    #      int toTypeId)
    from_ = CuteMixin._memoryOf(from_, None, False)
    to = CuteMixin._memoryOf(to, None, True)
    return Rituals.callFrom(
        'QtCore', 'ritual_ZN9QMetaType7convertEPKviPvi',
        from_[0], fromTypeId, to[0], toTypeId,
    )

  @staticmethod
  @overload(THIS, THIS)
  def canConvert(fromType: QMetaType, toType: QMetaType) -> bool:
    """
    Calls Qt's 'bool QMetaType::canConvert(QMetaType fromType, QMetaType
    toType)'.

    Qt's own words: https://doc.qt.io/qt-6/qmetatype.html#canConvert

    Parameters
    ----------

    fromType : QMetaType
      Passed on as a value: Qt reads the C++ QMetaType, which stays Python's
      own.

    toType : QMetaType
      Passed on as a value: Qt reads the C++ QMetaType, which stays Python's
      own.
    """
    #  bool QMetaType::canConvert(QMetaType fromType, QMetaType toType)
    return Rituals.callFrom(
        'QtCore', 'ritual_ZN9QMetaType10canConvertES_S_',
        CuteMixin._valueOf(fromType), CuteMixin._valueOf(toType),
    )

  @staticmethod
  @overload(THIS, object, THIS, object)
  def view(
      fromType: QMetaType,
      from_: object,
      toType: QMetaType,
      to: object,
  ) -> bool:
    """
    Calls Qt's 'bool QMetaType::view(QMetaType fromType, void *from,
    QMetaType toType, void *to)'.

    Qt's own words: https://doc.qt.io/qt-6/qmetatype.html#view

    Parameters
    ----------

    fromType : QMetaType
      Passed on as a value: Qt reads the C++ QMetaType, which stays Python's
      own.

    from_ : object
      Memory Qt writes: a writable object with the buffer protocol, as a
      bytearray, a writable memoryview or an array.array, as large as Qt
      needs: Python cannot know how much Qt writes there. Qt is handed where
      it begins. An int is taken as an address and passed on as it is, and
      None as no address.

    toType : QMetaType
      Passed on as a value: Qt reads the C++ QMetaType, which stays Python's
      own.

    to : object
      Memory Qt writes: a writable object with the buffer protocol, as a
      bytearray, a writable memoryview or an array.array, as large as Qt
      needs: Python cannot know how much Qt writes there. Qt is handed where
      it begins. An int is taken as an address and passed on as it is, and
      None as no address.
    """
    #  bool QMetaType::view(QMetaType fromType, void *from, QMetaType toType,
    #      void *to)
    from_ = CuteMixin._memoryOf(from_, None, True)
    to = CuteMixin._memoryOf(to, None, True)
    return Rituals.callFrom(
        'QtCore', 'ritual_ZN9QMetaType4viewES_PvS_S0_',
        CuteMixin._valueOf(fromType), from_[0], CuteMixin._valueOf(toType),
        to[0],
    )

  @staticmethod
  @overload(THIS, THIS)
  def canView(fromType: QMetaType, toType: QMetaType) -> bool:
    """
    Calls Qt's 'bool QMetaType::canView(QMetaType fromType, QMetaType
    toType)'.

    Qt's own words: https://doc.qt.io/qt-6/qmetatype.html#canView

    Parameters
    ----------

    fromType : QMetaType
      Passed on as a value: Qt reads the C++ QMetaType, which stays Python's
      own.

    toType : QMetaType
      Passed on as a value: Qt reads the C++ QMetaType, which stays Python's
      own.
    """
    #  bool QMetaType::canView(QMetaType fromType, QMetaType toType)
    return Rituals.callFrom(
        'QtCore', 'ritual_ZN9QMetaType7canViewES_S_',
        CuteMixin._valueOf(fromType), CuteMixin._valueOf(toType),
    )

  @staticmethod
  @overload(THIS, THIS)
  def hasRegisteredConverterFunction(
      fromType: QMetaType,
      toType: QMetaType,
  ) -> bool:
    """
    Calls Qt's 'bool QMetaType::hasRegisteredConverterFunction(QMetaType
    fromType, QMetaType toType)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qmetatype.html#hasRegisteredConverterFunction

    Parameters
    ----------

    fromType : QMetaType
      Passed on as a value: Qt reads the C++ QMetaType, which stays Python's
      own.

    toType : QMetaType
      Passed on as a value: Qt reads the C++ QMetaType, which stays Python's
      own.
    """
    #  bool QMetaType::hasRegisteredConverterFunction(QMetaType fromType,
    #      QMetaType toType)
    return Rituals.callFrom(
        'QtCore', 'ritual_ZN9QMetaType30hasRegisteredConverterFunctionES_S_',
        CuteMixin._valueOf(fromType), CuteMixin._valueOf(toType),
    )

  @staticmethod
  @overload(THIS, THIS)
  def hasRegisteredMutableViewFunction(
      fromType: QMetaType,
      toType: QMetaType,
  ) -> bool:
    """
    Calls Qt's 'bool QMetaType::hasRegisteredMutableViewFunction(QMetaType
    fromType, QMetaType toType)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qmetatype.html#hasRegisteredMutableViewFunction

    Parameters
    ----------

    fromType : QMetaType
      Passed on as a value: Qt reads the C++ QMetaType, which stays Python's
      own.

    toType : QMetaType
      Passed on as a value: Qt reads the C++ QMetaType, which stays Python's
      own.
    """
    #  bool QMetaType::hasRegisteredMutableViewFunction(QMetaType fromType,
    #      QMetaType toType)
    return Rituals.callFrom(
        'QtCore',
        'ritual_ZN9QMetaType32hasRegisteredMutableViewFunctionES_S_',
        CuteMixin._valueOf(fromType), CuteMixin._valueOf(toType),
    )

  @staticmethod
  @overload(THIS, THIS)
  def unregisterConverterFunction(from_: QMetaType, to: QMetaType) -> None:
    """
    Calls Qt's 'void QMetaType::unregisterConverterFunction(QMetaType from,
    QMetaType to)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qmetatype.html#unregisterConverterFunction

    Parameters
    ----------

    from_ : QMetaType
      Passed on as a value: Qt reads the C++ QMetaType, which stays Python's
      own.

    to : QMetaType
      Passed on as a value: Qt reads the C++ QMetaType, which stays Python's
      own.
    """
    #  void QMetaType::unregisterConverterFunction(QMetaType from, QMetaType
    #      to)
    Rituals.callFrom(
        'QtCore', 'ritual_ZN9QMetaType27unregisterConverterFunctionES_S_',
        CuteMixin._valueOf(from_), CuteMixin._valueOf(to),
    )
    #  The function of Python 'registerConverter' held for the pair goes
    #  too, now that Qt holds it no more (by hand, 2026-12-06).
    QMetaType.__converters__.pop((from_.id(), to.id()), None)

  @staticmethod
  @overload(THIS, THIS)
  def unregisterMutableViewFunction(from_: QMetaType, to: QMetaType) -> None:
    """
    Calls Qt's 'void QMetaType::unregisterMutableViewFunction(QMetaType from,
    QMetaType to)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qmetatype.html#unregisterMutableViewFunction

    Parameters
    ----------

    from_ : QMetaType
      Passed on as a value: Qt reads the C++ QMetaType, which stays Python's
      own.

    to : QMetaType
      Passed on as a value: Qt reads the C++ QMetaType, which stays Python's
      own.
    """
    #  void QMetaType::unregisterMutableViewFunction(QMetaType from,
    #      QMetaType to)
    Rituals.callFrom(
        'QtCore', 'ritual_ZN9QMetaType29unregisterMutableViewFunctionES_S_',
        CuteMixin._valueOf(from_), CuteMixin._valueOf(to),
    )
    #  The function of Python 'registerMutableView' held for the pair goes
    #  too, now that Qt holds it no more (by hand, 2026-12-06).
    QMetaType.__mutable_views__.pop((from_.id(), to.id()), None)

  @staticmethod
  @overload(THIS)
  def unregisterMetaType(type: QMetaType) -> None:
    """
    Calls Qt's 'void QMetaType::unregisterMetaType(QMetaType type)'.

    Qt's own words: https://doc.qt.io/qt-6/qmetatype.html#unregisterMetaType

    Parameters
    ----------

    type : QMetaType
      Passed on as a value: Qt reads the C++ QMetaType, which stays Python's
      own.
    """
    #  void QMetaType::unregisterMetaType(QMetaType type)
    Rituals.callFrom(
        'QtCore', 'ritual_ZN9QMetaType18unregisterMetaTypeES_',
        CuteMixin._valueOf(type),
    )

  @staticmethod
  @overload(WAIT['QtPrivate.QMetaTypeInterface'])
  @overload(NoneType)
  def registerHelper(iface: Optional[QtPrivate.QMetaTypeInterface]) -> int:
    """
    Calls Qt's 'int QMetaType::registerHelper(const
    QtPrivate::QMetaTypeInterface *iface)'.

    Qt's own words: https://doc.qt.io/qt-6/qmetatype.html#registerHelper

    Parameters
    ----------

    iface : Optional[QtPrivate.QMetaTypeInterface]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  int QMetaType::registerHelper(const QtPrivate::QMetaTypeInterface
    #      *iface)
    return Rituals.callFrom(
        'QtCore',
        'ritual_ZN9QMetaType14registerHelperEPKN9QtPrivate18QMetaTypeInterf'
        'aceE',
        CuteMixin._addressOf(iface),
    )

  @overload()
  def registerHelper(self) -> int:
    """
    Calls Qt's 'int QMetaType::registerHelper() const'.

    Qt's own words: https://doc.qt.io/qt-6/qmetatype.html#registerHelper
    """
    #  int QMetaType::registerHelper() const
    return self.uglySide.call('ritual_ZNK9QMetaType14registerHelperEv')

  @overload(WAIT['QtPrivate.QMetaTypeInterface'])
  @overload(NoneType)
  def registerHelper(self, *args: object, **kwargs: object) -> int:
    """
    Qt lets a static function be called through an object as well as through
    the class. This is the same call as 'QMetaType.registerHelper(...)',
    which calls Qt's 'static int QMetaType::registerHelper(const
    QtPrivate::QMetaTypeInterface *iface)'.
    """
    return QMetaType.registerHelper(*args, **kwargs)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QMetaType'

  #  Qt's '~QMetaType()'. Naming it makes this a value class: Python owns
  #  every C++ QMetaType behind a cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN9QMetaTypeD1Ev'

  #  The types of Qt 'fromType' gives for Python's own, as C++ types a
  #  literal: 'int' for int (by hand, 2026-12-06).
  __python_types__ = {
      bool: 'bool', int: 'int', float: 'double', str: 'QString',
      bytes: 'QByteArray', list: 'QVariantList', dict: 'QVariantMap',
  }

  #  The function of C Qt calls for a converter 'registerConverter' gave
  #  it: the number of the converter, the address of the value and that
  #  of the value to write (by hand, 2026-12-06).
  __converter_shape__ = ctypes.CFUNCTYPE(
      ctypes.c_bool, ctypes.c_void_p, ctypes.c_void_p, ctypes.c_void_p)

  #  Each converter 'registerConverter' gave Qt, by the numbers of its two
  #  types: the function of C Qt holds the address of, the classes and the
  #  function of Python. Held until 'unregisterConverterFunction'.
  __converters__ = dict()  # type: Dict[Tuple[int, int], Tuple[Any, ...]]

  #  Each mutable view 'registerMutableView' gave Qt, held the same way,
  #  until 'unregisterMutableViewFunction' (by hand, 2026-12-06).
  __mutable_views__ = dict()  # type: Dict[Tuple[int, int], Tuple[Any, ...]]

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QMetaType, each read and written by rituals of
  #  its own. A member that is a value of a class is read in place: what
  #  reading it gives stands for the member itself, so a change made through
  #  it changes this object, as in C++. One that cannot be changed has no
  #  function writing it, and writing it is refused.
  d_ptr = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @d_ptr.GET
  def _getD_ptr(self) -> Optional[QtPrivate.QMetaTypeInterface]:
    """
    Reads Qt's data member 'const QtPrivate::QMetaTypeInterface *
    QMetaType::d_ptr'.
    """
    #  reads the data member const QtPrivate::QMetaTypeInterface *
    #      QMetaType::d_ptr
    address = self.uglySide.call('ritual_get_9QMetaType5d_ptr')
    return QtPrivate.QMetaTypeInterface._cuteAt(address)

  @overload(WAIT['Qt.Disambiguated_t'])
  def isValid(self, a0: Qt.Disambiguated_t) -> bool:
    """
    Calls Qt's 'bool QMetaType::isValid(Qt::Disambiguated_t a0) const'.

    Qt's own words: https://doc.qt.io/qt-6/qmetatype.html#isValid

    Parameters
    ----------

    a0 : Qt.Disambiguated_t
      Passed on as a value: Qt reads the C++ Qt::Disambiguated_t, which stays
      Python's own.
    """
    #  bool QMetaType::isValid(Qt::Disambiguated_t a0) const
    return self.uglySide.call(
        'ritual_ZNK9QMetaType7isValidEN2Qt15Disambiguated_tE',
        self._valueOf(a0),
    )

  @overload()
  @overload(int)
  def id(self, a0: int = 0) -> int:
    """
    Calls Qt's 'int QMetaType::id(int a0) const'.

    Qt's own words: https://doc.qt.io/qt-6/qmetatype.html#id

    Parameters
    ----------

    a0 : int
      Passed on as it is. May be left out, as in Qt: it is then 0.
    """
    #  int QMetaType::id(int a0) const
    return self.uglySide.call('ritual_ZNK9QMetaType2idEi', a0)

  def rawId(self) -> int:
    """
    Calls Qt's 'int QMetaType::rawId() const'.

    Qt's own words: https://doc.qt.io/qt-6/qmetatype.html#rawId
    """
    #  int QMetaType::rawId() const
    return self.uglySide.call('ritual_ZNK9QMetaType5rawIdEv')

  def alignOf(self) -> int:
    """
    Calls Qt's 'qsizetype QMetaType::alignOf() const'.

    Qt's own words: https://doc.qt.io/qt-6/qmetatype.html#alignOf
    """
    #  qsizetype QMetaType::alignOf() const
    return self.uglySide.call('ritual_ZNK9QMetaType7alignOfEv')

  def flags(self) -> TypeFlags:
    """
    Calls Qt's 'TypeFlags QMetaType::flags() const'.

    Qt's own words: https://doc.qt.io/qt-6/qmetatype.html#flags

    Returns
    -------

    TypeFlags
      The value standing for the combination Qt gave back.
    """
    #  TypeFlags QMetaType::flags() const
    return QMetaType.TypeFlags(self.uglySide.call(
        'ritual_ZNK9QMetaType5flagsEv',
    ))

  def metaObject(self) -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject *QMetaType::metaObject() const'.

    Qt's own words: https://doc.qt.io/qt-6/qmetatype.html#metaObject

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *QMetaType::metaObject() const
    address = self.uglySide.call('ritual_ZNK9QMetaType10metaObjectEv')
    from . import QMetaObject
    return QMetaObject._cuteAt(address)

  def name(self) -> Optional[str]:
    """
    Calls Qt's 'const char *QMetaType::name() const'.

    Qt's own words: https://doc.qt.io/qt-6/qmetatype.html#name

    Returns
    -------

    Optional[str]
      The text Qt gave back. None when Qt gave back no text.
    """
    #  const char *QMetaType::name() const
    chars = self.uglySide.call('ritual_ZNK9QMetaType4nameEv')
    return None if not chars else ctypes.string_at(chars).decode()

  @overload(object, object)
  def compare(self, lhs: object, rhs: object) -> QPartialOrdering:
    """
    Calls Qt's 'QPartialOrdering QMetaType::compare(const void *lhs, const
    void *rhs) const'.

    Qt's own words: https://doc.qt.io/qt-6/qmetatype.html#compare

    Parameters
    ----------

    lhs : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. An int is taken as an address
      and passed on as it is, and None as no address.

    rhs : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. An int is taken as an address
      and passed on as it is, and None as no address.

    Returns
    -------

    QPartialOrdering
      A new cute QPartialOrdering around the copy Qt gave back. Python owns
      it.
    """
    #  QPartialOrdering QMetaType::compare(const void *lhs, const void *rhs)
    #      const
    lhs = self._memoryOf(lhs, None, False)
    rhs = self._memoryOf(rhs, None, False)
    address = self.uglySide.call(
        'ritual_ZNK9QMetaType7compareEPKvS1_', lhs[0], rhs[0],
    )
    from . import QPartialOrdering
    return QPartialOrdering._cuteOwning(address)

  @staticmethod
  @overload(object, object, int)
  def compare(lhs: object, rhs: object, typeId: int) -> Tuple[bool, int]:
    """
    Calls Qt's 'bool QMetaType::compare(const void *lhs, const void *rhs, int
    typeId, int *result)'.

    Qt's own words: https://doc.qt.io/qt-6/qmetatype.html#compare

    Parameters
    ----------

    lhs : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. An int is taken as an address
      and passed on as it is, and None as no address.

    rhs : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. An int is taken as an address
      and passed on as it is, and None as no address.

    typeId : int
      Passed on as it is.

    Returns
    -------

    Tuple[bool, int]
      What Qt gave back. Then what Qt left in 'result'.
    """
    #  bool QMetaType::compare(const void *lhs, const void *rhs, int typeId,
    #      int *result)
    lhs = CuteMixin._memoryOf(lhs, None, False)
    rhs = CuteMixin._memoryOf(rhs, None, False)
    result = ctypes.c_int()
    given = Rituals.callFrom(
        'QtCore', 'ritual_ZN9QMetaType7compareEPKvS1_iPi',
        lhs[0], rhs[0], typeId, ctypes.addressof(result),
    )
    return given, result.value

  @overload(object, object, int)
  def compare(self, *args: object, **kwargs: object) -> Tuple[bool, int]:
    """
    Qt lets a static function be called through an object as well as through
    the class. This is the same call as 'QMetaType.compare(...)', which calls
    Qt's 'static bool QMetaType::compare(const void *lhs, const void *rhs,
    int typeId, int *result)'.
    """
    return QMetaType.compare(*args, **kwargs)

  @overload(object, object)
  def equals(self, lhs: object, rhs: object) -> bool:
    """
    Calls Qt's 'bool QMetaType::equals(const void *lhs, const void *rhs)
    const'.

    Qt's own words: https://doc.qt.io/qt-6/qmetatype.html#equals

    Parameters
    ----------

    lhs : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. An int is taken as an address
      and passed on as it is, and None as no address.

    rhs : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. An int is taken as an address
      and passed on as it is, and None as no address.
    """
    #  bool QMetaType::equals(const void *lhs, const void *rhs) const
    lhs = self._memoryOf(lhs, None, False)
    rhs = self._memoryOf(rhs, None, False)
    return self.uglySide.call(
        'ritual_ZNK9QMetaType6equalsEPKvS1_', lhs[0], rhs[0],
    )

  @staticmethod
  @overload(object, object, int)
  def equals(lhs: object, rhs: object, typeId: int) -> Tuple[bool, int]:
    """
    Calls Qt's 'bool QMetaType::equals(const void *lhs, const void *rhs, int
    typeId, int *result)'.

    Qt's own words: https://doc.qt.io/qt-6/qmetatype.html#equals

    Parameters
    ----------

    lhs : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. An int is taken as an address
      and passed on as it is, and None as no address.

    rhs : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. An int is taken as an address
      and passed on as it is, and None as no address.

    typeId : int
      Passed on as it is.

    Returns
    -------

    Tuple[bool, int]
      What Qt gave back. Then what Qt left in 'result'.
    """
    #  bool QMetaType::equals(const void *lhs, const void *rhs, int typeId,
    #      int *result)
    lhs = CuteMixin._memoryOf(lhs, None, False)
    rhs = CuteMixin._memoryOf(rhs, None, False)
    result = ctypes.c_int()
    given = Rituals.callFrom(
        'QtCore', 'ritual_ZN9QMetaType6equalsEPKvS1_iPi',
        lhs[0], rhs[0], typeId, ctypes.addressof(result),
    )
    return given, result.value

  @overload(object, object, int)
  def equals(self, *args: object, **kwargs: object) -> Tuple[bool, int]:
    """
    Qt lets a static function be called through an object as well as through
    the class. This is the same call as 'QMetaType.equals(...)', which calls
    Qt's 'static bool QMetaType::equals(const void *lhs, const void *rhs, int
    typeId, int *result)'.
    """
    return QMetaType.equals(*args, **kwargs)

  @overload()
  def isDefaultConstructible(self) -> bool:
    """
    Calls Qt's 'bool QMetaType::isDefaultConstructible() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qmetatype.html#isDefaultConstructible
    """
    #  bool QMetaType::isDefaultConstructible() const
    return self.uglySide.call(
        'ritual_ZNK9QMetaType22isDefaultConstructibleEv',
    )

  @staticmethod
  @overload(WAIT['QtPrivate.QMetaTypeInterface'])
  @overload(NoneType)
  def isDefaultConstructible(
      iface: Optional[QtPrivate.QMetaTypeInterface],
  ) -> bool:
    """
    Calls Qt's 'bool QMetaType::isDefaultConstructible(const
    QtPrivate::QMetaTypeInterface *a0)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qmetatype.html#isDefaultConstructible

    Parameters
    ----------

    iface : Optional[QtPrivate.QMetaTypeInterface]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  bool QMetaType::isDefaultConstructible(const
    #      QtPrivate::QMetaTypeInterface *a0)
    return Rituals.callFrom(
        'QtCore',
        'ritual_ZN9QMetaType22isDefaultConstructibleEPKN9QtPrivate18QMetaTy'
        'peInterfaceE',
        CuteMixin._addressOf(iface),
    )

  @overload(WAIT['QtPrivate.QMetaTypeInterface'])
  @overload(NoneType)
  def isDefaultConstructible(self, *args: object, **kwargs: object) -> bool:
    """
    Qt lets a static function be called through an object as well as through
    the class. This is the same call as
    'QMetaType.isDefaultConstructible(...)', which calls Qt's 'static bool
    QMetaType::isDefaultConstructible(const QtPrivate::QMetaTypeInterface
    *a0)'.
    """
    return QMetaType.isDefaultConstructible(*args, **kwargs)

  @overload()
  def isCopyConstructible(self) -> bool:
    """
    Calls Qt's 'bool QMetaType::isCopyConstructible() const'.

    Qt's own words: https://doc.qt.io/qt-6/qmetatype.html#isCopyConstructible
    """
    #  bool QMetaType::isCopyConstructible() const
    return self.uglySide.call('ritual_ZNK9QMetaType19isCopyConstructibleEv')

  @staticmethod
  @overload(WAIT['QtPrivate.QMetaTypeInterface'])
  @overload(NoneType)
  def isCopyConstructible(
      iface: Optional[QtPrivate.QMetaTypeInterface],
  ) -> bool:
    """
    Calls Qt's 'bool QMetaType::isCopyConstructible(const
    QtPrivate::QMetaTypeInterface *a0)'.

    Qt's own words: https://doc.qt.io/qt-6/qmetatype.html#isCopyConstructible

    Parameters
    ----------

    iface : Optional[QtPrivate.QMetaTypeInterface]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  bool QMetaType::isCopyConstructible(const
    #      QtPrivate::QMetaTypeInterface *a0)
    return Rituals.callFrom(
        'QtCore',
        'ritual_ZN9QMetaType19isCopyConstructibleEPKN9QtPrivate18QMetaTypeI'
        'nterfaceE',
        CuteMixin._addressOf(iface),
    )

  @overload(WAIT['QtPrivate.QMetaTypeInterface'])
  @overload(NoneType)
  def isCopyConstructible(self, *args: object, **kwargs: object) -> bool:
    """
    Qt lets a static function be called through an object as well as through
    the class. This is the same call as 'QMetaType.isCopyConstructible(...)',
    which calls Qt's 'static bool QMetaType::isCopyConstructible(const
    QtPrivate::QMetaTypeInterface *a0)'.
    """
    return QMetaType.isCopyConstructible(*args, **kwargs)

  @overload()
  def isMoveConstructible(self) -> bool:
    """
    Calls Qt's 'bool QMetaType::isMoveConstructible() const'.

    Qt's own words: https://doc.qt.io/qt-6/qmetatype.html#isMoveConstructible
    """
    #  bool QMetaType::isMoveConstructible() const
    return self.uglySide.call('ritual_ZNK9QMetaType19isMoveConstructibleEv')

  @staticmethod
  @overload(WAIT['QtPrivate.QMetaTypeInterface'])
  @overload(NoneType)
  def isMoveConstructible(
      iface: Optional[QtPrivate.QMetaTypeInterface],
  ) -> bool:
    """
    Calls Qt's 'bool QMetaType::isMoveConstructible(const
    QtPrivate::QMetaTypeInterface *a0)'.

    Qt's own words: https://doc.qt.io/qt-6/qmetatype.html#isMoveConstructible

    Parameters
    ----------

    iface : Optional[QtPrivate.QMetaTypeInterface]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  bool QMetaType::isMoveConstructible(const
    #      QtPrivate::QMetaTypeInterface *a0)
    return Rituals.callFrom(
        'QtCore',
        'ritual_ZN9QMetaType19isMoveConstructibleEPKN9QtPrivate18QMetaTypeI'
        'nterfaceE',
        CuteMixin._addressOf(iface),
    )

  @overload(WAIT['QtPrivate.QMetaTypeInterface'])
  @overload(NoneType)
  def isMoveConstructible(self, *args: object, **kwargs: object) -> bool:
    """
    Qt lets a static function be called through an object as well as through
    the class. This is the same call as 'QMetaType.isMoveConstructible(...)',
    which calls Qt's 'static bool QMetaType::isMoveConstructible(const
    QtPrivate::QMetaTypeInterface *a0)'.
    """
    return QMetaType.isMoveConstructible(*args, **kwargs)

  @overload()
  def isDestructible(self) -> bool:
    """
    Calls Qt's 'bool QMetaType::isDestructible() const'.

    Qt's own words: https://doc.qt.io/qt-6/qmetatype.html#isDestructible
    """
    #  bool QMetaType::isDestructible() const
    return self.uglySide.call('ritual_ZNK9QMetaType14isDestructibleEv')

  @staticmethod
  @overload(WAIT['QtPrivate.QMetaTypeInterface'])
  @overload(NoneType)
  def isDestructible(iface: Optional[QtPrivate.QMetaTypeInterface]) -> bool:
    """
    Calls Qt's 'bool QMetaType::isDestructible(const
    QtPrivate::QMetaTypeInterface *a0)'.

    Qt's own words: https://doc.qt.io/qt-6/qmetatype.html#isDestructible

    Parameters
    ----------

    iface : Optional[QtPrivate.QMetaTypeInterface]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  bool QMetaType::isDestructible(const QtPrivate::QMetaTypeInterface
    #      *a0)
    return Rituals.callFrom(
        'QtCore',
        'ritual_ZN9QMetaType14isDestructibleEPKN9QtPrivate18QMetaTypeInterf'
        'aceE',
        CuteMixin._addressOf(iface),
    )

  @overload(WAIT['QtPrivate.QMetaTypeInterface'])
  @overload(NoneType)
  def isDestructible(self, *args: object, **kwargs: object) -> bool:
    """
    Qt lets a static function be called through an object as well as through
    the class. This is the same call as 'QMetaType.isDestructible(...)',
    which calls Qt's 'static bool QMetaType::isDestructible(const
    QtPrivate::QMetaTypeInterface *a0)'.
    """
    return QMetaType.isDestructible(*args, **kwargs)

  def isEqualityComparable(self) -> bool:
    """
    Calls Qt's 'bool QMetaType::isEqualityComparable() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qmetatype.html#isEqualityComparable
    """
    #  bool QMetaType::isEqualityComparable() const
    return self.uglySide.call('ritual_ZNK9QMetaType20isEqualityComparableEv')

  def isOrdered(self) -> bool:
    """
    Calls Qt's 'bool QMetaType::isOrdered() const'.

    Qt's own words: https://doc.qt.io/qt-6/qmetatype.html#isOrdered
    """
    #  bool QMetaType::isOrdered() const
    return self.uglySide.call('ritual_ZNK9QMetaType9isOrderedEv')

  @overload(QDataStream, object)
  def save(self, stream: QDataStream, data: object) -> bool:
    """
    Calls Qt's 'bool QMetaType::save(QDataStream &stream, const void *data)
    const'.

    Qt's own words: https://doc.qt.io/qt-6/qmetatype.html#save

    Parameters
    ----------

    stream : QDataStream
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    data : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. An int is taken as an address
      and passed on as it is, and None as no address.
    """
    #  bool QMetaType::save(QDataStream &stream, const void *data) const
    data = self._memoryOf(data, None, False)
    return self.uglySide.call(
        'ritual_ZNK9QMetaType4saveER11QDataStreamPKv',
        self._addressOf(stream), data[0],
    )

  @staticmethod
  @overload(QDataStream, int, object)
  def save(stream: QDataStream, type: int, data: object) -> bool:
    """
    Calls Qt's 'bool QMetaType::save(QDataStream &stream, int type, const
    void *data)'.

    Qt's own words: https://doc.qt.io/qt-6/qmetatype.html#save

    Parameters
    ----------

    stream : QDataStream
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    type : int
      Passed on as it is.

    data : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. An int is taken as an address
      and passed on as it is, and None as no address.
    """
    #  bool QMetaType::save(QDataStream &stream, int type, const void *data)
    data = CuteMixin._memoryOf(data, None, False)
    return Rituals.callFrom(
        'QtCore', 'ritual_ZN9QMetaType4saveER11QDataStreamiPKv',
        CuteMixin._addressOf(stream), type, data[0],
    )

  @overload(QDataStream, int, object)
  def save(self, *args: object, **kwargs: object) -> bool:
    """
    Qt lets a static function be called through an object as well as through
    the class. This is the same call as 'QMetaType.save(...)', which calls
    Qt's 'static bool QMetaType::save(QDataStream &stream, int type, const
    void *data)'.
    """
    return QMetaType.save(*args, **kwargs)

  @overload(QDataStream, object)
  def load(self, stream: QDataStream, data: object) -> bool:
    """
    Calls Qt's 'bool QMetaType::load(QDataStream &stream, void *data) const'.

    Qt's own words: https://doc.qt.io/qt-6/qmetatype.html#load

    Parameters
    ----------

    stream : QDataStream
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    data : object
      Memory Qt writes: a writable object with the buffer protocol, as a
      bytearray, a writable memoryview or an array.array, as large as Qt
      needs: Python cannot know how much Qt writes there. Qt is handed where
      it begins. An int is taken as an address and passed on as it is, and
      None as no address.
    """
    #  bool QMetaType::load(QDataStream &stream, void *data) const
    data = self._memoryOf(data, None, True)
    return self.uglySide.call(
        'ritual_ZNK9QMetaType4loadER11QDataStreamPv',
        self._addressOf(stream), data[0],
    )

  @staticmethod
  @overload(QDataStream, int, object)
  def load(stream: QDataStream, type: int, data: object) -> bool:
    """
    Calls Qt's 'bool QMetaType::load(QDataStream &stream, int type, void
    *data)'.

    Qt's own words: https://doc.qt.io/qt-6/qmetatype.html#load

    Parameters
    ----------

    stream : QDataStream
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    type : int
      Passed on as it is.

    data : object
      Memory Qt writes: a writable object with the buffer protocol, as a
      bytearray, a writable memoryview or an array.array, as large as Qt
      needs: Python cannot know how much Qt writes there. Qt is handed where
      it begins. An int is taken as an address and passed on as it is, and
      None as no address.
    """
    #  bool QMetaType::load(QDataStream &stream, int type, void *data)
    data = CuteMixin._memoryOf(data, None, True)
    return Rituals.callFrom(
        'QtCore', 'ritual_ZN9QMetaType4loadER11QDataStreamiPv',
        CuteMixin._addressOf(stream), type, data[0],
    )

  @overload(QDataStream, int, object)
  def load(self, *args: object, **kwargs: object) -> bool:
    """
    Qt lets a static function be called through an object as well as through
    the class. This is the same call as 'QMetaType.load(...)', which calls
    Qt's 'static bool QMetaType::load(QDataStream &stream, int type, void
    *data)'.
    """
    return QMetaType.load(*args, **kwargs)

  def hasRegisteredDataStreamOperators(self) -> bool:
    """
    Calls Qt's 'bool QMetaType::hasRegisteredDataStreamOperators() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qmetatype.html#hasRegisteredDataStreamOperators
    """
    #  bool QMetaType::hasRegisteredDataStreamOperators() const
    return self.uglySide.call(
        'ritual_ZNK9QMetaType32hasRegisteredDataStreamOperatorsEv',
    )

  def underlyingType(self) -> QMetaType:
    """
    Calls Qt's 'QMetaType QMetaType::underlyingType() const'.

    Qt's own words: https://doc.qt.io/qt-6/qmetatype.html#underlyingType

    Returns
    -------

    QMetaType
      A new cute QMetaType around the copy Qt gave back. Python owns it.
    """
    #  QMetaType QMetaType::underlyingType() const
    address = self.uglySide.call('ritual_ZNK9QMetaType14underlyingTypeEv')
    return QMetaType._cuteOwning(address)

  @overload()
  def hasRegisteredDebugStreamOperator(self) -> bool:
    """
    Calls Qt's 'bool QMetaType::hasRegisteredDebugStreamOperator() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qmetatype.html#hasRegisteredDebugStreamOperator
    """
    #  bool QMetaType::hasRegisteredDebugStreamOperator() const
    return self.uglySide.call(
        'ritual_ZNK9QMetaType32hasRegisteredDebugStreamOperatorEv',
    )

  @staticmethod
  @overload(int)
  def hasRegisteredDebugStreamOperator(typeId: int) -> bool:
    """
    Calls Qt's 'bool QMetaType::hasRegisteredDebugStreamOperator(int
    typeId)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qmetatype.html#hasRegisteredDebugStreamOperator

    Parameters
    ----------

    typeId : int
      Passed on as it is.
    """
    #  bool QMetaType::hasRegisteredDebugStreamOperator(int typeId)
    return Rituals.callFrom(
        'QtCore', 'ritual_ZN9QMetaType32hasRegisteredDebugStreamOperatorEi',
        typeId,
    )

  @overload(int)
  def hasRegisteredDebugStreamOperator(
      self,
      *args: object,
      **kwargs: object,
  ) -> bool:
    """
    Qt lets a static function be called through an object as well as through
    the class. This is the same call as
    'QMetaType.hasRegisteredDebugStreamOperator(...)', which calls Qt's
    'static bool QMetaType::hasRegisteredDebugStreamOperator(int typeId)'.
    """
    return QMetaType.hasRegisteredDebugStreamOperator(*args, **kwargs)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @d_ptr.SET
  def _setD_ptr(self, value: QtPrivate.QMetaTypeInterface) -> None:
    """
    Writes Qt's data member 'const QtPrivate::QMetaTypeInterface *
    QMetaType::d_ptr'. Anything but what the member holds is refused with
    'TypeException'.
    """
    if not isinstance(value, (QtPrivate.QMetaTypeInterface, NoneType)):
      raise TypeException(
          'd_ptr', value, QtPrivate.QMetaTypeInterface, NoneType)
    #  writes the data member const QtPrivate::QMetaTypeInterface *
    #      QMetaType::d_ptr
    self.uglySide.call('ritual_set_9QMetaType5d_ptr', self._addressOf(value))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QMetaType:
    """
    Gives a new QMetaType made by Qt's copy constructor: a C++ QMetaType of
    its own, which Python owns, holding what this one holds.
    """
    return QMetaType(self)

  def __deepcopy__(self, memo: dict) -> QMetaType:
    """As '__copy__': C++ copies a QMetaType whole."""
    return QMetaType(self)

  @overload(THIS)
  def __eq__(self, rhs: QMetaType) -> bool:
    """
    Calls Qt's 'bool operator==(const QMetaType &lhs, const QMetaType &rhs)'.

    Qt's own words: https://doc.qt.io/qt-6/qmetatype.html#operator==

    Parameters
    ----------

    rhs : QMetaType
      Passed on as a value: Qt reads the C++ QMetaType, which stays Python's
      own.
    """
    #  bool operator==(const QMetaType &lhs, const QMetaType &rhs)
    return Rituals.callFrom(
        'QtCore', 'ritual_ZeqRK9QMetaTypeS1_',
        CuteMixin._valueOf(self), CuteMixin._valueOf(rhs),
    )

  @overload.fallback
  def __eq__(self, *args: object) -> object:
    """
    Tells Python that no function of this name takes what it was
    handed, with Python's own word for it. Python then asks the
    other side of the operator.
    """
    return NotImplemented

  @overload(THIS)
  def __ne__(self, rhs: QMetaType) -> bool:
    """
    Calls Qt's 'bool operator!=(const QMetaType &lhs, const QMetaType &rhs)'.

    Qt's own words: https://doc.qt.io/qt-6/qmetatype.html#operator!=

    Parameters
    ----------

    rhs : QMetaType
      Passed on as a value: Qt reads the C++ QMetaType, which stays Python's
      own.
    """
    #  bool operator!=(const QMetaType &lhs, const QMetaType &rhs)
    return Rituals.callFrom(
        'QtCore', 'ritual_ZneRK9QMetaTypeS1_',
        CuteMixin._valueOf(self), CuteMixin._valueOf(rhs),
    )

  @overload.fallback
  def __ne__(self, *args: object) -> object:
    """
    Tells Python that no function of this name takes what it was
    handed, with Python's own word for it. Python then asks the
    other side of the operator.
    """
    return NotImplemented

  @overload(QDebug)
  def __rlshift__(self, d: QDebug) -> QDebug:
    """
    Calls Qt's 'QDebug operator<<(QDebug d, QMetaType m)'.

    Qt's own words: https://doc.qt.io/qt-6/qmetatype.html#operator<<

    Parameters
    ----------

    d : QDebug
      Passed on as a value: Qt reads the C++ QDebug, which stays Python's
      own.

    Returns
    -------

    QDebug
      A new cute QDebug around the copy Qt gave back. Python owns it.
    """
    #  QDebug operator<<(QDebug d, QMetaType m)
    address = Rituals.callFrom(
        'QtCore', 'ritual_Zls6QDebug9QMetaType',
        CuteMixin._valueOf(d), CuteMixin._valueOf(self),
    )
    from . import QDebug
    return QDebug._cuteOwning(address)

  @overload.fallback
  def __rlshift__(self, *args: object) -> object:
    """
    Tells Python that no function of this name takes what it was
    handed, with Python's own word for it. Python then asks the
    other side of the operator.
    """
    return NotImplemented

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(int)
  def __init__(self, type: int) -> None:
    """
    Notes what was given, for Qt's 'QMetaType::QMetaType(int type)', which is
    called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qmetatype.html#QMetaType

    Parameters
    ----------

    type : int
      Passed on as it is.
    """
    #  QMetaType::QMetaType(int type)
    self._noteCreation(QMetaType, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN9QMetaTypeC1Ei', type,
    ))

  @overload(WAIT['QtPrivate.QMetaTypeInterface'])
  @overload(NoneType)
  def __init__(self, d: Optional[QtPrivate.QMetaTypeInterface]) -> None:
    """
    Notes what was given, for Qt's 'QMetaType::QMetaType(const
    QtPrivate::QMetaTypeInterface *d)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qmetatype.html#QMetaType

    Parameters
    ----------

    d : Optional[QtPrivate.QMetaTypeInterface]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  QMetaType::QMetaType(const QtPrivate::QMetaTypeInterface *d)
    self._noteCreation(QMetaType, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN9QMetaTypeC1EPKN9QtPrivate18QMetaTypeInterfaceE',
        self._addressOf(d),
    ))

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'QMetaType::QMetaType()', which is called
    at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qmetatype.html#QMetaType
    """
    #  QMetaType::QMetaType()
    self._noteCreation(QMetaType, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN9QMetaTypeC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QMetaType) -> None:
    """
    Notes what was given, for Qt's 'QMetaType::QMetaType(const QMetaType
    &other)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qmetatype.html#QMetaType

    Parameters
    ----------

    other : QMetaType
      Passed on as a value: Qt reads the C++ QMetaType, which stays Python's
      own.
    """
    #  QMetaType::QMetaType(const QMetaType &other)
    self._noteCreation(QMetaType, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN9QMetaTypeC1ERKS_', self._valueOf(other),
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

  def registerType(self) -> None:
    """
    Calls Qt's 'void QMetaType::registerType() const'.

    Qt's own words: https://doc.qt.io/qt-6/qmetatype.html#registerType
    """
    #  void QMetaType::registerType() const
    self.uglySide.call('ritual_ZNK9QMetaType12registerTypeEv')

  @overload(QDebug, object)
  def debugStream(self, dbg: QDebug, rhs: object) -> bool:
    """
    Calls Qt's 'bool QMetaType::debugStream(QDebug &dbg, const void *rhs)'.

    Qt's own words: https://doc.qt.io/qt-6/qmetatype.html#debugStream

    Parameters
    ----------

    dbg : QDebug
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    rhs : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. An int is taken as an address
      and passed on as it is, and None as no address.
    """
    #  bool QMetaType::debugStream(QDebug &dbg, const void *rhs)
    rhs = self._memoryOf(rhs, None, False)
    return self.uglySide.call(
        'ritual_ZN9QMetaType11debugStreamER6QDebugPKv',
        self._addressOf(dbg), rhs[0],
    )

  @staticmethod
  @overload(QDebug, object, int)
  def debugStream(dbg: QDebug, rhs: object, typeId: int) -> bool:
    """
    Calls Qt's 'bool QMetaType::debugStream(QDebug &dbg, const void *rhs, int
    typeId)'.

    Qt's own words: https://doc.qt.io/qt-6/qmetatype.html#debugStream

    Parameters
    ----------

    dbg : QDebug
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    rhs : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. An int is taken as an address
      and passed on as it is, and None as no address.

    typeId : int
      Passed on as it is.
    """
    #  bool QMetaType::debugStream(QDebug &dbg, const void *rhs, int typeId)
    rhs = CuteMixin._memoryOf(rhs, None, False)
    return Rituals.callFrom(
        'QtCore', 'ritual_ZN9QMetaType11debugStreamER6QDebugPKvi',
        CuteMixin._addressOf(dbg), rhs[0], typeId,
    )

  @overload(QDebug, object, int)
  def debugStream(self, *args: object, **kwargs: object) -> bool:
    """
    Qt lets a static function be called through an object as well as through
    the class. This is the same call as 'QMetaType.debugStream(...)', which
    calls Qt's 'static bool QMetaType::debugStream(QDebug &dbg, const void
    *rhs, int typeId)'.
    """
    return QMetaType.debugStream(*args, **kwargs)

  def iface(self) -> Optional[QtPrivate.QMetaTypeInterface]:
    """
    Calls Qt's 'const QtPrivate::QMetaTypeInterface *QMetaType::iface()'.

    Qt's own words: https://doc.qt.io/qt-6/qmetatype.html#iface

    Returns
    -------

    Optional[QtPrivate.QMetaTypeInterface]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QtPrivate::QMetaTypeInterface *QMetaType::iface()
    address = self.uglySide.call('ritual_ZN9QMetaType5ifaceEv')
    return QtPrivate.QMetaTypeInterface._cuteAt(address)

  @staticmethod
  @overload(builtins.type)
  def fromType(cls: type) -> QMetaType:
    """
    Gives the QMetaType of a class, as Qt's template 'QMetaType
    QMetaType::fromType<T>()' does: 'fromType<QFileInfo>()' is
    'fromType(QFileInfo)'. Written by hand: a template is no single
    function the generator can call.

    Qt's own words: https://doc.qt.io/qt-6/qmetatype.html#fromType

    What it stands on
    -----------------

    - A cute class of a value, as QFileInfo, and a specialization, as
      'QList[int]': the type Qt knows by that name, once the library of
      its part is open; where Qt knows none yet, the ritual giving its
      QMetaType, which the compiler fills in as in C++
      ('ritual_meta_type_QFileInfo'; see MetaTypeExpert), and Qt knows
      the type by its name from then on.
    - A QObject: its meta-object ('metaObject().metaType()'); a class of
      Python built on one, that of the nearest cute class.
    - An enum or flags of Qt: 'QMetaEnum.fromType(cls).metaType()'.
    - bool, int, float, str, bytes, list, dict: 'bool', 'int' (as C++
      types a literal), 'double', 'QString', 'QByteArray',
      'QVariantList', 'QVariantMap'.

    Parameters
    ----------

    cls : type
      The class.

    Returns
    -------

    QMetaType
      A new cute QMetaType. Python owns it.

    Raises
    ------

    TypeError
      The class is no class of Qt and none of Python's own above.
    """
    from ..cute import CuteFlags, CuteNum
    held = QMetaType.__python_types__.get(cls, None)
    if held is not None:
      return QMetaType(Rituals.callFrom(
          'QtCore', 'ritual_cute_type_id', held.encode()))
    if issubclass(cls, (CuteNum, CuteFlags)):
      from . import QMetaEnum
      return QMetaEnum.fromType(cls).metaType()
    from . import QMetaObject, QObject
    holder = QMetaType._findCuteHolder(cls)
    if issubclass(holder, QObject):
      return QMetaObject.staticMetaObject(holder).metaType()
    #  A type Qt knows by its name already, as QVariant or QColor, once
    #  the library of its part is open; else the ritual, which has the
    #  compiler fill it in and registers it.
    partName = holder._getPartName()
    Rituals.getOpened(partName)
    known = Rituals.callFrom(
        'QtCore', 'ritual_cute_type_id',
        vars(holder)['__qt_class__'].encode())
    if known:
      return QMetaType(known)
    rituals = (getattr(holder, '__list_rituals__', None)
               or getattr(holder, '__map_rituals__', None))
    if rituals:
      #  'ritual_list_make_QUrl' -> 'ritual_list_meta_type_QUrl'.
      ritualName = rituals['make'].replace('_make_', '_meta_type_', 1)
    else:
      ritualName = 'ritual_meta_type_%s' % (
          vars(holder)['__qt_class__'].replace('::', '_'))
    address = Rituals.callFrom(partName, ritualName)
    return QMetaType._cuteOwning(address)

  @staticmethod
  def _findCuteHolder(cls: type) -> type:
    """Gives the nearest class of 'cls' that stands for a class of Qt:
    itself, for a cute class or a specialization, else the nearest cute
    class it is built on. Written by hand, for 'fromType'.

    Raises
    ------

    TypeError
      'cls' is built on no class of Qt."""
    for holder in cls.__mro__:
      if '__qt_class__' in vars(holder):
        return holder
      if getattr(holder, '__list_rituals__', None) or getattr(
          holder, '__map_rituals__', None):
        return holder
    infoSpec = """'%s' has no QMetaType: it is no class of Qt and none of
    bool, int, float, str, bytes, list or dict."""
    raise TypeError(' '.join((infoSpec % cls.__name__).split()))

  @staticmethod
  @overload(builtins.type, builtins.type)
  def registerConverter(fromClass: type, toClass: type) -> bool:
    """
    Teaches Qt to convert a value of 'fromClass' to 'toClass' by making
    one of the other ('toClass(value)'), as Qt's template 'bool
    QMetaType::registerConverter<From, To>()' teaches it C++'s
    conversion of the one to the other. Written by hand.

    Qt's own words:
    https://doc.qt.io/qt-6/qmetatype.html#registerConverter

    Returns
    -------

    bool
      False where Qt has a converter for the pair already, as Qt says.
    """
    return QMetaType.registerConverter(fromClass, toClass, toClass)

  @staticmethod
  @overload(builtins.type, builtins.type, object)
  def registerConverter(
      fromClass: type,
      toClass: type,
      function: Callable,
  ) -> bool:
    """
    Teaches Qt to convert a value of 'fromClass' to 'toClass' by a
    function of Python, as Qt's templates 'bool
    QMetaType::registerConverter<From, To>(UnaryFunction)' and
    'registerConverter<From, To>(To (From::*)() const)' do with a
    function of C++: 'registerConverter(QPoint, str, lambda p: ...)', or
    'registerConverter(QColor, str, QColor.name)'. Written by hand.

    Qt calls the function with a copy of the value, as 'fromClass', and
    takes what it gives as 'toClass' (by 'QVariant.fromValue', so 'int'
    and 'str' do for numbers and text), or None for no value, as a
    converter giving 'std::optional<To>' does. What it raises is raised
    where Python was, by 'Rituals.keepException'. The function is held
    until 'unregisterConverterFunction' of the two types.

    Qt's own words:
    https://doc.qt.io/qt-6/qmetatype.html#registerConverter-1

    Returns
    -------

    bool
      False where Qt has a converter for the pair already, as Qt says;
      the function is then not held.
    """
    if not callable(function):
      raise TypeException('function', function, Callable)
    fromType = QMetaType.fromType(fromClass)
    toType = QMetaType.fromType(toClass)
    key = (fromType.id(), toType.id())
    call = QMetaType.__converter_shape__(QMetaType._convertForQt)
    done = Rituals.callFrom(
        'QtCore', 'ritual_cute_register_converter',
        CuteMixin._valueOf(fromType), CuteMixin._valueOf(toType),
        ctypes.cast(call, ctypes.c_void_p).value,
        (key[0] << 32) | (key[1] & 0xFFFFFFFF))
    if not done:
      #  Qt keeps the converter it had, and what Python holds for that
      #  one stays as it is: Qt still calls its function of C.
      return False
    held = (call, fromClass, toClass, toType, function)
    QMetaType.__converters__[key] = held
    return True

  @staticmethod
  def _convertForQt(number: int, source: int, target: int) -> bool:
    """Converts for Qt by the function of Python 'registerConverter'
    holds under the number: reads the value at 'source', calls the
    function, and writes what it gives at 'target', a value of the type
    converted to that Qt made already. What the function raises is
    kept by 'Rituals.keepException'. Written by hand."""
    from . import QVariant
    try:
      key = (number >> 32, number & 0xFFFFFFFF)
      held = QMetaType.__converters__.get(key, None)
      if held is None:
        return False
      _, fromClass, toClass, toType, function = held
      box = QVariant._cuteOwning(Rituals.callFrom(
          'QtCore', 'ritual_cute_variant_of', key[0], source))
      made = function(box.value(fromClass))
      if made is None:
        return False
      made = QVariant.fromValue(made)
      if made.typeId() != key[1] and not made.convert(toType):
        infoSpec = """The converter to '%s' gave a '%s', which Qt
        cannot convert to it."""
        info = infoSpec % (toClass.__name__, made.typeName())
        raise TypeError(' '.join(info.split()))
      toType.destruct(target)
      toType.construct(target, made.constData())
      return True
    except BaseException as exception:
      Rituals.keepException(exception)
      return False

  @staticmethod
  def registerConverterFunction(*__, **_) -> Never:
    """
    Qt's 'bool QMetaType::registerConverterFunction(const ConverterFunction
    &f, QMetaType from, QMetaType to)': names 'QMetaType::ConverterFunction',
    which has no cute class yet.
    """
    raise NotImplementedError(
        "'QMetaType.registerConverterFunction' has no cute function yet. "
        "Qt's 'bool QMetaType::registerConverterFunction(const "
        "ConverterFunction &f, QMetaType from, QMetaType to)': names "
        "'QMetaType::ConverterFunction', which has no cute class yet.")

  @staticmethod
  @overload(builtins.type, builtins.type, object, THIS, THIS)
  def registerConverterImpl(
      fromClass: type,
      toClass: type,
      converter: Callable,
      fromType: QMetaType,
      toType: QMetaType,
  ) -> bool:
    """
    Teaches Qt to convert a value of one type to another by a converter
    as Qt itself keeps one, as Qt's template 'bool
    QMetaType::registerConverterImpl<From, To>(ConverterFunction
    converter, QMetaType fromType, QMetaType toType)' does, the inner
    step of 'registerConverter': the two classes come first, as
    'registerConverter' has them, so 'registerConverterImpl(From, To,
    converter, fromType, toType)'. Written by hand, on the hand ritual
    of 'registerConverter'.

    The converter is Qt's 'ConverterFunction', a function of two
    addresses. Qt calls it with the address of the value to convert,
    which it only reads, and the address of a value of the type converted
    to, which Qt made already and the converter writes; it gives True
    where it converted and False where it could not. 'registerConverter'
    is this with the reading and the writing done. What the converter
    raises is raised where Python was, by 'Rituals.keepException', and so
    is 'TypeError' where it gives anything but True or False. It is held
    until 'unregisterConverterFunction' of the two types.

    C++ uses 'From' and 'To' for one thing: to take the converter back
    when the program ends, once for each pair of them. Python notes them
    with the converter it holds, and checks them against nothing, as
    C++.

    Qt's own words:
    https://doc.qt.io/qt-6/qmetatype.html#registerConverterImpl

    Parameters
    ----------

    fromClass : type
      The class C++ names 'From'.

    toClass : type
      The class C++ names 'To'.

    converter : Callable
      Called with the two addresses, each an int; gives True or False.

    fromType : QMetaType
      The type converted from.

    toType : QMetaType
      The type converted to.

    Returns
    -------

    bool
      False where Qt has a converter for the pair already, as Qt says;
      the converter is then not held.

    Raises
    ------

    TypeException
      'converter' cannot be called.

    TypeError
      'converter' does not take two arguments, which the C++ compiler
      refuses too. Nothing reaches Qt then.
    """
    if not callable(converter):
      raise TypeException('converter', converter, Callable)
    key = (fromType.id(), toType.id())
    call = QMetaType._createImplCall('converter', converter)
    done = Rituals.callFrom(
        'QtCore', 'ritual_cute_register_converter',
        CuteMixin._valueOf(fromType), CuteMixin._valueOf(toType),
        ctypes.cast(call, ctypes.c_void_p).value,
        (key[0] << 32) | (key[1] & 0xFFFFFFFF))
    if not done:
      #  Qt keeps the converter it had, and what Python holds for that
      #  one stays as it is: Qt still calls its function of C.
      return False
    held = (call, fromClass, toClass, toType, converter)
    QMetaType.__converters__[key] = held
    return True

  @staticmethod
  def _createImplCall(role: str, function: Callable) -> Any:
    """Gives the function of C Qt calls for a converter or a mutable view
    handed over as Qt keeps one, a function of two addresses: it calls
    'function' with the address of the value and that of the value to
    write, and gives Qt its answer, True or False. What 'function'
    raises is kept by 'Rituals.keepException', and so is 'TypeError' for
    an answer that is neither; Qt is then told False. 'role' names what
    it is in the errors. A function that cannot take two addresses is
    refused with 'TypeError' here, as the C++ compiler refuses one that
    is no 'ConverterFunction'. Written by hand, for
    'registerConverterImpl' and 'registerMutableViewImpl', which hold
    what this gives for as long as Qt may call it."""
    import inspect
    try:
      signature = inspect.signature(function)
    except (TypeError, ValueError):
      #  A function Python cannot read the parameters of is taken.
      signature = None
    if signature is not None:
      try:
        signature.bind(0, 0)
      except TypeError as typeError:
        infoSpec = """Qt calls the %s with two addresses, which it does
        not take: %s."""
        info = infoSpec % (role, typeError)
        raise TypeError(' '.join(info.split())) from typeError

    def callForQt(number: int, source: int, target: int) -> bool:
      """Calls the function for Qt; 'number' is not needed here."""
      try:
        answer = function(source, target)
        if answer is True or answer is False:
          return answer
        infoSpec = """The %s Qt called gave %r, and Qt has to be told
        True, for done, or False."""
        raise TypeError(' '.join((infoSpec % (role, answer)).split()))
      except BaseException as exception:
        Rituals.keepException(exception)
        return False

    return QMetaType.__converter_shape__(callForQt)

  @staticmethod
  @overload(builtins.type, builtins.type, object)
  def registerMutableView(
      fromClass: type,
      toClass: type,
      function: Callable,
  ) -> bool:
    """
    Teaches Qt to view a value of 'fromClass' as one of 'toClass' by a
    function of Python, as Qt's templates 'bool
    QMetaType::registerMutableView<From, To>(To (From::*function)())' and
    'registerMutableView<From, To>(UnaryFunction)' do with a function of
    C++. A member function names both types in C++; Python names them as
    arguments, as 'registerConverter' does: 'registerMutableView(QFileInfo,
    str, QFileInfo.fileName)', or the same with any callable. Written by
    hand.

    Qt calls the function with the value itself, where it is, and not
    with a copy: what the function changes through it is changed for Qt,
    which is what makes the view mutable. It is a cute object of
    'fromClass' that stands for the value until the function returns, or,
    for bool, int and float, the 'ctypes' number there ('c_bool', 'c_int',
    'c_double'), whose 'value' reads and writes it; for one of
    cutienator's sized numbers, the 'ctypes' number of its width and
    sign, as 'c_uint' for 'quint32'. Qt takes what the function gives as
    'toClass' (by 'QVariant.fromValue', so 'int' and 'str' do for numbers
    and text). A whole number given for int, C++'s 'int', or for a sized
    number has to fit it: C++ would cut it short, Python raises
    'OverflowError'. What the function raises is raised where Python was,
    by 'Rituals.keepException'. The function is held until
    'unregisterMutableViewFunction' of the two types. 'QMetaType.view'
    and 'QVariant.view' then go through it.

    Qt's own words:
    https://doc.qt.io/qt-6/qmetatype.html#registerMutableView

    Parameters
    ----------

    fromClass : type
      The class of the value Qt hands the function, as 'From': a cute
      class, bool, int, float, or one of cutienator's sized numbers, as
      'quint32', for the number of C++ of that width and sign.

    toClass : type
      The class of what the function gives, as 'To': as 'fromClass', and
      also str, bytes, list, dict or an enum of Qt, of which the function
      gives a member.

    function : Callable
      Called with the value of 'fromClass' in place; gives a 'toClass'.

    Returns
    -------

    bool
      False where Qt has a mutable view for the pair already, as Qt says;
      the function is then not held.

    Raises
    ------

    TypeError
      What the C++ compiler refuses: both types are Qt's own built-in
      ones, where Qt wants at least one custom type, or 'toClass' is a
      QObject class, which C++ cannot assign. Also where 'fromClass' is
      text, bytes, a list, a dict or an enum, which Python has no object
      in place for, and where a class has no QMetaType; see 'fromType'.

    TypeException
      'function' cannot be called.
    """
    from ..cute import CuteNumber
    from . import QObject
    if not callable(function):
      raise TypeException('function', function, Callable)
    plain = (str, bytes, list, dict)
    if fromClass in plain or issubclass(fromClass, (CuteNum, CuteFlags)):
      infoSpec = """Python has no '%s' in place for a mutable view to
      change: 'registerConverter' takes a copy of one."""
      raise TypeError(' '.join((infoSpec % fromClass.__name__).split()))
    if issubclass(toClass, QObject):
      infoSpec = """A mutable view gives a value Qt assigns, and C++
      cannot assign a QObject as '%s'."""
      raise TypeError(' '.join((infoSpec % toClass.__name__).split()))
    found = []
    for cls in (fromClass, toClass):
      if issubclass(cls, CuteNumber) and cls.__qt_type__ is not None:
        #  One of cutienator's sized numbers: the number of C++ of that
        #  width and sign, by the name Qt's meta-types give it.
        found.append(QMetaType(Rituals.callFrom(
            'QtCore', 'ritual_cute_type_id', cls.__qt_type__.encode())))
      else:
        found.append(QMetaType.fromType(cls))
    fromType, toType = found
    key = (fromType.id(), toType.id())
    custom = QMetaType.Type.User.value
    if key[0] < custom and key[1] < custom:
      infoSpec = """QMetaType::registerMutableView: At least one of the
      types must be a custom type, and '%s' and '%s' are Qt's own."""
      info = infoSpec % (fromType.name(), toType.name())
      raise TypeError(' '.join(info.split()))
    call = QMetaType.__converter_shape__(QMetaType._viewForQt)
    done = Rituals.callFrom(
        'QtCore', 'ritual_cute_register_mutable_view',
        CuteMixin._valueOf(fromType), CuteMixin._valueOf(toType),
        ctypes.cast(call, ctypes.c_void_p).value,
        (key[0] << 32) | (key[1] & 0xFFFFFFFF))
    if not done:
      #  Qt keeps the view it had, and what Python holds for that one
      #  stays as it is.
      return False
    held = (call, fromClass, toClass, toType, function)
    QMetaType.__mutable_views__[key] = held
    return True

  @staticmethod
  def _findPlace(cls: type, address: int) -> Any:
    """Gives what stands for the value of 'cls' at an address, in place:
    the 'ctypes' number there for bool, int, float and cutienator's sized
    numbers, the cute object of a QObject, and else a new cute object of
    'cls' that owns nothing and is good as long as the value is there.
    Written by hand, for 'registerMutableView'."""
    from ..cute import CuteNumber
    from ..cute._signal import SIZED
    from . import QObject
    numbers = {
        bool: ctypes.c_bool, int: ctypes.c_int, float: ctypes.c_double}
    if cls in numbers:
      return numbers[cls].from_address(address)
    if issubclass(cls, CuteNumber):
      return SIZED[cls.__qt_type__].from_address(address)
    if issubclass(cls, QObject):
      return QObject._cuteAt(address)
    return cls._cuteInside(address, None)

  @staticmethod
  def _viewForQt(number: int, source: int, target: int) -> bool:
    """Views for Qt by the function of Python 'registerMutableView' holds
    under the number: hands it the value at 'source' in place, and writes
    what it gives at 'target', a value of the type viewed as that Qt made
    already. A whole number given for C++'s 'int' or for a sized number
    is made that size first, which raises 'OverflowError' for what it
    cannot hold; a member given for its enum goes as its number. What the
    function raises is kept by 'Rituals.keepException'. Written by
    hand."""
    from ..cute import CuteJoin, CuteNumber, qint32
    from . import QVariant
    try:
      key = (number >> 32, number & 0xFFFFFFFF)
      held = QMetaType.__mutable_views__.get(key, None)
      if held is None:
        return False
      _, fromClass, toClass, toType, function = held
      made = function(QMetaType._findPlace(fromClass, source))
      if made is None:
        infoSpec = """The mutable view to '%s' gave None, and Qt has to
        be given a value of it."""
        raise TypeError(' '.join((infoSpec % toClass.__name__).split()))
      if issubclass(toClass, (CuteNum, CuteFlags)):
        #  A member of the enum the view gives, or a join of members of
        #  its flags, is handed to Qt as its number, which Qt makes the
        #  enum of. A member of another enum is not, as in C++.
        if isinstance(made, toClass):
          made = made.value
        elif isinstance(made, CuteJoin) and issubclass(toClass, CuteFlags):
          made = made.value
      elif isinstance(made, int) and not isinstance(made, bool):
        #  A whole number of Python has no size. Where the view gives
        #  one of a size, it is made that size here, which refuses what
        #  the size cannot hold; Qt would cut it short without a word.
        if toClass is int:
          made = qint32(made)
        elif issubclass(toClass, CuteNumber):
          made = toClass(made)
      made = QVariant.fromValue(made)
      if made.typeId() != key[1] and not made.convert(toType):
        infoSpec = """The mutable view to '%s' gave a '%s', which Qt
        cannot convert to it."""
        info = infoSpec % (toClass.__name__, made.typeName())
        raise TypeError(' '.join(info.split()))
      toType.destruct(target)
      toType.construct(target, made.constData())
      return True
    except BaseException as exception:
      Rituals.keepException(exception)
      return False

  @staticmethod
  def registerMutableViewFunction(*__, **_) -> Never:
    """
    Qt's 'bool QMetaType::registerMutableViewFunction(const
    MutableViewFunction &f, QMetaType from, QMetaType to)': names
    'QMetaType::MutableViewFunction', which has no cute class yet.
    """
    raise NotImplementedError(
        "'QMetaType.registerMutableViewFunction' has no cute function yet. "
        "Qt's 'bool QMetaType::registerMutableViewFunction(const "
        "MutableViewFunction &f, QMetaType from, QMetaType to)': names "
        "'QMetaType::MutableViewFunction', which has no cute class yet.")

  @staticmethod
  @overload(builtins.type, builtins.type, object, THIS, THIS)
  def registerMutableViewImpl(
      fromClass: type,
      toClass: type,
      view: Callable,
      fromType: QMetaType,
      toType: QMetaType,
  ) -> bool:
    """
    Teaches Qt to view a value of one type as one of another by a view as
    Qt itself keeps one, as Qt's template 'bool
    QMetaType::registerMutableViewImpl<From, To>(MutableViewFunction
    view, QMetaType fromType, QMetaType toType)' does, the inner step of
    'registerMutableView': the two classes come first, as
    'registerMutableView' has them, so 'registerMutableViewImpl(From, To,
    view, fromType, toType)'. Written by hand, on the hand ritual of
    'registerMutableView'.

    The view is Qt's 'MutableViewFunction', a function of two addresses.
    Qt calls it with the address of the value viewed, which it may
    change, and the address of a value of the type viewed as, which Qt
    made already and the view writes; it gives True where it did and
    False where it could not. 'registerMutableView' is this with the
    reading and the writing done. What the view raises is raised where
    Python was, by 'Rituals.keepException', and so is 'TypeError' where
    it gives anything but True or False. It is held until
    'unregisterMutableViewFunction' of the two types.

    C++ uses 'From' and 'To' for one thing: to take the view back when
    the program ends, once for each pair of them. Python notes them with
    the view it holds, and checks them against nothing, as C++.

    Qt's own words:
    https://doc.qt.io/qt-6/qmetatype.html#registerMutableViewImpl

    Parameters
    ----------

    fromClass : type
      The class C++ names 'From'.

    toClass : type
      The class C++ names 'To'.

    view : Callable
      Called with the two addresses, each an int; gives True or False.

    fromType : QMetaType
      The type of the value viewed.

    toType : QMetaType
      The type it is viewed as.

    Returns
    -------

    bool
      False where Qt has a mutable view for the pair already, as Qt says;
      the view is then not held.

    Raises
    ------

    TypeException
      'view' cannot be called.

    TypeError
      'view' does not take two arguments, which the C++ compiler refuses
      too. Nothing reaches Qt then.
    """
    if not callable(view):
      raise TypeException('view', view, Callable)
    key = (fromType.id(), toType.id())
    call = QMetaType._createImplCall('mutable view', view)
    done = Rituals.callFrom(
        'QtCore', 'ritual_cute_register_mutable_view',
        CuteMixin._valueOf(fromType), CuteMixin._valueOf(toType),
        ctypes.cast(call, ctypes.c_void_p).value,
        (key[0] << 32) | (key[1] & 0xFFFFFFFF))
    if not done:
      #  Qt keeps the view it had, and what Python holds for that one
      #  stays as it is.
      return False
    held = (call, fromClass, toClass, toType, view)
    QMetaType.__mutable_views__[key] = held
    return True

  @staticmethod
  @overload(object, THIS)
  def registerNormalizedTypedef(
      normalizedTypeName: QByteArray,
      type: QMetaType,
  ) -> None:
    """
    Calls Qt's 'void QMetaType::registerNormalizedTypedef(const ::QByteArray
    &normalizedTypeName, QMetaType type)': teaches Qt a second name for the
    type, so that 'fromName' of that name gives it. Qt keeps the first type
    given a name, and does nothing for a type that is not valid. Written by
    hand: '::QByteArray' is Qt's QByteArray, the cute 'QByteArray', named
    from outside every namespace, which RitualGenerator took for a class of
    its own.

    Qt's own words:
    https://doc.qt.io/qt-6/qmetatype.html#registerNormalizedTypedef

    Parameters
    ----------

    normalizedTypeName : QByteArray
      Passed on as a value: Qt reads the C++ QByteArray, which stays
      Python's own. Qt takes it as it is, so it is to be written as
      'QMetaObject.normalizedType' writes a name.

    type : QMetaType
      Passed on as a value: Qt reads the C++ QMetaType, which stays Python's
      own.

    Raises
    ------

    TypeException
      'normalizedTypeName' is no QByteArray, bytes included, as C++ takes
      none for a '::QByteArray' here. Nothing reaches C++ then.
    """
    #  Brought in here, and the name checked here: QMetaType has a member
    #  'QByteArray' of its enum 'Type', so its class body cannot name the
    #  class QByteArray in '@overload' (by hand, 2026-12-07).
    from . import QByteArray
    if not isinstance(normalizedTypeName, QByteArray):
      raise TypeException(
          'normalizedTypeName', normalizedTypeName, QByteArray)
    #  void QMetaType::registerNormalizedTypedef(const ::QByteArray
    #      &normalizedTypeName, QMetaType type)
    Rituals.callFrom(
        'QtCore',
        'ritual_ZN9QMetaType25registerNormalizedTypedefERK10QByteArrayS_',
        CuteMixin._valueOf(normalizedTypeName), CuteMixin._valueOf(type),
    )


#  Qt's 'QList<QMetaType>': the list of QMetaType, which 'QList[QMetaType]'
#  gives. It is made here, so that there is one as soon as there can be a
#  QMetaType.
QList.createSpecialization(
    QMetaType, 'value',
    make='ritual_list_make_QMetaType',
    add='ritual_list_add_QMetaType',
    size='ritual_list_size_QMetaType',
    at='ritual_list_at_QMetaType',
    drop='ritual_list_drop_QMetaType',
)


#  Qt's 'QHash<QMetaType, QString>', which 'QHash[QMetaType, str]' gives. It
#  is completed here, in the file of the class whose rituals it has.
QHash.createSpecialization(
    QMetaType, str, 'text',
    keyCrossing='value',
    make='ritual_map_make_QHash_QMetaType_QString',
    put='ritual_map_put_QHash_QMetaType_QString',
    size='ritual_map_size_QHash_QMetaType_QString',
    key='ritual_map_key_QHash_QMetaType_QString',
    value='ritual_map_value_QHash_QMetaType_QString',
    has='ritual_map_has_QHash_QMetaType_QString',
    get='ritual_map_get_QHash_QMetaType_QString',
    drop='ritual_map_drop_QHash_QMetaType_QString',
)
