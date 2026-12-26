"""
QMetaType binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCore/qmetatype.h, Qt 6.12.0. Changes made here are lost, save
#  'fromType', '_findCuteHolder', 'registerConverter', '_convertForQt',
#  'registerMutableView', '_findPlace', '_viewForQt',
#  'unregisterConverterFunction', 'unregisterMutableViewFunction', written by
#  hand on 2026-12-06, 'registerNormalizedTypedef', written by hand on
#  2026-12-07 and again on 2026-12-15, and 'registerConverterFunction',
#  '_convertFunctionForQt', 'registerMutableViewFunction',
#  '_viewFunctionForQt', '_heldFunctionFor', written by hand on 2026-12-12,
#  and 'isRegistered', 'isValid', written by hand on 2026-12-17, and
#  'fromType', '_findCuteHolder', written by hand on 2026-12-17, and
#  'create', 'destroy', 'construct', 'destruct', 'convert', 'view',
#  'compare', 'equals', 'save', 'load', 'debugStream', '_cuteHeld',
#  '_cuteMadeByQt', written by hand on 2026-12-19, and 'fromType',
#  '_ownOfMembers', written by hand on 2026-12-26 (the ledger's P343), and
#  kept by hand; see bin/dev_tooling/by_hand.txt.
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
from . import QHash, QList, Qt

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
  so far, 46 names in all: 'type', 'typeName', 'sizeOf', 'typeFlags',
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
  'unregisterMetaType', 'registerNormalizedTypedef'. It can be made from
  Python, in 4 ways; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'int QMetaType::type(const ::QByteArray &typeName)': names
    '::QByteArray', which has no cute class yet.
  - Qt's 'bool QMetaType::registerConverterFunction(const ConverterFunction
    &f, QMetaType from, QMetaType to)': its ritual takes a std::function of
    C++, which Python has none of; written by hand, on the hand ritual of
    'registerConverter'.
  - Qt's 'bool QMetaType::registerMutableViewFunction(const
    MutableViewFunction &f, QMetaType from, QMetaType to)': the same; written
    by hand, on the hand ritual of 'registerMutableView'.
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
  - Qt's 'registerConverterFunction' and 'registerMutableViewFunction' are
    written by hand: the std::function of C++ is any callable of Python,
    called with the two addresses Qt hands it, as numbers, and giving a
    bool; see each.
  - Qt's 'registerNormalizedTypedef' is written by hand: its
    '::QByteArray' is the cute 'QByteArray'.
  - Qt's templates choosing a type at the call, 'fromType',
    'registerConverter', are written by hand: the type is an argument, as
    'fromType<QColor>()' is 'fromType(QColor)'.
  - Qt's template taking its types from a function of a class,
    'registerMutableView', is written by hand: the two types are arguments
    before the function, as 'registerConverter' has them, so
    'registerMutableView(From, To, function)'.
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
      Memory Qt reads as an object of the type, without a look. For a type of
      plain values (numbers, QPoint, QSize, a pointer...): any object with
      the buffer protocol, as bytes, a bytearray, a memoryview or an
      array.array, of at least 'sizeOf()' bytes of the type; a smaller one is
      refused. For a type Qt copies, moves and removes by code of its own
      (QString, QList...), only the address of one Qt made is taken, as an
      int ('QMetaType.create()' gives one), and memory of Python is refused.
      An int is taken as an address and passed on as it is, as in C++. None
      is taken as no address: Qt then makes an object of its own. May be left
      out, as in Qt: it is then None.

    Returns
    -------

    Optional[int]
      The address Qt gave back, a 'void *', as a number; None when Qt gave
      back no address.

    Raises
    ------

    TypeError
      Memory of Python where Qt takes an object of a type it copies, moves
      and removes by code of its own, or of a type Qt does not know: only an
      address Qt gave is taken there.

    ValueError
      The memory holds fewer bytes than the type, or None is given where Qt
      reads or writes it without a look.
    """
    #  void *QMetaType::create(int type, const void *copy)
    copy = CuteMixin._memoryOf(copy, None, False)
    QMetaType(type)._cuteHeld(copy, 'QMetaType::create', 'copy')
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
      Memory Qt reads as an object of the type, without a look. For a type of
      plain values (numbers, QPoint, QSize, a pointer...): any object with
      the buffer protocol, as bytes, a bytearray, a memoryview or an
      array.array, of at least 'sizeOf()' bytes of the type; a smaller one is
      refused. For a type Qt copies, moves and removes by code of its own
      (QString, QList...), only the address of one Qt made is taken, as an
      int ('QMetaType.create()' gives one), and memory of Python is refused.
      An int is taken as an address and passed on as it is, as in C++. None
      is taken as no address: Qt then makes an object of its own. May be left
      out, as in Qt: it is then None.

    Returns
    -------

    Optional[int]
      The address Qt gave back, a 'void *', as a number; None when Qt gave
      back no address.

    Raises
    ------

    TypeError
      Memory of Python where Qt takes an object of a type it copies, moves
      and removes by code of its own, or of a type Qt does not know: only an
      address Qt gave is taken there.

    ValueError
      The memory holds fewer bytes than the type, or None is given where Qt
      reads or writes it without a look.
    """
    #  void *QMetaType::create(const void *copy) const
    copy = self._memoryOf(copy, None, False)
    self._cuteHeld(copy, 'QMetaType::create', 'copy')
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
      The address of an object Qt made, as an int, as 'create()' gives one:
      Qt reads and changes it by code of its own without a look, so memory of
      Python is refused. An int is passed on as it is, as in C++. None is
      taken as no address: Qt looks for it.

    Raises
    ------

    TypeError
      Memory of Python where Qt removes an object it made: only the address
      Qt gave is taken there.
    """
    #  void QMetaType::destroy(int type, void *data)
    data = CuteMixin._memoryOf(data, None, True)
    QMetaType._cuteMadeByQt(
        data, 'QMetaType::destroy', 'data', 'an object', True)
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
      The address of an object Qt made, as an int, as 'create()' gives one:
      Qt reads and changes it by code of its own without a look, so memory of
      Python is refused. An int is passed on as it is, as in C++. None is
      taken as no address: Qt looks for it.

    Raises
    ------

    TypeError
      Memory of Python where Qt removes an object it made: only the address
      Qt gave is taken there.
    """
    #  void QMetaType::destroy(void *data) const
    data = self._memoryOf(data, None, True)
    QMetaType._cuteMadeByQt(
        data, 'QMetaType::destroy', 'data', 'an object', True)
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
      Memory Qt writes into, without a look, as a new object of the type. For
      a type of plain values (numbers, QPoint, QSize, a pointer...): a
      writable object with the buffer protocol, as a bytearray, a writable
      memoryview or an array.array, of at least 'sizeOf()' bytes of the type;
      a smaller one is refused. For a type Qt copies, moves and removes by
      code of its own (QString, QList...), only the address of one Qt made is
      taken, as an int ('QMetaType.create()' gives one), and memory of Python
      is refused. An int is taken as an address and passed on as it is, as in
      C++. None is taken as no address: Qt looks for it.

    copy : object
      Memory Qt reads as an object of the type, without a look. For a type of
      plain values (numbers, QPoint, QSize, a pointer...): any object with
      the buffer protocol, as bytes, a bytearray, a memoryview or an
      array.array, of at least 'sizeOf()' bytes of the type; a smaller one is
      refused. For a type Qt copies, moves and removes by code of its own
      (QString, QList...), only the address of one Qt made is taken, as an
      int ('QMetaType.create()' gives one), and memory of Python is refused.
      An int is taken as an address and passed on as it is, as in C++. None
      is taken as no address: Qt then makes an object of its own.

    Returns
    -------

    Optional[int]
      The address Qt gave back, a 'void *', as a number; None when Qt gave
      back no address.

    Raises
    ------

    TypeError
      Memory of Python where Qt takes an object of a type it copies, moves
      and removes by code of its own, or of a type Qt does not know: only an
      address Qt gave is taken there.

    ValueError
      The memory holds fewer bytes than the type, or None is given where Qt
      reads or writes it without a look.
    """
    #  void *QMetaType::construct(int type, void *where, const void *copy)
    where = CuteMixin._memoryOf(where, None, True)
    copy = CuteMixin._memoryOf(copy, None, False)
    kind = QMetaType(type)
    kind._cuteHeld(where, 'QMetaType::construct', 'where')
    kind._cuteHeld(copy, 'QMetaType::construct', 'copy')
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
      Memory Qt writes into, without a look, as a new object of the type. For
      a type of plain values (numbers, QPoint, QSize, a pointer...): a
      writable object with the buffer protocol, as a bytearray, a writable
      memoryview or an array.array, of at least 'sizeOf()' bytes of the type;
      a smaller one is refused. For a type Qt copies, moves and removes by
      code of its own (QString, QList...), only the address of one Qt made is
      taken, as an int ('QMetaType.create()' gives one), and memory of Python
      is refused. An int is taken as an address and passed on as it is, as in
      C++. None is taken as no address: Qt looks for it.

    copy : object
      Memory Qt reads as an object of the type, without a look. For a type of
      plain values (numbers, QPoint, QSize, a pointer...): any object with
      the buffer protocol, as bytes, a bytearray, a memoryview or an
      array.array, of at least 'sizeOf()' bytes of the type; a smaller one is
      refused. For a type Qt copies, moves and removes by code of its own
      (QString, QList...), only the address of one Qt made is taken, as an
      int ('QMetaType.create()' gives one), and memory of Python is refused.
      An int is taken as an address and passed on as it is, as in C++. None
      is taken as no address: Qt then makes an object of its own. May be left
      out, as in Qt: it is then None.

    Returns
    -------

    Optional[int]
      The address Qt gave back, a 'void *', as a number; None when Qt gave
      back no address.

    Raises
    ------

    TypeError
      Memory of Python where Qt takes an object of a type it copies, moves
      and removes by code of its own, or of a type Qt does not know: only an
      address Qt gave is taken there.

    ValueError
      The memory holds fewer bytes than the type, or None is given where Qt
      reads or writes it without a look.
    """
    #  void *QMetaType::construct(void *where, const void *copy) const
    where = self._memoryOf(where, None, True)
    copy = self._memoryOf(copy, None, False)
    self._cuteHeld(where, 'QMetaType::construct', 'where')
    self._cuteHeld(copy, 'QMetaType::construct', 'copy')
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
      Memory Qt reads as an object of the type, without a look. For a type of
      plain values (numbers, QPoint, QSize, a pointer...): any object with
      the buffer protocol, as bytes, a bytearray, a memoryview or an
      array.array, of at least 'sizeOf()' bytes of the type; a smaller one is
      refused. For a type Qt copies, moves and removes by code of its own
      (QString, QList...), only the address of one Qt made is taken, as an
      int ('QMetaType.create()' gives one), and memory of Python is refused.
      An int is taken as an address and passed on as it is, as in C++. None
      is taken as no address: Qt looks for it.

    Raises
    ------

    TypeError
      Memory of Python where Qt takes an object of a type it copies, moves
      and removes by code of its own, or of a type Qt does not know: only an
      address Qt gave is taken there.

    ValueError
      The memory holds fewer bytes than the type, or None is given where Qt
      reads or writes it without a look.
    """
    #  void QMetaType::destruct(int type, void *where)
    where = CuteMixin._memoryOf(where, None, True)
    QMetaType(type)._cuteHeld(where, 'QMetaType::destruct', 'where')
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
      Memory Qt reads as an object of the type, without a look. For a type of
      plain values (numbers, QPoint, QSize, a pointer...): any object with
      the buffer protocol, as bytes, a bytearray, a memoryview or an
      array.array, of at least 'sizeOf()' bytes of the type; a smaller one is
      refused. For a type Qt copies, moves and removes by code of its own
      (QString, QList...), only the address of one Qt made is taken, as an
      int ('QMetaType.create()' gives one), and memory of Python is refused.
      An int is taken as an address and passed on as it is, as in C++. None
      is taken as no address: Qt looks for it.

    Raises
    ------

    TypeError
      Memory of Python where Qt takes an object of a type it copies, moves
      and removes by code of its own, or of a type Qt does not know: only an
      address Qt gave is taken there.

    ValueError
      The memory holds fewer bytes than the type, or None is given where Qt
      reads or writes it without a look.
    """
    #  void QMetaType::destruct(void *data) const
    data = self._memoryOf(data, None, True)
    self._cuteHeld(data, 'QMetaType::destruct', 'data')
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

  @overload()
  @overload(WAIT['Qt.Disambiguated_t'])
  def isRegistered(self, type: Optional[Qt.Disambiguated_t] = None) -> bool:
    """
    Calls Qt's 'bool QMetaType::isRegistered(Qt::Disambiguated_t a0) const'.

    Qt's own words: https://doc.qt.io/qt-6/qmetatype.html#isRegistered

    Parameters
    ----------

    type : Optional[Qt.Disambiguated_t]
      The tag by which Qt tells two functions of one name apart in C++. It
      says nothing, and is left out, as in C++.
    """
    if type is None:
      from . import Qt
      type = Qt.Disambiguated_t()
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
      Memory Qt reads as an object of the type it is converted from, without
      a look. For a type of plain values (numbers, QPoint, QSize, a
      pointer...): any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array, of at least 'sizeOf()' bytes
      of the type; a smaller one is refused. For a type Qt copies, moves and
      removes by code of its own (QString, QList...), only the address of one
      Qt made is taken, as an int ('QMetaType.create()' gives one), and
      memory of Python is refused. An int is taken as an address and passed
      on as it is, as in C++. None is refused: Qt reads there without a look.

    toType : QMetaType
      Passed on as a value: Qt reads the C++ QMetaType, which stays Python's
      own.

    to : object
      Memory Qt writes into, without a look, as an object of the type it is
      converted to that is there. For a type of plain values (numbers,
      QPoint, QSize, a pointer...): a writable object with the buffer
      protocol, as a bytearray, a writable memoryview or an array.array, of
      at least 'sizeOf()' bytes of the type; a smaller one is refused. For a
      type Qt copies, moves and removes by code of its own (QString,
      QList...), only the address of one Qt made is taken, as an int
      ('QMetaType.create()' gives one), and memory of Python is refused. An
      int is taken as an address and passed on as it is, as in C++. None is
      refused: Qt writes there without a look.

    Raises
    ------

    TypeError
      Memory of Python where Qt takes an object of a type it copies, moves
      and removes by code of its own, or of a type Qt does not know: only an
      address Qt gave is taken there.

    ValueError
      The memory holds fewer bytes than the type, or None is given where Qt
      reads or writes it without a look.
    """
    #  bool QMetaType::convert(QMetaType fromType, const void *from,
    #      QMetaType toType, void *to)
    from_ = CuteMixin._memoryOf(from_, None, False)
    to = CuteMixin._memoryOf(to, None, True)
    fromType._cuteHeld(from_, 'QMetaType::convert', 'from_', False)
    toType._cuteHeld(to, 'QMetaType::convert', 'to', False)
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
      Memory Qt reads as an object of the type it is converted from, without
      a look. For a type of plain values (numbers, QPoint, QSize, a
      pointer...): any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array, of at least 'sizeOf()' bytes
      of the type; a smaller one is refused. For a type Qt copies, moves and
      removes by code of its own (QString, QList...), only the address of one
      Qt made is taken, as an int ('QMetaType.create()' gives one), and
      memory of Python is refused. An int is taken as an address and passed
      on as it is, as in C++. None is refused: Qt reads there without a look.

    fromTypeId : int
      Passed on as it is.

    to : object
      Memory Qt writes into, without a look, as an object of the type it is
      converted to that is there. For a type of plain values (numbers,
      QPoint, QSize, a pointer...): a writable object with the buffer
      protocol, as a bytearray, a writable memoryview or an array.array, of
      at least 'sizeOf()' bytes of the type; a smaller one is refused. For a
      type Qt copies, moves and removes by code of its own (QString,
      QList...), only the address of one Qt made is taken, as an int
      ('QMetaType.create()' gives one), and memory of Python is refused. An
      int is taken as an address and passed on as it is, as in C++. None is
      refused: Qt writes there without a look.

    toTypeId : int
      Passed on as it is.

    Raises
    ------

    TypeError
      Memory of Python where Qt takes an object of a type it copies, moves
      and removes by code of its own, or of a type Qt does not know: only an
      address Qt gave is taken there.

    ValueError
      The memory holds fewer bytes than the type, or None is given where Qt
      reads or writes it without a look.
    """
    #  bool QMetaType::convert(const void *from, int fromTypeId, void *to,
    #      int toTypeId)
    from_ = CuteMixin._memoryOf(from_, None, False)
    to = CuteMixin._memoryOf(to, None, True)
    fromKind = QMetaType(fromTypeId)
    toKind = QMetaType(toTypeId)
    fromKind._cuteHeld(from_, 'QMetaType::convert', 'from_', False)
    toKind._cuteHeld(to, 'QMetaType::convert', 'to', False)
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
      Memory Qt reads as an object of 'fromType', without a look. For a type
      of plain values (numbers, QPoint, QSize, a pointer...): any object with
      the buffer protocol, as bytes, a bytearray, a memoryview or an
      array.array, of at least 'sizeOf()' bytes of the type; a smaller one is
      refused. For a type Qt copies, moves and removes by code of its own
      (QString, QList...), only the address of one Qt made is taken, as an
      int ('QMetaType.create()' gives one), and memory of Python is refused.
      An int is taken as an address and passed on as it is, as in C++. None
      is refused: Qt reads there without a look.

    toType : QMetaType
      Passed on as a value: Qt reads the C++ QMetaType, which stays Python's
      own.

    to : object
      Memory Qt writes into, without a look, as a view, an object of
      'toType'. For a type of plain values (numbers, QPoint, QSize, a
      pointer...): a writable object with the buffer protocol, as a
      bytearray, a writable memoryview or an array.array, of at least
      'sizeOf()' bytes of the type; a smaller one is refused. For a type Qt
      copies, moves and removes by code of its own (QString, QList...), only
      the address of one Qt made is taken, as an int ('QMetaType.create()'
      gives one), and memory of Python is refused. An int is taken as an
      address and passed on as it is, as in C++. None is refused: Qt writes
      there without a look.

    Raises
    ------

    TypeError
      Memory of Python where Qt takes an object of a type it copies, moves
      and removes by code of its own, or of a type Qt does not know: only an
      address Qt gave is taken there.

    ValueError
      The memory holds fewer bytes than the type, or None is given where Qt
      reads or writes it without a look.
    """
    #  bool QMetaType::view(QMetaType fromType, void *from, QMetaType toType,
    #      void *to)
    from_ = CuteMixin._memoryOf(from_, None, True)
    to = CuteMixin._memoryOf(to, None, True)
    fromType._cuteHeld(from_, 'QMetaType::view', 'from_', False)
    toType._cuteHeld(to, 'QMetaType::view', 'to', False)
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
    #  The function of Python 'registerConverter' or
    #  'registerConverterFunction' held for the pair goes too, now that Qt
    #  holds it no more (by hand, 2026-12-06 and 2026-12-12).
    QMetaType.__converters__.pop((from_.id(), to.id()), None)
    QMetaType.__converter_functions__.pop((from_.id(), to.id()), None)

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
    #  The function of Python 'registerMutableView' or
    #  'registerMutableViewFunction' held for the pair goes too, now that
    #  Qt holds it no more (by hand, 2026-12-06 and 2026-12-12).
    QMetaType.__mutable_views__.pop((from_.id(), to.id()), None)
    QMetaType.__mutable_view_functions__.pop((from_.id(), to.id()), None)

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

  #  Each function of Python 'registerConverterFunction' gave Qt, by the
  #  numbers of its two types: the function of C Qt holds the address of,
  #  and the function of Python. Held until 'unregisterConverterFunction'
  #  (by hand, 2026-12-12).
  __converter_functions__ = dict()  # type: Dict[Tuple[int, int], Tuple]

  #  Each function of Python 'registerMutableViewFunction' gave Qt, held
  #  the same way, until 'unregisterMutableViewFunction' (by hand,
  #  2026-12-12).
  __mutable_view_functions__ = dict()  # type: Dict[Tuple[int, int], Tuple]

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  @overload(WAIT['Qt.Disambiguated_t'])
  def isValid(self, a0: Optional[Qt.Disambiguated_t] = None) -> bool:
    """
    Calls Qt's 'bool QMetaType::isValid(Qt::Disambiguated_t a0) const'.

    Qt's own words: https://doc.qt.io/qt-6/qmetatype.html#isValid

    Parameters
    ----------

    a0 : Optional[Qt.Disambiguated_t]
      The tag by which Qt tells two functions of one name apart in C++. It
      says nothing, and is left out, as in C++.
    """
    if a0 is None:
      from . import Qt
      a0 = Qt.Disambiguated_t()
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
      Memory Qt reads as an object of the type, without a look. For a type of
      plain values (numbers, QPoint, QSize, a pointer...): any object with
      the buffer protocol, as bytes, a bytearray, a memoryview or an
      array.array, of at least 'sizeOf()' bytes of the type; a smaller one is
      refused. For a type Qt copies, moves and removes by code of its own
      (QString, QList...), only the address of one Qt made is taken, as an
      int ('QMetaType.create()' gives one), and memory of Python is refused.
      An int is taken as an address and passed on as it is, as in C++. None
      is taken as no address: Qt looks for it.

    rhs : object
      Memory Qt reads as an object of the type, without a look. For a type of
      plain values (numbers, QPoint, QSize, a pointer...): any object with
      the buffer protocol, as bytes, a bytearray, a memoryview or an
      array.array, of at least 'sizeOf()' bytes of the type; a smaller one is
      refused. For a type Qt copies, moves and removes by code of its own
      (QString, QList...), only the address of one Qt made is taken, as an
      int ('QMetaType.create()' gives one), and memory of Python is refused.
      An int is taken as an address and passed on as it is, as in C++. None
      is taken as no address: Qt looks for it.

    Returns
    -------

    QPartialOrdering
      A new cute QPartialOrdering around the copy Qt gave back. Python owns
      it.

    Raises
    ------

    TypeError
      Memory of Python where Qt takes an object of a type it copies, moves
      and removes by code of its own, or of a type Qt does not know: only an
      address Qt gave is taken there.

    ValueError
      The memory holds fewer bytes than the type, or None is given where Qt
      reads or writes it without a look.
    """
    #  QPartialOrdering QMetaType::compare(const void *lhs, const void *rhs)
    #      const
    lhs = self._memoryOf(lhs, None, False)
    rhs = self._memoryOf(rhs, None, False)
    self._cuteHeld(lhs, 'QMetaType::compare', 'lhs')
    self._cuteHeld(rhs, 'QMetaType::compare', 'rhs')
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
      Memory Qt reads as an object of the type, without a look. For a type of
      plain values (numbers, QPoint, QSize, a pointer...): any object with
      the buffer protocol, as bytes, a bytearray, a memoryview or an
      array.array, of at least 'sizeOf()' bytes of the type; a smaller one is
      refused. For a type Qt copies, moves and removes by code of its own
      (QString, QList...), only the address of one Qt made is taken, as an
      int ('QMetaType.create()' gives one), and memory of Python is refused.
      An int is taken as an address and passed on as it is, as in C++. None
      is taken as no address: Qt looks for it.

    rhs : object
      Memory Qt reads as an object of the type, without a look. For a type of
      plain values (numbers, QPoint, QSize, a pointer...): any object with
      the buffer protocol, as bytes, a bytearray, a memoryview or an
      array.array, of at least 'sizeOf()' bytes of the type; a smaller one is
      refused. For a type Qt copies, moves and removes by code of its own
      (QString, QList...), only the address of one Qt made is taken, as an
      int ('QMetaType.create()' gives one), and memory of Python is refused.
      An int is taken as an address and passed on as it is, as in C++. None
      is taken as no address: Qt looks for it.

    typeId : int
      Passed on as it is.

    Returns
    -------

    Tuple[bool, int]
      What Qt gave back. Then what Qt left in 'result'.

    Raises
    ------

    TypeError
      Memory of Python where Qt takes an object of a type it copies, moves
      and removes by code of its own, or of a type Qt does not know: only an
      address Qt gave is taken there.

    ValueError
      The memory holds fewer bytes than the type, or None is given where Qt
      reads or writes it without a look.
    """
    #  bool QMetaType::compare(const void *lhs, const void *rhs, int typeId,
    #      int *result)
    lhs = CuteMixin._memoryOf(lhs, None, False)
    rhs = CuteMixin._memoryOf(rhs, None, False)
    kind = QMetaType(typeId)
    kind._cuteHeld(lhs, 'QMetaType::compare', 'lhs')
    kind._cuteHeld(rhs, 'QMetaType::compare', 'rhs')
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
      Memory Qt reads as an object of the type, without a look. For a type of
      plain values (numbers, QPoint, QSize, a pointer...): any object with
      the buffer protocol, as bytes, a bytearray, a memoryview or an
      array.array, of at least 'sizeOf()' bytes of the type; a smaller one is
      refused. For a type Qt copies, moves and removes by code of its own
      (QString, QList...), only the address of one Qt made is taken, as an
      int ('QMetaType.create()' gives one), and memory of Python is refused.
      An int is taken as an address and passed on as it is, as in C++. None
      is taken as no address: Qt looks for it.

    rhs : object
      Memory Qt reads as an object of the type, without a look. For a type of
      plain values (numbers, QPoint, QSize, a pointer...): any object with
      the buffer protocol, as bytes, a bytearray, a memoryview or an
      array.array, of at least 'sizeOf()' bytes of the type; a smaller one is
      refused. For a type Qt copies, moves and removes by code of its own
      (QString, QList...), only the address of one Qt made is taken, as an
      int ('QMetaType.create()' gives one), and memory of Python is refused.
      An int is taken as an address and passed on as it is, as in C++. None
      is taken as no address: Qt looks for it.

    Raises
    ------

    TypeError
      Memory of Python where Qt takes an object of a type it copies, moves
      and removes by code of its own, or of a type Qt does not know: only an
      address Qt gave is taken there.

    ValueError
      The memory holds fewer bytes than the type, or None is given where Qt
      reads or writes it without a look.
    """
    #  bool QMetaType::equals(const void *lhs, const void *rhs) const
    lhs = self._memoryOf(lhs, None, False)
    rhs = self._memoryOf(rhs, None, False)
    self._cuteHeld(lhs, 'QMetaType::equals', 'lhs')
    self._cuteHeld(rhs, 'QMetaType::equals', 'rhs')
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
      Memory Qt reads as an object of the type, without a look. For a type of
      plain values (numbers, QPoint, QSize, a pointer...): any object with
      the buffer protocol, as bytes, a bytearray, a memoryview or an
      array.array, of at least 'sizeOf()' bytes of the type; a smaller one is
      refused. For a type Qt copies, moves and removes by code of its own
      (QString, QList...), only the address of one Qt made is taken, as an
      int ('QMetaType.create()' gives one), and memory of Python is refused.
      An int is taken as an address and passed on as it is, as in C++. None
      is taken as no address: Qt looks for it.

    rhs : object
      Memory Qt reads as an object of the type, without a look. For a type of
      plain values (numbers, QPoint, QSize, a pointer...): any object with
      the buffer protocol, as bytes, a bytearray, a memoryview or an
      array.array, of at least 'sizeOf()' bytes of the type; a smaller one is
      refused. For a type Qt copies, moves and removes by code of its own
      (QString, QList...), only the address of one Qt made is taken, as an
      int ('QMetaType.create()' gives one), and memory of Python is refused.
      An int is taken as an address and passed on as it is, as in C++. None
      is taken as no address: Qt looks for it.

    typeId : int
      Passed on as it is.

    Returns
    -------

    Tuple[bool, int]
      What Qt gave back. Then what Qt left in 'result'.

    Raises
    ------

    TypeError
      Memory of Python where Qt takes an object of a type it copies, moves
      and removes by code of its own, or of a type Qt does not know: only an
      address Qt gave is taken there.

    ValueError
      The memory holds fewer bytes than the type, or None is given where Qt
      reads or writes it without a look.
    """
    #  bool QMetaType::equals(const void *lhs, const void *rhs, int typeId,
    #      int *result)
    lhs = CuteMixin._memoryOf(lhs, None, False)
    rhs = CuteMixin._memoryOf(rhs, None, False)
    kind = QMetaType(typeId)
    kind._cuteHeld(lhs, 'QMetaType::equals', 'lhs')
    kind._cuteHeld(rhs, 'QMetaType::equals', 'rhs')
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

  def isCopyConstructible(self) -> bool:
    """
    Calls Qt's 'bool QMetaType::isCopyConstructible() const'.

    Qt's own words: https://doc.qt.io/qt-6/qmetatype.html#isCopyConstructible
    """
    #  bool QMetaType::isCopyConstructible() const
    return self.uglySide.call('ritual_ZNK9QMetaType19isCopyConstructibleEv')

  def isMoveConstructible(self) -> bool:
    """
    Calls Qt's 'bool QMetaType::isMoveConstructible() const'.

    Qt's own words: https://doc.qt.io/qt-6/qmetatype.html#isMoveConstructible
    """
    #  bool QMetaType::isMoveConstructible() const
    return self.uglySide.call('ritual_ZNK9QMetaType19isMoveConstructibleEv')

  def isDestructible(self) -> bool:
    """
    Calls Qt's 'bool QMetaType::isDestructible() const'.

    Qt's own words: https://doc.qt.io/qt-6/qmetatype.html#isDestructible
    """
    #  bool QMetaType::isDestructible() const
    return self.uglySide.call('ritual_ZNK9QMetaType14isDestructibleEv')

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
      Memory Qt reads as an object of the type, without a look. For a type of
      plain values (numbers, QPoint, QSize, a pointer...): any object with
      the buffer protocol, as bytes, a bytearray, a memoryview or an
      array.array, of at least 'sizeOf()' bytes of the type; a smaller one is
      refused. For a type Qt copies, moves and removes by code of its own
      (QString, QList...), only the address of one Qt made is taken, as an
      int ('QMetaType.create()' gives one), and memory of Python is refused.
      An int is taken as an address and passed on as it is, as in C++. None
      is taken as no address: Qt looks for it.

    Raises
    ------

    TypeError
      Memory of Python where Qt takes an object of a type it copies, moves
      and removes by code of its own, or of a type Qt does not know: only an
      address Qt gave is taken there.

    ValueError
      The memory holds fewer bytes than the type, or None is given where Qt
      reads or writes it without a look.
    """
    #  bool QMetaType::save(QDataStream &stream, const void *data) const
    data = self._memoryOf(data, None, False)
    self._cuteHeld(data, 'QMetaType::save', 'data')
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
      Memory Qt reads as an object of the type, without a look. For a type of
      plain values (numbers, QPoint, QSize, a pointer...): any object with
      the buffer protocol, as bytes, a bytearray, a memoryview or an
      array.array, of at least 'sizeOf()' bytes of the type; a smaller one is
      refused. For a type Qt copies, moves and removes by code of its own
      (QString, QList...), only the address of one Qt made is taken, as an
      int ('QMetaType.create()' gives one), and memory of Python is refused.
      An int is taken as an address and passed on as it is, as in C++. None
      is taken as no address: Qt looks for it.

    Raises
    ------

    TypeError
      Memory of Python where Qt takes an object of a type it copies, moves
      and removes by code of its own, or of a type Qt does not know: only an
      address Qt gave is taken there.

    ValueError
      The memory holds fewer bytes than the type, or None is given where Qt
      reads or writes it without a look.
    """
    #  bool QMetaType::save(QDataStream &stream, int type, const void *data)
    data = CuteMixin._memoryOf(data, None, False)
    QMetaType(type)._cuteHeld(data, 'QMetaType::save', 'data')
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
      Memory Qt writes into, without a look, as an object of the type. For a
      type of plain values (numbers, QPoint, QSize, a pointer...): a writable
      object with the buffer protocol, as a bytearray, a writable memoryview
      or an array.array, of at least 'sizeOf()' bytes of the type; a smaller
      one is refused. For a type Qt copies, moves and removes by code of its
      own (QString, QList...), only the address of one Qt made is taken, as
      an int ('QMetaType.create()' gives one), and memory of Python is
      refused. An int is taken as an address and passed on as it is, as in
      C++. None is taken as no address: Qt looks for it.

    Raises
    ------

    TypeError
      Memory of Python where Qt takes an object of a type it copies, moves
      and removes by code of its own, or of a type Qt does not know: only an
      address Qt gave is taken there.

    ValueError
      The memory holds fewer bytes than the type, or None is given where Qt
      reads or writes it without a look.
    """
    #  bool QMetaType::load(QDataStream &stream, void *data) const
    data = self._memoryOf(data, None, True)
    self._cuteHeld(data, 'QMetaType::load', 'data')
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
      Memory Qt writes into, without a look, as an object of the type. For a
      type of plain values (numbers, QPoint, QSize, a pointer...): a writable
      object with the buffer protocol, as a bytearray, a writable memoryview
      or an array.array, of at least 'sizeOf()' bytes of the type; a smaller
      one is refused. For a type Qt copies, moves and removes by code of its
      own (QString, QList...), only the address of one Qt made is taken, as
      an int ('QMetaType.create()' gives one), and memory of Python is
      refused. An int is taken as an address and passed on as it is, as in
      C++. None is taken as no address: Qt looks for it.

    Raises
    ------

    TypeError
      Memory of Python where Qt takes an object of a type it copies, moves
      and removes by code of its own, or of a type Qt does not know: only an
      address Qt gave is taken there.

    ValueError
      The memory holds fewer bytes than the type, or None is given where Qt
      reads or writes it without a look.
    """
    #  bool QMetaType::load(QDataStream &stream, int type, void *data)
    data = CuteMixin._memoryOf(data, None, True)
    QMetaType(type)._cuteHeld(data, 'QMetaType::load', 'data')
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
    Calls Qt's 'QMetaType::QMetaType(const QMetaType &other)' at once, as C++
    does: Qt reads what it is handed as it is now.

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
    self._getUglySide()

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  DOMAIN SPECIFIC  # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def _cuteHeld(
      self,
      given: Tuple[Optional[int], Any],
      function: str,
      name: str,
      empty: bool = True,
  ) -> None:
    """
    Looks whether what a function hands Qt as an object of this type can
    be one: Qt reads or writes it there without a look. Of a type holding
    addresses Qt alone makes (as QString or QList, which Qt copies, moves
    and removes by code of its own), memory of Python is no such object:
    only an address Qt gave is taken there. Memory of Python for a type of
    plain values holds at least 'sizeOf()' bytes; a pointer, as
    'QObject*', is one, as the address in it is the program's word, as an
    int is. An address given as an int is the program's word, as in C++.
    Written by hand on 2026-12-19 (the ledger's P186), on his word:
    "trusting only addresses from Qt".

    Parameters
    ----------

    given : Tuple[Optional[int], Any]
      What '_memoryOf' gave: the address, and what holds the memory.

    function : str
      The function of Qt, as 'QMetaType::create', for the words of the
      error.

    name : str
      The name of the parameter, for the words of the error.

    empty : bool
      Whether Qt looks for None, no address, itself; otherwise it reads or
      writes there without a look, and None is refused.

    Raises
    ------

    TypeError
      Memory of Python for a type holding addresses Qt alone makes, or for
      a type Qt does not know.

    ValueError
      The memory holds fewer bytes than the type, None is given where Qt
      reads or writes without a look, or the number is no address.
    """
    address, made = given
    if made is None:
      if address is not None or empty:
        CuteMixin._anAddress(address)
        return
      infoSpec = """Qt's '%s' reads or writes '%s' without a look, and
      None was given: hand it the address of an object."""
      raise ValueError(' '.join((infoSpec % (function, name)).split()))
    if not self.isValid() or self.sizeOf() <= 0:
      infoSpec = """Qt's '%s' takes '%s' as an object of a type Qt does
      not know, so what it reads there cannot be looked at: hand it an
      address as an int."""
      raise TypeError(' '.join((infoSpec % (function, name)).split()))
    flag = QMetaType.TypeFlag
    flags = self.flags()
    for each in (flag.NeedsDestruction, flag.NeedsCopyConstruction,
                 flag.NeedsMoveConstruction):
      if each in flags:
        infoSpec = """Qt's '%s' takes '%s' as a '%s', which holds
        addresses Qt alone makes, and memory of Python is no such object:
        hand it the address of one Qt made, as an int, as
        'QMetaType.create()' gives."""
        info = infoSpec % (function, name, self.name())
        raise TypeError(' '.join(info.split()))
    if isinstance(made, bytes):
      size = len(made)
    else:
      size = ctypes.sizeof(made)
    need = self.sizeOf()
    if size >= need:
      return
    infoSpec = """Qt's '%s' reads or writes '%s' as a '%s' of %d bytes
    without a look, and the memory holds %d: hand it as much."""
    info = infoSpec % (function, name, self.name(), need, size)
    raise ValueError(' '.join(info.split()))

  @staticmethod
  def _cuteMadeByQt(
      given: Tuple[Optional[int], Any],
      function: str,
      name: str,
      what: str,
      empty: bool = False,
  ) -> None:
    """
    Looks whether what a function hands Qt as an object Qt made, as a
    container, an iterator or an object Qt is to remove, is an address: Qt
    reads, changes or removes it by code of its own without a look, so
    only an address Qt gave is taken there, and memory of Python is
    refused. An address given as an int is the program's word, as in C++.
    Written by hand on 2026-12-19 (the ledger's P186), on his word:
    "trusting only addresses from Qt".

    Parameters
    ----------

    given : Tuple[Optional[int], Any]
      What '_memoryOf' gave: the address, and what holds the memory.

    function : str
      The function of Qt, as 'QMetaContainer::size', for the words of the
      error.

    name : str
      The name of the parameter, for the words of the error.

    what : str
      What Qt takes there, as 'a container', for the words of the error.

    empty : bool
      Whether Qt looks for None, no address, itself; otherwise it reads
      there without a look, and None is refused.

    Raises
    ------

    TypeError
      Memory of Python was given.

    ValueError
      None is given where Qt reads without a look.
    """
    address, made = given
    if made is not None:
      infoSpec = """Qt's '%s' takes '%s' as %s Qt made, and memory of
      Python is none: hand it the address Qt gave for it, as an int."""
      info = infoSpec % (function, name, what)
      raise TypeError(' '.join(info.split()))
    if address is None and not empty:
      infoSpec = """Qt's '%s' reads '%s' as %s without a look, and None
      was given: hand it the address Qt gave for one."""
      info = infoSpec % (function, name, what)
      raise ValueError(' '.join(info.split()))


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
      Memory Qt reads as an object of the type, without a look. For a type of
      plain values (numbers, QPoint, QSize, a pointer...): any object with
      the buffer protocol, as bytes, a bytearray, a memoryview or an
      array.array, of at least 'sizeOf()' bytes of the type; a smaller one is
      refused. For a type Qt copies, moves and removes by code of its own
      (QString, QList...), only the address of one Qt made is taken, as an
      int ('QMetaType.create()' gives one), and memory of Python is refused.
      An int is taken as an address and passed on as it is, as in C++. None
      is refused: Qt reads there without a look.

    Raises
    ------

    TypeError
      Memory of Python where Qt takes an object of a type it copies, moves
      and removes by code of its own, or of a type Qt does not know: only an
      address Qt gave is taken there.

    ValueError
      The memory holds fewer bytes than the type, or None is given where Qt
      reads or writes it without a look.
    """
    #  bool QMetaType::debugStream(QDebug &dbg, const void *rhs)
    rhs = self._memoryOf(rhs, None, False)
    self._cuteHeld(rhs, 'QMetaType::debugStream', 'rhs', False)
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
      Memory Qt reads as an object of the type, without a look. For a type of
      plain values (numbers, QPoint, QSize, a pointer...): any object with
      the buffer protocol, as bytes, a bytearray, a memoryview or an
      array.array, of at least 'sizeOf()' bytes of the type; a smaller one is
      refused. For a type Qt copies, moves and removes by code of its own
      (QString, QList...), only the address of one Qt made is taken, as an
      int ('QMetaType.create()' gives one), and memory of Python is refused.
      An int is taken as an address and passed on as it is, as in C++. None
      is refused: Qt reads there without a look.

    typeId : int
      Passed on as it is.

    Raises
    ------

    TypeError
      Memory of Python where Qt takes an object of a type it copies, moves
      and removes by code of its own, or of a type Qt does not know: only an
      address Qt gave is taken there.

    ValueError
      The memory holds fewer bytes than the type, or None is given where Qt
      reads or writes it without a look.
    """
    #  bool QMetaType::debugStream(QDebug &dbg, const void *rhs, int typeId)
    rhs = CuteMixin._memoryOf(rhs, None, False)
    QMetaType(typeId)._cuteHeld(rhs, 'QMetaType::debugStream', 'rhs', False)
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
      own = QMetaType._ownOfMembers(cls)
      if own is not None:
        return own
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
    #  Those of a specialization itself: a class Qt builds on a list, as
    #  QPolygon, has a QMetaType of its own.
    rituals = (vars(holder).get('__list_rituals__', None)
               or vars(holder).get('__map_rituals__', None)
               or vars(holder).get('__set_rituals__', None))
    if rituals:
      #  'ritual_list_make_QUrl' -> 'ritual_list_meta_type_QUrl'.
      from ..cute import CuteContainer
      ritualName = CuteContainer.getMetaRitual(
          rituals['make'], 'meta_type')
    else:
      ritualName = 'ritual_meta_type_%s' % (
          vars(holder)['__qt_class__'].replace('::', '_'))
    address = Rituals.callFrom(partName, ritualName)
    return QMetaType._cuteOwning(address)

  @staticmethod
  def _ownOfMembers(cls: type) -> Optional[QMetaType]:
    """
    Gives the QMetaType of an enumerating class no meta-object of Qt knows
    and Qt has an operator for all the same that writes a member to a QDebug,
    as 'QAudio.Error': a ritual has the compiler fill it in, as for a class.
    None for any other, as nearly all are. Written by hand on 2026-12-26 (the
    ledger's P343).
    """
    partName = CuteMixin._findPartOf(cls)
    if partName is None:
      return None
    names = [cls.getSpaceName() or '', *cls.__qualname__.split('.')]
    ritualName = 'ritual_meta_type_%s' % '_'.join(filter(None, names))
    if ritualName not in Rituals.getSigils(partName):
      return None
    return QMetaType._cuteOwning(Rituals.callFrom(partName, ritualName))

  @staticmethod
  def _findCuteHolder(cls: type) -> type:
    """Gives the nearest class of 'cls' that stands for a class of Qt:
    itself, for a cute class or a specialization, else the nearest cute
    class it is built on. Written by hand, for 'fromType'.

    Raises
    ------

    TypeError
      'cls' is built on no class of Qt."""
    for holder in getattr(cls, '_mainOrder', lambda: cls.__mro__)():
      if '__qt_class__' in vars(holder):
        return holder
      if any(getattr(holder, name, None) for name in (
          '__list_rituals__', '__map_rituals__', '__set_rituals__')):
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
      made = QVariant._ofQt(made)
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
  @overload(object, THIS, THIS)
  def registerConverterFunction(
      f: Callable,
      from_: QMetaType,
      to: QMetaType,
  ) -> bool:
    """
    Calls Qt's 'bool QMetaType::registerConverterFunction(const
    ConverterFunction &f, QMetaType from, QMetaType to)' with a function
    of Python for 'f'. Written by hand on 2026-12-12, on the ritual
    written by hand for 'registerConverter',
    'ritual_cute_register_converter', which hands Qt a std::function
    calling a function of C: the ritual RitualGenerator writes takes a
    std::function of C++ itself, which Python has none of.

    Qt's 'QMetaType::ConverterFunction' is 'std::function<bool(const void
    *src, void *target)>', and so is 'f': Qt calls it with where the value
    of 'from' is and where the value of 'to' is, a value Qt made already,
    each an address as a number (None for none), and takes its answer,
    True where it wrote the converted value at 'target'. It works on the
    bytes of the two values, as a function of C++ does; 'registerConverter'
    hands a function the values themselves. What 'f' raises, and an
    answer that is no bool, is raised where Python was, by
    'Rituals.keepException', and Qt is told False. 'f' is held until
    'unregisterConverterFunction' of the two types.

    Qt's own words:
    https://doc.qt.io/qt-6/qmetatype.html#registerConverterFunction

    Parameters
    ----------

    f : Callable
      Called as 'f(src, target)', with two numbers, and gives a bool.

    from_ : QMetaType
      The type converted from. Qt reads the C++ QMetaType, which stays
      Python's own.

    to : QMetaType
      The type converted to, as 'from_'.

    Returns
    -------

    bool
      False where Qt has a converter for the pair already, as Qt says;
      'f' is then not held.

    Raises
    ------

    TypeException
      'f' cannot be called. Nothing reaches C++ then.
    """
    #  bool QMetaType::registerConverterFunction(const ConverterFunction &f,
    #      QMetaType from, QMetaType to)
    if not callable(f):
      raise TypeException('f', f, Callable)
    key = (from_.id(), to.id())
    call = QMetaType.__converter_shape__(QMetaType._convertFunctionForQt)
    done = Rituals.callFrom(
        'QtCore', 'ritual_cute_register_converter',
        CuteMixin._valueOf(from_), CuteMixin._valueOf(to),
        ctypes.cast(call, ctypes.c_void_p).value,
        (key[0] << 32) | (key[1] & 0xFFFFFFFF))
    if not done:
      #  Qt keeps the converter it had, and what Python holds for that
      #  one stays as it is: Qt still calls its function of C.
      return False
    QMetaType.__converter_functions__[key] = (call, f)
    return True

  @staticmethod
  def _heldFunctionFor(
      held: Dict[Tuple[int, int], Tuple],
      number: Optional[int],
      source: Optional[int],
      target: Optional[int],
  ) -> bool:
    """Calls for Qt the function of Python 'registerConverterFunction' or
    'registerMutableViewFunction' holds under the number in 'held', with
    the two addresses, and gives its answer. What it raises, and an
    answer that is no bool, is kept by 'Rituals.keepException', and Qt
    is told False. Written by hand on 2026-12-12."""
    try:
      #  A number of 0, of two types that are not valid, comes from C as
      #  None, as any address of 0 does.
      number = number or 0
      key = (number >> 32, number & 0xFFFFFFFF)
      found = held.get(key, None)
      if found is None:
        return False
      answer = found[1](source, target)
      if not isinstance(answer, bool):
        raise TypeException('answer', answer, bool)
      return answer
    except BaseException as exception:
      Rituals.keepException(exception)
      return False

  @staticmethod
  def _convertFunctionForQt(
      number: Optional[int],
      source: Optional[int],
      target: Optional[int],
  ) -> bool:
    """Converts for Qt by the function of Python
    'registerConverterFunction' holds under the number; see
    '_heldFunctionFor'. Written by hand on 2026-12-12."""
    return QMetaType._heldFunctionFor(
        QMetaType.__converter_functions__, number, source, target)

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
      made = QVariant._ofQt(made)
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
  @overload(object, THIS, THIS)
  def registerMutableViewFunction(
      f: Callable,
      from_: QMetaType,
      to: QMetaType,
  ) -> bool:
    """
    Calls Qt's 'bool QMetaType::registerMutableViewFunction(const
    MutableViewFunction &f, QMetaType from, QMetaType to)' with a function
    of Python for 'f'. Written by hand on 2026-12-12, on the ritual
    written by hand for 'registerMutableView',
    'ritual_cute_register_mutable_view', as 'registerConverterFunction'
    is on that of 'registerConverter'.

    Qt's 'QMetaType::MutableViewFunction' is 'std::function<bool(void
    *src, void *target)>', and so is 'f': Qt calls it with where the value
    of 'from' is, which it may change, and where the value of 'to' is, a
    value Qt made already, each an address as a number (None for none),
    and takes its answer, True where it wrote the view at 'target'. What
    'f' raises, and an answer that is no bool, is raised where Python
    was, by 'Rituals.keepException', and Qt is told False. 'f' is held
    until 'unregisterMutableViewFunction' of the two types.

    Qt's own words:
    https://doc.qt.io/qt-6/qmetatype.html#registerMutableViewFunction

    Parameters
    ----------

    f : Callable
      Called as 'f(src, target)', with two numbers, and gives a bool.

    from_ : QMetaType
      The type viewed. Qt reads the C++ QMetaType, which stays Python's
      own.

    to : QMetaType
      The type it is viewed as, as 'from_'.

    Returns
    -------

    bool
      False where Qt has a mutable view for the pair already, as Qt says;
      'f' is then not held.

    Raises
    ------

    TypeException
      'f' cannot be called. Nothing reaches C++ then.
    """
    #  bool QMetaType::registerMutableViewFunction(const MutableViewFunction
    #      &f, QMetaType from, QMetaType to)
    if not callable(f):
      raise TypeException('f', f, Callable)
    key = (from_.id(), to.id())
    call = QMetaType.__converter_shape__(QMetaType._viewFunctionForQt)
    done = Rituals.callFrom(
        'QtCore', 'ritual_cute_register_mutable_view',
        CuteMixin._valueOf(from_), CuteMixin._valueOf(to),
        ctypes.cast(call, ctypes.c_void_p).value,
        (key[0] << 32) | (key[1] & 0xFFFFFFFF))
    if not done:
      #  Qt keeps the view it had, and what Python holds for that one
      #  stays as it is.
      return False
    QMetaType.__mutable_view_functions__[key] = (call, f)
    return True

  @staticmethod
  def _viewFunctionForQt(
      number: Optional[int],
      source: Optional[int],
      target: Optional[int],
  ) -> bool:
    """Views for Qt by the function of Python
    'registerMutableViewFunction' holds under the number; see
    '_heldFunctionFor'. Written by hand on 2026-12-12."""
    return QMetaType._heldFunctionFor(
        QMetaType.__mutable_view_functions__, number, source, target)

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
    from ..cute import BytesLike
    normalizedTypeName = BytesLike.fit(QByteArray, normalizedTypeName)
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
