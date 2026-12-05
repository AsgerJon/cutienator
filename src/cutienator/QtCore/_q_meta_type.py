"""
QMetaType binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCore/qmetatype.h, Qt 6.12.0. Changes made here are lost.
from __future__ import annotations

import ctypes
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
  from typing import Never, Optional, Tuple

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
  so far, 47 names in all: 'type', 'typeName', 'sizeOf', 'typeFlags',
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
  'unregisterMetaType', 'iface', 'registerHelper'. It can be made from
  Python, in 4 ways; see '__init__'. The data members of Qt's QMetaType that
  Python can read are attributes, 1 in all: 'd_ptr'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void QMetaType::registerNormalizedTypedef(const ::QByteArray
    &normalizedTypeName, QMetaType type)': names '::QByteArray', which has no
    cute class yet.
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
  - Each name of Qt's QMetaType that has no cute function yet, 'fromType',
    'registerConverter', 'registerConverterFunction',
    'registerConverterImpl', 'registerMutableView',
    'registerMutableViewFunction', 'registerMutableViewImpl',
    'registerNormalizedTypedef', holds a function that raises
    'NotImplementedError', and its docstring says why.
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

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QMetaType'

  #  Qt's '~QMetaType()'. Naming it makes this a value class: Python owns
  #  every C++ QMetaType behind a cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN9QMetaTypeD1Ev'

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
  def fromType(*__, **_) -> Never:
    """
    Qt's 'QMetaType::fromType': a template: a pattern and no single function.
    """
    raise NotImplementedError(
        "'QMetaType.fromType' has no cute function yet. Qt's "
        "'QMetaType::fromType': a template: a pattern and no single "
        "function.")

  @staticmethod
  def registerConverter(*__, **_) -> Never:
    """
    Qt's 'QMetaType::registerConverter': a template: a pattern and no single
    function.
    """
    raise NotImplementedError(
        "'QMetaType.registerConverter' has no cute function yet. Qt's "
        "'QMetaType::registerConverter': a template: a pattern and no "
        "single function.")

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
  def registerConverterImpl(*__, **_) -> Never:
    """
    Qt's 'QMetaType::registerConverterImpl': a template: a pattern and no
    single function.
    """
    raise NotImplementedError(
        "'QMetaType.registerConverterImpl' has no cute function yet. Qt's "
        "'QMetaType::registerConverterImpl': a template: a pattern and no "
        "single function.")

  @staticmethod
  def registerMutableView(*__, **_) -> Never:
    """
    Qt's 'QMetaType::registerMutableView': a template: a pattern and no
    single function.
    """
    raise NotImplementedError(
        "'QMetaType.registerMutableView' has no cute function yet. Qt's "
        "'QMetaType::registerMutableView': a template: a pattern and no "
        "single function.")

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
  def registerMutableViewImpl(*__, **_) -> Never:
    """
    Qt's 'QMetaType::registerMutableViewImpl': a template: a pattern and no
    single function.
    """
    raise NotImplementedError(
        "'QMetaType.registerMutableViewImpl' has no cute function yet. Qt's "
        "'QMetaType::registerMutableViewImpl': a template: a pattern and no "
        "single function.")

  @staticmethod
  def registerNormalizedTypedef(*__, **_) -> Never:
    """
    Qt's 'void QMetaType::registerNormalizedTypedef(const ::QByteArray
    &normalizedTypeName, QMetaType type)': names '::QByteArray', which has no
    cute class yet.
    """
    raise NotImplementedError(
        "'QMetaType.registerNormalizedTypedef' has no cute function yet. "
        "Qt's 'void QMetaType::registerNormalizedTypedef(const ::QByteArray "
        "&normalizedTypeName, QMetaType type)': names '::QByteArray', which "
        "has no cute class yet.")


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
