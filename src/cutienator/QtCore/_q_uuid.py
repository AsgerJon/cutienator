"""
QUuid binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of QtCore/quuid.h,
#  Qt 6.12.0. Changes made here are lost, save 'Id128Bytes.__doc__', the
#  docstring of the class Id128Bytes, written by hand on 2026-12-07, and
#  'fromUInt128', 'toUInt128', written by hand on 2026-12-12, and 'isNull',
#  'variant', 'version', written by hand on 2026-12-17, and 'fromBytes',
#  written by hand on 2026-12-18, and 'createUuidV3', 'createUuidV5',
#  '__doc__', written by hand on 2026-12-22, and kept by hand; see
#  bin/dev_tooling/by_hand.txt.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.keenum import Kee
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, CuteNum, MetaCute, WAIT
from ..occult import Rituals
from . import QSet, QSysInfo, Qt

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from . import QByteArray, QByteArrayView
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QByteArrayView = WAIT['QByteArrayView']


class QUuid(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QUuid: a plain Python object standing in front of one
  C++ QUuid.

  C++ hands a QUuid around as a copy, so every C++ QUuid behind a cute one is
  Python's own: it is removed, by the ritual named in '__delete_ritual__',
  when the cute object goes.

  What exists
  -----------

  Every function of Qt's QUuid that has a ritual and that Python can call so
  far, 22 names in all: 'fromString', 'toString', 'toByteArray', 'toBytes',
  'toRfc4122', 'fromBytes', 'fromRfc4122', 'isNull', '__eq__', '__ne__',
  '__lt__', '__gt__', '__le__', '__ge__', 'createUuid', 'createUuidV5',
  'createUuidV3', 'createUuidV7', 'variant', 'version', 'fromUInt128',
  'toUInt128'. It can be made from
  Python, in 6 ways; see '__init__'. The data members of Qt's QUuid that
  Python can read are attributes, 3 in all: 'data1', 'data2', 'data3'; see
  the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QUuid::~QUuid()': the destructor: Python removes its C++ QUuid by
    it, and has no other use for it.

  What to expect
  --------------

  - The C++ QUuid is created at the first use, not by 'QUuid(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QUuid back gives a copy the ritual made for Python,
    in a new cute QUuid.
  - Qt's 'fromUInt128' and 'toUInt128' are written by hand: C++'s
    quint128 is an 'int' of Python, from 0 up to 2 ** 128 - 1, handed over
    and read as its 16 bytes, as 'QUuid.fromUInt128(n)' and
    'uuid.toUInt128()'. Qt has them only where the compiler has a whole
    number of 128 bits: on Linux and macOS, not with Visual Studio on
    Windows, where the call raises 'NotImplementedError'.
  """

  #  The enums Qt writes inside QUuid, each a class in here as in C++, and
  #  the names Qt has for the combinations of its flags enums.

  class StringFormat(CuteNum):
    """
    The enum 'QUuid::StringFormat' of Qt, with the 3 names Qt gives in it.
    """

    WithBraces = Kee[int](0)
    WithoutBraces = Kee[int](1)
    Id128 = Kee[int](3)

  class Variant(CuteNum):
    """The enum 'QUuid::Variant' of Qt, with the 5 names Qt gives in it."""

    VarUnknown = Kee[int](-1)
    NCS = Kee[int](0)
    DCE = Kee[int](2)
    Microsoft = Kee[int](6)
    Reserved = Kee[int](7)

  class Version(CuteNum):
    """The enum 'QUuid::Version' of Qt, with the 8 names Qt gives in it."""

    VerUnknown = Kee[int](-1)
    Time = Kee[int](1)
    EmbeddedPOSIX = Kee[int](2)
    Md5 = Kee[int](3)
    Name = Kee[int](3)
    Random = Kee[int](4)
    Sha1 = Kee[int](5)
    UnixEpoch = Kee[int](7)

  #  The classes Qt writes inside QUuid, each a class in here as in C++.

  class Id128Bytes(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QUuid::Id128Bytes: a plain Python object standing
    in front of one C++ QUuid::Id128Bytes.

    C++ hands a QUuid::Id128Bytes around as a copy, so every C++
    QUuid::Id128Bytes behind a cute one is Python's own: it is removed, by
    the ritual named in '__delete_ritual__', when the cute object goes.

    What exists
    -----------

    No function of Qt's QUuid::Id128Bytes yet. It can be made from Python, in
    2 ways; see '__init__'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QUuid::Id128Bytes::~Id128Bytes()': the destructor: Python removes
      its C++ QUuid::Id128Bytes by it, and has no other use for it.

    What to expect
    --------------

    - The C++ QUuid::Id128Bytes is created at the first use, not by
      'QUuid::Id128Bytes(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QUuid::Id128Bytes back gives a copy the ritual made
      for Python, in a new cute QUuid::Id128Bytes.
    - Qt's conversion operator 'operator QByteArrayView()' is written by
      hand, on the side of QByteArrayView: 'QByteArrayView(id128)' makes a
      view of the 16 bytes, which keeps the Id128Bytes for as long as it
      lives. Qt declares the operator 'explicit', so a cute function
      taking a QByteArrayView takes no Id128Bytes, as in C++.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QUuid::Id128Bytes'

    #  Qt's '~QUuid::Id128Bytes()'. Naming it makes this a value class:
    #  Python owns every C++ QUuid::Id128Bytes behind a cute one, and removes
    #  it by this ritual.
    __delete_ritual__ = 'ritual_ZN5QUuid10Id128BytesD1Ev'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> Id128Bytes:
      """
      Gives a new QUuid::Id128Bytes made by Qt's copy constructor: a C++
      QUuid::Id128Bytes of its own, which Python owns, holding what this one
      holds.
      """
      return QUuid.Id128Bytes(self)

    def __deepcopy__(self, memo: dict) -> Id128Bytes:
      """As '__copy__': C++ copies a QUuid::Id128Bytes whole."""
      return QUuid.Id128Bytes(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's 'QUuid::Id128Bytes::Id128Bytes()', which
      is called at the first use.

      Qt's own words: https://doc.qt.io/qt-6/quuid-id128bytes.html#Id128Bytes
      """
      #  QUuid::Id128Bytes::Id128Bytes()
      self._noteCreation(QUuid.Id128Bytes, lambda: Rituals.callFrom(
          'QtCore', 'ritual_ZN5QUuid10Id128BytesC1Ev',
      ))

    @overload(THIS)
    def __init__(self, other: QUuid.Id128Bytes) -> None:
      """
      Calls Qt's 'QUuid::Id128Bytes::Id128Bytes(const QUuid::Id128Bytes
      &other)' at once, as C++ does: Qt reads what it is handed as it is now.

      Qt's own words: https://doc.qt.io/qt-6/quuid-id128bytes.html#Id128Bytes

      Parameters
      ----------

      other : QUuid.Id128Bytes
        Passed on as a value: Qt reads the C++ QUuid::Id128Bytes, which stays
        Python's own.
      """
      #  QUuid::Id128Bytes::Id128Bytes(const QUuid::Id128Bytes &other)
      self._noteCreation(QUuid.Id128Bytes, lambda: Rituals.callFrom(
          'QtCore', 'ritual_ZN5QUuid10Id128BytesC1ERKS0_',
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
  @overload(str)
  def fromString(string: str) -> QUuid:
    """
    Calls Qt's 'QUuid QUuid::fromString(QAnyStringView string)'.

    Qt's own words: https://doc.qt.io/qt-6/quuid.html#fromString

    Parameters
    ----------

    string : str
      Passed on as it is: a QString is made of it for the call.

    Returns
    -------

    QUuid
      A new cute QUuid around the copy Qt gave back. Python owns it.
    """
    #  QUuid QUuid::fromString(QAnyStringView string)
    address = Rituals.callFrom(
        'QtCore', 'ritual_ZN5QUuid10fromStringE14QAnyStringView', string,
    )
    return QUuid._cuteOwning(address)

  @staticmethod
  @overload(object)
  @overload(object, QSysInfo.Endian)
  def fromBytes(
      bytes: object,
      order: QSysInfo.Endian = QSysInfo.Endian.BigEndian,
  ) -> QUuid:
    """
    Calls Qt's 'QUuid QUuid::fromBytes(const void *bytes, QSysInfo::Endian
    order)'.

    Qt's own words: https://doc.qt.io/qt-6/quuid.html#fromBytes

    Parameters
    ----------

    bytes : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array, of at least 16 bytes: Qt
      reads so many there without a look, and a smaller one is refused. Qt is
      handed where it begins. An int is taken as an address and passed on as
      it is, as in C++. None is refused.

    order : QSysInfo.Endian
      Passed on as its number. May be left out, as in Qt: it is then
      QSysInfo.Endian.BigEndian.

    Returns
    -------

    QUuid
      A new cute QUuid around the copy Qt gave back. Python owns it.

    Raises
    ------

    ValueError
      The memory holds fewer than 16 bytes, which Qt reads, or None is given.
    """
    #  QUuid QUuid::fromBytes(const void *bytes, QSysInfo::Endian order)
    bytes = CuteMixin._memoryOf(bytes, None, False)
    CuteMixin._memoryHolds(bytes, 16, 1, 'QUuid::fromBytes')
    address = Rituals.callFrom(
        'QtCore', 'ritual_ZN5QUuid9fromBytesEPKvN8QSysInfo6EndianE',
        bytes[0], order.value,
    )
    return QUuid._cuteOwning(address)

  @staticmethod
  @overload(QByteArrayView)
  def fromRfc4122(bytes: QByteArrayView) -> QUuid:
    """
    Calls Qt's 'QUuid QUuid::fromRfc4122(QByteArrayView a0)'.

    Qt's own words: https://doc.qt.io/qt-6/quuid.html#fromRfc4122

    Parameters
    ----------

    bytes : QByteArrayView
      Passed on as a value: Qt reads the C++ QByteArrayView, which stays
      Python's own.

    Returns
    -------

    QUuid
      A new cute QUuid around the copy Qt gave back. Python owns it.
    """
    #  QUuid QUuid::fromRfc4122(QByteArrayView a0)
    address = Rituals.callFrom(
        'QtCore', 'ritual_ZN5QUuid11fromRfc4122E14QByteArrayView',
        CuteMixin._valueOf(bytes),
    )
    return QUuid._cuteOwning(address)

  @staticmethod
  def createUuid() -> QUuid:
    """
    Calls Qt's 'QUuid QUuid::createUuid()'.

    Qt's own words: https://doc.qt.io/qt-6/quuid.html#createUuid

    Returns
    -------

    QUuid
      A new cute QUuid around the copy Qt gave back. Python owns it.
    """
    #  QUuid QUuid::createUuid()
    address = Rituals.callFrom('QtCore', 'ritual_ZN5QUuid10createUuidEv')
    return QUuid._cuteOwning(address)

  @staticmethod
  @overload(THIS, str)
  def createUuidV5(ns: QUuid, baseData: str) -> QUuid:
    """
    Calls Qt's 'QUuid QUuid::createUuidV5(const QUuid &ns, const QString
    &baseData)', which takes the UTF-8 of the text. Written by hand: Qt marks
    it 'Q_WEAK_OVERLOAD', which makes a function template of it.

    Qt's own words: https://doc.qt.io/qt-6/quuid.html#createUuidV5

    Parameters
    ----------

    ns : QUuid
      Passed on as a value: Qt reads the C++ QUuid, which stays Python's own.

    baseData : str
      Passed on as it is: a QString is made of it for the call.

    Returns
    -------

    QUuid
      A new cute QUuid around the copy Qt gave back. Python owns it.
    """
    #  QUuid QUuid::createUuidV5<void>(const QUuid &ns, const QString
    #      &baseData)
    address = Rituals.callFrom(
        'QtCore', 'ritual_ZN5QUuid12createUuidV5IvEES_RKS_RK7QString',
        CuteMixin._valueOf(ns), baseData,
    )
    return QUuid._cuteOwning(address)

  @staticmethod
  @overload(THIS, QByteArrayView)
  def createUuidV5(ns: QUuid, baseData: QByteArrayView) -> QUuid:
    """
    Calls Qt's 'QUuid QUuid::createUuidV5(QUuid ns, QByteArrayView
    baseData)'.

    Qt's own words: https://doc.qt.io/qt-6/quuid.html#createUuidV5

    Parameters
    ----------

    ns : QUuid
      Passed on as a value: Qt reads the C++ QUuid, which stays Python's own.

    baseData : QByteArrayView
      Passed on as a value: Qt reads the C++ QByteArrayView, which stays
      Python's own.

    Returns
    -------

    QUuid
      A new cute QUuid around the copy Qt gave back. Python owns it.
    """
    #  QUuid QUuid::createUuidV5(QUuid ns, QByteArrayView baseData)
    address = Rituals.callFrom(
        'QtCore', 'ritual_ZN5QUuid12createUuidV5ES_14QByteArrayView',
        CuteMixin._valueOf(ns), CuteMixin._valueOf(baseData),
    )
    return QUuid._cuteOwning(address)

  @staticmethod
  @overload(THIS, str)
  def createUuidV3(ns: QUuid, baseData: str) -> QUuid:
    """
    Calls Qt's 'QUuid QUuid::createUuidV3(const QUuid &ns, const QString
    &baseData)', which takes the UTF-8 of the text. Written by hand: Qt marks
    it 'Q_WEAK_OVERLOAD', which makes a function template of it.

    Qt's own words: https://doc.qt.io/qt-6/quuid.html#createUuidV3

    Parameters
    ----------

    ns : QUuid
      Passed on as a value: Qt reads the C++ QUuid, which stays Python's own.

    baseData : str
      Passed on as it is: a QString is made of it for the call.

    Returns
    -------

    QUuid
      A new cute QUuid around the copy Qt gave back. Python owns it.
    """
    #  QUuid QUuid::createUuidV3<void>(const QUuid &ns, const QString
    #      &baseData)
    address = Rituals.callFrom(
        'QtCore', 'ritual_ZN5QUuid12createUuidV3IvEES_RKS_RK7QString',
        CuteMixin._valueOf(ns), baseData,
    )
    return QUuid._cuteOwning(address)

  @staticmethod
  @overload(THIS, QByteArrayView)
  def createUuidV3(ns: QUuid, baseData: QByteArrayView) -> QUuid:
    """
    Calls Qt's 'QUuid QUuid::createUuidV3(QUuid ns, QByteArrayView
    baseData)'.

    Qt's own words: https://doc.qt.io/qt-6/quuid.html#createUuidV3

    Parameters
    ----------

    ns : QUuid
      Passed on as a value: Qt reads the C++ QUuid, which stays Python's own.

    baseData : QByteArrayView
      Passed on as a value: Qt reads the C++ QByteArrayView, which stays
      Python's own.

    Returns
    -------

    QUuid
      A new cute QUuid around the copy Qt gave back. Python owns it.
    """
    #  QUuid QUuid::createUuidV3(QUuid ns, QByteArrayView baseData)
    address = Rituals.callFrom(
        'QtCore', 'ritual_ZN5QUuid12createUuidV3ES_14QByteArrayView',
        CuteMixin._valueOf(ns), CuteMixin._valueOf(baseData),
    )
    return QUuid._cuteOwning(address)

  @staticmethod
  def createUuidV7() -> QUuid:
    """
    Calls Qt's 'QUuid QUuid::createUuidV7()'.

    Qt's own words: https://doc.qt.io/qt-6/quuid.html#createUuidV7

    Returns
    -------

    QUuid
      A new cute QUuid around the copy Qt gave back. Python owns it.
    """
    #  QUuid QUuid::createUuidV7()
    address = Rituals.callFrom('QtCore', 'ritual_ZN5QUuid12createUuidV7Ev')
    return QUuid._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QUuid'

  #  What C++ makes a QUuid of, unasked, where a QUuid is taken: the one
  #  argument of each constructor Qt does not declare 'explicit'. A call
  #  given one of these where a QUuid is taken makes one of it; see
  #  'CuteSpace'.
  __implicit_from__ = ('Qt.Initialization',)

  #  Qt's '~QUuid()'. Naming it makes this a value class: Python owns every
  #  C++ QUuid behind a cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN5QUuidD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QUuid, each read and written by rituals of its
  #  own. A member that is a value of a class is read in place: what reading
  #  it gives stands for the member itself, so a change made through it
  #  changes this object, as in C++. One that cannot be changed has no
  #  function writing it, and writing it is refused.
  data1 = Field()
  data2 = Field()
  data3 = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @data1.GET
  def _getData1(self) -> int:
    """
    Reads Qt's data member 'uint QUuid::data1'.
    """
    #  reads the data member uint QUuid::data1
    return self.uglySide.call('ritual_get_5QUuid5data1')

  @data2.GET
  def _getData2(self) -> int:
    """
    Reads Qt's data member 'ushort QUuid::data2'.
    """
    #  reads the data member ushort QUuid::data2
    return self.uglySide.call('ritual_get_5QUuid5data2')

  @data3.GET
  def _getData3(self) -> int:
    """
    Reads Qt's data member 'ushort QUuid::data3'.
    """
    #  reads the data member ushort QUuid::data3
    return self.uglySide.call('ritual_get_5QUuid5data3')

  @overload()
  @overload(StringFormat)
  def toString(self, mode: StringFormat = StringFormat.WithBraces) -> str:
    """
    Calls Qt's 'QString QUuid::toString(StringFormat mode) const'.

    Qt's own words: https://doc.qt.io/qt-6/quuid.html#toString

    Parameters
    ----------

    mode : StringFormat
      Passed on as its number. May be left out, as in Qt: it is then
      StringFormat.WithBraces.

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QUuid::toString(StringFormat mode) const
    return self.uglySide.call(
        'ritual_ZNK5QUuid8toStringENS_12StringFormatE', mode.value,
    )

  @overload()
  @overload(StringFormat)
  def toByteArray(
      self,
      mode: StringFormat = StringFormat.WithBraces,
  ) -> QByteArray:
    """
    Calls Qt's 'QByteArray QUuid::toByteArray(StringFormat mode) const'.

    Qt's own words: https://doc.qt.io/qt-6/quuid.html#toByteArray

    Parameters
    ----------

    mode : StringFormat
      Passed on as its number. May be left out, as in Qt: it is then
      StringFormat.WithBraces.

    Returns
    -------

    QByteArray
      A new cute QByteArray around the copy Qt gave back. Python owns it.
    """
    #  QByteArray QUuid::toByteArray(StringFormat mode) const
    address = self.uglySide.call(
        'ritual_ZNK5QUuid11toByteArrayENS_12StringFormatE', mode.value,
    )
    from . import QByteArray
    return QByteArray._cuteOwning(address)

  @overload()
  @overload(QSysInfo.Endian)
  def toBytes(
      self,
      order: QSysInfo.Endian = QSysInfo.Endian.BigEndian,
  ) -> Id128Bytes:
    """
    Calls Qt's 'Id128Bytes QUuid::toBytes(QSysInfo::Endian order) const'.

    Qt's own words: https://doc.qt.io/qt-6/quuid.html#toBytes

    Parameters
    ----------

    order : QSysInfo.Endian
      Passed on as its number. May be left out, as in Qt: it is then
      QSysInfo.Endian.BigEndian.

    Returns
    -------

    Id128Bytes
      A new cute QUuid::Id128Bytes around the copy Qt gave back. Python owns
      it.
    """
    #  Id128Bytes QUuid::toBytes(QSysInfo::Endian order) const
    address = self.uglySide.call(
        'ritual_ZNK5QUuid7toBytesEN8QSysInfo6EndianE', order.value,
    )
    return QUuid.Id128Bytes._cuteOwning(address)

  def toRfc4122(self) -> QByteArray:
    """
    Calls Qt's 'QByteArray QUuid::toRfc4122() const'.

    Qt's own words: https://doc.qt.io/qt-6/quuid.html#toRfc4122

    Returns
    -------

    QByteArray
      A new cute QByteArray around the copy Qt gave back. Python owns it.
    """
    #  QByteArray QUuid::toRfc4122() const
    address = self.uglySide.call('ritual_ZNK5QUuid9toRfc4122Ev')
    from . import QByteArray
    return QByteArray._cuteOwning(address)

  @overload()
  @overload(WAIT['Qt.Disambiguated_t'])
  def isNull(self, a0: Optional[Qt.Disambiguated_t] = None) -> bool:
    """
    Calls Qt's 'bool QUuid::isNull(Qt::Disambiguated_t a0) const'.

    Qt's own words: https://doc.qt.io/qt-6/quuid.html#isNull

    Parameters
    ----------

    a0 : Optional[Qt.Disambiguated_t]
      The tag by which Qt tells two functions of one name apart in C++. It
      says nothing, and is left out, as in C++.
    """
    if a0 is None:
      from . import Qt
      a0 = Qt.Disambiguated_t()
    #  bool QUuid::isNull(Qt::Disambiguated_t a0) const
    return self.uglySide.call(
        'ritual_ZNK5QUuid6isNullEN2Qt15Disambiguated_tE', self._valueOf(a0),
    )

  @overload()
  @overload(WAIT['Qt.Disambiguated_t'])
  def variant(self, a0: Optional[Qt.Disambiguated_t] = None) -> Variant:
    """
    Calls Qt's 'Variant QUuid::variant(Qt::Disambiguated_t a0) const'.

    Qt's own words: https://doc.qt.io/qt-6/quuid.html#variant

    Parameters
    ----------

    a0 : Optional[Qt.Disambiguated_t]
      The tag by which Qt tells two functions of one name apart in C++. It
      says nothing, and is left out, as in C++.

    Returns
    -------

    Variant
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that 'Variant(number)' gives.
    """
    if a0 is None:
      from . import Qt
      a0 = Qt.Disambiguated_t()
    #  Variant QUuid::variant(Qt::Disambiguated_t a0) const
    return QUuid.Variant(self.uglySide.call(
        'ritual_ZNK5QUuid7variantEN2Qt15Disambiguated_tE', self._valueOf(a0),
    ))

  @overload()
  @overload(WAIT['Qt.Disambiguated_t'])
  def version(self, a0: Optional[Qt.Disambiguated_t] = None) -> Version:
    """
    Calls Qt's 'Version QUuid::version(Qt::Disambiguated_t a0) const'.

    Qt's own words: https://doc.qt.io/qt-6/quuid.html#version

    Parameters
    ----------

    a0 : Optional[Qt.Disambiguated_t]
      The tag by which Qt tells two functions of one name apart in C++. It
      says nothing, and is left out, as in C++.

    Returns
    -------

    Version
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that 'Version(number)' gives.
    """
    if a0 is None:
      from . import Qt
      a0 = Qt.Disambiguated_t()
    #  Version QUuid::version(Qt::Disambiguated_t a0) const
    return QUuid.Version(self.uglySide.call(
        'ritual_ZNK5QUuid7versionEN2Qt15Disambiguated_tE', self._valueOf(a0),
    ))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @data1.SET
  def _setData1(self, value: int) -> None:
    """
    Writes Qt's data member 'uint QUuid::data1'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('data1', value, int)
    #  writes the data member uint QUuid::data1
    self.uglySide.call('ritual_set_5QUuid5data1', value)

  @data2.SET
  def _setData2(self, value: int) -> None:
    """
    Writes Qt's data member 'ushort QUuid::data2'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('data2', value, int)
    #  writes the data member ushort QUuid::data2
    self.uglySide.call('ritual_set_5QUuid5data2', value)

  @data3.SET
  def _setData3(self, value: int) -> None:
    """
    Writes Qt's data member 'ushort QUuid::data3'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('data3', value, int)
    #  writes the data member ushort QUuid::data3
    self.uglySide.call('ritual_set_5QUuid5data3', value)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QUuid:
    """
    Gives a new QUuid made by Qt's copy constructor: a C++ QUuid of its own,
    which Python owns, holding what this one holds.
    """
    return QUuid(self)

  def __deepcopy__(self, memo: dict) -> QUuid:
    """As '__copy__': C++ copies a QUuid whole."""
    return QUuid(self)

  @overload(THIS)
  def __eq__(self, rhs: QUuid) -> bool:
    """
    Calls Qt's 'bool operator==(const QUuid &lhs, const QUuid &rhs)'.

    Qt's own words: https://doc.qt.io/qt-6/quuid.html#operator==

    Parameters
    ----------

    rhs : QUuid
      Passed on as a value: Qt reads the C++ QUuid, which stays Python's own.
    """
    #  bool operator==(const QUuid &lhs, const QUuid &rhs)
    return Rituals.callFrom(
        'QtCore', 'ritual_ZeqRK5QUuidS1_',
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
  def __ne__(self, rhs: QUuid) -> bool:
    """
    Calls Qt's 'bool operator!=(const QUuid &lhs, const QUuid &rhs)'.

    Qt's own words: https://doc.qt.io/qt-6/quuid.html#operator!=

    Parameters
    ----------

    rhs : QUuid
      Passed on as a value: Qt reads the C++ QUuid, which stays Python's own.
    """
    #  bool operator!=(const QUuid &lhs, const QUuid &rhs)
    return Rituals.callFrom(
        'QtCore', 'ritual_ZneRK5QUuidS1_',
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

  @overload(THIS)
  def __lt__(self, rhs: QUuid) -> bool:
    """
    Calls Qt's 'bool operator<(const QUuid &lhs, const QUuid &rhs)'.

    Qt's own words: https://doc.qt.io/qt-6/quuid.html#operator<

    Parameters
    ----------

    rhs : QUuid
      Passed on as a value: Qt reads the C++ QUuid, which stays Python's own.
    """
    #  bool operator<(const QUuid &lhs, const QUuid &rhs)
    return Rituals.callFrom(
        'QtCore', 'ritual_ZltRK5QUuidS1_',
        CuteMixin._valueOf(self), CuteMixin._valueOf(rhs),
    )

  @overload.fallback
  def __lt__(self, *args: object) -> object:
    """
    Tells Python that no function of this name takes what it was
    handed, with Python's own word for it. Python then asks the
    other side of the operator.
    """
    return NotImplemented

  @overload(THIS)
  def __gt__(self, rhs: QUuid) -> bool:
    """
    Calls Qt's 'bool operator>(const QUuid &lhs, const QUuid &rhs)'.

    Qt's own words: https://doc.qt.io/qt-6/quuid.html#operator>

    Parameters
    ----------

    rhs : QUuid
      Passed on as a value: Qt reads the C++ QUuid, which stays Python's own.
    """
    #  bool operator>(const QUuid &lhs, const QUuid &rhs)
    return Rituals.callFrom(
        'QtCore', 'ritual_ZgtRK5QUuidS1_',
        CuteMixin._valueOf(self), CuteMixin._valueOf(rhs),
    )

  @overload.fallback
  def __gt__(self, *args: object) -> object:
    """
    Tells Python that no function of this name takes what it was
    handed, with Python's own word for it. Python then asks the
    other side of the operator.
    """
    return NotImplemented

  @overload(THIS)
  def __le__(self, rhs: QUuid) -> bool:
    """
    Calls Qt's 'bool operator<=(const QUuid &lhs, const QUuid &rhs)'.

    Qt's own words: https://doc.qt.io/qt-6/quuid.html#operator<=

    Parameters
    ----------

    rhs : QUuid
      Passed on as a value: Qt reads the C++ QUuid, which stays Python's own.
    """
    #  bool operator<=(const QUuid &lhs, const QUuid &rhs)
    return Rituals.callFrom(
        'QtCore', 'ritual_ZleRK5QUuidS1_',
        CuteMixin._valueOf(self), CuteMixin._valueOf(rhs),
    )

  @overload.fallback
  def __le__(self, *args: object) -> object:
    """
    Tells Python that no function of this name takes what it was
    handed, with Python's own word for it. Python then asks the
    other side of the operator.
    """
    return NotImplemented

  @overload(THIS)
  def __ge__(self, rhs: QUuid) -> bool:
    """
    Calls Qt's 'bool operator>=(const QUuid &lhs, const QUuid &rhs)'.

    Qt's own words: https://doc.qt.io/qt-6/quuid.html#operator>=

    Parameters
    ----------

    rhs : QUuid
      Passed on as a value: Qt reads the C++ QUuid, which stays Python's own.
    """
    #  bool operator>=(const QUuid &lhs, const QUuid &rhs)
    return Rituals.callFrom(
        'QtCore', 'ritual_ZgeRK5QUuidS1_',
        CuteMixin._valueOf(self), CuteMixin._valueOf(rhs),
    )

  @overload.fallback
  def __ge__(self, *args: object) -> object:
    """
    Tells Python that no function of this name takes what it was
    handed, with Python's own word for it. Python then asks the
    other side of the operator.
    """
    return NotImplemented

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'QUuid::QUuid()', which is called at the
    first use.

    Qt's own words: https://doc.qt.io/qt-6/quuid.html#QUuid
    """
    #  QUuid::QUuid()
    self._noteCreation(QUuid, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN5QUuidC1Ev',
    ))

  @overload(int, int, int, int, int, int, int, int, int, int, int)
  def __init__(
      self,
      l: int,
      w1: int,
      w2: int,
      b1: int,
      b2: int,
      b3: int,
      b4: int,
      b5: int,
      b6: int,
      b7: int,
      b8: int,
  ) -> None:
    """
    Notes what was given, for Qt's 'QUuid::QUuid(uint l, ushort w1, ushort
    w2, uchar b1, uchar b2, uchar b3, uchar b4, uchar b5, uchar b6, uchar b7,
    uchar b8)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/quuid.html#QUuid

    Parameters
    ----------

    l : int
      Passed on as it is.

    w1 : int
      Passed on as it is.

    w2 : int
      Passed on as it is.

    b1 : int
      Passed on as it is.

    b2 : int
      Passed on as it is.

    b3 : int
      Passed on as it is.

    b4 : int
      Passed on as it is.

    b5 : int
      Passed on as it is.

    b6 : int
      Passed on as it is.

    b7 : int
      Passed on as it is.

    b8 : int
      Passed on as it is.
    """
    #  QUuid::QUuid(uint l, ushort w1, ushort w2, uchar b1, uchar b2, uchar
    #      b3, uchar b4, uchar b5, uchar b6, uchar b7, uchar b8)
    self._noteCreation(QUuid, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN5QUuidC1Ejtthhhhhhhh',
        l, w1, w2, b1, b2, b3, b4, b5, b6, b7, b8,
    ))

  @overload(Id128Bytes)
  @overload(Id128Bytes, QSysInfo.Endian)
  def __init__(
      self,
      id128: Id128Bytes,
      order: QSysInfo.Endian = QSysInfo.Endian.BigEndian,
  ) -> None:
    """
    Calls Qt's 'QUuid::QUuid(Id128Bytes id128, QSysInfo::Endian order)' at
    once, as C++ does: Qt reads what it is handed as it is now.

    Qt's own words: https://doc.qt.io/qt-6/quuid.html#QUuid

    Parameters
    ----------

    id128 : Id128Bytes
      Passed on as a value: Qt reads the C++ QUuid::Id128Bytes, which stays
      Python's own.

    order : QSysInfo.Endian
      Passed on as its number. May be left out, as in Qt: it is then
      QSysInfo.Endian.BigEndian.
    """
    #  QUuid::QUuid(Id128Bytes id128, QSysInfo::Endian order)
    self._noteCreation(QUuid, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN5QUuidC1ENS_10Id128BytesEN8QSysInfo6EndianE',
        self._valueOf(id128), order.value,
    ))
    self._getUglySide()

  @overload(str)
  def __init__(self, string: str) -> None:
    """
    Notes what was given, for Qt's 'QUuid::QUuid(QAnyStringView string)',
    which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/quuid.html#QUuid

    Parameters
    ----------

    string : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  QUuid::QUuid(QAnyStringView string)
    self._noteCreation(QUuid, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN5QUuidC1E14QAnyStringView', string,
    ))

  @overload(THIS)
  def __init__(self, other: QUuid) -> None:
    """
    Calls Qt's 'QUuid::QUuid(const QUuid &other)' at once, as C++ does: Qt
    reads what it is handed as it is now.

    Qt's own words: https://doc.qt.io/qt-6/quuid.html#QUuid

    Parameters
    ----------

    other : QUuid
      Passed on as a value: Qt reads the C++ QUuid, which stays Python's own.
    """
    #  QUuid::QUuid(const QUuid &other)
    self._noteCreation(QUuid, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN5QUuidC1ERKS_', self._valueOf(other),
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

  @staticmethod
  @overload(int)
  @overload(int, QSysInfo.Endian)
  def fromUInt128(
      uuid: int,
      order: QSysInfo.Endian = QSysInfo.Endian.BigEndian,
  ) -> QUuid:
    """
    Calls Qt's 'QUuid QUuid::fromUInt128(quint128 uuid, QSysInfo::Endian
    order)': C++'s quint128, a whole number of 128 bits with no sign, is an
    'int' in Python, as 'fromUInt128(0x1234, QSysInfo.Endian.LittleEndian)'.
    Written by hand: the number goes to the ritual of Qt's function as its
    16 bytes, in the order this machine keeps a quint128 in, at an address
    a quint128 may stand at.

    Qt has quint128 only where the compiler has a whole number of 128
    bits, and this function with it: on Linux and macOS, not with Visual
    Studio on Windows. Where Qt has none, the ritual is not there and the
    call raises 'NotImplementedError'.

    Qt's own words: https://doc.qt.io/qt-6/quuid.html#fromUInt128

    Parameters
    ----------

    uuid : int
      The number, from 0 up to 2 ** 128 - 1. Qt reads it in the byte
      order 'order'.

    order : QSysInfo.Endian
      Passed on as its number. May be left out, as in Qt: it is then
      QSysInfo.Endian.BigEndian.

    Returns
    -------

    QUuid
      A new cute QUuid around the copy Qt gave back. Python owns it.

    Raises
    ------

    OverflowError
      'uuid' is below 0 or needs more than 128 bits: a quint128 cannot
      hold it. Nothing reaches C++ then.
    """
    #  Brought in here: ClassGenerator keeps a function written by hand,
    #  and not a line at the top of the file bringing this in.
    import ctypes
    import sys
    if uuid < 0 or uuid >> 128:
      infoSpec = """A quint128 holds a whole number from 0 up to 2 ** 128
      - 1, not %d."""
      raise OverflowError(' '.join((infoSpec % uuid).split()))
    #  32 bytes, of which the 16 from the first address a multiple of 16
    #  bytes hold the number: C++ may read a quint128 only where one may
    #  stand. They live until the ritual has run.
    room = (ctypes.c_ubyte * 32)()
    start = (ctypes.addressof(room) + 15) & ~15
    ctypes.memmove(start, uuid.to_bytes(16, sys.byteorder), 16)
    #  QUuid QUuid::fromUInt128(quint128 uuid, QSysInfo::Endian order)
    address = Rituals.callFrom(
        'QtCore', 'ritual_ZN5QUuid11fromUInt128EoN8QSysInfo6EndianE',
        start, order.value,
    )
    return QUuid._cuteOwning(address)

  @overload()
  @overload(QSysInfo.Endian)
  def toUInt128(
      self,
      order: QSysInfo.Endian = QSysInfo.Endian.BigEndian,
  ) -> int:
    """
    Calls Qt's 'quint128 QUuid::toUInt128(QSysInfo::Endian order) const':
    C++'s quint128, a whole number of 128 bits with no sign, is an 'int' in
    Python. Written by hand: the ritual of Qt's function gives a copy of the
    quint128, Python reads its 16 bytes, in the order this machine keeps a
    quint128 in, and the copy is removed again.

    With QSysInfo.Endian.BigEndian the 16 bytes of the number as this
    machine keeps them are those 'toRfc4122' gives, as Qt says; on a
    machine keeping the lowest byte first, as every one Qt builds for
    does, QSysInfo.Endian.LittleEndian gives the number the text of the
    QUuid writes in hexadecimal, as Python's 'uuid.UUID(text).int'.

    Qt has quint128 only where the compiler has a whole number of 128
    bits, and this function with it: on Linux and macOS, not with Visual
    Studio on Windows. Where Qt has none, the ritual is not there and the
    call raises 'NotImplementedError'.

    Qt's own words: https://doc.qt.io/qt-6/quuid.html#toUInt128

    Parameters
    ----------

    order : QSysInfo.Endian
      Passed on as its number. May be left out, as in Qt: it is then
      QSysInfo.Endian.BigEndian.

    Returns
    -------

    int
      The number, from 0 up to 2 ** 128 - 1.
    """
    #  Brought in here: ClassGenerator keeps a function written by hand,
    #  and not a line at the top of the file bringing this in.
    import ctypes
    import sys
    #  quint128 QUuid::toUInt128(QSysInfo::Endian order) const
    address = self.uglySide.call(
        'ritual_ZNK5QUuid9toUInt128EN8QSysInfo6EndianE', order.value,
    )
    try:
      held = ctypes.string_at(address, 16)
    finally:
      Rituals.callFrom('QtCore', 'ritual_drop_QUuid__quint128', address)
    return int.from_bytes(held, sys.byteorder)
