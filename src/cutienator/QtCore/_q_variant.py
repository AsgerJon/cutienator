"""
QVariant binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCore/qvariant.h, Qt 6.12.0. Changes made here are lost, save
#  'fromValue', 'value', '_findConverted', '_findObject', '__cast_as__',
#  'emplace', 'fromStdVariant', written by hand on 2026-12-06, and
#  '_findInPlace', '_refuseUnsuitable', written by hand on 2026-12-08 (they
#  were typedData and verifySuitableForEmplace), and 'data_ptr',
#  'Private.get', 'Private.__doc__', and the docstring of the stub
#  'Private.hasAlwaysBeenAbleToUseInternalSpace', written by hand on
#  2026-12-12, and '__init__', '__doc__', written by hand on 2026-12-16, and
#  'fromValue', '__cast_as__', 'value', 'emplace', '_placeOf',
#  '_findInPlace', written by hand on 2026-12-17, and 'value', written by
#  hand on 2026-12-17, and 'fromMetaType', 'create', 'convert', 'view',
#  written by hand on 2026-12-19, and 'fromValue', '_ofQt', '__cast_as__',
#  '__carry_as__', written by hand on 2026-12-22, and '__reduce_ex__',
#  written by hand on 2026-12-22, and 'value', 'convert',
#  'toPersistentModelIndex', '_needModel', '_notePointed', '_findPointed',
#  written by hand on 2026-12-23, and '__lt__', '__le__', '__gt__', '__ge__',
#  '_heldBy', written by hand on 2026-12-23, and '__bool__', written by hand
#  on 2026-12-23, and 'toModelIndex', 'value', '_needModel', written by hand
#  on 2026-12-23, and '_findHalves', '_findIterable', 'value', written by
#  hand on 2026-12-26, and kept by hand; see bin/dev_tooling/by_hand.txt.
from __future__ import annotations

import ctypes
from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.keenum import Kee
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, CuteNum, MetaCute, WAIT
from ..occult import EndMark, IndexUgly, Rituals, Ugly
from . import QHash, QList, QMap, QMultiMap, QStringList

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, Never, Optional, Tuple

  from . import QBitArray, QByteArray, QChar, QDataStream, QDate, QDateTime
  from . import QEasingCurve, QJsonArray, QJsonDocument, QJsonObject
  from . import QJsonValue, QLatin1String, QLine, QLineF, QLocale, QMetaType
  from . import QModelIndex, QPartialOrdering, QPersistentModelIndex, QPoint
  from . import QPointF, QRect, QRectF, QRegularExpression, QSize, QSizeF
  from . import QDebug, QTime, QUrl, QUuid
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QBitArray = WAIT['QBitArray']
  QByteArray = WAIT['QByteArray']
  QChar = WAIT['QChar']
  QDataStream = WAIT['QDataStream']
  QDate = WAIT['QDate']
  QDateTime = WAIT['QDateTime']
  QDebug = WAIT['QDebug']
  QEasingCurve = WAIT['QEasingCurve']
  QJsonArray = WAIT['QJsonArray']
  QJsonDocument = WAIT['QJsonDocument']
  QJsonObject = WAIT['QJsonObject']
  QJsonValue = WAIT['QJsonValue']
  QLatin1String = WAIT['QLatin1String']
  QLine = WAIT['QLine']
  QLineF = WAIT['QLineF']
  QLocale = WAIT['QLocale']
  QMetaType = WAIT['QMetaType']
  QModelIndex = WAIT['QModelIndex']
  QPersistentModelIndex = WAIT['QPersistentModelIndex']
  QPoint = WAIT['QPoint']
  QPointF = WAIT['QPointF']
  QRect = WAIT['QRect']
  QRectF = WAIT['QRectF']
  QRegularExpression = WAIT['QRegularExpression']
  QSize = WAIT['QSize']
  QSizeF = WAIT['QSizeF']
  QTime = WAIT['QTime']
  QUrl = WAIT['QUrl']
  QUuid = WAIT['QUuid']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QVariant(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QVariant: a plain Python object standing in front of
  one C++ QVariant.

  C++ hands a QVariant around as a copy, so every C++ QVariant behind a cute
  one is Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QVariant that has a ritual and that Python can call
  so far, 67 names in all: 'swap', 'userType', 'typeId', 'typeName',
  'metaType', 'canConvert', 'convert', 'canView', 'isValid', 'isNull',
  'clear', 'detach', 'isDetached', 'toInt', 'toUInt', 'toLongLong',
  'toULongLong', 'toBool', 'toDouble', 'toFloat', 'toReal', 'toByteArray',
  'toBitArray', 'toString', 'toStringList', 'toChar', 'toDate', 'toTime',
  'toDateTime', 'toList', 'toMap', 'toHash', 'toPoint', 'toPointF', 'toRect',
  'toSize', 'toSizeF', 'toLine', 'toLineF', 'toRectF', 'toLocale',
  'toRegularExpression', 'toEasingCurve', 'toUuid', 'toUrl', 'toJsonValue',
  'toJsonObject', 'toJsonArray', 'toJsonDocument', 'toModelIndex',
  'toPersistentModelIndex', 'load', 'save', 'type', 'typeToName',
  'nameToType', 'data', 'constData', 'setValue', 'fromMetaType', 'compare',
  '__eq__', '__ne__', 'create', 'view', 'equals', 'data_ptr'. It can be made
  from Python, in 39 ways; see '__init__'. The data members of Qt's QVariant
  that Python can read are attributes, 1 in all: 'd'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QVariant::~QVariant()': the destructor: Python removes its C++
    QVariant by it, and has no other use for it.
  - Qt's 'QVariant::QVariant(float f)': takes in Python what
    'QVariant::QVariant(double d)' takes.
  - Qt's 'QVariant::QVariant(QBitArray &&bitarray)': takes a type Python has
    no way to hand over yet.
  - Qt's 'QVariant::QVariant(QByteArray &&bytearray)': takes a type Python
    has no way to hand over yet.
  - Qt's 'QVariant::QVariant(QDateTime &&datetime)': takes a type Python has
    no way to hand over yet.
  - Qt's 'QVariant::QVariant(QHash<QString, QVariant> &&hash)': takes a type
    Python has no way to hand over yet.
  - Qt's 'QVariant::QVariant(QJsonArray &&jsonArray)': takes a type Python
    has no way to hand over yet.
  - Qt's 'QVariant::QVariant(QJsonObject &&jsonObject)': takes a type Python
    has no way to hand over yet.
  - Qt's 'QVariant::QVariant(QList<QVariant> &&list)': takes a type Python
    has no way to hand over yet.
  - Qt's 'QVariant::QVariant(QLocale &&locale)': takes a type Python has no
    way to hand over yet.
  - Qt's 'QVariant::QVariant(QMap<QString, QVariant> &&map)': takes a type
    Python has no way to hand over yet.
  - Qt's 'QVariant::QVariant(QRegularExpression &&re)': takes a type Python
    has no way to hand over yet.
  - Qt's 'QVariant::QVariant(QString &&string)': takes a type Python has no
    way to hand over yet.
  - Qt's 'QVariant::QVariant(QStringList &&stringlist)': takes a type Python
    has no way to hand over yet.
  - Qt's 'QVariant::QVariant(QUrl &&url)': takes a type Python has no way to
    hand over yet.
  - Qt's 'QVariant::QVariant(QJsonValue &&jsonValue)': takes a type Python
    has no way to hand over yet.
  - Qt's 'QVariant::QVariant(QEasingCurve &&easing)': takes a type Python has
    no way to hand over yet.
  - Qt's 'QVariant::QVariant(QJsonDocument &&jsonDocument)': takes a type
    Python has no way to hand over yet.
  - Qt's 'QVariant::QVariant(QPersistentModelIndex &&modelIndex)': takes a
    type Python has no way to hand over yet.
  - Qt's 'QVariant &QVariant::operator=(const QVariant &other)': assignment:
    Python binds a name and has no operator for it.
  - Qt's 'QVariant::QVariant(QVariant &&other)': takes a type Python has no
    way to hand over yet.
  - Qt's 'QVariant &QVariant::operator=(QVariant &&other)': assignment:
    Python binds a name and has no operator for it.
  - Qt's 'const void *QVariant::data() const': takes in Python what 'void
    *QVariant::data()' takes.
  - Qt's 'void QVariant::setValue(QVariant &&avalue)': takes a type Python
    has no way to hand over yet.
  - Qt's 'QVariant::QVariant(std::in_place_t a0, QMetaType type)': takes a
    type Python has no way to hand over yet.
  - Qt's 'const DataPtr &QVariant::data_ptr() const': takes in Python what
    'DataPtr &QVariant::data_ptr()' takes.

  What has no ritual
  ------------------

  27 of the 170 functions Qt declares: 21 a template; 6 forbidden.

  What to expect
  --------------

  - The C++ QVariant is created at the first use, not by 'QVariant(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QVariant back gives a copy the ritual made for
    Python, in a new cute QVariant.
  - Qt's templates 'fromValue' and 'value' are written by hand:
    'QVariant.fromValue(color)', 'box.value()' for what the box holds as
    it is, 'box.value(QColor)' for it converted by Qt. A value is taken
    wherever Qt takes a QVariant, as C++ takes it by the class's
    'operator QVariant()'.
  - Qt's template 'emplace' is written by hand, on Qt's public 'swap' and
    'data': the class comes last, after what the new value is made of, as
    'emplace<QPoint>(3, 4)' is 'box.emplace(3, 4, QPoint)'. What the C++
    compiler refuses, a class that cannot be made of the arguments or
    whose values cannot be copied, is refused with 'TypeError', and the
    box keeps what it held.
  - Qt's template 'fromStdVariant' is written by hand, on 'fromValue': what a
    'std::variant' of C++ holds is in Python the value itself, so
    'QVariant.fromStdVariant(value)' takes the value, and None for the one
    that holds nothing.
  """

  #  The enums Qt writes inside QVariant, each a class in here as in C++, and
  #  the names Qt has for the combinations of its flags enums.

  class Type(CuteNum):
    """The enum 'QVariant::Type' of Qt, with the 60 names Qt gives in it."""

    Invalid = Kee[int](0)
    Bool = Kee[int](1)
    Int = Kee[int](2)
    UInt = Kee[int](3)
    LongLong = Kee[int](4)
    ULongLong = Kee[int](5)
    Double = Kee[int](6)
    Char = Kee[int](7)
    Map = Kee[int](8)
    List = Kee[int](9)
    String = Kee[int](10)
    StringList = Kee[int](11)
    ByteArray = Kee[int](12)
    BitArray = Kee[int](13)
    Date = Kee[int](14)
    Time = Kee[int](15)
    DateTime = Kee[int](16)
    Url = Kee[int](17)
    Locale = Kee[int](18)
    Rect = Kee[int](19)
    RectF = Kee[int](20)
    Size = Kee[int](21)
    SizeF = Kee[int](22)
    Line = Kee[int](23)
    LineF = Kee[int](24)
    Point = Kee[int](25)
    PointF = Kee[int](26)
    RegularExpression = Kee[int](44)
    Hash = Kee[int](28)
    EasingCurve = Kee[int](29)
    Uuid = Kee[int](30)
    ModelIndex = Kee[int](42)
    PersistentModelIndex = Kee[int](50)
    LastCoreType = Kee[int](63)
    Font = Kee[int](4096)
    Pixmap = Kee[int](4097)
    Brush = Kee[int](4098)
    Color = Kee[int](4099)
    Palette = Kee[int](4100)
    Image = Kee[int](4102)
    Polygon = Kee[int](4103)
    Region = Kee[int](4104)
    Bitmap = Kee[int](4105)
    Cursor = Kee[int](4106)
    KeySequence = Kee[int](4107)
    Pen = Kee[int](4108)
    TextLength = Kee[int](4109)
    TextFormat = Kee[int](4110)
    Transform = Kee[int](4112)
    Matrix4x4 = Kee[int](4113)
    Vector2D = Kee[int](4114)
    Vector3D = Kee[int](4115)
    Vector4D = Kee[int](4116)
    Quaternion = Kee[int](4117)
    PolygonF = Kee[int](4118)
    Icon = Kee[int](4101)
    LastGuiType = Kee[int](4119)
    SizePolicy = Kee[int](8192)
    UserType = Kee[int](65536)
    LastType = Kee[int](4294967295)

  #  The classes Qt writes inside QVariant, each a class in here as in C++.

  class Private(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QVariant::Private: a plain Python object standing
    in front of one C++ QVariant::Private.

    C++ hands a QVariant::Private around as a copy, so every C++
    QVariant::Private behind a cute one is Python's own: it is removed, by
    the ritual named in '__delete_ritual__', when the cute object goes.

    What exists
    -----------

    Every function of Qt's QVariant::Private that has a ritual and that
    Python can call so far, 3 names in all: 'storage', 'type', and 'get',
    written by hand on no ritual of its own. It can be made from Python, in
    2 ways; see '__init__'. The data members of Qt's
    QVariant::Private that Python can read are attributes, 3 in all:
    'is_shared', 'is_null', 'packedType'; see the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QVariant::Private::~Private()': the destructor: Python removes
      its C++ QVariant::Private by it, and has no other use for it.

    What has no ritual
    ------------------

    7 of the 12 functions Qt declares: 4 a template; 3 not a gap.

    What to expect
    --------------

    - The C++ QVariant::Private is created at the first use, not by
      'QVariant::Private(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QVariant::Private back gives a copy the ritual made
      for Python, in a new cute QVariant::Private.
    - Qt's function template 'get', which takes its type at the call, is
      written by hand, on 'storage', 'type' and Qt's QVariant: the type is
      an argument, as 'get<QColor>()' is 'get(QColor)'.
    - Each name of Qt's QVariant::Private that has no cute function yet,
      'hasAlwaysBeenAbleToUseInternalSpace', holds a function that raises
      'NotImplementedError', and its docstring says why and what would
      give it one.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QVariant::Private'

    #  Qt's '~QVariant::Private()'. Naming it makes this a value class:
    #  Python owns every C++ QVariant::Private behind a cute one, and removes
    #  it by this ritual.
    __delete_ritual__ = 'ritual_ZN8QVariant7PrivateD1Ev'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QVariant::Private, each read and written by
    #  rituals of its own. A member that is a value of a class is read in
    #  place: what reading it gives stands for the member itself, so a change
    #  made through it changes this object, as in C++. One that cannot be
    #  changed has no function writing it, and writing it is refused.
    is_shared = Field()
    is_null = Field()
    packedType = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @is_shared.GET
    def _getIs_shared(self) -> int:
      """
      Reads Qt's data member 'quintptr QVariant::Private::is_shared'.
      """
      #  reads the data member quintptr QVariant::Private::is_shared
      return self.uglySide.call('ritual_get_8QVariant7Private9is_shared')

    @is_null.GET
    def _getIs_null(self) -> int:
      """
      Reads Qt's data member 'quintptr QVariant::Private::is_null'.
      """
      #  reads the data member quintptr QVariant::Private::is_null
      return self.uglySide.call('ritual_get_8QVariant7Private7is_null')

    @packedType.GET
    def _getPackedType(self) -> int:
      """
      Reads Qt's data member 'quintptr QVariant::Private::packedType'.
      """
      #  reads the data member quintptr QVariant::Private::packedType
      return self.uglySide.call('ritual_get_8QVariant7Private10packedType')

    def storage(self) -> Optional[int]:
      """
      Calls Qt's 'const void *QVariant::Private::storage() const'.

      Qt's own words: https://doc.qt.io/qt-6/qvariant-private.html#storage

      Returns
      -------

      Optional[int]
        The address Qt gave back, a 'const void *', as a number; None when Qt
        gave back no address.
      """
      #  const void *QVariant::Private::storage() const
      return self.uglySide.call('ritual_ZNK8QVariant7Private7storageEv')

    def type(self) -> QMetaType:
      """
      Calls Qt's 'QMetaType QVariant::Private::type() const'.

      Qt's own words: https://doc.qt.io/qt-6/qvariant-private.html#type

      Returns
      -------

      QMetaType
        A new cute QMetaType around the copy Qt gave back. Python owns it.
      """
      #  QMetaType QVariant::Private::type() const
      address = self.uglySide.call('ritual_ZNK8QVariant7Private4typeEv')
      from . import QMetaType
      return QMetaType._cuteOwning(address)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @is_shared.SET
    def _setIs_shared(self, value: int) -> None:
      """
      Writes Qt's data member 'quintptr QVariant::Private::is_shared'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('is_shared', value, int)
      #  writes the data member quintptr QVariant::Private::is_shared
      self.uglySide.call('ritual_set_8QVariant7Private9is_shared', value)

    @is_null.SET
    def _setIs_null(self, value: int) -> None:
      """
      Writes Qt's data member 'quintptr QVariant::Private::is_null'. Anything
      but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('is_null', value, int)
      #  writes the data member quintptr QVariant::Private::is_null
      self.uglySide.call('ritual_set_8QVariant7Private7is_null', value)

    @packedType.SET
    def _setPackedType(self, value: int) -> None:
      """
      Writes Qt's data member 'quintptr QVariant::Private::packedType'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('packedType', value, int)
      #  writes the data member quintptr QVariant::Private::packedType
      self.uglySide.call('ritual_set_8QVariant7Private10packedType', value)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> Private:
      """
      Gives a new QVariant::Private made by Qt's copy constructor: a C++
      QVariant::Private of its own, which Python owns, holding what this one
      holds.
      """
      return QVariant.Private(self)

    def __deepcopy__(self, memo: dict) -> Private:
      """As '__copy__': C++ copies a QVariant::Private whole."""
      return QVariant.Private(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's 'QVariant::Private::Private()', which is
      called at the first use.

      Qt's own words: https://doc.qt.io/qt-6/qvariant-private.html#Private
      """
      #  QVariant::Private::Private()
      self._noteCreation(QVariant.Private, lambda: Rituals.callFrom(
          'QtCore', 'ritual_ZN8QVariant7PrivateC1Ev',
      ))

    @overload(THIS)
    def __init__(self, other: QVariant.Private) -> None:
      """
      Calls Qt's 'QVariant::Private::Private(const QVariant::Private &other)'
      at once, as C++ does: Qt reads what it is handed as it is now.

      Qt's own words: https://doc.qt.io/qt-6/qvariant-private.html#Private

      Parameters
      ----------

      other : QVariant.Private
        Passed on as a value: Qt reads the C++ QVariant::Private, which stays
        Python's own.
      """
      #  QVariant::Private::Private(const QVariant::Private &other)
      self._noteCreation(QVariant.Private, lambda: Rituals.callFrom(
          'QtCore', 'ritual_ZN8QVariant7PrivateC1ERKS0_',
          self._valueOf(other),
      ))
      self._getUglySide()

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

    def get(self, cls: type) -> Any:
      """
      Gives the value the QVariant::Private holds, as Qt's function
      template 'template <typename T> const T &QVariant::Private::get()
      const' does: 'get<QColor>()' is 'get(QColor)'. Written by hand on
      2026-12-12: a function template is no single function
      RitualGenerator can write a ritual for.

      Qt's 'get' reads the memory of the value, 'storage()', as a 'T' and
      checks nothing: asked for another type than the one held, C++ reads
      that memory as what it is not. Python refuses that: the type asked
      for must be the type held, 'type()', as 'QMetaType.fromType(cls)'
      names it. The value is then copied by Qt, by the QMetaType of the
      type held ('QVariant.fromMetaType(type(), storage())'), and given as
      'QVariant.value(cls)' gives it. Qt gives a reference to the value
      inside; Python gives a copy, as for every reference to a value Qt
      gives that cannot be changed.

      Qt's own words: Qt keeps the template out of its documentation.

      Parameters
      ----------

      cls : type
        The class asked for, as 'QMetaType.fromType' takes it: a cute class
        of a value, as QColor or 'QList[int]'; an enum of Qt; or bool, int
        (C++'s 'int'), float ('double'), str ('QString'), bytes
        ('QByteArray'), list ('QVariantList') or dict ('QVariantMap').

      Returns
      -------

      Any
        A copy of the value, as 'QVariant.value(cls)' gives it: a new cute
        object Python owns, or what Python has as its own.

      Raises
      ------

      TypeException
        'cls' is no class.

      TypeError
        The QVariant::Private holds nothing, or a value of another type
        than 'cls', or 'cls' is no class 'QMetaType.fromType' takes.
      """
      #  template <typename T> const T &QVariant::Private::get() const
      if not isinstance(cls, type):
        raise TypeException('cls', cls, type)
      from . import QMetaType
      wanted = QMetaType.fromType(cls)
      held = self.type()
      if not held.id():
        infoSpec = """The QVariant::Private holds nothing, so there is no
        '%s' to give."""
        raise TypeError(' '.join((infoSpec % cls.__name__).split()))
      if not held == wanted:
        infoSpec = """The QVariant::Private holds a value of the type
        '%s', and 'get' reads only the type held: '%s' is '%s' to Qt."""
        info = infoSpec % (held.name(), cls.__name__, wanted.name())
        raise TypeError(' '.join(info.split()))
      box = QVariant.fromMetaType(held, self.storage())
      return box.value(cls)

    @staticmethod
    def hasAlwaysBeenAbleToUseInternalSpace(*__, **_) -> Never:
      """
      Qt's 'template <typename T> static constexpr bool
      QVariant::Private::hasAlwaysBeenAbleToUseInternalSpace()': a
      template: a pattern and no single function. The compiler answers it
      for one type at a time, from what only the compiler knows of the
      type: 'QTypeInfo<T>::isRelocatable', its size and alignment,
      'std::is_scalar_v<T>', whether it is a QFlags or a container of Qt
      ('QtPrivate::IsQFlags', 'QtPrivate::qIsQtRelocatableContainer'), and
      'QMetaTypeId2<T>::IsBuiltIn' with the number of the type. Qt's
      QMetaType holds no flag for a QFlags or a container, so no form
      reading a QMetaType at run time gives Qt's answer for every type,
      and Python has no single function to call. Edited by hand on
      2026-12-12: the docstring says why and what would cover it.

      What would cover it: a ritual for each type Python names,
      'hasAlwaysBeenAbleToUseInternalSpace(QColor)', returning
      'QVariant::Private::hasAlwaysBeenAbleToUseInternalSpace<QColor>()',
      in the ritual file of the class of the type, as the rituals
      'ritual_meta_type_<Class>' of RitualGenerator's MetaTypeExpert give
      'QMetaType::fromType<T>()'; MetaTypeExpert would write one more for
      each class it writes one for, over 100 rituals.
      """
      raise NotImplementedError(
          "'QVariant.Private.hasAlwaysBeenAbleToUseInternalSpace' has no "
          "cute function yet. Qt's 'template <typename T> static constexpr "
          "bool QVariant::Private::hasAlwaysBeenAbleToUseInternalSpace()': "
          "a template: a pattern and no single function. The compiler "
          "answers it for one type at a time, from what only it knows of "
          "the type (QTypeInfo<T>::isRelocatable, its size and alignment, "
          "whether it is a scalar, a QFlags or a container of Qt, and "
          "QMetaTypeId2<T>::IsBuiltIn), and no QMetaType holds all of it. "
          "What would cover it: a ritual for each type, "
          "'hasAlwaysBeenAbleToUseInternalSpace(QColor)', returning the "
          "template for that type, written by RitualGenerator's "
          "MetaTypeExpert beside each 'ritual_meta_type_<Class>'.")

  class PrivateShared(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QVariant::PrivateShared: a plain Python object
    standing in front of one C++ QVariant::PrivateShared.

    C++ hands a QVariant::PrivateShared around as a copy, so every C++
    QVariant::PrivateShared behind a cute one is Python's own: it is removed,
    by the ritual named in '__delete_ritual__', when the cute object goes.

    What exists
    -----------

    Every function of Qt's QVariant::PrivateShared that has a ritual and that
    Python can call so far, 5 names in all: 'computeOffset',
    'computeAllocationSize', 'create', 'free', 'data'. It can be made from
    Python, in 1 way; see '__init__'. The data members of Qt's
    QVariant::PrivateShared that Python can read are attributes, 2 in all:
    'ref', 'offset'; see the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'void *QVariant::PrivateShared::data()': takes in Python what
      'const void *QVariant::PrivateShared::data() const' takes.
    - Qt's 'QVariant::PrivateShared::~PrivateShared()': the destructor:
      Python removes its C++ QVariant::PrivateShared by it, and has no other
      use for it.

    What has no ritual
    ------------------

    1 of the 9 functions Qt declares: 1 not a gap.

    What to expect
    --------------

    - The C++ QVariant::PrivateShared is created by
      'QVariant::PrivateShared(...)' at once, as C++ creates it: Qt reads
      what it is handed as it is then.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QVariant::PrivateShared back gives a copy the
      ritual made for Python, in a new cute QVariant::PrivateShared.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @staticmethod
    @overload(THIS, int)
    @overload(NoneType, int)
    def computeOffset(
        ps: Optional[QVariant.PrivateShared],
        align: int,
    ) -> int:
      """
      Calls Qt's 'int QVariant::PrivateShared::computeOffset(PrivateShared
      *ps, size_t align)'.

      Qt's own words:
      https://doc.qt.io/qt-6/qvariant-privateshared.html#computeOffset

      Parameters
      ----------

      ps : Optional[QVariant.PrivateShared]
        Passed on as the address of its C++ object. None is passed on as no
        object.

      align : int
        Passed on as it is.
      """
      #  int QVariant::PrivateShared::computeOffset(PrivateShared *ps, size_t
      #      align)
      return Rituals.callFrom(
          'QtCore', 'ritual_ZN8QVariant13PrivateShared13computeOffsetEPS0_m',
          CuteMixin._addressOf(ps), align,
      )

    @staticmethod
    @overload(int, int)
    def computeAllocationSize(size: int, align: int) -> int:
      """
      Calls Qt's 'size_t
      QVariant::PrivateShared::computeAllocationSize(size_t size, size_t
      align)'.

      Qt's own words:
      https://doc.qt.io/qt-6/qvariant-privateshared.html

      Parameters
      ----------

      size : int
        Passed on as it is.

      align : int
        Passed on as it is.
      """
      #  size_t QVariant::PrivateShared::computeAllocationSize(size_t size,
      #      size_t align)
      return Rituals.callFrom(
          'QtCore',
          'ritual_ZN8QVariant13PrivateShared21computeAllocationSizeEmm',
          size, align,
      )

    @staticmethod
    @overload(int, int)
    def create(size: int, align: int) -> Optional[QVariant.PrivateShared]:
      """
      Calls Qt's 'PrivateShared *QVariant::PrivateShared::create(size_t size,
      size_t align)'.

      Qt's own words:
      https://doc.qt.io/qt-6/qvariant-privateshared.html#create

      Parameters
      ----------

      size : int
        Passed on as it is.

      align : int
        Passed on as it is.

      Returns
      -------

      Optional[QVariant.PrivateShared]
        The cute object standing for what Qt gave back. None when Qt gave
        back no object.
      """
      #  PrivateShared *QVariant::PrivateShared::create(size_t size, size_t
      #      align)
      address = Rituals.callFrom(
          'QtCore', 'ritual_ZN8QVariant13PrivateShared6createEmm',
          size, align,
      )
      return QVariant.PrivateShared._cuteAt(address)

    @staticmethod
    @overload(THIS)
    @overload(NoneType)
    def free(p: Optional[QVariant.PrivateShared]) -> None:
      """
      Calls Qt's 'void QVariant::PrivateShared::free(PrivateShared *p)'.

      Qt's own words: https://doc.qt.io/qt-6/qvariant-privateshared.html#free

      Parameters
      ----------

      p : Optional[QVariant.PrivateShared]
        Passed on as the address of its C++ object. None is passed on as no
        object.
      """
      #  void QVariant::PrivateShared::free(PrivateShared *p)
      Rituals.callFrom(
          'QtCore', 'ritual_ZN8QVariant13PrivateShared4freeEPS0_',
          CuteMixin._addressOf(p),
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QVariant::PrivateShared'

    #  Qt's '~QVariant::PrivateShared()'. Naming it makes this a value class:
    #  Python owns every C++ QVariant::PrivateShared behind a cute one, and
    #  removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN8QVariant13PrivateSharedD1Ev'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QVariant::PrivateShared, each read and
    #  written by rituals of its own. A member that is a value of a class is
    #  read in place: what reading it gives stands for the member itself, so
    #  a change made through it changes this object, as in C++. One that
    #  cannot be changed has no function writing it, and writing it is
    #  refused.
    ref = Field()
    offset = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @ref.GET
    def _getRef(self) -> QAtomicInt:
      """
      Reads Qt's data member 'QAtomicInt QVariant::PrivateShared::ref' in
      place: what it gives stands for the member itself, and a change made
      through it changes this QVariant::PrivateShared. It keeps this object
      alive while it is held.
      """
      #  reads the data member QAtomicInt QVariant::PrivateShared::ref
      address = self.uglySide.call('ritual_get_8QVariant13PrivateShared3ref')
      from . import QAtomicInt
      return QAtomicInt._cuteInside(address, self)

    @offset.GET
    def _getOffset(self) -> int:
      """
      Reads Qt's data member 'int QVariant::PrivateShared::offset'.
      """
      #  reads the data member int QVariant::PrivateShared::offset
      return self.uglySide.call('ritual_get_8QVariant13PrivateShared6offset')

    def data(self) -> Optional[int]:
      """
      Calls Qt's 'const void *QVariant::PrivateShared::data() const'.

      Qt's own words: https://doc.qt.io/qt-6/qvariant-privateshared.html#data

      Returns
      -------

      Optional[int]
        The address Qt gave back, a 'const void *', as a number; None when Qt
        gave back no address.
      """
      #  const void *QVariant::PrivateShared::data() const
      return self.uglySide.call('ritual_ZNK8QVariant13PrivateShared4dataEv')

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @ref.SET
    def _setRef(self, value: QAtomicInt) -> None:
      """
      Writes Qt's data member 'QAtomicInt QVariant::PrivateShared::ref'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      from . import QAtomicInt
      if not isinstance(value, QAtomicInt):
        raise TypeException('ref', value, QAtomicInt)
      #  writes the data member QAtomicInt QVariant::PrivateShared::ref
      self.uglySide.call(
          'ritual_set_8QVariant13PrivateShared3ref', self._valueOf(value),
      )

    @offset.SET
    def _setOffset(self, value: int) -> None:
      """
      Writes Qt's data member 'int QVariant::PrivateShared::offset'. Anything
      but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('offset', value, int)
      #  writes the data member int QVariant::PrivateShared::offset
      self.uglySide.call('ritual_set_8QVariant13PrivateShared6offset', value)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> PrivateShared:
      """
      Gives a new QVariant::PrivateShared made by Qt's copy constructor: a
      C++ QVariant::PrivateShared of its own, which Python owns, holding what
      this one holds.
      """
      return QVariant.PrivateShared(self)

    def __deepcopy__(self, memo: dict) -> PrivateShared:
      """As '__copy__': C++ copies a QVariant::PrivateShared whole."""
      return QVariant.PrivateShared(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload(THIS)
    def __init__(self, other: QVariant.PrivateShared) -> None:
      """
      Calls Qt's 'QVariant::PrivateShared::PrivateShared(const
      QVariant::PrivateShared &other)' at once, as C++ does: Qt reads what it
      is handed as it is now.

      Qt's own words:
      https://doc.qt.io/qt-6/qvariant-privateshared.html#PrivateShared

      Parameters
      ----------

      other : QVariant.PrivateShared
        Passed on as a value: Qt reads the C++ QVariant::PrivateShared, which
        stays Python's own.
      """
      #  QVariant::PrivateShared::PrivateShared(const QVariant::PrivateShared
      #      &other)
      self._noteCreation(QVariant.PrivateShared, lambda: Rituals.callFrom(
          'QtCore', 'ritual_ZN8QVariant13PrivateSharedC1ERKS0_',
          self._valueOf(other),
      ))
      self._getUglySide()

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
  @overload(int)
  def typeToName(typeId: int) -> Optional[str]:
    """
    Calls Qt's 'const char *QVariant::typeToName(int typeId)'.

    Qt's own words: https://doc.qt.io/qt-6/qvariant.html#typeToName

    Parameters
    ----------

    typeId : int
      Passed on as it is.

    Returns
    -------

    Optional[str]
      The text Qt gave back. None when Qt gave back no text.
    """
    #  const char *QVariant::typeToName(int typeId)
    chars = Rituals.callFrom(
        'QtCore', 'ritual_ZN8QVariant10typeToNameEi', typeId,
    )
    return None if not chars else ctypes.string_at(chars).decode()

  @staticmethod
  @overload(str)
  @overload(NoneType)
  def nameToType(name: Optional[str]) -> Type:
    """
    Calls Qt's 'Type QVariant::nameToType(const char *name)'.

    Qt's own words: https://doc.qt.io/qt-6/qvariant.html#nameToType

    Parameters
    ----------

    name : Optional[str]
      Passed on as the bytes of the text. None is passed on as no text.

    Returns
    -------

    Type
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that 'Type(number)' gives.
    """
    #  Type QVariant::nameToType(const char *name)
    return QVariant.Type(Rituals.callFrom(
        'QtCore', 'ritual_ZN8QVariant10nameToTypeEPKc',
        CuteMixin._bytesOf(name),
    ))

  @staticmethod
  @overload(QMetaType)
  @overload(QMetaType, object)
  def fromMetaType(type: QMetaType, copy: object = None) -> QVariant:
    """
    Calls Qt's 'QVariant QVariant::fromMetaType(QMetaType type, const void
    *copy)'.

    Qt's own words: https://doc.qt.io/qt-6/qvariant.html#fromMetaType

    Parameters
    ----------

    type : QMetaType
      Passed on as a value: Qt reads the C++ QMetaType, which stays Python's
      own.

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

    QVariant
      A new cute QVariant around the copy Qt gave back. Python owns it.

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
    #  QVariant QVariant::fromMetaType(QMetaType type, const void *copy)
    copy = CuteMixin._memoryOf(copy, None, False)
    type._cuteHeld(copy, 'QVariant::fromMetaType', 'copy')
    address = Rituals.callFrom(
        'QtCore', 'ritual_ZN8QVariant12fromMetaTypeE9QMetaTypePKv',
        CuteMixin._valueOf(type), copy[0],
    )
    return QVariant._cuteOwning(address)

  @staticmethod
  @overload(THIS, THIS)
  def compare(lhs: QVariant, rhs: QVariant) -> QPartialOrdering:
    """
    Calls Qt's 'QPartialOrdering QVariant::compare(const QVariant &lhs, const
    QVariant &rhs)'.

    Qt's own words: https://doc.qt.io/qt-6/qvariant.html#compare

    Parameters
    ----------

    lhs : QVariant
      Passed on as a value: Qt reads the C++ QVariant, which stays Python's
      own.

    rhs : QVariant
      Passed on as a value: Qt reads the C++ QVariant, which stays Python's
      own.

    Returns
    -------

    QPartialOrdering
      A new cute QPartialOrdering around the copy Qt gave back. Python owns
      it.
    """
    #  QPartialOrdering QVariant::compare(const QVariant &lhs, const QVariant
    #      &rhs)
    address = Rituals.callFrom(
        'QtCore', 'ritual_ZN8QVariant7compareERKS_S1_',
        CuteMixin._valueOf(lhs), CuteMixin._valueOf(rhs),
    )
    from . import QPartialOrdering
    return QPartialOrdering._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QVariant'

  #  Written by hand, for 'value' and 'fromValue': the names QMetaType
  #  gives the types of Qt a QVariant holds what Python asks for as its
  #  own types, and QMetaType's number of 'QObject *'.
  __python_types__ = {
      bool: 'bool', int: 'qlonglong', float: 'double', str: 'QString',
      bytes: 'QByteArray', list: 'QVariantList', dict: 'QVariantMap',
  }

  __qobject_star__ = 39

  #  QMetaType's numbers of a QVariantMap, a QVariantList, a QStringList and
  #  a QVariantHash, for '__bool__'.
  __item_types__ = (8, 9, 11, 28)

  #  What C++ makes a QVariant of, unasked, where a QVariant is taken: the
  #  one argument of each constructor Qt does not declare 'explicit'. A call
  #  given one of these where a QVariant is taken makes one of it; see
  #  'CuteSpace'.
  __implicit_from__ = (
      'int', 'bool', 'float', 'QChar', 'QDate', 'QTime', 'QBitArray',
      'QByteArray', 'QDateTime', 'QJsonArray', 'QJsonObject', 'QLocale',
      'QRegularExpression', 'str', 'QUrl', 'QJsonValue', 'QModelIndex',
      'QUuid', 'QSize', 'QSizeF', 'QPoint', 'QPointF', 'QLine', 'QLineF',
      'QRect', 'QRectF', 'QEasingCurve', 'QJsonDocument',
      'QPersistentModelIndex', 'QLatin1String',
  )

  #  Qt's '~QVariant()'. Naming it makes this a value class: Python owns
  #  every C++ QVariant behind a cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN8QVariantD1Ev'

  #  Fallback Variables

  #  Private Variables
  #  Of one that has the address of an item 'itemChange' is told of: a mark
  #  of that moment and the Ugly of the item; see '_notePointed'. By hand on
  #  2026-12-23 (the ledger's P227).
  __pointed_mark__: Optional[Tuple] = None

  #  Public Variables
  #  The data members of Qt's QVariant, each read and written by rituals of
  #  its own. A member that is a value of a class is read in place: what
  #  reading it gives stands for the member itself, so a change made through
  #  it changes this object, as in C++. One that cannot be changed has no
  #  function writing it, and writing it is refused.
  d = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @d.GET
  def _getD(self) -> Private:
    """
    Reads Qt's data member 'QVariant::Private QVariant::d' in place: what it
    gives stands for the member itself, and a change made through it changes
    this QVariant. It keeps this object alive while it is held.
    """
    #  reads the data member Private QVariant::d
    address = self.uglySide.call('ritual_get_8QVariant1d')
    return QVariant.Private._cuteInside(address, self)

  def userType(self) -> int:
    """
    Calls Qt's 'int QVariant::userType() const'.

    Qt's own words: https://doc.qt.io/qt-6/qvariant.html#userType
    """
    #  int QVariant::userType() const
    return self.uglySide.call('ritual_ZNK8QVariant8userTypeEv')

  def typeId(self) -> int:
    """
    Calls Qt's 'int QVariant::typeId() const'.

    Qt's own words: https://doc.qt.io/qt-6/qvariant.html#typeId
    """
    #  int QVariant::typeId() const
    return self.uglySide.call('ritual_ZNK8QVariant6typeIdEv')

  def typeName(self) -> Optional[str]:
    """
    Calls Qt's 'const char *QVariant::typeName() const'.

    Qt's own words: https://doc.qt.io/qt-6/qvariant.html#typeName

    Returns
    -------

    Optional[str]
      The text Qt gave back. None when Qt gave back no text.
    """
    #  const char *QVariant::typeName() const
    chars = self.uglySide.call('ritual_ZNK8QVariant8typeNameEv')
    return None if not chars else ctypes.string_at(chars).decode()

  def metaType(self) -> QMetaType:
    """
    Calls Qt's 'QMetaType QVariant::metaType() const'.

    Qt's own words: https://doc.qt.io/qt-6/qvariant.html#metaType

    Returns
    -------

    QMetaType
      A new cute QMetaType around the copy Qt gave back. Python owns it.
    """
    #  QMetaType QVariant::metaType() const
    address = self.uglySide.call('ritual_ZNK8QVariant8metaTypeEv')
    from . import QMetaType
    return QMetaType._cuteOwning(address)

  @overload(QMetaType)
  def canConvert(self, targetType: QMetaType) -> bool:
    """
    Calls Qt's 'bool QVariant::canConvert(QMetaType targetType) const'.

    Qt's own words: https://doc.qt.io/qt-6/qvariant.html#canConvert

    Parameters
    ----------

    targetType : QMetaType
      Passed on as a value: Qt reads the C++ QMetaType, which stays Python's
      own.
    """
    #  bool QVariant::canConvert(QMetaType targetType) const
    return self.uglySide.call(
        'ritual_ZNK8QVariant10canConvertE9QMetaType',
        self._valueOf(targetType),
    )

  @overload(int)
  def canConvert(self, targetTypeId: int) -> bool:
    """
    Calls Qt's 'bool QVariant::canConvert(int targetTypeId) const'.

    Qt's own words: https://doc.qt.io/qt-6/qvariant.html#canConvert

    Parameters
    ----------

    targetTypeId : int
      Passed on as it is.
    """
    #  bool QVariant::canConvert(int targetTypeId) const
    return self.uglySide.call(
        'ritual_ZNK8QVariant10canConvertEi', targetTypeId,
    )

  @overload(QMetaType)
  def canView(self, targetType: QMetaType) -> bool:
    """
    Calls Qt's 'bool QVariant::canView(QMetaType targetType) const'.

    Qt's own words: https://doc.qt.io/qt-6/qvariant.html#canView

    Parameters
    ----------

    targetType : QMetaType
      Passed on as a value: Qt reads the C++ QMetaType, which stays Python's
      own.
    """
    #  bool QVariant::canView(QMetaType targetType) const
    return self.uglySide.call(
        'ritual_ZNK8QVariant7canViewE9QMetaType', self._valueOf(targetType),
    )

  def isValid(self) -> bool:
    """
    Calls Qt's 'bool QVariant::isValid() const'.

    Qt's own words: https://doc.qt.io/qt-6/qvariant.html#isValid
    """
    #  bool QVariant::isValid() const
    return self.uglySide.call('ritual_ZNK8QVariant7isValidEv')

  def isNull(self) -> bool:
    """
    Calls Qt's 'bool QVariant::isNull() const'.

    Qt's own words: https://doc.qt.io/qt-6/qvariant.html#isNull
    """
    #  bool QVariant::isNull() const
    return self.uglySide.call('ritual_ZNK8QVariant6isNullEv')

  def isDetached(self) -> bool:
    """
    Calls Qt's 'bool QVariant::isDetached() const'.

    Qt's own words: https://doc.qt.io/qt-6/qvariant.html#isDetached
    """
    #  bool QVariant::isDetached() const
    return self.uglySide.call('ritual_ZNK8QVariant10isDetachedEv')

  def toInt(self) -> Tuple[int, bool]:
    """
    Calls Qt's 'int QVariant::toInt(bool *ok) const'.

    Qt's own words: https://doc.qt.io/qt-6/qvariant.html#toInt

    Returns
    -------

    Tuple[int, bool]
      What Qt gave back. Then what Qt left in 'ok'.
    """
    #  int QVariant::toInt(bool *ok) const
    ok = ctypes.c_bool()
    given = self.uglySide.call(
        'ritual_ZNK8QVariant5toIntEPb', ctypes.addressof(ok),
    )
    return given, ok.value

  def toUInt(self) -> Tuple[int, bool]:
    """
    Calls Qt's 'uint QVariant::toUInt(bool *ok) const'.

    Qt's own words: https://doc.qt.io/qt-6/qvariant.html#toUInt

    Returns
    -------

    Tuple[int, bool]
      What Qt gave back. Then what Qt left in 'ok'.
    """
    #  uint QVariant::toUInt(bool *ok) const
    ok = ctypes.c_bool()
    given = self.uglySide.call(
        'ritual_ZNK8QVariant6toUIntEPb', ctypes.addressof(ok),
    )
    return given, ok.value

  def toLongLong(self) -> Tuple[int, bool]:
    """
    Calls Qt's 'qlonglong QVariant::toLongLong(bool *ok) const'.

    Qt's own words: https://doc.qt.io/qt-6/qvariant.html#toLongLong

    Returns
    -------

    Tuple[int, bool]
      What Qt gave back. Then what Qt left in 'ok'.
    """
    #  qlonglong QVariant::toLongLong(bool *ok) const
    ok = ctypes.c_bool()
    given = self.uglySide.call(
        'ritual_ZNK8QVariant10toLongLongEPb', ctypes.addressof(ok),
    )
    return given, ok.value

  def toULongLong(self) -> Tuple[int, bool]:
    """
    Calls Qt's 'qulonglong QVariant::toULongLong(bool *ok) const'.

    Qt's own words: https://doc.qt.io/qt-6/qvariant.html#toULongLong

    Returns
    -------

    Tuple[int, bool]
      What Qt gave back. Then what Qt left in 'ok'.
    """
    #  qulonglong QVariant::toULongLong(bool *ok) const
    ok = ctypes.c_bool()
    given = self.uglySide.call(
        'ritual_ZNK8QVariant11toULongLongEPb', ctypes.addressof(ok),
    )
    return given, ok.value

  def toBool(self) -> bool:
    """
    Calls Qt's 'bool QVariant::toBool() const'.

    Qt's own words: https://doc.qt.io/qt-6/qvariant.html#toBool
    """
    #  bool QVariant::toBool() const
    return self.uglySide.call('ritual_ZNK8QVariant6toBoolEv')

  def toDouble(self) -> Tuple[float, bool]:
    """
    Calls Qt's 'double QVariant::toDouble(bool *ok) const'.

    Qt's own words: https://doc.qt.io/qt-6/qvariant.html#toDouble

    Returns
    -------

    Tuple[float, bool]
      What Qt gave back. Then what Qt left in 'ok'.
    """
    #  double QVariant::toDouble(bool *ok) const
    ok = ctypes.c_bool()
    given = self.uglySide.call(
        'ritual_ZNK8QVariant8toDoubleEPb', ctypes.addressof(ok),
    )
    return given, ok.value

  def toFloat(self) -> Tuple[float, bool]:
    """
    Calls Qt's 'float QVariant::toFloat(bool *ok) const'.

    Qt's own words: https://doc.qt.io/qt-6/qvariant.html#toFloat

    Returns
    -------

    Tuple[float, bool]
      What Qt gave back. Then what Qt left in 'ok'.
    """
    #  float QVariant::toFloat(bool *ok) const
    ok = ctypes.c_bool()
    given = self.uglySide.call(
        'ritual_ZNK8QVariant7toFloatEPb', ctypes.addressof(ok),
    )
    return given, ok.value

  def toReal(self) -> Tuple[float, bool]:
    """
    Calls Qt's 'qreal QVariant::toReal(bool *ok) const'.

    Qt's own words: https://doc.qt.io/qt-6/qvariant.html#toReal

    Returns
    -------

    Tuple[float, bool]
      What Qt gave back. Then what Qt left in 'ok'.
    """
    #  qreal QVariant::toReal(bool *ok) const
    ok = ctypes.c_bool()
    given = self.uglySide.call(
        'ritual_ZNK8QVariant6toRealEPb', ctypes.addressof(ok),
    )
    return given, ok.value

  def toByteArray(self) -> QByteArray:
    """
    Calls Qt's 'QByteArray QVariant::toByteArray() const'.

    Qt's own words: https://doc.qt.io/qt-6/qvariant.html#toByteArray

    Returns
    -------

    QByteArray
      A new cute QByteArray around the copy Qt gave back. Python owns it.
    """
    #  QByteArray QVariant::toByteArray() const
    address = self.uglySide.call('ritual_ZNK8QVariant11toByteArrayEv')
    from . import QByteArray
    return QByteArray._cuteOwning(address)

  def toBitArray(self) -> QBitArray:
    """
    Calls Qt's 'QBitArray QVariant::toBitArray() const'.

    Qt's own words: https://doc.qt.io/qt-6/qvariant.html#toBitArray

    Returns
    -------

    QBitArray
      A new cute QBitArray around the copy Qt gave back. Python owns it.
    """
    #  QBitArray QVariant::toBitArray() const
    address = self.uglySide.call('ritual_ZNK8QVariant10toBitArrayEv')
    from . import QBitArray
    return QBitArray._cuteOwning(address)

  def toString(self) -> str:
    """
    Calls Qt's 'QString QVariant::toString() const'.

    Qt's own words: https://doc.qt.io/qt-6/qvariant.html#toString

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QVariant::toString() const
    return self.uglySide.call('ritual_ZNK8QVariant8toStringEv')

  def toStringList(self) -> QStringList:
    """
    Calls Qt's 'QStringList QVariant::toStringList() const'.

    Qt's own words: https://doc.qt.io/qt-6/qvariant.html#toStringList

    Returns
    -------

    QStringList
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QStringList QVariant::toStringList() const
    address = self.uglySide.call('ritual_ZNK8QVariant12toStringListEv')
    return QStringList._cuteOwning(address)

  def toChar(self) -> QChar:
    """
    Calls Qt's 'QChar QVariant::toChar() const'.

    Qt's own words: https://doc.qt.io/qt-6/qvariant.html#toChar

    Returns
    -------

    QChar
      A new cute QChar around the copy Qt gave back. Python owns it.
    """
    #  QChar QVariant::toChar() const
    address = self.uglySide.call('ritual_ZNK8QVariant6toCharEv')
    from . import QChar
    return QChar._cuteOwning(address)

  def toDate(self) -> QDate:
    """
    Calls Qt's 'QDate QVariant::toDate() const'.

    Qt's own words: https://doc.qt.io/qt-6/qvariant.html#toDate

    Returns
    -------

    QDate
      A new cute QDate around the copy Qt gave back. Python owns it.
    """
    #  QDate QVariant::toDate() const
    address = self.uglySide.call('ritual_ZNK8QVariant6toDateEv')
    from . import QDate
    return QDate._cuteOwning(address)

  def toTime(self) -> QTime:
    """
    Calls Qt's 'QTime QVariant::toTime() const'.

    Qt's own words: https://doc.qt.io/qt-6/qvariant.html#toTime

    Returns
    -------

    QTime
      A new cute QTime around the copy Qt gave back. Python owns it.
    """
    #  QTime QVariant::toTime() const
    address = self.uglySide.call('ritual_ZNK8QVariant6toTimeEv')
    from . import QTime
    return QTime._cuteOwning(address)

  def toDateTime(self) -> QDateTime:
    """
    Calls Qt's 'QDateTime QVariant::toDateTime() const'.

    Qt's own words: https://doc.qt.io/qt-6/qvariant.html#toDateTime

    Returns
    -------

    QDateTime
      A new cute QDateTime around the copy Qt gave back. Python owns it.
    """
    #  QDateTime QVariant::toDateTime() const
    address = self.uglySide.call('ritual_ZNK8QVariant10toDateTimeEv')
    from . import QDateTime
    return QDateTime._cuteOwning(address)

  def toList(self) -> QList[QVariant]:
    """
    Calls Qt's 'QList<QVariant> QVariant::toList() const'.

    Qt's own words: https://doc.qt.io/qt-6/qvariant.html#toList

    Returns
    -------

    QList[QVariant]
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QList<QVariant> QVariant::toList() const
    address = self.uglySide.call('ritual_ZNK8QVariant6toListEv')
    return QList[QVariant]._cuteOwning(address)

  def toMap(self) -> QMap[str, QVariant]:
    """
    Calls Qt's 'QMap<QString, QVariant> QVariant::toMap() const'.

    Qt's own words: https://doc.qt.io/qt-6/qvariant.html#toMap

    Returns
    -------

    QMap[str, QVariant]
      A new cute map around the copy Qt gave back. Python owns it.
    """
    #  QMap<QString, QVariant> QVariant::toMap() const
    address = self.uglySide.call('ritual_ZNK8QVariant5toMapEv')
    return QMap[str, QVariant]._cuteOwning(address)

  def toHash(self) -> QHash[str, QVariant]:
    """
    Calls Qt's 'QHash<QString, QVariant> QVariant::toHash() const'.

    Qt's own words: https://doc.qt.io/qt-6/qvariant.html#toHash

    Returns
    -------

    QHash[str, QVariant]
      A new cute map around the copy Qt gave back. Python owns it.
    """
    #  QHash<QString, QVariant> QVariant::toHash() const
    address = self.uglySide.call('ritual_ZNK8QVariant6toHashEv')
    return QHash[str, QVariant]._cuteOwning(address)

  def toPoint(self) -> QPoint:
    """
    Calls Qt's 'QPoint QVariant::toPoint() const'.

    Qt's own words: https://doc.qt.io/qt-6/qvariant.html#toPoint

    Returns
    -------

    QPoint
      A new cute QPoint around the copy Qt gave back. Python owns it.
    """
    #  QPoint QVariant::toPoint() const
    address = self.uglySide.call('ritual_ZNK8QVariant7toPointEv')
    from . import QPoint
    return QPoint._cuteOwning(address)

  def toPointF(self) -> QPointF:
    """
    Calls Qt's 'QPointF QVariant::toPointF() const'.

    Qt's own words: https://doc.qt.io/qt-6/qvariant.html#toPointF

    Returns
    -------

    QPointF
      A new cute QPointF around the copy Qt gave back. Python owns it.
    """
    #  QPointF QVariant::toPointF() const
    address = self.uglySide.call('ritual_ZNK8QVariant8toPointFEv')
    from . import QPointF
    return QPointF._cuteOwning(address)

  def toRect(self) -> QRect:
    """
    Calls Qt's 'QRect QVariant::toRect() const'.

    Qt's own words: https://doc.qt.io/qt-6/qvariant.html#toRect

    Returns
    -------

    QRect
      A new cute QRect around the copy Qt gave back. Python owns it.
    """
    #  QRect QVariant::toRect() const
    address = self.uglySide.call('ritual_ZNK8QVariant6toRectEv')
    from . import QRect
    return QRect._cuteOwning(address)

  def toSize(self) -> QSize:
    """
    Calls Qt's 'QSize QVariant::toSize() const'.

    Qt's own words: https://doc.qt.io/qt-6/qvariant.html#toSize

    Returns
    -------

    QSize
      A new cute QSize around the copy Qt gave back. Python owns it.
    """
    #  QSize QVariant::toSize() const
    address = self.uglySide.call('ritual_ZNK8QVariant6toSizeEv')
    from . import QSize
    return QSize._cuteOwning(address)

  def toSizeF(self) -> QSizeF:
    """
    Calls Qt's 'QSizeF QVariant::toSizeF() const'.

    Qt's own words: https://doc.qt.io/qt-6/qvariant.html#toSizeF

    Returns
    -------

    QSizeF
      A new cute QSizeF around the copy Qt gave back. Python owns it.
    """
    #  QSizeF QVariant::toSizeF() const
    address = self.uglySide.call('ritual_ZNK8QVariant7toSizeFEv')
    from . import QSizeF
    return QSizeF._cuteOwning(address)

  def toLine(self) -> QLine:
    """
    Calls Qt's 'QLine QVariant::toLine() const'.

    Qt's own words: https://doc.qt.io/qt-6/qvariant.html#toLine

    Returns
    -------

    QLine
      A new cute QLine around the copy Qt gave back. Python owns it.
    """
    #  QLine QVariant::toLine() const
    address = self.uglySide.call('ritual_ZNK8QVariant6toLineEv')
    from . import QLine
    return QLine._cuteOwning(address)

  def toLineF(self) -> QLineF:
    """
    Calls Qt's 'QLineF QVariant::toLineF() const'.

    Qt's own words: https://doc.qt.io/qt-6/qvariant.html#toLineF

    Returns
    -------

    QLineF
      A new cute QLineF around the copy Qt gave back. Python owns it.
    """
    #  QLineF QVariant::toLineF() const
    address = self.uglySide.call('ritual_ZNK8QVariant7toLineFEv')
    from . import QLineF
    return QLineF._cuteOwning(address)

  def toRectF(self) -> QRectF:
    """
    Calls Qt's 'QRectF QVariant::toRectF() const'.

    Qt's own words: https://doc.qt.io/qt-6/qvariant.html#toRectF

    Returns
    -------

    QRectF
      A new cute QRectF around the copy Qt gave back. Python owns it.
    """
    #  QRectF QVariant::toRectF() const
    address = self.uglySide.call('ritual_ZNK8QVariant7toRectFEv')
    from . import QRectF
    return QRectF._cuteOwning(address)

  def toLocale(self) -> QLocale:
    """
    Calls Qt's 'QLocale QVariant::toLocale() const'.

    Qt's own words: https://doc.qt.io/qt-6/qvariant.html#toLocale

    Returns
    -------

    QLocale
      A new cute QLocale around the copy Qt gave back. Python owns it.
    """
    #  QLocale QVariant::toLocale() const
    address = self.uglySide.call('ritual_ZNK8QVariant8toLocaleEv')
    from . import QLocale
    return QLocale._cuteOwning(address)

  def toRegularExpression(self) -> QRegularExpression:
    """
    Calls Qt's 'QRegularExpression QVariant::toRegularExpression() const'.

    Qt's own words: https://doc.qt.io/qt-6/qvariant.html#toRegularExpression

    Returns
    -------

    QRegularExpression
      A new cute QRegularExpression around the copy Qt gave back. Python owns
      it.
    """
    #  QRegularExpression QVariant::toRegularExpression() const
    address = self.uglySide.call(
        'ritual_ZNK8QVariant19toRegularExpressionEv',
    )
    from . import QRegularExpression
    return QRegularExpression._cuteOwning(address)

  def toEasingCurve(self) -> QEasingCurve:
    """
    Calls Qt's 'QEasingCurve QVariant::toEasingCurve() const'.

    Qt's own words: https://doc.qt.io/qt-6/qvariant.html#toEasingCurve

    Returns
    -------

    QEasingCurve
      A new cute QEasingCurve around the copy Qt gave back. Python owns it.
    """
    #  QEasingCurve QVariant::toEasingCurve() const
    address = self.uglySide.call('ritual_ZNK8QVariant13toEasingCurveEv')
    from . import QEasingCurve
    return QEasingCurve._cuteOwning(address)

  def toUuid(self) -> QUuid:
    """
    Calls Qt's 'QUuid QVariant::toUuid() const'.

    Qt's own words: https://doc.qt.io/qt-6/qvariant.html#toUuid

    Returns
    -------

    QUuid
      A new cute QUuid around the copy Qt gave back. Python owns it.
    """
    #  QUuid QVariant::toUuid() const
    address = self.uglySide.call('ritual_ZNK8QVariant6toUuidEv')
    from . import QUuid
    return QUuid._cuteOwning(address)

  def toUrl(self) -> QUrl:
    """
    Calls Qt's 'QUrl QVariant::toUrl() const'.

    Qt's own words: https://doc.qt.io/qt-6/qvariant.html#toUrl

    Returns
    -------

    QUrl
      A new cute QUrl around the copy Qt gave back. Python owns it.
    """
    #  QUrl QVariant::toUrl() const
    address = self.uglySide.call('ritual_ZNK8QVariant5toUrlEv')
    from . import QUrl
    return QUrl._cuteOwning(address)

  def toJsonValue(self) -> QJsonValue:
    """
    Calls Qt's 'QJsonValue QVariant::toJsonValue() const'.

    Qt's own words: https://doc.qt.io/qt-6/qvariant.html#toJsonValue

    Returns
    -------

    QJsonValue
      A new cute QJsonValue around the copy Qt gave back. Python owns it.
    """
    #  QJsonValue QVariant::toJsonValue() const
    address = self.uglySide.call('ritual_ZNK8QVariant11toJsonValueEv')
    from . import QJsonValue
    return QJsonValue._cuteOwning(address)

  def toJsonObject(self) -> QJsonObject:
    """
    Calls Qt's 'QJsonObject QVariant::toJsonObject() const'.

    Qt's own words: https://doc.qt.io/qt-6/qvariant.html#toJsonObject

    Returns
    -------

    QJsonObject
      A new cute QJsonObject around the copy Qt gave back. Python owns it.
    """
    #  QJsonObject QVariant::toJsonObject() const
    address = self.uglySide.call('ritual_ZNK8QVariant12toJsonObjectEv')
    from . import QJsonObject
    return QJsonObject._cuteOwning(address)

  def toJsonArray(self) -> QJsonArray:
    """
    Calls Qt's 'QJsonArray QVariant::toJsonArray() const'.

    Qt's own words: https://doc.qt.io/qt-6/qvariant.html#toJsonArray

    Returns
    -------

    QJsonArray
      A new cute QJsonArray around the copy Qt gave back. Python owns it.
    """
    #  QJsonArray QVariant::toJsonArray() const
    address = self.uglySide.call('ritual_ZNK8QVariant11toJsonArrayEv')
    from . import QJsonArray
    return QJsonArray._cuteOwning(address)

  def toJsonDocument(self) -> QJsonDocument:
    """
    Calls Qt's 'QJsonDocument QVariant::toJsonDocument() const'.

    Qt's own words: https://doc.qt.io/qt-6/qvariant.html#toJsonDocument

    Returns
    -------

    QJsonDocument
      A new cute QJsonDocument around the copy Qt gave back. Python owns it.
    """
    #  QJsonDocument QVariant::toJsonDocument() const
    address = self.uglySide.call('ritual_ZNK8QVariant14toJsonDocumentEv')
    from . import QJsonDocument
    return QJsonDocument._cuteOwning(address)

  def toModelIndex(self) -> QModelIndex:
    """
    Calls Qt's 'QModelIndex QVariant::toModelIndex() const'.

    Qt's own words: https://doc.qt.io/qt-6/qvariant.html#toModelIndex

    Returns
    -------

    QModelIndex
      A new cute QModelIndex around the copy Qt gave back. Python owns it.
    """
    #  QModelIndex QVariant::toModelIndex() const
    address = self.uglySide.call('ritual_ZNK8QVariant12toModelIndexEv')
    from . import QModelIndex
    #  It may have been in here for long (the ledger's P237).
    IndexUgly.doubt(address)
    return QModelIndex._cuteOwning(address)

  def toPersistentModelIndex(self) -> QPersistentModelIndex:
    """
    Calls Qt's 'QPersistentModelIndex QVariant::toPersistentModelIndex()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qvariant.html#toPersistentModelIndex

    Returns
    -------

    QPersistentModelIndex
      A new cute QPersistentModelIndex around the copy Qt gave back. Python
      owns it.
    """
    #  QPersistentModelIndex QVariant::toPersistentModelIndex() const
    self._needModel()
    address = self.uglySide.call(
        'ritual_ZNK8QVariant22toPersistentModelIndexEv',
    )
    from . import QPersistentModelIndex
    return QPersistentModelIndex._cuteOwning(address)

  def type(self) -> Type:
    """
    Calls Qt's 'Type QVariant::type() const'.

    Qt's own words: https://doc.qt.io/qt-6/qvariant.html#type

    Returns
    -------

    Type
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that 'Type(number)' gives.
    """
    #  Type QVariant::type() const
    return QVariant.Type(self.uglySide.call('ritual_ZNK8QVariant4typeEv'))

  def constData(self) -> Optional[int]:
    """
    Calls Qt's 'const void *QVariant::constData() const'.

    Qt's own words: https://doc.qt.io/qt-6/qvariant.html#constData

    Returns
    -------

    Optional[int]
      The address Qt gave back, a 'const void *', as a number; None when Qt
      gave back no address.
    """
    #  const void *QVariant::constData() const
    return self.uglySide.call('ritual_ZNK8QVariant9constDataEv')

  @overload(THIS)
  def equals(self, other: QVariant) -> bool:
    """
    Calls Qt's 'bool QVariant::equals(const QVariant &other) const'.

    Qt's own words: https://doc.qt.io/qt-6/qvariant.html#equals

    Parameters
    ----------

    other : QVariant
      Passed on as a value: Qt reads the C++ QVariant, which stays Python's
      own.
    """
    #  bool QVariant::equals(const QVariant &other) const
    return self.uglySide.call(
        'ritual_ZNK8QVariant6equalsERKS_', self._valueOf(other),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @d.SET
  def _setD(self, value: Private) -> None:
    """
    Writes Qt's data member 'QVariant::Private QVariant::d'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, QVariant.Private):
      raise TypeException('d', value, QVariant.Private)
    #  writes the data member Private QVariant::d
    self.uglySide.call('ritual_set_8QVariant1d', self._valueOf(value))

  @overload(THIS)
  def setValue(self, avalue: QVariant) -> None:
    """
    Calls Qt's 'void QVariant::setValue(const QVariant &avalue)'.

    Qt's own words: https://doc.qt.io/qt-6/qvariant.html#setValue

    Parameters
    ----------

    avalue : QVariant
      Passed on as a value: Qt reads the C++ QVariant, which stays Python's
      own.
    """
    #  void QVariant::setValue(const QVariant &avalue)
    self.uglySide.call(
        'ritual_ZN8QVariant8setValueERKS_', self._valueOf(avalue),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QVariant:
    """
    Gives a new QVariant made by Qt's copy constructor: a C++ QVariant of its
    own, which Python owns, holding what this one holds.
    """
    return QVariant(self)

  def __deepcopy__(self, memo: dict) -> QVariant:
    """As '__copy__': C++ copies a QVariant whole."""
    return QVariant(self)

  @overload(THIS)
  def __eq__(self, rhs: QVariant) -> bool:
    """
    Calls Qt's 'bool operator==(const QVariant &lhs, const QVariant &rhs)'.

    Qt's own words: https://doc.qt.io/qt-6/qvariant.html#operator==

    Parameters
    ----------

    rhs : QVariant
      Passed on as a value: Qt reads the C++ QVariant, which stays Python's
      own.
    """
    #  bool operator==(const QVariant &lhs, const QVariant &rhs)
    return Rituals.callFrom(
        'QtCore', 'ritual_ZeqRK8QVariantS1_',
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
  def __ne__(self, rhs: QVariant) -> bool:
    """
    Calls Qt's 'bool operator!=(const QVariant &lhs, const QVariant &rhs)'.

    Qt's own words: https://doc.qt.io/qt-6/qvariant.html#operator!=

    Parameters
    ----------

    rhs : QVariant
      Passed on as a value: Qt reads the C++ QVariant, which stays Python's
      own.
    """
    #  bool operator!=(const QVariant &lhs, const QVariant &rhs)
    return Rituals.callFrom(
        'QtCore', 'ritual_ZneRK8QVariantS1_',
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

  def __bool__(self) -> bool:
    """
    Says whether what the QVariant holds is true, as Python says it of the
    value itself: 'if index.data():' is False for an empty cell, for 0, for
    no text and for an empty list. A value Python cannot take is there, and
    so true. Written by hand on 2026-12-23, his word "truth" (the ledger's
    P235). Whether it holds anything at all is 'isValid()'.

    Of a list or a dict only the length is asked for. An object Qt may have
    removed meanwhile is not looked at in C++: a QVariant with the address of
    one is true, unless its cute object says otherwise.
    """
    typeId = self.typeId()
    if typeId in self.__item_types__:
      held = self.toMap() if typeId == 8 else (
          self.toHash() if typeId == 28 else self.toList())
      return not held.isEmpty()
    if typeId == QVariant.__qobject_star__ or (
        self.typeName() or '').endswith('*'):
      address = ctypes.c_void_p.from_address(self.constData()).value
      side = None if address is None else Ugly.sideAt(address)
      return bool(address) if side is None else bool(side)
    try:
      held = self.value()
    except TypeError:
      return True
    return bool(held)

  @staticmethod
  def _heldBy(value: Any) -> Any:
    """Gives what a QVariant holds, and any other value as it is, for
    '__lt__' and its like."""
    return value.value() if isinstance(value, QVariant) else value

  def __lt__(self, other: Any) -> Any:
    """
    Compares what the QVariant holds, as Python compares it, with what
    another one holds, or with a value: 'left.data() < right.data()' in the
    'lessThan' of a program, 'index.data() < 5'. Written by hand on
    2026-12-23 (the ledger's P233), and so are '__le__', '__gt__' and
    '__ge__': Qt 6 has no such operator, and 'QVariant.compare' for it, which
    says of two values that cannot be compared that they are not ordered,
    where Python raises.

    Raises
    ------

    TypeError
      Python does not compare the two, as text with a number, or anything
      with an empty QVariant, which holds None. The message names what is
      held.
    """
    return self.value() < QVariant._heldBy(other)

  def __le__(self, other: Any) -> Any:
    """As '__lt__'."""
    return self.value() <= QVariant._heldBy(other)

  def __gt__(self, other: Any) -> Any:
    """As '__lt__'."""
    return self.value() > QVariant._heldBy(other)

  def __ge__(self, other: Any) -> Any:
    """As '__lt__'."""
    return self.value() >= QVariant._heldBy(other)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'QVariant::QVariant()', which is called at
    the first use.

    Qt's own words: https://doc.qt.io/qt-6/qvariant.html#QVariant
    """
    #  QVariant::QVariant()
    self._noteCreation(QVariant, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN8QVariantC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QVariant) -> None:
    """
    Calls Qt's 'QVariant::QVariant(const QVariant &other)' at once, as C++
    does: Qt reads what it is handed as it is now.

    Qt's own words: https://doc.qt.io/qt-6/qvariant.html#QVariant

    Parameters
    ----------

    other : QVariant
      Passed on as a value: Qt reads the C++ QVariant, which stays Python's
      own.
    """
    #  QVariant::QVariant(const QVariant &other)
    self._noteCreation(QVariant, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN8QVariantC1ERKS_', self._valueOf(other),
    ))
    self._getUglySide()

  @overload(int)
  def __init__(self, i: int) -> None:
    """
    Notes what was given, for Qt's 'QVariant::QVariant(int i)', which is
    called at the first use. A number no 'int' holds is kept as a
    'qlonglong', one no 'qlonglong' holds as a 'qulonglong', and a sized
    number, as 'quint32(5)', as what it is. Written by hand on 2026-12-16.

    Qt's own words: https://doc.qt.io/qt-6/qvariant.html#QVariant

    Parameters
    ----------

    i : int
      Passed on as it is.

    Raises
    ------

    OverflowError
      The number is below -2 ** 63 or above 2 ** 64 - 1, which no form of Qt
      holds.
    """
    #  QVariant::QVariant(int i)
    #  QVariant::QVariant(uint ui)
    #  QVariant::QVariant(qlonglong ll)
    #  QVariant::QVariant(qulonglong ull)
    from ..cute import CuteNumber
    ritual = CuteNumber.chooseForm(i, {
        'int': 'ritual_ZN8QVariantC1Ei',
        'uint': 'ritual_ZN8QVariantC1Ej',
        'qlonglong': 'ritual_ZN8QVariantC1Ex',
        'qulonglong': 'ritual_ZN8QVariantC1Ey',
    })
    self._noteCreation(QVariant, lambda: Rituals.callFrom(
        'QtCore', ritual, i,
    ))

  @overload(bool)
  def __init__(self, b: bool) -> None:
    """
    Notes what was given, for Qt's 'QVariant::QVariant(bool b)', which is
    called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qvariant.html#QVariant

    Parameters
    ----------

    b : bool
      Passed on as it is.
    """
    #  QVariant::QVariant(bool b)
    self._noteCreation(QVariant, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN8QVariantC1Eb', b,
    ))

  @overload(float)
  def __init__(self, d: float) -> None:
    """
    Notes what was given, for Qt's 'QVariant::QVariant(double d)', which is
    called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qvariant.html#QVariant

    Parameters
    ----------

    d : float
      Passed on as it is.
    """
    #  QVariant::QVariant(double d)
    self._noteCreation(QVariant, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN8QVariantC1Ed', d,
    ))

  @overload(QChar)
  def __init__(self, qchar: QChar) -> None:
    """
    Calls Qt's 'QVariant::QVariant(QChar qchar)' at once, as C++ does: Qt
    reads what it is handed as it is now.

    Qt's own words: https://doc.qt.io/qt-6/qvariant.html#QVariant

    Parameters
    ----------

    qchar : QChar
      Passed on as a value: Qt reads the C++ QChar, which stays Python's own.
    """
    #  QVariant::QVariant(QChar qchar)
    self._noteCreation(QVariant, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN8QVariantC1E5QChar', self._valueOf(qchar),
    ))
    self._getUglySide()

  @overload(QDate)
  def __init__(self, date: QDate) -> None:
    """
    Calls Qt's 'QVariant::QVariant(QDate date)' at once, as C++ does: Qt
    reads what it is handed as it is now.

    Qt's own words: https://doc.qt.io/qt-6/qvariant.html#QVariant

    Parameters
    ----------

    date : QDate
      Passed on as a value: Qt reads the C++ QDate, which stays Python's own.
    """
    #  QVariant::QVariant(QDate date)
    self._noteCreation(QVariant, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN8QVariantC1E5QDate', self._valueOf(date),
    ))
    self._getUglySide()

  @overload(QTime)
  def __init__(self, time: QTime) -> None:
    """
    Calls Qt's 'QVariant::QVariant(QTime time)' at once, as C++ does: Qt
    reads what it is handed as it is now.

    Qt's own words: https://doc.qt.io/qt-6/qvariant.html#QVariant

    Parameters
    ----------

    time : QTime
      Passed on as a value: Qt reads the C++ QTime, which stays Python's own.
    """
    #  QVariant::QVariant(QTime time)
    self._noteCreation(QVariant, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN8QVariantC1E5QTime', self._valueOf(time),
    ))
    self._getUglySide()

  @overload(QBitArray)
  def __init__(self, bitarray: QBitArray) -> None:
    """
    Calls Qt's 'QVariant::QVariant(const QBitArray &bitarray)' at once, as
    C++ does: Qt reads what it is handed as it is now.

    Qt's own words: https://doc.qt.io/qt-6/qvariant.html#QVariant

    Parameters
    ----------

    bitarray : QBitArray
      Passed on as a value: Qt reads the C++ QBitArray, which stays Python's
      own.
    """
    #  QVariant::QVariant(const QBitArray &bitarray)
    self._noteCreation(QVariant, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN8QVariantC1ERK9QBitArray',
        self._valueOf(bitarray),
    ))
    self._getUglySide()

  @overload(QByteArray)
  def __init__(self, bytearray: QByteArray) -> None:
    """
    Calls Qt's 'QVariant::QVariant(const QByteArray &bytearray)' at once, as
    C++ does: Qt reads what it is handed as it is now.

    Qt's own words: https://doc.qt.io/qt-6/qvariant.html#QVariant

    Parameters
    ----------

    bytearray : QByteArray
      Passed on as a value: Qt reads the C++ QByteArray, which stays Python's
      own.
    """
    #  QVariant::QVariant(const QByteArray &bytearray)
    self._noteCreation(QVariant, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN8QVariantC1ERK10QByteArray',
        self._valueOf(bytearray),
    ))
    self._getUglySide()

  @overload(QDateTime)
  def __init__(self, datetime: QDateTime) -> None:
    """
    Calls Qt's 'QVariant::QVariant(const QDateTime &datetime)' at once, as
    C++ does: Qt reads what it is handed as it is now.

    Qt's own words: https://doc.qt.io/qt-6/qvariant.html#QVariant

    Parameters
    ----------

    datetime : QDateTime
      Passed on as a value: Qt reads the C++ QDateTime, which stays Python's
      own.
    """
    #  QVariant::QVariant(const QDateTime &datetime)
    self._noteCreation(QVariant, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN8QVariantC1ERK9QDateTime',
        self._valueOf(datetime),
    ))
    self._getUglySide()

  @overload(QHash[str, WAIT['QVariant']])
  def __init__(self, hash: QHash[str, QVariant]) -> None:
    """
    Calls Qt's 'QVariant::QVariant(const QHash<QString, QVariant> &hash)' at
    once, as C++ does: Qt reads what it is handed as it is now.

    Qt's own words: https://doc.qt.io/qt-6/qvariant.html#QVariant

    Parameters
    ----------

    hash : QHash[str, QVariant]
      Passed on as a map of Qt: Qt reads the C++ map, which stays Python's
      own. A dict of Python is made into one first, and refused when a key or
      a value does not fit.
    """
    #  QVariant::QVariant(const QHash<QString, QVariant> &hash)
    self._noteCreation(QVariant, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN8QVariantC1ERK5QHashI7QStringS_E',
        self._valueOf(hash),
    ))
    self._getUglySide()

  @overload(QJsonArray)
  def __init__(self, jsonArray: QJsonArray) -> None:
    """
    Calls Qt's 'QVariant::QVariant(const QJsonArray &jsonArray)' at once, as
    C++ does: Qt reads what it is handed as it is now.

    Qt's own words: https://doc.qt.io/qt-6/qvariant.html#QVariant

    Parameters
    ----------

    jsonArray : QJsonArray
      Passed on as a value: Qt reads the C++ QJsonArray, which stays Python's
      own.
    """
    #  QVariant::QVariant(const QJsonArray &jsonArray)
    self._noteCreation(QVariant, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN8QVariantC1ERK10QJsonArray',
        self._valueOf(jsonArray),
    ))
    self._getUglySide()

  @overload(QJsonObject)
  def __init__(self, jsonObject: QJsonObject) -> None:
    """
    Calls Qt's 'QVariant::QVariant(const QJsonObject &jsonObject)' at once,
    as C++ does: Qt reads what it is handed as it is now.

    Qt's own words: https://doc.qt.io/qt-6/qvariant.html#QVariant

    Parameters
    ----------

    jsonObject : QJsonObject
      Passed on as a value: Qt reads the C++ QJsonObject, which stays
      Python's own.
    """
    #  QVariant::QVariant(const QJsonObject &jsonObject)
    self._noteCreation(QVariant, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN8QVariantC1ERK11QJsonObject',
        self._valueOf(jsonObject),
    ))
    self._getUglySide()

  @overload(QList[WAIT['QVariant']])
  def __init__(self, list: QList[QVariant]) -> None:
    """
    Calls Qt's 'QVariant::QVariant(const QList<QVariant> &list)' at once, as
    C++ does: Qt reads what it is handed as it is now.

    Qt's own words: https://doc.qt.io/qt-6/qvariant.html#QVariant

    Parameters
    ----------

    list : QList[QVariant]
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.
    """
    #  QVariant::QVariant(const QList<QVariant> &list)
    self._noteCreation(QVariant, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN8QVariantC1ERK5QListIS_E', self._valueOf(list),
    ))
    self._getUglySide()

  @overload(QLocale)
  def __init__(self, locale: QLocale) -> None:
    """
    Calls Qt's 'QVariant::QVariant(const QLocale &locale)' at once, as C++
    does: Qt reads what it is handed as it is now.

    Qt's own words: https://doc.qt.io/qt-6/qvariant.html#QVariant

    Parameters
    ----------

    locale : QLocale
      Passed on as a value: Qt reads the C++ QLocale, which stays Python's
      own.
    """
    #  QVariant::QVariant(const QLocale &locale)
    self._noteCreation(QVariant, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN8QVariantC1ERK7QLocale', self._valueOf(locale),
    ))
    self._getUglySide()

  @overload(QMap[str, WAIT['QVariant']])
  def __init__(self, map: QMap[str, QVariant]) -> None:
    """
    Calls Qt's 'QVariant::QVariant(const QMap<QString, QVariant> &map)' at
    once, as C++ does: Qt reads what it is handed as it is now.

    Qt's own words: https://doc.qt.io/qt-6/qvariant.html#QVariant

    Parameters
    ----------

    map : QMap[str, QVariant]
      Passed on as a map of Qt: Qt reads the C++ map, which stays Python's
      own. A dict of Python is made into one first, and refused when a key or
      a value does not fit.
    """
    #  QVariant::QVariant(const QMap<QString, QVariant> &map)
    self._noteCreation(QVariant, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN8QVariantC1ERK4QMapI7QStringS_E',
        self._valueOf(map),
    ))
    self._getUglySide()

  @overload(QRegularExpression)
  def __init__(self, re: QRegularExpression) -> None:
    """
    Calls Qt's 'QVariant::QVariant(const QRegularExpression &re)' at once, as
    C++ does: Qt reads what it is handed as it is now.

    Qt's own words: https://doc.qt.io/qt-6/qvariant.html#QVariant

    Parameters
    ----------

    re : QRegularExpression
      Passed on as a value: Qt reads the C++ QRegularExpression, which stays
      Python's own.
    """
    #  QVariant::QVariant(const QRegularExpression &re)
    self._noteCreation(QVariant, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN8QVariantC1ERK18QRegularExpression',
        self._valueOf(re),
    ))
    self._getUglySide()

  @overload(str)
  def __init__(self, string: str) -> None:
    """
    Notes what was given, for Qt's 'QVariant::QVariant(const QString
    &string)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qvariant.html#QVariant

    Parameters
    ----------

    string : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  QVariant::QVariant(const QString &string)
    self._noteCreation(QVariant, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN8QVariantC1ERK7QString', string,
    ))

  @overload(QStringList)
  def __init__(self, stringlist: QStringList) -> None:
    """
    Calls Qt's 'QVariant::QVariant(const QStringList &stringlist)' at once,
    as C++ does: Qt reads what it is handed as it is now.

    Qt's own words: https://doc.qt.io/qt-6/qvariant.html#QVariant

    Parameters
    ----------

    stringlist : QStringList
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.
    """
    #  QVariant::QVariant(const QStringList &stringlist)
    self._noteCreation(QVariant, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN8QVariantC1ERK5QListI7QStringE',
        self._valueOf(stringlist),
    ))
    self._getUglySide()

  @overload(QUrl)
  def __init__(self, url: QUrl) -> None:
    """
    Calls Qt's 'QVariant::QVariant(const QUrl &url)' at once, as C++ does: Qt
    reads what it is handed as it is now.

    Qt's own words: https://doc.qt.io/qt-6/qvariant.html#QVariant

    Parameters
    ----------

    url : QUrl
      Passed on as a value: Qt reads the C++ QUrl, which stays Python's own.
    """
    #  QVariant::QVariant(const QUrl &url)
    self._noteCreation(QVariant, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN8QVariantC1ERK4QUrl', self._valueOf(url),
    ))
    self._getUglySide()

  @overload(QJsonValue)
  def __init__(self, jsonValue: QJsonValue) -> None:
    """
    Calls Qt's 'QVariant::QVariant(const QJsonValue &jsonValue)' at once, as
    C++ does: Qt reads what it is handed as it is now.

    Qt's own words: https://doc.qt.io/qt-6/qvariant.html#QVariant

    Parameters
    ----------

    jsonValue : QJsonValue
      Passed on as a value: Qt reads the C++ QJsonValue, which stays Python's
      own.
    """
    #  QVariant::QVariant(const QJsonValue &jsonValue)
    self._noteCreation(QVariant, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN8QVariantC1ERK10QJsonValue',
        self._valueOf(jsonValue),
    ))
    self._getUglySide()

  @overload(QModelIndex)
  def __init__(self, modelIndex: QModelIndex) -> None:
    """
    Calls Qt's 'QVariant::QVariant(const QModelIndex &modelIndex)' at once,
    as C++ does: Qt reads what it is handed as it is now.

    Qt's own words: https://doc.qt.io/qt-6/qvariant.html#QVariant

    Parameters
    ----------

    modelIndex : QModelIndex
      Passed on as a value: Qt reads the C++ QModelIndex, which stays
      Python's own.
    """
    #  QVariant::QVariant(const QModelIndex &modelIndex)
    self._noteCreation(QVariant, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN8QVariantC1ERK11QModelIndex',
        self._bareValueOf(modelIndex),
    ))
    self._getUglySide()

  @overload(QUuid)
  def __init__(self, uuid: QUuid) -> None:
    """
    Calls Qt's 'QVariant::QVariant(QUuid uuid)' at once, as C++ does: Qt
    reads what it is handed as it is now.

    Qt's own words: https://doc.qt.io/qt-6/qvariant.html#QVariant

    Parameters
    ----------

    uuid : QUuid
      Passed on as a value: Qt reads the C++ QUuid, which stays Python's own.
    """
    #  QVariant::QVariant(QUuid uuid)
    self._noteCreation(QVariant, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN8QVariantC1E5QUuid', self._valueOf(uuid),
    ))
    self._getUglySide()

  @overload(QSize)
  def __init__(self, size: QSize) -> None:
    """
    Calls Qt's 'QVariant::QVariant(QSize size)' at once, as C++ does: Qt
    reads what it is handed as it is now.

    Qt's own words: https://doc.qt.io/qt-6/qvariant.html#QVariant

    Parameters
    ----------

    size : QSize
      Passed on as a value: Qt reads the C++ QSize, which stays Python's own.
    """
    #  QVariant::QVariant(QSize size)
    self._noteCreation(QVariant, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN8QVariantC1E5QSize', self._valueOf(size),
    ))
    self._getUglySide()

  @overload(QSizeF)
  def __init__(self, size: QSizeF) -> None:
    """
    Calls Qt's 'QVariant::QVariant(QSizeF size)' at once, as C++ does: Qt
    reads what it is handed as it is now.

    Qt's own words: https://doc.qt.io/qt-6/qvariant.html#QVariant

    Parameters
    ----------

    size : QSizeF
      Passed on as a value: Qt reads the C++ QSizeF, which stays Python's
      own.
    """
    #  QVariant::QVariant(QSizeF size)
    self._noteCreation(QVariant, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN8QVariantC1E6QSizeF', self._valueOf(size),
    ))
    self._getUglySide()

  @overload(QPoint)
  def __init__(self, pt: QPoint) -> None:
    """
    Calls Qt's 'QVariant::QVariant(QPoint pt)' at once, as C++ does: Qt reads
    what it is handed as it is now.

    Qt's own words: https://doc.qt.io/qt-6/qvariant.html#QVariant

    Parameters
    ----------

    pt : QPoint
      Passed on as a value: Qt reads the C++ QPoint, which stays Python's
      own.
    """
    #  QVariant::QVariant(QPoint pt)
    self._noteCreation(QVariant, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN8QVariantC1E6QPoint', self._valueOf(pt),
    ))
    self._getUglySide()

  @overload(QPointF)
  def __init__(self, pt: QPointF) -> None:
    """
    Calls Qt's 'QVariant::QVariant(QPointF pt)' at once, as C++ does: Qt
    reads what it is handed as it is now.

    Qt's own words: https://doc.qt.io/qt-6/qvariant.html#QVariant

    Parameters
    ----------

    pt : QPointF
      Passed on as a value: Qt reads the C++ QPointF, which stays Python's
      own.
    """
    #  QVariant::QVariant(QPointF pt)
    self._noteCreation(QVariant, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN8QVariantC1E7QPointF', self._valueOf(pt),
    ))
    self._getUglySide()

  @overload(QLine)
  def __init__(self, line: QLine) -> None:
    """
    Calls Qt's 'QVariant::QVariant(QLine line)' at once, as C++ does: Qt
    reads what it is handed as it is now.

    Qt's own words: https://doc.qt.io/qt-6/qvariant.html#QVariant

    Parameters
    ----------

    line : QLine
      Passed on as a value: Qt reads the C++ QLine, which stays Python's own.
    """
    #  QVariant::QVariant(QLine line)
    self._noteCreation(QVariant, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN8QVariantC1E5QLine', self._valueOf(line),
    ))
    self._getUglySide()

  @overload(QLineF)
  def __init__(self, line: QLineF) -> None:
    """
    Calls Qt's 'QVariant::QVariant(QLineF line)' at once, as C++ does: Qt
    reads what it is handed as it is now.

    Qt's own words: https://doc.qt.io/qt-6/qvariant.html#QVariant

    Parameters
    ----------

    line : QLineF
      Passed on as a value: Qt reads the C++ QLineF, which stays Python's
      own.
    """
    #  QVariant::QVariant(QLineF line)
    self._noteCreation(QVariant, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN8QVariantC1E6QLineF', self._valueOf(line),
    ))
    self._getUglySide()

  @overload(QRect)
  def __init__(self, rect: QRect) -> None:
    """
    Calls Qt's 'QVariant::QVariant(QRect rect)' at once, as C++ does: Qt
    reads what it is handed as it is now.

    Qt's own words: https://doc.qt.io/qt-6/qvariant.html#QVariant

    Parameters
    ----------

    rect : QRect
      Passed on as a value: Qt reads the C++ QRect, which stays Python's own.
    """
    #  QVariant::QVariant(QRect rect)
    self._noteCreation(QVariant, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN8QVariantC1E5QRect', self._valueOf(rect),
    ))
    self._getUglySide()

  @overload(QRectF)
  def __init__(self, rect: QRectF) -> None:
    """
    Calls Qt's 'QVariant::QVariant(QRectF rect)' at once, as C++ does: Qt
    reads what it is handed as it is now.

    Qt's own words: https://doc.qt.io/qt-6/qvariant.html#QVariant

    Parameters
    ----------

    rect : QRectF
      Passed on as a value: Qt reads the C++ QRectF, which stays Python's
      own.
    """
    #  QVariant::QVariant(QRectF rect)
    self._noteCreation(QVariant, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN8QVariantC1E6QRectF', self._valueOf(rect),
    ))
    self._getUglySide()

  @overload(QEasingCurve)
  def __init__(self, easing: QEasingCurve) -> None:
    """
    Calls Qt's 'QVariant::QVariant(const QEasingCurve &easing)' at once, as
    C++ does: Qt reads what it is handed as it is now.

    Qt's own words: https://doc.qt.io/qt-6/qvariant.html#QVariant

    Parameters
    ----------

    easing : QEasingCurve
      Passed on as a value: Qt reads the C++ QEasingCurve, which stays
      Python's own.
    """
    #  QVariant::QVariant(const QEasingCurve &easing)
    self._noteCreation(QVariant, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN8QVariantC1ERK12QEasingCurve',
        self._valueOf(easing),
    ))
    self._getUglySide()

  @overload(QJsonDocument)
  def __init__(self, jsonDocument: QJsonDocument) -> None:
    """
    Calls Qt's 'QVariant::QVariant(const QJsonDocument &jsonDocument)' at
    once, as C++ does: Qt reads what it is handed as it is now.

    Qt's own words: https://doc.qt.io/qt-6/qvariant.html#QVariant

    Parameters
    ----------

    jsonDocument : QJsonDocument
      Passed on as a value: Qt reads the C++ QJsonDocument, which stays
      Python's own.
    """
    #  QVariant::QVariant(const QJsonDocument &jsonDocument)
    self._noteCreation(QVariant, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN8QVariantC1ERK13QJsonDocument',
        self._valueOf(jsonDocument),
    ))
    self._getUglySide()

  @overload(QPersistentModelIndex)
  def __init__(self, modelIndex: QPersistentModelIndex) -> None:
    """
    Calls Qt's 'QVariant::QVariant(const QPersistentModelIndex &modelIndex)'
    at once, as C++ does: Qt reads what it is handed as it is now.

    Qt's own words: https://doc.qt.io/qt-6/qvariant.html#QVariant

    Parameters
    ----------

    modelIndex : QPersistentModelIndex
      Passed on as a value: Qt reads the C++ QPersistentModelIndex, which
      stays Python's own.
    """
    #  QVariant::QVariant(const QPersistentModelIndex &modelIndex)
    self._noteCreation(QVariant, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN8QVariantC1ERK21QPersistentModelIndex',
        self._valueOf(modelIndex),
    ))
    self._getUglySide()

  @overload(NoneType)
  def __init__(self, str: Optional[str]) -> None:
    """
    Notes what was given, for Qt's 'QVariant::QVariant(const char *str)',
    which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qvariant.html#QVariant

    Parameters
    ----------

    str : Optional[str]
      Passed on as the bytes of the text. None is passed on as no text.
    """
    #  QVariant::QVariant(const char *str)
    self._noteCreation(QVariant, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN8QVariantC1EPKc', self._bytesOf(str),
    ))

  @overload(QLatin1String)
  def __init__(self, string: QLatin1String) -> None:
    """
    Calls Qt's 'QVariant::QVariant(QLatin1StringView string)' at once, as C++
    does: Qt reads what it is handed as it is now.

    Qt's own words: https://doc.qt.io/qt-6/qvariant.html#QVariant

    Parameters
    ----------

    string : QLatin1String
      Passed on as a value: Qt reads the C++ QLatin1String, which stays
      Python's own.
    """
    #  QVariant::QVariant(QLatin1StringView string)
    self._noteCreation(QVariant, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN8QVariantC1E13QLatin1String',
        self._valueOf(string),
    ))
    self._getUglySide()

  @overload(Type)
  def __init__(self, type: Type) -> None:
    """
    Notes what was given, for Qt's 'QVariant::QVariant(Type type)', which is
    called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qvariant.html#QVariant

    Parameters
    ----------

    type : Type
      Passed on as its number.
    """
    #  QVariant::QVariant(Type type)
    self._noteCreation(QVariant, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN8QVariantC1ENS_4TypeE', type.value,
    ))

  @overload(QMetaType)
  @overload(QMetaType, object)
  def __init__(self, type: QMetaType, copy: object = None) -> None:
    """
    Calls Qt's 'QVariant::QVariant(QMetaType type, const void *copy)' at
    once, as C++ does: Qt reads what it is handed as it is now.

    Qt's own words: https://doc.qt.io/qt-6/qvariant.html#QVariant

    Parameters
    ----------

    type : QMetaType
      Passed on as a value: Qt reads the C++ QMetaType, which stays Python's
      own.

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
    #  QVariant::QVariant(QMetaType type, const void *copy)
    copy = self._memoryOf(copy, None, False)
    type._cuteHeld(copy, 'QVariant::QVariant', 'copy')
    self._noteCreation(QVariant, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN8QVariantC1E9QMetaTypePKv',
        self._valueOf(type), copy[0],
    ))
    self._getUglySide()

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

  @overload(THIS)
  def swap(self, other: QVariant) -> None:
    """
    Calls Qt's 'void QVariant::swap(QVariant &other)'.

    Qt's own words: https://doc.qt.io/qt-6/qvariant.html#swap

    Parameters
    ----------

    other : QVariant
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.
    """
    #  void QVariant::swap(QVariant &other)
    self.uglySide.call('ritual_ZN8QVariant4swapERS_', self._valueOf(other))

  @overload(QMetaType)
  def convert(self, type: QMetaType) -> bool:
    """
    Calls Qt's 'bool QVariant::convert(QMetaType type)'.

    Qt's own words: https://doc.qt.io/qt-6/qvariant.html#convert

    Parameters
    ----------

    type : QMetaType
      Passed on as a value: Qt reads the C++ QMetaType, which stays Python's
      own.
    """
    #  bool QVariant::convert(QMetaType type)
    self._needModel()
    return self.uglySide.call(
        'ritual_ZN8QVariant7convertE9QMetaType', self._valueOf(type),
    )

  @overload(int)
  def convert(self, targetTypeId: int) -> bool:
    """
    Calls Qt's 'bool QVariant::convert(int targetTypeId)'.

    Qt's own words: https://doc.qt.io/qt-6/qvariant.html#convert

    Parameters
    ----------

    targetTypeId : int
      Passed on as it is.
    """
    #  bool QVariant::convert(int targetTypeId)
    self._needModel()
    return self.uglySide.call('ritual_ZN8QVariant7convertEi', targetTypeId)

  @overload(int, object)
  def convert(self, type: int, ptr: object) -> bool:
    """
    Calls Qt's 'bool QVariant::convert(int type, void *ptr) const'.

    Qt's own words: https://doc.qt.io/qt-6/qvariant.html#convert

    Parameters
    ----------

    type : int
      Passed on as it is.

    ptr : object
      Memory Qt writes into, without a look, as an object of the type that is
      there. For a type of plain values (numbers, QPoint, QSize, a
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
    #  bool QVariant::convert(int type, void *ptr) const
    ptr = self._memoryOf(ptr, None, True)
    from . import QMetaType
    QMetaType(type)._cuteHeld(ptr, 'QVariant::convert', 'ptr', False)
    return self.uglySide.call(
        'ritual_ZNK8QVariant7convertEiPv', type, ptr[0],
    )

  def clear(self) -> None:
    """
    Calls Qt's 'void QVariant::clear()'.

    Qt's own words: https://doc.qt.io/qt-6/qvariant.html#clear
    """
    #  void QVariant::clear()
    self.uglySide.call('ritual_ZN8QVariant5clearEv')

  def detach(self) -> None:
    """
    Calls Qt's 'void QVariant::detach()'.

    Qt's own words: https://doc.qt.io/qt-6/qvariant.html#detach
    """
    #  void QVariant::detach()
    self.uglySide.call('ritual_ZN8QVariant6detachEv')

  @overload(QDataStream)
  def load(self, ds: QDataStream) -> None:
    """
    Calls Qt's 'void QVariant::load(QDataStream &ds)'.

    Qt's own words: https://doc.qt.io/qt-6/qvariant.html#load

    Parameters
    ----------

    ds : QDataStream
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.
    """
    #  void QVariant::load(QDataStream &ds)
    self.uglySide.call(
        'ritual_ZN8QVariant4loadER11QDataStream', self._addressOf(ds),
    )

  @overload(QDataStream)
  def save(self, ds: QDataStream) -> None:
    """
    Calls Qt's 'void QVariant::save(QDataStream &ds) const'.

    Qt's own words: https://doc.qt.io/qt-6/qvariant.html#save

    Parameters
    ----------

    ds : QDataStream
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.
    """
    #  void QVariant::save(QDataStream &ds) const
    self.uglySide.call(
        'ritual_ZNK8QVariant4saveER11QDataStream', self._addressOf(ds),
    )

  def data(self) -> Optional[int]:
    """
    Calls Qt's 'void *QVariant::data()'.

    Qt's own words: https://doc.qt.io/qt-6/qvariant.html#data

    Returns
    -------

    Optional[int]
      The address Qt gave back, a 'void *', as a number; None when Qt gave
      back no address.
    """
    #  void *QVariant::data()
    return self.uglySide.call('ritual_ZN8QVariant4dataEv')

  @overload(int, object)
  def create(self, type: int, copy: object) -> None:
    """
    Calls Qt's 'void QVariant::create(int type, const void *copy)'.

    Qt's own words: https://doc.qt.io/qt-6/qvariant.html#create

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
      is taken as no address: Qt then makes an object of its own.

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
    #  void QVariant::create(int type, const void *copy)
    copy = self._memoryOf(copy, None, False)
    from . import QMetaType
    QMetaType(type)._cuteHeld(copy, 'QVariant::create', 'copy')
    self.uglySide.call('ritual_ZN8QVariant6createEiPKv', type, copy[0])

  @overload(QMetaType, object)
  def create(self, type: QMetaType, copy: object) -> None:
    """
    Calls Qt's 'void QVariant::create(QMetaType type, const void *copy)'.

    Qt's own words: https://doc.qt.io/qt-6/qvariant.html#create

    Parameters
    ----------

    type : QMetaType
      Passed on as a value: Qt reads the C++ QMetaType, which stays Python's
      own.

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
    #  void QVariant::create(QMetaType type, const void *copy)
    copy = self._memoryOf(copy, None, False)
    type._cuteHeld(copy, 'QVariant::create', 'copy')
    self.uglySide.call(
        'ritual_ZN8QVariant6createE9QMetaTypePKv',
        self._valueOf(type), copy[0],
    )

  @overload(int, object)
  def view(self, type: int, ptr: object) -> bool:
    """
    Calls Qt's 'bool QVariant::view(int type, void *ptr)'.

    Qt's own words: https://doc.qt.io/qt-6/qvariant.html#view

    Parameters
    ----------

    type : int
      Passed on as it is.

    ptr : object
      Memory Qt writes into, without a look, as a view, an object of the
      type. For a type of plain values (numbers, QPoint, QSize, a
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
    #  bool QVariant::view(int type, void *ptr)
    ptr = self._memoryOf(ptr, None, True)
    from . import QMetaType
    QMetaType(type)._cuteHeld(ptr, 'QVariant::view', 'ptr', False)
    return self.uglySide.call('ritual_ZN8QVariant4viewEiPv', type, ptr[0])

  def data_ptr(self) -> Private:
    """
    Calls Qt's 'DataPtr &QVariant::data_ptr()': the QVariant::Private
    inside this QVariant, where its value lives. Written by hand on
    2026-12-12: the Private is the first member of the QVariant and sits
    at its address, where '_cuteAt' finds this cute QVariant and gives it
    back; the Private is read in place instead, as '_cuteInside' gives a
    member, so a change made through it is a change of this QVariant, and
    it holds this QVariant as long as it lives.

    Qt's own words: https://doc.qt.io/qt-6/qvariant.html#data_ptr

    Returns
    -------

    Private
      The cute object standing for the Private inside this QVariant,
      which the QVariant keeps owning.
    """
    #  DataPtr &QVariant::data_ptr()
    address = self.uglySide.call('ritual_ZN8QVariant8data_ptrEv')
    return QVariant.Private._cuteInside(address, self)

  def emplace(self, *args: Any) -> Any:
    """
    Puts a new value of a class in the place of what the QVariant holds,
    made of the arguments given, as Qt's templates 'T
    &QVariant::emplace<T>(Args &&...args)' and 'T &QVariant::emplace<T,
    U>(std::initializer_list<U> list, Args &&...args)' do. The class C++
    writes in angle brackets comes last, after what the value is made of:
    'emplace<QPoint>(3, 4)' is 'emplace(3, 4, QPoint)', and
    'emplace<QString>()' is 'emplace(str)'. A list in braces of C++ is a
    list of Python. Written by hand, on Qt's public API: Python makes the
    new value first, of the arguments, in a QVariant of its own, and the
    box takes it by Qt's 'swap', so whatever refuses the arguments leaves
    the box as it was. The old value goes with the other QVariant. What
    came back from 'emplace' before stands for a value that is gone, as a
    reference of C++ would.

    Qt's own words: https://doc.qt.io/qt-6/qvariant.html#emplace

    What the value is made of
    -------------------------

    - A cute class of a value, as QPoint: what its own constructors take,
      as 'QPoint(3, 4)'; the new value is a copy of the object they make.
    - bool and float: nothing, for False and 0.0, or one number.
    - int, C++'s 'int', and one of cutienator's sized numbers, as
      'quint8': nothing, for 0, or one whole number that fits.
    - str, bytes, list and dict, Qt's QString, QByteArray, QVariantList
      and QVariantMap: nothing, for an empty one, or one value of the
      type.
    - An enum or flags of Qt: nothing, for 0, or one member of it.
    - A QObject class: nothing or None, for no object, or one object of
      the class. The box then holds the address of the object, as
      'QObject *', as the box 'fromValue' makes of a QObject does.

    Parameters
    ----------

    *args : Any
      What the new value is made of, then its class.

    Returns
    -------

    Any
      The new value where it is, in the box, as C++ gives a reference to
      it: a cute object of the class standing for it, which holds the
      box; for bool, int, float, a sized number and an enum the 'ctypes'
      number there, whose 'value' reads and writes it; for a QObject
      class the 'ctypes.c_void_p' the address is in. For str, bytes, list
      and dict, which Python has no object in place for, the value as
      'value' gives it, a copy.

    Raises
    ------

    TypeError
      The last argument is no class; the class cannot be made of the
      arguments before it, which the C++ compiler refuses too; or a
      QVariant cannot hold a value of the class: one whose values cannot
      be copied or removed, in the words of Qt's 'static_assert'. Nothing
      reaches C++ then, and the box keeps what it held.

    OverflowError
      A whole number is too large for C++'s 'int' or for the sized number
      named. The box keeps what it held.
    """
    from ..cute import CuteFlags, CuteJoin, CuteNumber, Signal
    from ..cute._signal import SIZED
    from . import QMetaType, QObject
    if not args or not isinstance(args[-1], type):
      infoSpec = """Qt's 'QVariant::emplace' is told the class of the new
      value: give it last, after what the value is made of, as
      'emplace(3, 4, QPoint)'."""
      raise TypeError(' '.join(infoSpec.split()))
    cls, given = args[-1], args[:-1]
    self._refuseUnsuitable(cls)
    #  The type of C++ the class names, as '_refuseUnsuitable' reads it.
    if issubclass(cls, CuteNumber) and cls.__qt_type__ is not None:
      metaType = QMetaType(Rituals.callFrom(
          'QtCore', 'ritual_cute_type_id', cls.__qt_type__.encode()))
    elif issubclass(cls, QObject):
      metaType = QMetaType(QVariant.__qobject_star__)
    else:
      metaType = QMetaType.fromType(cls)
    typeId = metaType.id()
    #  The new value, in a QVariant of its own, 'made'. Python makes it
    #  of the arguments here, so whatever refuses them does so before
    #  the box is touched.
    count = len(given)
    first = given[0] if count == 1 else None
    made = None
    if issubclass(cls, QObject):
      takes = 'nothing, None or one object of the class'
      if not count or (count == 1 and isinstance(first, (cls, NoneType))):
        #  'T' is the address of an object, and None is no object.
        pointer = ctypes.c_void_p(
            None if first is None else first._addressAs('QObject'))
        made = QVariant._cuteOwning(Rituals.callFrom(
            'QtCore', 'ritual_cute_variant_of', typeId,
            ctypes.addressof(pointer)))
    elif issubclass(cls, (CuteNum, CuteFlags)):
      takes = 'nothing or one member of it'
      if not count:
        made = QVariant.fromValue(0)
      elif count == 1 and (isinstance(first, cls) or (
          isinstance(first, CuteJoin) and issubclass(cls, CuteFlags))):
        #  Qt makes the enum of its number.
        made = QVariant.fromValue(first.value)
    elif cls in (bool, float):
      takes = 'nothing or one number'
      if not count or (count == 1 and isinstance(first, (int, float))):
        made = QVariant.fromValue(cls(*given))
    elif cls is int or issubclass(cls, CuteNumber):
      takes = 'nothing or one whole number'
      if not count or (count == 1 and isinstance(first, int)):
        #  A sized number refuses what it cannot hold by itself.
        number = cls(*given)
        if cls is int and not -2 ** 31 <= number < 2 ** 31:
          infoSpec = """C++'s 'int' holds -2147483648 to 2147483647, not
          %d: name a wider number, as 'qint64'."""
          raise OverflowError(' '.join((infoSpec % number).split()))
        made = QVariant.fromValue(number)
    elif cls in (str, bytes, list, dict):
      takes = "nothing or one '%s'" % cls.__name__
      if not count or (count == 1 and isinstance(first, cls)):
        made = QVariant.fromValue(cls(*given))
    else:
      #  A class of Qt: its own constructors say what it is made of, and
      #  refuse the rest. The C++ object is made here, at '_valueOf', and
      #  the QVariant holds a copy of it.
      value = cls(*given)
      made = QVariant._cuteOwning(Rituals.callFrom(
          'QtCore', 'ritual_cute_variant_of', typeId,
          CuteMixin._valueOf(value)))
    if made is None:
      infoSpec = """Qt's 'QVariant::emplace' makes a '%s' of %s, not of
      (%s)."""
      shown = ', '.join(type(each).__name__ for each in given)
      info = infoSpec % (cls.__name__, takes, shown)
      raise TypeError(' '.join(info.split()))
    if made.typeId() != typeId and not made.convert(metaType):
      infoSpec = """Qt cannot make a '%s' of the '%s' given."""
      info = infoSpec % (metaType.name(), made.typeName())
      raise TypeError(' '.join(info.split()))
    #  The box takes the new value; the old one goes with 'made'.
    self.swap(made)
    if cls in (str, bytes, list, dict):
      return self.value(cls)
    if issubclass(cls, QObject):
      return self._placeOf(ctypes.c_void_p)
    if issubclass(cls, CuteNumber):
      return self._placeOf(SIZED[cls.__qt_type__])
    if issubclass(cls, (CuteNum, CuteFlags)):
      return self._placeOf(Signal._enumNumber(
          metaType.sizeOf(), metaType.flags().value))
    return self._findInPlace(cls)

  def _placeOf(self, kind: Any) -> Any:
    """Gives the 'ctypes' number lying in the box, which holds the box: in
    'QVariant().emplace(5, int).value' nothing else does. Written by hand,
    for 'emplace' and '_findInPlace'."""
    number = kind.from_address(self.data())
    number.__kept_box__ = self
    return number

  @staticmethod
  def fromStdVariant(value: Any) -> QVariant:
    """
    Gives a new QVariant of the value a 'std::variant' of C++ holds, as
    Qt's templates 'QVariant QVariant::fromStdVariant<Types...>(const
    std::variant<Types...> &value)' and 'QVariant
    QVariant::fromStdVariant<Types...>(std::variant<Types...> &&value)'
    do. A 'std::variant' holds one value, of one of the types it names;
    in Python that is the value itself, whose type is the one in use, so
    'fromStdVariant(value)' takes the value: 'fromStdVariant(7)',
    'fromStdVariant(QPoint(3, 4))'. None stands for the one that holds
    nothing, C++'s 'std::monostate', of which Qt makes an empty
    QVariant. Written by hand, on 'fromValue': None, for
    'std::monostate', gives an empty QVariant, as 'fromValue' of it does in
    C++.

    Qt's own words: https://doc.qt.io/qt-6/qvariant.html#fromStdVariant

    Parameters
    ----------

    value : Any
      The value, or None.

    Returns
    -------

    QVariant
      A new QVariant of the type of the value, as 'fromValue' makes it;
      for None one that holds nothing. Python owns it.
    """
    if value is None:
      return QVariant()
    return QVariant.fromValue(value)

  @staticmethod
  def fromValue(value: Any) -> QVariant:
    """
    Gives a new QVariant holding a copy of a value, as Qt's template
    'QVariant QVariant::fromValue(const T &value)' does for the type of
    the value: Qt copies it in by the QMetaType of its type, so the box
    holds what C++ would put in it. Written by hand: a function template
    is no single function RitualGenerator can write a ritual for.

    Qt's own words: https://doc.qt.io/qt-6/qvariant.html#fromValue

    What it holds
    -------------

    - A value of a class of Qt, as a QColor or a QUrl: a copy, of its
      type.
    - A QObject: the address of it, as 'QObject *'; the object itself is
      not copied, and the box does not keep it alive.
    - bool, int, float, str: by QVariant's own constructors, as C++
      does for a literal: an int as 'int', or as 'qlonglong' where it
      does not fit in one; a float as 'double'.
    - bytes, a list (of text alone as a 'QStringList'), a dict with text
      keys: as Qt has them.
    - A member of an enumerating class of Qt: of its type, as 'Qt::Key',
      which 'value()' gives as the member; where Qt's meta-types do not know
      the class, as that of 'QDir.Filter', its number, an 'int'. In a list
      or a dict it is its number, as C++ puts it into a QVariantList, and
      'QVariant(member)' is an 'int' as in C++.
    - A QVariant: itself.
    - None: nothing, as 'QVariant()'.
    - Any other object, as one of a class of the program, a set, a function
      or a 'datetime.date': the object itself, which 'value()' gives back.
      It is held until the last copy Qt makes of the QVariant goes. Qt, QML
      and a QSettings see nothing of it.

    Parameters
    ----------

    value : Any
      What the new QVariant holds.

    Returns
    -------

    QVariant
      A new QVariant, which Python owns.
    """
    try:
      return QVariant._ofQt(value)
    except TypeError:
      return QVariant.__carry_as__(value)

  @staticmethod
  def _ofQt(value: Any) -> QVariant:
    """
    Gives a new QVariant of a value Qt has one of, for 'fromValue' and
    '__cast_as__'. Written by hand on 2026-12-22 (the ledger's P221); it was
    'fromValue' itself.

    Raises
    ------

    TypeError
      Qt has no QVariant of such a value: its type has no QMetaType.
    """
    from ..cute import CuteValue
    from . import QObject
    if isinstance(value, QObject):
      address = ctypes.c_void_p(value._addressAs('QObject'))
      made = Rituals.callFrom(
          'QtCore', 'ritual_cute_variant_of', QVariant.__qobject_star__,
          ctypes.addressof(address))
      return QVariant._cuteOwning(made)
    if type(value) in (bool, float, str):
      return QVariant(value)
    if type(value) is int and -2 ** 31 <= value < 2 ** 31:
      return QVariant(value)
    return CuteValue.toVariant(value)

  #  The numbers of C a number '_findInPlace' gives a place of, by its
  #  class of Python (by hand, 2026-12-06).
  __number_places__ = {
      bool: ctypes.c_bool, int: ctypes.c_int, float: ctypes.c_double}

  def _findInPlace(self, cls: type) -> Any:
    """
    Gives the value the QVariant holds in place, for what 'emplace' gives
    back, on Qt's public 'void *QVariant::data()'. Written by hand (it was
    'typedData', Qt's private template, until 2026-12-08). As in C++, the
    box is made its own first (it detaches), and a change made through
    what comes back is a change of what the box holds.

    What comes back
    ---------------

    - A cute object of 'cls' standing for the value in the box, holding
      the box, which lives as long as it is held.
    - For bool, int and float, the 'ctypes' number in the box
      ('c_bool', 'c_int', 'c_double'), whose 'value' reads and writes it.
    - For a QObject class, the 'ctypes.c_void_p' the box holds the address
      of the object in, as 'T *' is 'QObject **' then.

    Raises
    ------

    TypeError
      The box holds no value of that type (C++ gives what is there as
      if it were one), or the type is text, bytes, a list or a dict,
      which Python has no object in place for: 'value' gives a copy.
    """
    from ..cute._signal import POINTER_TO_QOBJECT
    from . import QMetaType, QObject
    if isinstance(cls, type) and issubclass(cls, QObject):
      held = QMetaType(self.typeId())
      if not held.flags().value & POINTER_TO_QOBJECT:
        infoSpec = """The QVariant holds a '%s', not the address of a
        QObject."""
        raise TypeError(' '.join((infoSpec % self.typeName()).split()))
      return self._placeOf(ctypes.c_void_p)
    if cls in (str, bytes, list, dict):
      infoSpec = """Python has no '%s' in place: 'value(%s)' gives a
      copy."""
      info = infoSpec % (cls.__name__, cls.__name__)
      raise TypeError(' '.join(info.split()))
    wanted = QMetaType.fromType(cls)
    if self.typeId() != wanted.id():
      infoSpec = """The QVariant holds a '%s', not a '%s'."""
      info = infoSpec % (self.typeName(), wanted.name())
      raise TypeError(' '.join(info.split()))
    if cls in self.__number_places__:
      return self._placeOf(self.__number_places__[cls])
    return cls._cuteInside(self.data(), self)

  def value(self, cls: Optional[type] = None) -> Any:
    """
    Gives what the QVariant holds, as Qt's template 'T QVariant::value()
    const': with no class, as it is, of the type the box says it holds;
    with a class, converted to it by Qt, by whatever the class or anyone
    taught Qt for that pair of types, as C++ does. Written by hand: a
    function template is no single function RitualGenerator can write a
    ritual for; 'value<QColor>' is 'value(QColor)'.

    Qt's own words: https://doc.qt.io/qt-6/qvariant.html#value

    What comes back
    ---------------

    - bool, int, float, str, bytes, list, dict for what Python has as its
      own (a number, text, a QByteArray, a QStringList, lists and maps of
      QVariant), as asked for with one of these types.
    - One of cutienator's sized numbers, as 'value(quint8)'; C++ cuts off
      what does not fit, Python raises OverflowError.
    - A copy, of its cute class, of a value of a class of Qt, as a QColor;
      Python owns the copy.
    - The cute object of a QObject the box holds the address of, or None
      for no object.
    - A tuple of two, for a pair of C++ of whatever types, as the name and
      the password 'QOpcUaAuthenticationInformation.authenticationData'
      gives, each as this function would give it.
    - The member, for a value of an enumerating class of Qt, as
      'label.property('alignment').value()' gives one of Qt.AlignmentFlag.
    - None, with no class, for a box that holds nothing.

    Parameters
    ----------

    cls : Optional[type]
      The class wanted; None, as left out, for what the box holds as it
      is.

    Returns
    -------

    Any
      What the box holds, as said above.

    Raises
    ------

    TypeError
      Qt cannot convert what the box holds to the class (where C++ would
      give an empty one), the box holds nothing and a class is asked for,
      or Python cannot take a value of that type yet.
    """
    from ..cute import CuteFlags, CuteNum, CuteNumber, CuteValue
    from ..cute import NamedCall, Signal
    from . import QObject
    typeId = self.typeId()
    if cls is None:
      if not typeId:
        return None
      found = CuteValue.fromVariant(self, typeId)
      if found is not self:
        return found
      #  A list of objects of QML, as 'property list<Page> many', is a
      #  QQmlListProperty around a copy of its struct (2026-12-19, P130).
      from . import QMetaType
      if QMetaType.TypeFlag.IsQmlList in self.metaType().flags():
        from ..QtQml import QQmlListProperty
        return QQmlListProperty._cuteFromVariant(self)
      halves = self._findHalves()
      if halves is not None:
        return halves
      #  A list of one type, as a 'list<int>' of QML, is its cute QList.
      cls = NamedCall._findListClass(typeId) or (
          Signal._findPythonType(typeId))
    if not typeId:
      infoSpec = """The QVariant holds nothing, so there is no '%s' to
      give."""
      raise TypeError(' '.join((infoSpec % cls.__name__).split()))
    if cls is tuple:
      halves = self._findHalves()
      if halves is None:
        infoSpec = """The '%s' this QVariant holds is no pair, so there is
        no tuple to give."""
        info = infoSpec % self.typeName()
        raise TypeError(' '.join(info.split()))
      return halves
    if cls in self.__python_types__:
      box = self._findConverted(self.__python_types__[cls])
      return CuteValue.fromVariant(box)
    if isinstance(cls, type) and issubclass(cls, CuteNumber) and (
        cls.__qt_type__ is not None):
      number = CuteValue.fromVariant(self)
      return cls(number if type(number) is int else self.value(int))
    if isinstance(cls, type) and issubclass(cls, (CuteNum, CuteFlags)):
      own = CuteValue.fromVariant(self)
      if type(own) is cls:
        #  A member, one Qt gave no name too, as a QEvent.Type of a program.
        return own
      number = self.value(int)
      if issubclass(cls, CuteFlags):
        #  Any bits are a value of flags, as a combination of some.
        return cls(number)
      cast = cls.__cast_as__(number)
      if cast is NotImplemented:
        infoSpec = """The QVariant holds %d, which no '%s' is."""
        info = infoSpec % (number, cls.__name__)
        raise TypeError(' '.join(info.split()))
      return cast
    if isinstance(cls, type) and issubclass(cls, QObject):
      return self._findObject(cls)
    qtClass = getattr(cls, '__qt_class__', None)
    if not isinstance(qtClass, str):
      infoSpec = """A QVariant cannot give a '%s': it is no class of Qt
      and none of bool, int, float, str, bytes, list or dict."""
      raise TypeError(' '.join((infoSpec % cls.__name__).split()))
    if (self.typeName() or '').endswith('*'):
      return self._findPointed(cls)
    if qtClass in ('QAssociativeIterable', 'QSequentialIterable'):
      return self._findIterable(cls)
    box = self._findConverted(qtClass, cls)
    holder = (ctypes.c_void_p * 1)(box.constData())
    address = Rituals.callFrom(
        'QtCore', 'ritual_cute_slot_copy', ctypes.addressof(holder), 0,
        box.typeId())
    if qtClass == 'QModelIndex':
      #  It may have been in here for long (the ledger's P237).
      IndexUgly.doubt(address)
    return cls._cuteOwning(address)

  def _findIterable(self, cls: type) -> Any:
    """
    Gives a QAssociativeIterable over the map the QVariant holds, or a
    QSequentialIterable over its list, of whatever types. It reads a copy of
    what is in here now, which shares its data with this one until either
    changes, and stays as long as the iterable does: this one may be cleared
    or swapped. Written by hand on 2026-12-26 (the ledger's P386 and P392),
    for 'value'.

    Raises
    ------

    TypeError
      The QVariant holds no map, or no list.
    """
    own = QVariant(self)
    address = own.uglySide.call('ritual_cute_variant_%s' % cls.__qt_class__)
    if not address:
      infoSpec = """Qt has no '%s' over the '%s' this QVariant holds."""
      info = infoSpec % (cls.__qt_class__, self.typeName())
      raise TypeError(' '.join(info.split()))
    made = cls._cuteOwning(address)
    made._standOn(own)
    return made

  def _findHalves(self) -> Optional[tuple]:
    """
    Gives the pair of C++ the QVariant holds, a 'std::pair' of whatever two
    types Qt can box, as a tuple of Python, or None where it holds no pair.
    Written by hand on 2026-12-26 (the ledger's P380), for 'value', on the
    ritual 'ritual_cute_variant_half'.
    """
    boxes = []
    for isSecond in (False, True):
      address = self.uglySide.call('ritual_cute_variant_half', isSecond)
      if not address:
        return None
      boxes.append(QVariant._cuteOwning(address).value())
    return tuple(boxes)

  def _findConverted(self, qtType: str, cls: Any = None) -> QVariant:
    """
    Gives a QVariant holding what this one holds as a type of Qt, named
    as QMetaType names it ('qlonglong', 'QColor'): this one, where it
    holds that type already, else a copy Qt converted. The part of Qt of
    a cute class 'cls' is opened first, as Qt knows the names of a
    part's types only once its library is open; a type of a cute class
    Qt knows no name of yet is found by 'QMetaType.fromType'. Written by
    hand, for 'value'.

    Raises
    ------

    TypeError
      Qt knows no type of the name, or cannot convert to it.
    """
    from . import QMetaType
    partName = None if cls is None else cls._getPartName()
    if partName is not None:
      Rituals.getOpened(partName)
    target = Rituals.callFrom(
        'QtCore', 'ritual_cute_type_id', qtType.encode())
    if not target and cls is not None:
      #  A type nothing has registered yet, as QFileInfo: its QMetaType
      #  as C++ has the compiler fill it in, which registers it (by hand,
      #  2026-12-06).
      target = QMetaType.fromType(cls).id()
    if not target:
      infoSpec = """Qt knows no type '%s' a QVariant could hold."""
      raise TypeError(' '.join((infoSpec % qtType).split()))
    if self.typeId() == target:
      return self
    box = QVariant(self)
    if not box.convert(QMetaType(target)):
      infoSpec = """Qt cannot convert the '%s' this QVariant holds to
      '%s'."""
      info = infoSpec % (self.typeName(), qtType)
      raise TypeError(' '.join(info.split()))
    return box

  def _needModel(self) -> None:
    """Looks at what a QModelIndex the QVariant holds stands for: Qt reads
    its model as it makes a QPersistentModelIndex of it, which takes its row
    to be there. Written by hand on 2026-12-23 (the ledger's P225 and P237).

    Raises
    ------

    RuntimeError
      The model is gone, or the row."""
    if self.typeName() == 'QModelIndex':
      from . import QModelIndex
      self.value(QModelIndex).uglySide.needRow()

  def _notePointed(self) -> None:
    """Notes that what the QVariant holds the address of, if of anything, is
    there now: 'value' says so once it is gone. The item it names tells of
    its end. Written by hand on 2026-12-23 (the ledger's P227), for
    'QGraphicsItem.itemChange'."""
    if self.typeName() == 'QGraphicsItem*':
      address = ctypes.c_void_p.from_address(self.constData()).value
      if address:
        from ..QtWidgets import QGraphicsItem
        side = QGraphicsItem._cuteAt(address)._halfOn(QGraphicsItem)
        self.__pointed_mark__ = EndMark(), side.uglySide

  def _findPointed(self, cls: type) -> Any:
    """
    Gives the cute object of an object that is no QObject and that the
    QVariant holds the address of, or None for no object, when it is a 'cls':
    the item 'itemChange' is told of, a 'QGraphicsItem *' in C++. Written by
    hand on 2026-12-23 (the ledger's P225), for 'value'.

    Raises
    ------

    TypeError
      The object is no 'cls', or cutienator has no class for it.

    RuntimeError
      Qt has removed the object since.
    """
    from ..cute import Signal
    pointed = Signal._findPythonType(self.typeId())
    address = ctypes.c_void_p.from_address(self.constData()).value
    mark, gone = self.__pointed_mark__, False
    if mark is not None:
      gone = mark[0].isGone(address) or mark[1].isGone()
    elif address is not None and Ugly.sideAt(address) is None:
      gone = Ugly.endedAt(address) is not None
    if gone:
      infoSpec = """The QVariant holds the address of a '%s' that Qt has
      removed, so there is no '%s' to give."""
      info = infoSpec % (self.typeName(), cls.__name__)
      raise RuntimeError(' '.join(info.split()))
    if not isinstance(pointed, type) or not issubclass(pointed, CuteMixin):
      infoSpec = """The QVariant holds a '%s', of which Python has no '%s' to
      give."""
      info = infoSpec % (self.typeName(), cls.__name__)
      raise TypeError(' '.join(info.split()))
    found = pointed._cuteAt(address)
    if found is not None and not isinstance(found, cls):
      infoSpec = """The QVariant holds a '%s', which is no '%s'."""
      info = infoSpec % (type(found).__name__, cls.__name__)
      raise TypeError(' '.join(info.split()))
    return found

  def _findObject(self, cls: type) -> Any:
    """
    Gives the cute object of the QObject the QVariant holds the address
    of, or None for no object, when it is a 'cls'. Written by hand, for
    'value'.

    Raises
    ------

    TypeError
      The box holds no QObject, or one that is no 'cls'.

    RuntimeError
      Qt has removed the QObject whose address the box holds, as far as
      can be told: the cute object that stood for it is still held, and its
      QObject is gone, or a QVariant was made of it by Python before, and
      C++ has watched it since. Qt keeps no watch on an address in a
      QVariant, so asking Qt about that object would end the program
      (the ledger's P43 and P235).
    """
    from ..cute._signal import POINTER_TO_QOBJECT
    from ..occult import Ugly
    from . import QMetaType, QObject
    typeId = self.typeId()
    flags = QMetaType(typeId).flags().value
    if not flags & POINTER_TO_QOBJECT and (
        typeId != QVariant.__qobject_star__):
      infoSpec = """The QVariant holds a '%s', not a QObject, so it has
      no '%s' to give."""
      info = infoSpec % (self.typeName(), cls.__name__)
      raise TypeError(' '.join(info.split()))
    address = ctypes.c_void_p.from_address(self.constData()).value
    #  Where no cute object stands for it any more, C++ noted it as it was
    #  put into a QVariant (2026-12-23, the ledger's P235).
    if address is not None and (Ugly.isGoneAt(address) or (
        Ugly.sideAt(address) is None and Rituals.callFrom(
            'QtCore', 'ritual_cute_held_object_went', address))):
      infoSpec = """The QVariant holds the address of a QObject that Qt
      has removed, so there is no '%s' to give."""
      raise RuntimeError(' '.join((infoSpec % cls.__name__).split()))
    found = QObject._cuteAt(address)
    if found is not None and not isinstance(found, cls):
      infoSpec = """The QVariant holds a '%s', which is no '%s'."""
      info = infoSpec % (type(found).__name__, cls.__name__)
      raise TypeError(' '.join(info.split()))
    return found

  @classmethod
  def __cast_as__(cls, value: Any) -> Any:
    """
    Gives a new QVariant of a value given where Qt takes a QVariant, as
    C++ makes one by the constructors of QVariant or by the conversion
    operator of the class of the value ('QColor::operator QVariant()'):
    'fromValue' of it; NotImplemented where Qt has no QVariant of it.
    Written by hand: so a QColor, a str or a number is taken wherever a
    QVariant is, and a Python function standing in for one of Qt giving a
    QVariant may give the value itself. A member of an enumerating class is
    left to the form taking a number, as C++ has it: a QSettings written by
    one program is then read by any other.
    """
    from ..cute import CuteFlags, PlainValue
    if isinstance(value, (CuteNum, CuteFlags, type(None))):
      return NotImplemented
    value = PlainValue.ofNumber(value)
    try:
      return cls._ofQt(value)
    except TypeError:
      return NotImplemented

  @classmethod
  def __carry_as__(cls, value: Any) -> QVariant:
    """
    Gives a new QVariant that carries any object of Python as it is, where a
    QVariant is taken and nothing else fits: 'item.setData(node, role)'. For
    None one that holds nothing. Asked after '__cast_as__' of every form of a
    function; see 'CuteSpace._fitImplicit'. Written by hand on 2026-12-22
    (the ledger's P221).
    """
    from ..cute import CuteValue
    return cls() if value is None else CuteValue._pythonVariant(value)

  def __reduce_ex__(self, protocol: int) -> tuple:
    """As every value, by the bytes Qt writes, but for one that carries an
    object of Python: 'pickle' stores that. See 'CuteMixin.__reduce_ex__'.
    Written by hand on 2026-12-22 (the ledger's P221)."""
    from ..cute import CuteValue
    if CuteValue.isCarrying(self):
      return QVariant.fromValue, (self.value(),)
    return CuteMixin.__reduce_ex__(self, protocol)

  def _refuseUnsuitable(self, cls: type) -> None:
    """
    Refuses a class a QVariant cannot hold a value of, for 'emplace', as
    Qt's 'emplace' has the C++ compiler refuse it. Written by hand, in
    Python (it was 'verifySuitableForEmplace', Qt's private template,
    until 2026-12-08): Qt asks the compiler whether a value of the type
    can be copied and removed, and Python asks the QMetaType of the class
    the same ('isCopyConstructible', 'isDestructible'). A reference and a
    'const' type, which Qt refuses too, Python cannot name.

    Parameters
    ----------

    cls : type
      The class, read as 'QMetaType.fromType' reads it: bool, int, float,
      str, bytes, list, dict, a cute class of a value, an enum or flags
      of Qt. Besides, one of cutienator's sized numbers, for the number
      of C++ of that width and sign, and a QObject class, for the address
      of an object, 'QObject *', as 'fromValue' holds one.

    Raises
    ------

    TypeError
      A value of the class cannot be copied, or cannot be removed, in the
      words Qt's 'static_assert' has for it; 'cls' is no class; or Qt has
      no QMetaType of it; see 'QMetaType.fromType'.
    """
    from ..cute import CuteNumber
    from . import QMetaType, QObject
    if not isinstance(cls, type):
      raise TypeException('cls', cls, type)
    if issubclass(cls, CuteNumber) and cls.__qt_type__ is not None:
      #  One of cutienator's sized numbers: the number of C++ of that
      #  width and sign, by the name Qt's meta-types give it.
      metaType = QMetaType(Rituals.callFrom(
          'QtCore', 'ritual_cute_type_id', cls.__qt_type__.encode()))
    elif issubclass(cls, QObject):
      #  The address of an object, 'QObject *', as 'fromValue' holds one.
      metaType = QMetaType(QVariant.__qobject_star__)
    else:
      metaType = QMetaType.fromType(cls)
    if not metaType.isCopyConstructible():
      infoSpec = """QVariant requires that the type is copyable, and a
      '%s' cannot be copied."""
      raise TypeError(' '.join((infoSpec % metaType.name()).split()))
    if not metaType.isDestructible():
      infoSpec = """QVariant requires that the type is destructible, and
      a '%s' cannot be removed."""
      raise TypeError(' '.join((infoSpec % metaType.name()).split()))


#  Qt's 'QList<QVariant>': the list of QVariant, which 'QList[QVariant]'
#  gives. It is made here, so that there is one as soon as there can be a
#  QVariant. Qt has a name of its own for it.
QVariantList = QList.createSpecialization(
    QVariant, 'value',
    name='QVariantList',
    make='ritual_list_make_QVariant',
    add='ritual_list_add_QVariant',
    size='ritual_list_size_QVariant',
    at='ritual_list_at_QVariant',
    drop='ritual_list_drop_QVariant',
)


#  Qt's 'QList<QList<QVariant>>': the list of QList<QVariant>, which
#  'QList[QList[QVariant]]' gives. It is made here, so that there is one as
#  soon as there can be a QList<QVariant>.
QList.createSpecialization(
    QList[QVariant], 'list',
    make='ritual_list_make_QList_QVariant',
    add='ritual_list_add_QList_QVariant',
    size='ritual_list_size_QList_QVariant',
    at='ritual_list_at_QList_QVariant',
    drop='ritual_list_drop_QList_QVariant',
)


#  Qt's 'QHash<QString, QVariant>', which 'QHash[str, QVariant]' gives. It is
#  completed here, in the file of the class whose rituals it has. Qt has a
#  name of its own for it.
QVariantHash = QHash.createSpecialization(
    str, QVariant, 'value',
    name='QVariantHash',
    make='ritual_map_make_QHash_QString_QVariant',
    put='ritual_map_put_QHash_QString_QVariant',
    size='ritual_map_size_QHash_QString_QVariant',
    key='ritual_map_key_QHash_QString_QVariant',
    value='ritual_map_value_QHash_QString_QVariant',
    has='ritual_map_has_QHash_QString_QVariant',
    get='ritual_map_get_QHash_QString_QVariant',
    drop='ritual_map_drop_QHash_QString_QVariant',
)


#  Qt's 'QMap<QString, QVariant>', which 'QMap[str, QVariant]' gives. It is
#  completed here, in the file of the class whose rituals it has. Qt has a
#  name of its own for it.
QVariantMap = QMap.createSpecialization(
    str, QVariant, 'value',
    name='QVariantMap',
    make='ritual_map_make_QMap_QString_QVariant',
    put='ritual_map_put_QMap_QString_QVariant',
    size='ritual_map_size_QMap_QString_QVariant',
    key='ritual_map_key_QMap_QString_QVariant',
    value='ritual_map_value_QMap_QString_QVariant',
    has='ritual_map_has_QMap_QString_QVariant',
    get='ritual_map_get_QMap_QString_QVariant',
    drop='ritual_map_drop_QMap_QString_QVariant',
)


#  Qt's 'QMultiMap<QString, QVariant>', which 'QMultiMap[str, QVariant]'
#  gives. It is completed here, in the file of the class whose rituals it
#  has.
QMultiMap.createSpecialization(
    str, QVariant, 'value',
    make='ritual_map_make_QMultiMap_QString_QVariant',
    put='ritual_map_put_QMultiMap_QString_QVariant',
    size='ritual_map_size_QMultiMap_QString_QVariant',
    key='ritual_map_key_QMultiMap_QString_QVariant',
    value='ritual_map_value_QMultiMap_QString_QVariant',
    has='ritual_map_has_QMultiMap_QString_QVariant',
    get='ritual_map_get_QMultiMap_QString_QVariant',
    drop='ritual_map_drop_QMultiMap_QString_QVariant',
)


#  Qt's 'QMap<int, QVariant>', which 'QMap[int, QVariant]' gives. It is
#  completed here, in the file of the class whose rituals it has.
QMap.createSpecialization(
    int, QVariant, 'value',
    make='ritual_map_make_QMap_int_QVariant',
    put='ritual_map_put_QMap_int_QVariant',
    size='ritual_map_size_QMap_int_QVariant',
    key='ritual_map_key_QMap_int_QVariant',
    value='ritual_map_value_QMap_int_QVariant',
    has='ritual_map_has_QMap_int_QVariant',
    get='ritual_map_get_QMap_int_QVariant',
    drop='ritual_map_drop_QMap_int_QVariant',
)


#  Qt's 'QMap<QByteArray, QVariant>', which 'QMap[QByteArray, QVariant]'
#  gives. It is completed here, in the file of the class whose rituals it
#  has.
from . import QByteArray
QMap.createSpecialization(
    QByteArray, QVariant, 'value',
    keyCrossing='value',
    make='ritual_map_make_QMap_QByteArray_QVariant',
    put='ritual_map_put_QMap_QByteArray_QVariant',
    size='ritual_map_size_QMap_QByteArray_QVariant',
    key='ritual_map_key_QMap_QByteArray_QVariant',
    value='ritual_map_value_QMap_QByteArray_QVariant',
    has='ritual_map_has_QMap_QByteArray_QVariant',
    get='ritual_map_get_QMap_QByteArray_QVariant',
    drop='ritual_map_drop_QMap_QByteArray_QVariant',
)
