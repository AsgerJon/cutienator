"""
QCborStreamReader binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCore/qcborstreamreader.h, Qt 6.12.0. Changes made here are lost, save
#  '_readByteArray_helper', '_readString_helper', '_readUtf8String_helper',
#  '_toFloatingPoint', 'preparse', 'readByteArray', 'readString',
#  'readStringChunk', 'readUtf8String', written by hand on 2026-12-06, and
#  'toNegativeInteger', 'toTag', written by hand on 2026-12-07 and kept by
#  hand; see bin/dev_tooling/by_hand.txt.
from __future__ import annotations

import ctypes
from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.keenum import Kee
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, CuteNum, MetaCute, WAIT
from ..occult import Rituals
from . import QCborSimpleType

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, Never, Optional, Tuple

  from . import QByteArray, QCborError, QIODevice, qfloat16
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QByteArray = WAIT['QByteArray']
  QIODevice = WAIT['QIODevice']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QCborStreamReader(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QCborStreamReader: a plain Python object standing in
  front of one C++ QCborStreamReader.

  What exists
  -----------

  Every function of Qt's QCborStreamReader that has a ritual and that Python
  can call so far, 66 names in all: 'setDevice', 'device', 'addData',
  'reparse', 'clear', 'reset', 'lastError', 'currentOffset', 'isValid',
  'containerDepth', 'parentContainerType', 'hasNext', 'next', 'type',
  'isUnsignedInteger', 'isNegativeInteger', 'isInteger', 'isByteArray',
  'isString', 'isArray', 'isMap', 'isTag', 'isSimpleType', 'isFloat16',
  'isFloat', 'isDouble', 'isInvalid', 'isFalse', 'isTrue', 'isBool',
  'isNull', 'isUndefined', 'isLengthKnown', 'length', 'isContainer',
  'enterContainer', 'leaveContainer', 'readAndAppendToString',
  'readAndAppendToUtf8String', 'readAndAppendToByteArray',
  'currentStringChunkSize', 'toBool', 'toUnsignedInteger', 'toSimpleType',
  'toFloat16', 'toFloat', 'toDouble', 'toInteger', 'readAllString',
  'readAllUtf8String', 'readAllByteArray', '_enterContainer_helper',
  '_currentStringChunkSize', '_readAndAppendToString_helper',
  '_readAndAppendToUtf8String_helper', '_readAndAppendToByteArray_helper',
  'readString', 'readUtf8String', 'readByteArray', 'readStringChunk',
  '_readString_helper', '_readUtf8String_helper', '_readByteArray_helper',
  'preparse', 'toNegativeInteger', 'toTag'. It can be made from Python, in
  5 ways; see '__init__'. The data members of Qt's QCborStreamReader that
  Python can read are attributes, 2 in all: 'value64', 'type_'; see the
  section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QCborStreamReader::~QCborStreamReader()': the destructor: Python
    never removes a C++ QCborStreamReader.

  What has no ritual
  ------------------

  6 of the 81 functions Qt declares: 3 not a gap; 2 forbidden; 1 a
  template. The template, '_toFloatingPoint', can be called: it is
  written in Python, on 'toFloat16', 'toFloat', 'toDouble' and 'value64'.

  What to expect
  --------------

  - The C++ QCborStreamReader is created at the first use, not by
    'QCborStreamReader(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QCborStreamReader.
  - Qt's 'QCborTag' and 'QCborNegativeInteger', enums with no names that
    only hold a number of 64 bits without a sign, are that number, an int:
    'toTag' and 'toNegativeInteger' give one, written by hand. As Qt calls
    either an error where the element is not of its type, and checks it
    only where it is built for debugging, both check it at every call and
    raise 'ValueError'.
  - Qt's functions giving the struct template 'StringResult<Container>',
    'readString', 'readUtf8String', 'readByteArray', 'readStringChunk' and
    the three '_helper' functions inside the first three, are written by
    hand, each on a hand ritual 'ritual_cute_cbor_read_...': the struct
    has no cute class, so its two members come back as a tuple, 'data'
    then 'status', as 'text, status = reader.readString()'. 'data' is a
    str, a cute QByteArray, or for 'readStringChunk(ptr, maxlen)', which
    writes into memory Python gives, the number of bytes written. The
    check Qt makes only where it is built for debugging, that the element
    is a string, is not made, as in Qt's library.
  - Qt's private 'preparse', which its library has no name for, is
    written by hand, on the hand ritual 'ritual_cute_cbor_preparse', a
    copy of Qt's code with the private classes it reads declared once
    more; see 'preparse'.
  - Qt's template choosing a type at the call, '_toFloatingPoint', the
    inner step of 'toFloat16', 'toFloat' and 'toDouble', is written by
    hand: the type is an argument, as '_toFloatingPoint<double>()' is
    '_toFloatingPoint(float)'. C++'s 'float', which Python has no class
    of, is named as Qt writes it, '_toFloatingPoint('float')', and Qt's
    'qfloat16' by its cute class. As C++ takes a type of whole numbers
    too, int and cutienator's sized numbers give the lowest bits of
    'value64'. Any other type is refused with 'TypeError'.
  """

  #  The enums Qt writes inside QCborStreamReader, each a class in here as in
  #  C++, and the names Qt has for the combinations of its flags enums.

  class StringResultCode(CuteNum):
    """
    The enum 'QCborStreamReader::StringResultCode' of Qt, with the 3 names Qt
    gives in it.
    """

    EndOfString = Kee[int](0)
    Ok = Kee[int](1)
    Error = Kee[int](-1)

  class Type(CuteNum):
    """
    The enum 'QCborStreamReader::Type' of Qt, with the 15 names Qt gives in
    it.
    """

    UnsignedInteger = Kee[int](0)
    NegativeInteger = Kee[int](32)
    ByteString = Kee[int](64)
    ByteArray = Kee[int](64)
    TextString = Kee[int](96)
    String = Kee[int](96)
    Array = Kee[int](128)
    Map = Kee[int](160)
    Tag = Kee[int](192)
    SimpleType = Kee[int](224)
    HalfFloat = Kee[int](249)
    Float16 = Kee[int](249)
    Float = Kee[int](250)
    Double = Kee[int](251)
    Invalid = Kee[int](255)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QCborStreamReader'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QCborStreamReader, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  value64 = Field()
  type_ = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @value64.GET
  def _getValue64(self) -> int:
    """
    Reads Qt's data member 'quint64 QCborStreamReader::value64'.
    """
    #  reads the data member quint64 QCborStreamReader::value64
    return self.uglySide.call('ritual_get_17QCborStreamReader7value64')

  @type_.GET
  def _getType_(self) -> int:
    """
    Reads Qt's data member 'quint8 QCborStreamReader::type_'.
    """
    #  reads the data member quint8 QCborStreamReader::type_
    return self.uglySide.call('ritual_get_17QCborStreamReader5type_')

  def device(self) -> Optional[QIODevice]:
    """
    Calls Qt's 'QIODevice *QCborStreamReader::device() const'.

    Qt's own words: https://doc.qt.io/qt-6/qcborstreamreader.html#device

    Returns
    -------

    Optional[QIODevice]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QIODevice *QCborStreamReader::device() const
    address = self.uglySide.call('ritual_ZNK17QCborStreamReader6deviceEv')
    from . import QIODevice
    return QIODevice._cuteAt(address)

  def lastError(self) -> QCborError:
    """
    Calls Qt's 'QCborError QCborStreamReader::lastError() const'.

    Qt's own words: https://doc.qt.io/qt-6/qcborstreamreader.html#lastError

    Returns
    -------

    QCborError
      A new cute QCborError around the copy Qt gave back. Python owns it.
    """
    #  QCborError QCborStreamReader::lastError() const
    address = self.uglySide.call('ritual_ZNK17QCborStreamReader9lastErrorEv')
    from . import QCborError
    return QCborError._cuteOwning(address)

  def currentOffset(self) -> int:
    """
    Calls Qt's 'qint64 QCborStreamReader::currentOffset() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcborstreamreader.html#currentOffset
    """
    #  qint64 QCborStreamReader::currentOffset() const
    return self.uglySide.call(
        'ritual_ZNK17QCborStreamReader13currentOffsetEv',
    )

  def isValid(self) -> bool:
    """
    Calls Qt's 'bool QCborStreamReader::isValid() const'.

    Qt's own words: https://doc.qt.io/qt-6/qcborstreamreader.html#isValid
    """
    #  bool QCborStreamReader::isValid() const
    return self.uglySide.call('ritual_ZNK17QCborStreamReader7isValidEv')

  def containerDepth(self) -> int:
    """
    Calls Qt's 'int QCborStreamReader::containerDepth() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcborstreamreader.html#containerDepth
    """
    #  int QCborStreamReader::containerDepth() const
    return self.uglySide.call(
        'ritual_ZNK17QCborStreamReader14containerDepthEv',
    )

  def parentContainerType(self) -> Type:
    """
    Calls Qt's 'QCborStreamReader::Type
    QCborStreamReader::parentContainerType() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcborstreamreader.html#parentContainerType

    Returns
    -------

    Type
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that 'Type(number)' gives.
    """
    #  QCborStreamReader::Type QCborStreamReader::parentContainerType() const
    return QCborStreamReader.Type(self.uglySide.call(
        'ritual_ZNK17QCborStreamReader19parentContainerTypeEv',
    ))

  def hasNext(self) -> bool:
    """
    Calls Qt's 'bool QCborStreamReader::hasNext() const'.

    Qt's own words: https://doc.qt.io/qt-6/qcborstreamreader.html#hasNext
    """
    #  bool QCborStreamReader::hasNext() const
    return self.uglySide.call('ritual_ZNK17QCborStreamReader7hasNextEv')

  def type(self) -> Type:
    """
    Calls Qt's 'Type QCborStreamReader::type() const'.

    Qt's own words: https://doc.qt.io/qt-6/qcborstreamreader.html#type

    Returns
    -------

    Type
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that 'Type(number)' gives.
    """
    #  Type QCborStreamReader::type() const
    return QCborStreamReader.Type(self.uglySide.call(
        'ritual_ZNK17QCborStreamReader4typeEv',
    ))

  def isUnsignedInteger(self) -> bool:
    """
    Calls Qt's 'bool QCborStreamReader::isUnsignedInteger() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcborstreamreader.html#isUnsignedInteger
    """
    #  bool QCborStreamReader::isUnsignedInteger() const
    return self.uglySide.call(
        'ritual_ZNK17QCborStreamReader17isUnsignedIntegerEv',
    )

  def isNegativeInteger(self) -> bool:
    """
    Calls Qt's 'bool QCborStreamReader::isNegativeInteger() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcborstreamreader.html#isNegativeInteger
    """
    #  bool QCborStreamReader::isNegativeInteger() const
    return self.uglySide.call(
        'ritual_ZNK17QCborStreamReader17isNegativeIntegerEv',
    )

  def isInteger(self) -> bool:
    """
    Calls Qt's 'bool QCborStreamReader::isInteger() const'.

    Qt's own words: https://doc.qt.io/qt-6/qcborstreamreader.html#isInteger
    """
    #  bool QCborStreamReader::isInteger() const
    return self.uglySide.call('ritual_ZNK17QCborStreamReader9isIntegerEv')

  def isByteArray(self) -> bool:
    """
    Calls Qt's 'bool QCborStreamReader::isByteArray() const'.

    Qt's own words: https://doc.qt.io/qt-6/qcborstreamreader.html#isByteArray
    """
    #  bool QCborStreamReader::isByteArray() const
    return self.uglySide.call('ritual_ZNK17QCborStreamReader11isByteArrayEv')

  def isString(self) -> bool:
    """
    Calls Qt's 'bool QCborStreamReader::isString() const'.

    Qt's own words: https://doc.qt.io/qt-6/qcborstreamreader.html#isString
    """
    #  bool QCborStreamReader::isString() const
    return self.uglySide.call('ritual_ZNK17QCborStreamReader8isStringEv')

  def isArray(self) -> bool:
    """
    Calls Qt's 'bool QCborStreamReader::isArray() const'.

    Qt's own words: https://doc.qt.io/qt-6/qcborstreamreader.html#isArray
    """
    #  bool QCborStreamReader::isArray() const
    return self.uglySide.call('ritual_ZNK17QCborStreamReader7isArrayEv')

  def isMap(self) -> bool:
    """
    Calls Qt's 'bool QCborStreamReader::isMap() const'.

    Qt's own words: https://doc.qt.io/qt-6/qcborstreamreader.html#isMap
    """
    #  bool QCborStreamReader::isMap() const
    return self.uglySide.call('ritual_ZNK17QCborStreamReader5isMapEv')

  def isTag(self) -> bool:
    """
    Calls Qt's 'bool QCborStreamReader::isTag() const'.

    Qt's own words: https://doc.qt.io/qt-6/qcborstreamreader.html#isTag
    """
    #  bool QCborStreamReader::isTag() const
    return self.uglySide.call('ritual_ZNK17QCborStreamReader5isTagEv')

  @overload()
  def isSimpleType(self) -> bool:
    """
    Calls Qt's 'bool QCborStreamReader::isSimpleType() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcborstreamreader.html#isSimpleType
    """
    #  bool QCborStreamReader::isSimpleType() const
    return self.uglySide.call(
        'ritual_ZNK17QCborStreamReader12isSimpleTypeEv',
    )

  @overload(QCborSimpleType)
  def isSimpleType(self, st: QCborSimpleType) -> bool:
    """
    Calls Qt's 'bool QCborStreamReader::isSimpleType(QCborSimpleType st)
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcborstreamreader.html#isSimpleType

    Parameters
    ----------

    st : QCborSimpleType
      Passed on as its number.
    """
    #  bool QCborStreamReader::isSimpleType(QCborSimpleType st) const
    return self.uglySide.call(
        'ritual_ZNK17QCborStreamReader12isSimpleTypeE15QCborSimpleType',
        st.value,
    )

  def isFloat16(self) -> bool:
    """
    Calls Qt's 'bool QCborStreamReader::isFloat16() const'.

    Qt's own words: https://doc.qt.io/qt-6/qcborstreamreader.html#isFloat16
    """
    #  bool QCborStreamReader::isFloat16() const
    return self.uglySide.call('ritual_ZNK17QCborStreamReader9isFloat16Ev')

  def isFloat(self) -> bool:
    """
    Calls Qt's 'bool QCborStreamReader::isFloat() const'.

    Qt's own words: https://doc.qt.io/qt-6/qcborstreamreader.html#isFloat
    """
    #  bool QCborStreamReader::isFloat() const
    return self.uglySide.call('ritual_ZNK17QCborStreamReader7isFloatEv')

  def isDouble(self) -> bool:
    """
    Calls Qt's 'bool QCborStreamReader::isDouble() const'.

    Qt's own words: https://doc.qt.io/qt-6/qcborstreamreader.html#isDouble
    """
    #  bool QCborStreamReader::isDouble() const
    return self.uglySide.call('ritual_ZNK17QCborStreamReader8isDoubleEv')

  def isInvalid(self) -> bool:
    """
    Calls Qt's 'bool QCborStreamReader::isInvalid() const'.

    Qt's own words: https://doc.qt.io/qt-6/qcborstreamreader.html#isInvalid
    """
    #  bool QCborStreamReader::isInvalid() const
    return self.uglySide.call('ritual_ZNK17QCborStreamReader9isInvalidEv')

  def isFalse(self) -> bool:
    """
    Calls Qt's 'bool QCborStreamReader::isFalse() const'.

    Qt's own words: https://doc.qt.io/qt-6/qcborstreamreader.html#isFalse
    """
    #  bool QCborStreamReader::isFalse() const
    return self.uglySide.call('ritual_ZNK17QCborStreamReader7isFalseEv')

  def isTrue(self) -> bool:
    """
    Calls Qt's 'bool QCborStreamReader::isTrue() const'.

    Qt's own words: https://doc.qt.io/qt-6/qcborstreamreader.html#isTrue
    """
    #  bool QCborStreamReader::isTrue() const
    return self.uglySide.call('ritual_ZNK17QCborStreamReader6isTrueEv')

  def isBool(self) -> bool:
    """
    Calls Qt's 'bool QCborStreamReader::isBool() const'.

    Qt's own words: https://doc.qt.io/qt-6/qcborstreamreader.html#isBool
    """
    #  bool QCborStreamReader::isBool() const
    return self.uglySide.call('ritual_ZNK17QCborStreamReader6isBoolEv')

  def isNull(self) -> bool:
    """
    Calls Qt's 'bool QCborStreamReader::isNull() const'.

    Qt's own words: https://doc.qt.io/qt-6/qcborstreamreader.html#isNull
    """
    #  bool QCborStreamReader::isNull() const
    return self.uglySide.call('ritual_ZNK17QCborStreamReader6isNullEv')

  def isUndefined(self) -> bool:
    """
    Calls Qt's 'bool QCborStreamReader::isUndefined() const'.

    Qt's own words: https://doc.qt.io/qt-6/qcborstreamreader.html#isUndefined
    """
    #  bool QCborStreamReader::isUndefined() const
    return self.uglySide.call('ritual_ZNK17QCborStreamReader11isUndefinedEv')

  def isLengthKnown(self) -> bool:
    """
    Calls Qt's 'bool QCborStreamReader::isLengthKnown() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcborstreamreader.html#isLengthKnown
    """
    #  bool QCborStreamReader::isLengthKnown() const
    return self.uglySide.call(
        'ritual_ZNK17QCborStreamReader13isLengthKnownEv',
    )

  def length(self) -> int:
    """
    Calls Qt's 'quint64 QCborStreamReader::length() const'.

    Qt's own words: https://doc.qt.io/qt-6/qcborstreamreader.html#length
    """
    #  quint64 QCborStreamReader::length() const
    return self.uglySide.call('ritual_ZNK17QCborStreamReader6lengthEv')

  def isContainer(self) -> bool:
    """
    Calls Qt's 'bool QCborStreamReader::isContainer() const'.

    Qt's own words: https://doc.qt.io/qt-6/qcborstreamreader.html#isContainer
    """
    #  bool QCborStreamReader::isContainer() const
    return self.uglySide.call('ritual_ZNK17QCborStreamReader11isContainerEv')

  def currentStringChunkSize(self) -> int:
    """
    Calls Qt's 'qsizetype QCborStreamReader::currentStringChunkSize() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcborstreamreader.html#currentStringChunkSize
    """
    #  qsizetype QCborStreamReader::currentStringChunkSize() const
    return self.uglySide.call(
        'ritual_ZNK17QCborStreamReader22currentStringChunkSizeEv',
    )

  def toBool(self) -> bool:
    """
    Calls Qt's 'bool QCborStreamReader::toBool() const'.

    Qt's own words: https://doc.qt.io/qt-6/qcborstreamreader.html#toBool
    """
    #  bool QCborStreamReader::toBool() const
    return self.uglySide.call('ritual_ZNK17QCborStreamReader6toBoolEv')

  def toUnsignedInteger(self) -> int:
    """
    Calls Qt's 'quint64 QCborStreamReader::toUnsignedInteger() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcborstreamreader.html#toUnsignedInteger
    """
    #  quint64 QCborStreamReader::toUnsignedInteger() const
    return self.uglySide.call(
        'ritual_ZNK17QCborStreamReader17toUnsignedIntegerEv',
    )

  def toSimpleType(self) -> QCborSimpleType:
    """
    Calls Qt's 'QCborSimpleType QCborStreamReader::toSimpleType() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcborstreamreader.html#toSimpleType

    Returns
    -------

    QCborSimpleType
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that 'QCborSimpleType(number)'
      gives.
    """
    #  QCborSimpleType QCborStreamReader::toSimpleType() const
    return QCborSimpleType(self.uglySide.call(
        'ritual_ZNK17QCborStreamReader12toSimpleTypeEv',
    ))

  def toFloat16(self) -> qfloat16:
    """
    Calls Qt's 'qfloat16 QCborStreamReader::toFloat16() const'.

    Qt's own words: https://doc.qt.io/qt-6/qcborstreamreader.html#toFloat16

    Returns
    -------

    qfloat16
      A new cute qfloat16 around the copy Qt gave back. Python owns it.
    """
    #  qfloat16 QCborStreamReader::toFloat16() const
    address = self.uglySide.call('ritual_ZNK17QCborStreamReader9toFloat16Ev')
    from . import qfloat16
    return qfloat16._cuteOwning(address)

  def toFloat(self) -> float:
    """
    Calls Qt's 'float QCborStreamReader::toFloat() const'.

    Qt's own words: https://doc.qt.io/qt-6/qcborstreamreader.html#toFloat
    """
    #  float QCborStreamReader::toFloat() const
    return self.uglySide.call('ritual_ZNK17QCborStreamReader7toFloatEv')

  def toDouble(self) -> float:
    """
    Calls Qt's 'double QCborStreamReader::toDouble() const'.

    Qt's own words: https://doc.qt.io/qt-6/qcborstreamreader.html#toDouble
    """
    #  double QCborStreamReader::toDouble() const
    return self.uglySide.call('ritual_ZNK17QCborStreamReader8toDoubleEv')

  def toInteger(self) -> int:
    """
    Calls Qt's 'qint64 QCborStreamReader::toInteger() const'.

    Qt's own words: https://doc.qt.io/qt-6/qcborstreamreader.html#toInteger
    """
    #  qint64 QCborStreamReader::toInteger() const
    return self.uglySide.call('ritual_ZNK17QCborStreamReader9toIntegerEv')

  def _currentStringChunkSize(self) -> int:
    """
    Calls Qt's 'qsizetype QCborStreamReader::_currentStringChunkSize()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcborstreamreader.html#_currentStringChunkSize
    """
    #  qsizetype QCborStreamReader::_currentStringChunkSize() const
    return self.uglySide.call(
        'ritual_ZNK17QCborStreamReader23_currentStringChunkSizeEv',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @value64.SET
  def _setValue64(self, value: int) -> None:
    """
    Writes Qt's data member 'quint64 QCborStreamReader::value64'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('value64', value, int)
    #  writes the data member quint64 QCborStreamReader::value64
    self.uglySide.call('ritual_set_17QCborStreamReader7value64', value)

  @type_.SET
  def _setType_(self, value: int) -> None:
    """
    Writes Qt's data member 'quint8 QCborStreamReader::type_'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('type_', value, int)
    #  writes the data member quint8 QCborStreamReader::type_
    self.uglySide.call('ritual_set_17QCborStreamReader5type_', value)

  @overload(QIODevice)
  @overload(NoneType)
  def setDevice(self, device: Optional[QIODevice]) -> None:
    """
    Calls Qt's 'void QCborStreamReader::setDevice(QIODevice *device)'.

    Qt's own words: https://doc.qt.io/qt-6/qcborstreamreader.html#setDevice

    Parameters
    ----------

    device : Optional[QIODevice]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QCborStreamReader::setDevice(QIODevice *device)
    self.uglySide.call(
        'ritual_ZN17QCborStreamReader9setDeviceEP9QIODevice',
        self._addressOf(device),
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

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'QCborStreamReader::QCborStreamReader()',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qcborstreamreader.html#QCborStreamReader
    """
    #  QCborStreamReader::QCborStreamReader()
    self._noteCreation(QCborStreamReader, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN17QCborStreamReaderC1Ev',
    ))

  @overload(bytes)
  def __init__(self, data: bytes) -> None:
    """
    Notes what was given, for Qt's
    'QCborStreamReader::QCborStreamReader(const char *data, qsizetype len)',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qcborstreamreader.html#QCborStreamReader

    Parameters
    ----------

    data : bytes
      Passed on as Qt takes them: where the bytes begin, and how many there
      are.
    """
    #  QCborStreamReader::QCborStreamReader(const char *data, qsizetype len)
    self._noteCreation(QCborStreamReader, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN17QCborStreamReaderC1EPKcx', data, len(data),
    ))

  @overload(QByteArray)
  def __init__(self, data: QByteArray) -> None:
    """
    Notes what was given, for Qt's
    'QCborStreamReader::QCborStreamReader(const QByteArray &data)', which is
    called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qcborstreamreader.html#QCborStreamReader

    Parameters
    ----------

    data : QByteArray
      Passed on as a value: Qt reads the C++ QByteArray, which stays Python's
      own.
    """
    #  QCborStreamReader::QCborStreamReader(const QByteArray &data)
    self._noteCreation(QCborStreamReader, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN17QCborStreamReaderC1ERK10QByteArray',
        self._valueOf(data),
    ))

  @overload(QIODevice)
  @overload(NoneType)
  def __init__(self, device: Optional[QIODevice]) -> None:
    """
    Notes what was given, for Qt's
    'QCborStreamReader::QCborStreamReader(QIODevice *device)', which is
    called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qcborstreamreader.html#QCborStreamReader

    Parameters
    ----------

    device : Optional[QIODevice]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  QCborStreamReader::QCborStreamReader(QIODevice *device)
    self._noteCreation(QCborStreamReader, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN17QCborStreamReaderC1EP9QIODevice',
        self._addressOf(device),
    ))

  @overload(object, int)
  def __init__(self, data: object, len: int) -> None:
    """
    Notes what was given, for Qt's
    'QCborStreamReader::QCborStreamReader(const quint8 *data, qsizetype
    len)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qcborstreamreader.html#QCborStreamReader

    Parameters
    ----------

    data : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, and None as no address.

    len : int
      Passed on as it is.
    """
    #  QCborStreamReader::QCborStreamReader(const quint8 *data, qsizetype
    #      len)
    data = self._memoryOf(data, ctypes.c_ubyte, False)
    self._noteCreation(QCborStreamReader, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN17QCborStreamReaderC1EPKhx', data[0], len,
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

  @overload(QByteArray)
  def addData(self, data: QByteArray) -> None:
    """
    Calls Qt's 'void QCborStreamReader::addData(const QByteArray &data)'.

    Qt's own words: https://doc.qt.io/qt-6/qcborstreamreader.html#addData

    Parameters
    ----------

    data : QByteArray
      Passed on as a value: Qt reads the C++ QByteArray, which stays Python's
      own.
    """
    #  void QCborStreamReader::addData(const QByteArray &data)
    self.uglySide.call(
        'ritual_ZN17QCborStreamReader7addDataERK10QByteArray',
        self._valueOf(data),
    )

  @overload(bytes)
  def addData(self, data: bytes) -> None:
    """
    Calls Qt's 'void QCborStreamReader::addData(const char *data, qsizetype
    len)'.

    Qt's own words: https://doc.qt.io/qt-6/qcborstreamreader.html#addData

    Parameters
    ----------

    data : bytes
      Passed on as Qt takes them: where the bytes begin, and how many there
      are.
    """
    #  void QCborStreamReader::addData(const char *data, qsizetype len)
    self.uglySide.call(
        'ritual_ZN17QCborStreamReader7addDataEPKcx', data, len(data),
    )

  @overload(object, int)
  def addData(self, data: object, len: int) -> None:
    """
    Calls Qt's 'void QCborStreamReader::addData(const quint8 *data, qsizetype
    len)'.

    Qt's own words: https://doc.qt.io/qt-6/qcborstreamreader.html#addData

    Parameters
    ----------

    data : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, and None as no address.

    len : int
      Passed on as it is.
    """
    #  void QCborStreamReader::addData(const quint8 *data, qsizetype len)
    data = self._memoryOf(data, ctypes.c_ubyte, False)
    self.uglySide.call(
        'ritual_ZN17QCborStreamReader7addDataEPKhx', data[0], len,
    )

  def reparse(self) -> None:
    """
    Calls Qt's 'void QCborStreamReader::reparse()'.

    Qt's own words: https://doc.qt.io/qt-6/qcborstreamreader.html#reparse
    """
    #  void QCborStreamReader::reparse()
    self.uglySide.call('ritual_ZN17QCborStreamReader7reparseEv')

  def clear(self) -> None:
    """
    Calls Qt's 'void QCborStreamReader::clear()'.

    Qt's own words: https://doc.qt.io/qt-6/qcborstreamreader.html#clear
    """
    #  void QCborStreamReader::clear()
    self.uglySide.call('ritual_ZN17QCborStreamReader5clearEv')

  def reset(self) -> None:
    """
    Calls Qt's 'void QCborStreamReader::reset()'.

    Qt's own words: https://doc.qt.io/qt-6/qcborstreamreader.html#reset
    """
    #  void QCborStreamReader::reset()
    self.uglySide.call('ritual_ZN17QCborStreamReader5resetEv')

  @overload()
  @overload(int)
  def next(self, maxRecursion: int = 10000) -> bool:
    """
    Calls Qt's 'bool QCborStreamReader::next(int maxRecursion)'.

    Qt's own words: https://doc.qt.io/qt-6/qcborstreamreader.html#next

    Parameters
    ----------

    maxRecursion : int
      Passed on as it is. May be left out, as in Qt: it is then 10000.
    """
    #  bool QCborStreamReader::next(int maxRecursion)
    return self.uglySide.call(
        'ritual_ZN17QCborStreamReader4nextEi', maxRecursion,
    )

  def enterContainer(self) -> bool:
    """
    Calls Qt's 'bool QCborStreamReader::enterContainer()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcborstreamreader.html#enterContainer
    """
    #  bool QCborStreamReader::enterContainer()
    return self.uglySide.call(
        'ritual_ZN17QCborStreamReader14enterContainerEv',
    )

  def leaveContainer(self) -> bool:
    """
    Calls Qt's 'bool QCborStreamReader::leaveContainer()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcborstreamreader.html#leaveContainer
    """
    #  bool QCborStreamReader::leaveContainer()
    return self.uglySide.call(
        'ritual_ZN17QCborStreamReader14leaveContainerEv',
    )

  @overload(str)
  def readAndAppendToString(self, dst: str) -> Tuple[bool, str]:
    """
    Calls Qt's 'bool QCborStreamReader::readAndAppendToString(QString &dst)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcborstreamreader.html#readAndAppendToString

    Parameters
    ----------

    dst : str
      Qt reads the text and may change it: the text as Qt left it is given
      back after the result.

    Returns
    -------

    Tuple[bool, str]
      What Qt gave back. Then what Qt left in 'dst'.
    """
    #  bool QCborStreamReader::readAndAppendToString(QString &dst)
    dst = Rituals.holdText(dst)
    given = self.uglySide.call(
        'ritual_ZN17QCborStreamReader21readAndAppendToStringER7QString', dst,
    )
    return given, Rituals.releaseText(dst)

  @overload(QByteArray)
  def readAndAppendToUtf8String(self, dst: QByteArray) -> bool:
    """
    Calls Qt's 'bool QCborStreamReader::readAndAppendToUtf8String(QByteArray
    &dst)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcborstreamreader.html#readAndAppendToUtf8String

    Parameters
    ----------

    dst : QByteArray
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.
    """
    #  bool QCborStreamReader::readAndAppendToUtf8String(QByteArray &dst)
    return self.uglySide.call(
        'ritual_ZN17QCborStreamReader25readAndAppendToUtf8StringER10QByteAr'
        'ray',
        self._addressOf(dst),
    )

  @overload(QByteArray)
  def readAndAppendToByteArray(self, dst: QByteArray) -> bool:
    """
    Calls Qt's 'bool QCborStreamReader::readAndAppendToByteArray(QByteArray
    &dst)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcborstreamreader.html#readAndAppendToByteArray

    Parameters
    ----------

    dst : QByteArray
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.
    """
    #  bool QCborStreamReader::readAndAppendToByteArray(QByteArray &dst)
    return self.uglySide.call(
        'ritual_ZN17QCborStreamReader24readAndAppendToByteArrayER10QByteArr'
        'ay',
        self._addressOf(dst),
    )

  def readAllString(self) -> str:
    """
    Calls Qt's 'QString QCborStreamReader::readAllString()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcborstreamreader.html#readAllString

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QCborStreamReader::readAllString()
    return self.uglySide.call(
        'ritual_ZN17QCborStreamReader13readAllStringEv',
    )

  def readAllUtf8String(self) -> QByteArray:
    """
    Calls Qt's 'QByteArray QCborStreamReader::readAllUtf8String()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcborstreamreader.html#readAllUtf8String

    Returns
    -------

    QByteArray
      A new cute QByteArray around the copy Qt gave back. Python owns it.
    """
    #  QByteArray QCborStreamReader::readAllUtf8String()
    address = self.uglySide.call(
        'ritual_ZN17QCborStreamReader17readAllUtf8StringEv',
    )
    from . import QByteArray
    return QByteArray._cuteOwning(address)

  def readAllByteArray(self) -> QByteArray:
    """
    Calls Qt's 'QByteArray QCborStreamReader::readAllByteArray()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcborstreamreader.html#readAllByteArray

    Returns
    -------

    QByteArray
      A new cute QByteArray around the copy Qt gave back. Python owns it.
    """
    #  QByteArray QCborStreamReader::readAllByteArray()
    address = self.uglySide.call(
        'ritual_ZN17QCborStreamReader16readAllByteArrayEv',
    )
    from . import QByteArray
    return QByteArray._cuteOwning(address)

  def _enterContainer_helper(self) -> bool:
    """
    Calls Qt's 'bool QCborStreamReader::_enterContainer_helper()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcborstreamreader.html#_enterContainer_helper
    """
    #  bool QCborStreamReader::_enterContainer_helper()
    return self.uglySide.call(
        'ritual_ZN17QCborStreamReader22_enterContainer_helperEv',
    )

  @overload(str)
  def _readAndAppendToString_helper(self, dst: str) -> Tuple[bool, str]:
    """
    Calls Qt's 'bool QCborStreamReader::_readAndAppendToString_helper(QString
    &a0)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcborstreamreader.html

    Parameters
    ----------

    dst : str
      Qt reads the text and may change it: the text as Qt left it is given
      back after the result.

    Returns
    -------

    Tuple[bool, str]
      What Qt gave back. Then what Qt left in 'dst'.
    """
    #  bool QCborStreamReader::_readAndAppendToString_helper(QString &a0)
    dst = Rituals.holdText(dst)
    given = self.uglySide.call(
        'ritual_ZN17QCborStreamReader29_readAndAppendToString_helperER7QStr'
        'ing',
        dst,
    )
    return given, Rituals.releaseText(dst)

  @overload(QByteArray)
  def _readAndAppendToUtf8String_helper(self, dst: QByteArray) -> bool:
    """
    Calls Qt's 'bool
    QCborStreamReader::_readAndAppendToUtf8String_helper(QByteArray &a0)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcborstreamreader.html

    Parameters
    ----------

    dst : QByteArray
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.
    """
    #  bool QCborStreamReader::_readAndAppendToUtf8String_helper(QByteArray
    #      &a0)
    return self.uglySide.call(
        'ritual_ZN17QCborStreamReader33_readAndAppendToUtf8String_helperER1'
        '0QByteArray',
        self._addressOf(dst),
    )

  @overload(QByteArray)
  def _readAndAppendToByteArray_helper(self, dst: QByteArray) -> bool:
    """
    Calls Qt's 'bool
    QCborStreamReader::_readAndAppendToByteArray_helper(QByteArray &a0)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcborstreamreader.html

    Parameters
    ----------

    dst : QByteArray
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.
    """
    #  bool QCborStreamReader::_readAndAppendToByteArray_helper(QByteArray
    #      &a0)
    return self.uglySide.call(
        'ritual_ZN17QCborStreamReader32_readAndAppendToByteArray_helperER10'
        'QByteArray',
        self._addressOf(dst),
    )

  def _readByteArray_helper(self) -> Tuple[QByteArray, StringResultCode]:
    """
    Decodes one chunk of the byte string the reader is at, as Qt's
    'StringResult<QByteArray> QCborStreamReader::_readByteArray_helper()'.
    Written by hand, on the hand ritual
    'ritual_cute_cbor_read_byte_array_helper': Qt gives the struct template
    'QCborStreamReader::StringResult<QByteArray>', which has no cute class,
    so its two members come back as a tuple, in Qt's order. The inner step of
    'readByteArray', which is this and Qt's check, made only where Qt is
    built for debugging, that the element is a byte string.

    Qt's own words:
    https://doc.qt.io/qt-6/qcborstreamreader.html#readByteArray

    Returns
    -------

    Tuple[QByteArray, StringResultCode]
      'data', the bytes of the chunk, in a new cute QByteArray
      Python owns, empty at the end and after an error, then 'status':
      'Ok' for a chunk, 'EndOfString' after the last, 'Error' for an
      error, which 'lastError' names.
    """
    from . import QByteArray
    data = QByteArray()
    #  StringResult<QByteArray> QCborStreamReader::_readByteArray_helper()
    status = self.uglySide.call(
        'ritual_cute_cbor_read_byte_array_helper', self._addressOf(data),
    )
    return data, QCborStreamReader.StringResultCode(status)

  def _readString_helper(self) -> Tuple[str, StringResultCode]:
    """
    Decodes one chunk of the text string the reader is at, as Qt's
    'StringResult<QString> QCborStreamReader::_readString_helper()'. Written
    by hand, on the hand ritual 'ritual_cute_cbor_read_string_helper': Qt
    gives the struct template 'QCborStreamReader::StringResult<QString>',
    which has no cute class, so its two members come back as a tuple, in Qt's
    order. The inner step of 'readString', which is this and Qt's check, made
    only where Qt is built for debugging, that the element is a text string.

    Qt's own words:
    https://doc.qt.io/qt-6/qcborstreamreader.html#readString

    Returns
    -------

    Tuple[str, StringResultCode]
      'data', the text of the chunk, '' at the end of the string and
      after an error, then 'status': 'Ok' for a chunk, 'EndOfString'
      after the last, 'Error' for an error, which 'lastError' names.
    """
    held = Rituals.holdText('')
    try:
      #  StringResult<QString> QCborStreamReader::_readString_helper()
      status = self.uglySide.call(
          'ritual_cute_cbor_read_string_helper', held,
      )
    finally:
      data = Rituals.releaseText(held)
    return data, QCborStreamReader.StringResultCode(status)

  def _readUtf8String_helper(self) -> Tuple[QByteArray, StringResultCode]:
    """
    Decodes one chunk of the text string the reader is at, as Qt's
    'StringResult<QByteArray> QCborStreamReader::_readUtf8String_helper()'.
    Written by hand, on the hand ritual
    'ritual_cute_cbor_read_utf8_string_helper': Qt gives the struct template
    'QCborStreamReader::StringResult<QByteArray>', which has no cute class,
    so its two members come back as a tuple, in Qt's order. The inner step of
    'readUtf8String', which is this and Qt's check, made only where Qt is
    built for debugging, that the element is a text string.

    Qt's own words:
    https://doc.qt.io/qt-6/qcborstreamreader.html#readUtf8String

    Returns
    -------

    Tuple[QByteArray, StringResultCode]
      'data', the bytes of the chunk in UTF-8, in a new cute QByteArray
      Python owns, empty at the end and after an error, then 'status':
      'Ok' for a chunk, 'EndOfString' after the last, 'Error' for an
      error, which 'lastError' names.
    """
    from . import QByteArray
    data = QByteArray()
    #  StringResult<QByteArray> QCborStreamReader::_readUtf8String_helper()
    status = self.uglySide.call(
        'ritual_cute_cbor_read_utf8_string_helper', self._addressOf(data),
    )
    return data, QCborStreamReader.StringResultCode(status)

  def _toFloatingPoint(self, cls: Any) -> Any:
    """
    Gives the bits Qt holds of the element the reader is at as a number
    of one type, as Qt's template 'FP
    QCborStreamReader::_toFloatingPoint<FP>() const' does: the inner step
    of Qt's 'toFloat16', 'toFloat' and 'toDouble'. C++ writes the type in
    angle brackets, so it is the argument: '_toFloatingPoint<double>()'
    is '_toFloatingPoint(float)'. Written by hand, in Python: for the
    three floating-point types on the cute functions of the three, each
    of which is the template for its type after a check that the element
    is of that type, which Qt makes only where it is built for debugging
    ('Q_ASSERT') and a target file never holds. So, as the template, this
    asks nothing of the element: for one of another type the number is
    whatever its bits say, as in C++. The template takes any type of 1,
    2, 4 or 8 bytes, and copies that many of the lowest bytes of
    'value64' into it; so a type of whole numbers is taken too, read
    from 'value64' as C++ reads those bits.

    Qt's own words:
    https://doc.qt.io/qt-6/qcborstreamreader.html#_toFloatingPoint

    Parameters
    ----------

    cls : Any
      The type of the number: float for C++'s 'double'; the cute class
      qfloat16 for Qt's 'qfloat16'; for C++'s 'float', which Python has
      no class of, the name Qt writes it by, 'float', as 'QList['float']'
      names it; int for C++'s 'int'; or one of cutienator's sized
      numbers, as 'quint8' or 'qint64'.

    Returns
    -------

    Any
      A float for 'double' and for 'float', whose every number a float
      of Python holds as it is; for qfloat16 a new cute qfloat16 around
      the copy Qt gave back, which Python owns; an int for 'int', and a
      number of the sized class for one of those.

    Raises
    ------

    TypeError
      'cls' is none of these. bool is refused: C++ gives no defined
      'bool' of a byte that is neither 0 nor 1. A class of Qt of such a
      size, as QPoint, is refused too: Python has no way to make one of
      bits.
    """
    from ..cute import CuteNumber
    from . import qfloat16
    if cls is float:
      #  double QCborStreamReader::_toFloatingPoint<double>() const, by
      #      double QCborStreamReader::toDouble() const
      return self.toDouble()
    if isinstance(cls, str) and cls == 'float':
      #  float QCborStreamReader::_toFloatingPoint<float>() const, by float
      #      QCborStreamReader::toFloat() const
      return self.toFloat()
    if cls is qfloat16:
      #  qfloat16 QCborStreamReader::_toFloatingPoint<qfloat16>() const, by
      #      qfloat16 QCborStreamReader::toFloat16() const
      return self.toFloat16()
    sized = isinstance(cls, type) and issubclass(cls, CuteNumber)
    if cls is int or (sized and cls.__qt_type__ is not None):
      #  FP QCborStreamReader::_toFloatingPoint<FP>() const for a type of
      #  whole numbers: the lowest bits of 'quint64 value64', as many as
      #  the type has, read as C++ reads them, with a sign or without.
      least = -2 ** 31 if cls is int else cls.__least__
      most = 2 ** 31 - 1 if cls is int else cls.__most__
      bits = (most - least).bit_length()
      number = int(self.value64) & ((1 << bits) - 1)
      if least < 0 and number >> (bits - 1):
        number -= 1 << bits
      return number if cls is int else cls(number)
    shown = cls.__name__ if isinstance(cls, type) else repr(cls)
    infoSpec = """Qt's 'QCborStreamReader::_toFloatingPoint' gives a
    number of C++: float for a 'double', the name 'float' for a 'float',
    qfloat16, int for an 'int' or one of cutienator's sized numbers, not
    %s."""
    raise TypeError(' '.join((infoSpec % shown).split()))

  def preparse(self) -> None:
    """
    Reads the type and the value of the element the reader is at into
    'type_' and 'value64' once more, as Qt's private 'void
    QCborStreamReader::preparse()', which Qt calls after each step.
    Written by hand, on the hand ritual 'ritual_cute_cbor_preparse': Qt
    defines it 'inline' in its source, so Qt's library has no name for
    it, and its code reads the reader's private data, whose classes no
    header of Qt has. The ritual declares them once more, member for
    member as Qt's source does, and runs Qt's lines on them; see the
    ritual file.

    Qt's own words: https://doc.qt.io/qt-6/qcborstreamreader.html

    Raises
    ------

    RuntimeError
      Qt's lines would read bytes of the number past what the reader
      holds, which Qt's reader asserts they never are: called in the
      middle of a string, as after one chunk of a string longer than
      65535 bytes, where Qt never calls it. Nothing is changed then.
    """
    #  void QCborStreamReader::preparse()
    if not self.uglySide.call('ritual_cute_cbor_preparse'):
      infoSpec = """Qt's 'QCborStreamReader::preparse' would read the
      bytes of a number past what the reader holds: the reader is in
      the middle of a string, where Qt never calls it. Read the string
      to its end first."""
      raise RuntimeError(' '.join(infoSpec.split()))

  def readByteArray(self) -> Tuple[QByteArray, StringResultCode]:
    """
    Decodes one chunk of the byte string the reader is at, as Qt's
    'StringResult<QByteArray> QCborStreamReader::readByteArray()'. Written by
    hand, on the hand ritual 'ritual_cute_cbor_read_byte_array': Qt gives the
    struct template 'QCborStreamReader::StringResult<QByteArray>', which has
    no cute class, so its two members come back as a tuple, in Qt's order.
    The check that the element is a byte string, which Qt makes only where it
    is built for debugging ('Q_ASSERT'), is not made, as in Qt's library.

    Qt's own words:
    https://doc.qt.io/qt-6/qcborstreamreader.html#readByteArray

    Returns
    -------

    Tuple[QByteArray, StringResultCode]
      'data', the bytes of the chunk, in a new cute QByteArray
      Python owns, empty at the end and after an error, then 'status':
      'Ok' for a chunk, 'EndOfString' after the last, 'Error' for an
      error, which 'lastError' names.
    """
    from . import QByteArray
    data = QByteArray()
    #  StringResult<QByteArray> QCborStreamReader::readByteArray()
    status = self.uglySide.call(
        'ritual_cute_cbor_read_byte_array', self._addressOf(data),
    )
    return data, QCborStreamReader.StringResultCode(status)

  def readString(self) -> Tuple[str, StringResultCode]:
    """
    Decodes one chunk of the text string the reader is at, as Qt's
    'StringResult<QString> QCborStreamReader::readString()'. Written by hand,
    on the hand ritual 'ritual_cute_cbor_read_string': Qt gives the struct
    template 'QCborStreamReader::StringResult<QString>', which has no cute
    class, so its two members come back as a tuple, in Qt's order. The check
    that the element is a text string, which Qt makes only where it is built
    for debugging ('Q_ASSERT'), is not made, as in Qt's library.

    Qt's own words:
    https://doc.qt.io/qt-6/qcborstreamreader.html#readString

    Returns
    -------

    Tuple[str, StringResultCode]
      'data', the text of the chunk, '' at the end of the string and
      after an error, then 'status': 'Ok' for a chunk, 'EndOfString'
      after the last, 'Error' for an error, which 'lastError' names.
    """
    held = Rituals.holdText('')
    try:
      #  StringResult<QString> QCborStreamReader::readString()
      status = self.uglySide.call('ritual_cute_cbor_read_string', held)
    finally:
      data = Rituals.releaseText(held)
    return data, QCborStreamReader.StringResultCode(status)

  @overload(object, int)
  def readStringChunk(
      self,
      ptr: Any,
      maxlen: int,
  ) -> Tuple[int, StringResultCode]:
    """
    Reads the chunk of the text or byte string the reader is at into
    memory, as Qt's 'StringResult<qsizetype>
    QCborStreamReader::readStringChunk(char *ptr, qsizetype maxlen)'.
    Written by hand, on the hand ritual
    'ritual_cute_cbor_read_string_chunk': Qt gives the struct template
    'QCborStreamReader::StringResult<qsizetype>', which has no cute
    class, so its two members come back as a tuple, in Qt's order. A text
    string is read in UTF-8.

    Qt's own words:
    https://doc.qt.io/qt-6/qcborstreamreader.html#readStringChunk

    Parameters
    ----------

    ptr : Any
      The memory Qt writes the bytes into: a writable object with the
      buffer protocol, as a bytearray, a writable memoryview, an
      array.array or an array of ctypes. None, no memory, with a 'maxlen'
      of 0 only: Qt then skips the chunk.

    maxlen : int
      How many bytes Qt may write at most, 0 to the size of 'ptr' in
      bytes. Qt skips what does not fit.

    Returns
    -------

    Tuple[int, StringResultCode]
      'data', how many bytes Qt wrote, -1 for an error while it wrote,
      then 'status': 'Ok' for a chunk, 'EndOfString' after the last,
      'Error' for an error, which 'lastError' names.

    Raises
    ------

    TypeError
      'ptr' is no memory Qt can write, or is an address as an int, whose
      size Python cannot know.

    ValueError
      'maxlen' is below 0, which Qt takes as one of its own inner kinds
      of target and not as a size, or above the size of 'ptr', or above
      0 with None: Qt would write where there is no memory of 'ptr'.

    OverflowError
      'maxlen' is too large for C++'s 'qsizetype'.
    """
    if maxlen > 2 ** 63 - 1:
      infoSpec = """Qt's 'QCborStreamReader::readStringChunk' takes a
      'qsizetype' for 'maxlen', at most 2**63 - 1, not %d."""
      raise OverflowError(' '.join((infoSpec % maxlen).split()))
    if maxlen < 0:
      infoSpec = """Qt's 'QCborStreamReader::readStringChunk' takes 0
      or more for 'maxlen', not %d: Qt takes a number below 0 as one of
      its own inner kinds of target, and would write where 'ptr' does
      not point."""
      raise ValueError(' '.join((infoSpec % maxlen).split()))
    address, kept = None, None
    if ptr is None:
      if maxlen:
        infoSpec = """Qt's 'QCborStreamReader::readStringChunk' writes
        up to 'maxlen' bytes at 'ptr', and None is no memory: give a
        'maxlen' of 0 with None, to skip the chunk."""
        raise ValueError(' '.join(infoSpec.split()))
    elif isinstance(ptr, int) and not isinstance(ptr, bool):
      infoSpec = """Qt's 'QCborStreamReader::readStringChunk' writes up
      to 'maxlen' bytes at 'ptr', and Python cannot know the size of
      memory given as an address: give a writable object with the
      buffer protocol, as a bytearray."""
      raise TypeError(' '.join(infoSpec.split()))
    else:
      address, kept = self._memoryOf(ptr, None, True)
      size = memoryview(ptr).nbytes
      if maxlen > size:
        infoSpec = """Qt's 'QCborStreamReader::readStringChunk' writes
        up to 'maxlen' bytes at 'ptr', %d, and 'ptr' holds %d."""
        raise ValueError(' '.join((infoSpec % (maxlen, size)).split()))
    status = ctypes.c_int(0)
    #  StringResult<qsizetype> QCborStreamReader::readStringChunk(char
    #      *ptr, qsizetype maxlen)
    data = self.uglySide.call(
        'ritual_cute_cbor_read_string_chunk',
        address, maxlen, ctypes.addressof(status),
    )
    del kept
    return data, QCborStreamReader.StringResultCode(status.value)

  def readUtf8String(self) -> Tuple[QByteArray, StringResultCode]:
    """
    Decodes one chunk of the text string the reader is at, as Qt's
    'StringResult<QByteArray> QCborStreamReader::readUtf8String()'. Written
    by hand, on the hand ritual 'ritual_cute_cbor_read_utf8_string': Qt gives
    the struct template 'QCborStreamReader::StringResult<QByteArray>', which
    has no cute class, so its two members come back as a tuple, in Qt's
    order. The check that the element is a text string, which Qt makes only
    where it is built for debugging ('Q_ASSERT'), is not made, as in Qt's
    library.

    Qt's own words:
    https://doc.qt.io/qt-6/qcborstreamreader.html#readUtf8String

    Returns
    -------

    Tuple[QByteArray, StringResultCode]
      'data', the bytes of the chunk in UTF-8, in a new cute QByteArray
      Python owns, empty at the end and after an error, then 'status':
      'Ok' for a chunk, 'EndOfString' after the last, 'Error' for an
      error, which 'lastError' names.
    """
    from . import QByteArray
    data = QByteArray()
    #  StringResult<QByteArray> QCborStreamReader::readUtf8String()
    status = self.uglySide.call(
        'ritual_cute_cbor_read_utf8_string', self._addressOf(data),
    )
    return data, QCborStreamReader.StringResultCode(status)

  def toNegativeInteger(self) -> int:
    """
    Calls Qt's 'QCborNegativeInteger QCborStreamReader::toNegativeInteger()
    const'. Written by hand on 2026-12-07: Qt's 'QCborNegativeInteger' is
    an enum with no names that only holds a number of 64 bits without a
    sign, and is that number here, an int.

    Qt's own words:
    https://doc.qt.io/qt-6/qcborstreamreader.html#toNegativeInteger

    Returns
    -------

    int
      As in Qt, the absolute value of the negative number of the element,
      from 1 to 2 ** 64 - 1, or 0 for the number -2 ** 64: the number is
      '-(n or 2 ** 64)'.

    Raises
    ------

    ValueError
      The element is no negative integer: Qt calls this an error, and
      checks it only where it is built for debugging.
    """
    if not self.isNegativeInteger():
      infoSpec = """Qt's 'QCborStreamReader::toNegativeInteger' reads a
      negative integer, and the element is a '%s': 'isNegativeInteger()'
      says when to call it."""
      raise ValueError(' '.join((infoSpec % self.type().name).split()))
    #  QCborNegativeInteger QCborStreamReader::toNegativeInteger() const
    return self.uglySide.call(
        'ritual_ZNK17QCborStreamReader17toNegativeIntegerEv',
    )

  def toTag(self) -> int:
    """
    Calls Qt's 'QCborTag QCborStreamReader::toTag() const'. Written by hand
    on 2026-12-07: Qt's 'QCborTag' is an enum with no names, a tag of CBOR
    of 64 bits, and is an int here, as in 'QCborValue.tag'.

    Qt's own words: https://doc.qt.io/qt-6/qcborstreamreader.html#toTag

    Returns
    -------

    int
      The tag, from 0 to 2 ** 64 - 1; compare it with a member of
      'QCborKnownTags' with '==', as in C++.

    Raises
    ------

    ValueError
      The element is no tag: Qt calls this an error, and checks it only
      where it is built for debugging.
    """
    if not self.isTag():
      infoSpec = """Qt's 'QCborStreamReader::toTag' reads a tag, and the
      element is a '%s': 'isTag()' says when to call it."""
      raise ValueError(' '.join((infoSpec % self.type().name).split()))
    #  QCborTag QCborStreamReader::toTag() const
    return self.uglySide.call('ritual_ZNK17QCborStreamReader5toTagEv')
