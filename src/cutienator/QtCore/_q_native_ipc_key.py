"""
QNativeIpcKey binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCore/qtipccommon.h, Qt 6.12.0. Changes made here are lost, save
#  'move_internal', written by hand on 2026-12-06 and kept by hand; see
#  bin/dev_tooling/by_hand.txt.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.keenum import Kee
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, CuteNum, MetaCute
from ..occult import Rituals

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QNativeIpcKey(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QNativeIpcKey: a plain Python object standing in
  front of one C++ QNativeIpcKey.

  C++ hands a QNativeIpcKey around as a copy, so every C++ QNativeIpcKey
  behind a cute one is Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QNativeIpcKey that has a ritual and that Python can
  call so far, 20 names in all: 'legacyDefaultTypeForOs', 'swap', 'isEmpty',
  'isValid', 'type', 'setType', 'nativeKey', 'setNativeKey', 'toString',
  'fromString', 'isSlowPath', 'copy_internal', 'move_internal',
  'assign_internal', 'destroy_internal', 'setType_internal',
  'setNativeKey_internal', 'compare_internal', '__eq__', '__ne__'. It can be
  made from Python, in 4 ways; see '__init__'. The data members of Qt's
  QNativeIpcKey that Python can read are attributes, 3 in all: 'd', 'key',
  'typeAndFlags'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QNativeIpcKey::QNativeIpcKey(QNativeIpcKey &&other)': takes a type
    Python has no way to hand over yet.
  - Qt's 'QNativeIpcKey::~QNativeIpcKey()': the destructor: Python removes
    its C++ QNativeIpcKey by it, and has no other use for it.
  - Qt's 'QNativeIpcKey &QNativeIpcKey::operator=(const QNativeIpcKey
    &other)': assignment: Python binds a name and has no operator for it.
  - Qt's 'QNativeIpcKey &QNativeIpcKey::operator=(QNativeIpcKey &&other)':
    assignment: Python binds a name and has no operator for it.

  What has no ritual
  ------------------

  3 of the 31 functions Qt declares: 3 not a gap.

  What to expect
  --------------

  - The C++ QNativeIpcKey is created at the first use, not by
    'QNativeIpcKey(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QNativeIpcKey back gives a copy the ritual made for
    Python, in a new cute QNativeIpcKey.
  - Qt's 'move_internal', taking the other key moved in, is written by
    hand: 'key.move_internal(other)' hands Qt a copy of 'other', and 'other'
    stays as it was.
  """

  #  The enums Qt writes inside QNativeIpcKey, each a class in here as in
  #  C++, and the names Qt has for the combinations of its flags enums.

  class Type(CuteNum, scoped=True):
    """
    The enum 'QNativeIpcKey::Type' of Qt, with the 3 names Qt gives in it.
    C++ keeps these names inside the enum, so the class that holds the enum
    does not have them.
    """

    SystemV = Kee[int](81)
    PosixRealtime = Kee[int](256)
    Windows = Kee[int](257)

  #  The classes Qt writes inside QNativeIpcKey, each a class in here as in
  #  C++.

  class TypeAndFlags(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QNativeIpcKey::TypeAndFlags: a plain Python object
    standing in front of one C++ QNativeIpcKey::TypeAndFlags.

    C++ hands a QNativeIpcKey::TypeAndFlags around as a copy, so every C++
    QNativeIpcKey::TypeAndFlags behind a cute one is Python's own: it is
    removed, by the ritual named in '__delete_ritual__', when the cute object
    goes.

    What exists
    -----------

    Every function of Qt's QNativeIpcKey::TypeAndFlags that has a ritual and
    that Python can call so far, 2 names in all: 'swap', '__eq__'. It can be
    made from Python, in 2 ways; see '__init__'. The data members of Qt's
    QNativeIpcKey::TypeAndFlags that Python can read are attributes, 2 in
    all: 'reserved1', 'reserved2'; see the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QNativeIpcKey::TypeAndFlags::~TypeAndFlags()': the destructor:
      Python removes its C++ QNativeIpcKey::TypeAndFlags by it, and has no
      other use for it.
    - Qt's 'reads the data member Type QNativeIpcKey::TypeAndFlags::type':
      gives the enum 'QNativeIpcKey::Type', whose class cannot be named here.

    What to expect
    --------------

    - The C++ QNativeIpcKey::TypeAndFlags is created at the first use, not by
      'QNativeIpcKey::TypeAndFlags(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QNativeIpcKey::TypeAndFlags back gives a copy the
      ritual made for Python, in a new cute QNativeIpcKey::TypeAndFlags.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QNativeIpcKey::TypeAndFlags'

    #  Qt's '~QNativeIpcKey::TypeAndFlags()'. Naming it makes this a value
    #  class: Python owns every C++ QNativeIpcKey::TypeAndFlags behind a cute
    #  one, and removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN13QNativeIpcKey12TypeAndFlagsD1Ev'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QNativeIpcKey::TypeAndFlags, each read and
    #  written by rituals of its own. A member that is a value of a class is
    #  read in place: what reading it gives stands for the member itself, so
    #  a change made through it changes this object, as in C++. One that
    #  cannot be changed has no function writing it, and writing it is
    #  refused.
    reserved1 = Field()
    reserved2 = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @reserved1.GET
    def _getReserved1(self) -> int:
      """
      Reads Qt's data member 'quint16
      QNativeIpcKey::TypeAndFlags::reserved1'.
      """
      #  reads the data member quint16 QNativeIpcKey::TypeAndFlags::reserved1
      return self.uglySide.call(
          'ritual_get_13QNativeIpcKey12TypeAndFlags9reserved1',
      )

    @reserved2.GET
    def _getReserved2(self) -> int:
      """
      Reads Qt's data member 'quint32
      QNativeIpcKey::TypeAndFlags::reserved2'.
      """
      #  reads the data member quint32 QNativeIpcKey::TypeAndFlags::reserved2
      return self.uglySide.call(
          'ritual_get_13QNativeIpcKey12TypeAndFlags9reserved2',
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @reserved1.SET
    def _setReserved1(self, value: int) -> None:
      """
      Writes Qt's data member 'quint16
      QNativeIpcKey::TypeAndFlags::reserved1'. Anything but what the member
      holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('reserved1', value, int)
      #  writes the data member quint16
      #      QNativeIpcKey::TypeAndFlags::reserved1
      self.uglySide.call(
          'ritual_set_13QNativeIpcKey12TypeAndFlags9reserved1', value,
      )

    @reserved2.SET
    def _setReserved2(self, value: int) -> None:
      """
      Writes Qt's data member 'quint32
      QNativeIpcKey::TypeAndFlags::reserved2'. Anything but what the member
      holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('reserved2', value, int)
      #  writes the data member quint32
      #      QNativeIpcKey::TypeAndFlags::reserved2
      self.uglySide.call(
          'ritual_set_13QNativeIpcKey12TypeAndFlags9reserved2', value,
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> TypeAndFlags:
      """
      Gives a new QNativeIpcKey::TypeAndFlags made by Qt's copy constructor:
      a C++ QNativeIpcKey::TypeAndFlags of its own, which Python owns,
      holding what this one holds.
      """
      return QNativeIpcKey.TypeAndFlags(self)

    def __deepcopy__(self, memo: dict) -> TypeAndFlags:
      """As '__copy__': C++ copies a QNativeIpcKey::TypeAndFlags whole."""
      return QNativeIpcKey.TypeAndFlags(self)

    @overload(THIS)
    def __eq__(self, rhs: QNativeIpcKey.TypeAndFlags) -> bool:
      """
      Calls Qt's 'bool operator==(const TypeAndFlags &lhs, const TypeAndFlags
      &rhs)'.

      Qt's own words:
      https://doc.qt.io/qt-6/qnativeipckey-typeandflags.html#operator==

      Parameters
      ----------

      rhs : QNativeIpcKey.TypeAndFlags
        Passed on as a value: Qt reads the C++ QNativeIpcKey::TypeAndFlags,
        which stays Python's own.
      """
      #  bool operator==(const TypeAndFlags &lhs, const TypeAndFlags &rhs)
      return Rituals.callFrom(
          'QtCore', 'ritual_ZeqRKN13QNativeIpcKey12TypeAndFlagsES2_',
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

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QNativeIpcKey::TypeAndFlags::TypeAndFlags()', which is called at the
      first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qnativeipckey-typeandflags.html#TypeAndFlags
      """
      #  QNativeIpcKey::TypeAndFlags::TypeAndFlags()
      self._noteCreation(
          QNativeIpcKey.TypeAndFlags, lambda: Rituals.callFrom(
              'QtCore', 'ritual_ZN13QNativeIpcKey12TypeAndFlagsC1Ev',
          ))

    @overload(THIS)
    def __init__(self, other: QNativeIpcKey.TypeAndFlags) -> None:
      """
      Notes what was given, for Qt's
      'QNativeIpcKey::TypeAndFlags::TypeAndFlags(const
      QNativeIpcKey::TypeAndFlags &other)', which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qnativeipckey-typeandflags.html#TypeAndFlags

      Parameters
      ----------

      other : QNativeIpcKey.TypeAndFlags
        Passed on as a value: Qt reads the C++ QNativeIpcKey::TypeAndFlags,
        which stays Python's own.
      """
      #  QNativeIpcKey::TypeAndFlags::TypeAndFlags(const
      #      QNativeIpcKey::TypeAndFlags &other)
      self._noteCreation(
          QNativeIpcKey.TypeAndFlags, lambda: Rituals.callFrom(
              'QtCore', 'ritual_ZN13QNativeIpcKey12TypeAndFlagsC1ERKS0_',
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

    @overload(THIS)
    def swap(self, other: QNativeIpcKey.TypeAndFlags) -> None:
      """
      Calls Qt's 'void QNativeIpcKey::TypeAndFlags::swap(TypeAndFlags
      &other)'.

      Qt's own words:
      https://doc.qt.io/qt-6/qnativeipckey-typeandflags.html#swap

      Parameters
      ----------

      other : QNativeIpcKey.TypeAndFlags
        Passed on as the address of its C++ object, which Qt reads and may
        change: the change is seen in the object.
      """
      #  void QNativeIpcKey::TypeAndFlags::swap(TypeAndFlags &other)
      self.uglySide.call(
          'ritual_ZN13QNativeIpcKey12TypeAndFlags4swapERS0_',
          self._addressOf(other),
      )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  def legacyDefaultTypeForOs() -> Type:
    """
    Calls Qt's 'Type QNativeIpcKey::legacyDefaultTypeForOs()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qnativeipckey.html#legacyDefaultTypeForOs

    Returns
    -------

    Type
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that 'Type(number)' gives.
    """
    #  Type QNativeIpcKey::legacyDefaultTypeForOs()
    return QNativeIpcKey.Type(Rituals.callFrom(
        'QtCore', 'ritual_ZN13QNativeIpcKey22legacyDefaultTypeForOsEv',
    ))

  @staticmethod
  @overload(str)
  def fromString(string: str) -> QNativeIpcKey:
    """
    Calls Qt's 'QNativeIpcKey QNativeIpcKey::fromString(const QString
    &string)'.

    Qt's own words: https://doc.qt.io/qt-6/qnativeipckey.html#fromString

    Parameters
    ----------

    string : str
      Passed on as it is: a QString is made of it for the call.

    Returns
    -------

    QNativeIpcKey
      A new cute QNativeIpcKey around the copy Qt gave back. Python owns it.
    """
    #  QNativeIpcKey QNativeIpcKey::fromString(const QString &string)
    address = Rituals.callFrom(
        'QtCore', 'ritual_ZN13QNativeIpcKey10fromStringERK7QString', string,
    )
    return QNativeIpcKey._cuteOwning(address)

  @staticmethod
  @overload(THIS, THIS)
  def compare_internal(lhs: QNativeIpcKey, rhs: QNativeIpcKey) -> int:
    """
    Calls Qt's 'int QNativeIpcKey::compare_internal(const QNativeIpcKey &lhs,
    const QNativeIpcKey &rhs)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qnativeipckey.html#compare_internal

    Parameters
    ----------

    lhs : QNativeIpcKey
      Passed on as a value: Qt reads the C++ QNativeIpcKey, which stays
      Python's own.

    rhs : QNativeIpcKey
      Passed on as a value: Qt reads the C++ QNativeIpcKey, which stays
      Python's own.
    """
    #  int QNativeIpcKey::compare_internal(const QNativeIpcKey &lhs, const
    #      QNativeIpcKey &rhs)
    return Rituals.callFrom(
        'QtCore', 'ritual_ZN13QNativeIpcKey16compare_internalERKS_S1_',
        CuteMixin._valueOf(lhs), CuteMixin._valueOf(rhs),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QNativeIpcKey'

  #  What C++ makes a QNativeIpcKey of, unasked, where a QNativeIpcKey is
  #  taken: the one argument of each constructor Qt does not declare
  #  'explicit'. A call given one of these where a QNativeIpcKey is taken
  #  makes one of it; see 'CuteSpace'.
  __implicit_from__ = ('str',)

  #  Qt's '~QNativeIpcKey()'. Naming it makes this a value class: Python owns
  #  every C++ QNativeIpcKey behind a cute one, and removes it by this
  #  ritual.
  __delete_ritual__ = 'ritual_ZN13QNativeIpcKeyD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QNativeIpcKey, each read and written by rituals
  #  of its own. A member that is a value of a class is read in place: what
  #  reading it gives stands for the member itself, so a change made through
  #  it changes this object, as in C++. One that cannot be changed has no
  #  function writing it, and writing it is refused.
  d = Field()
  key = Field()
  typeAndFlags = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @d.GET
  def _getD(self) -> Optional[QNativeIpcKeyPrivate]:
    """
    Reads Qt's data member 'QNativeIpcKeyPrivate * QNativeIpcKey::d'.
    """
    #  reads the data member QNativeIpcKeyPrivate * QNativeIpcKey::d
    address = self.uglySide.call('ritual_get_13QNativeIpcKey1d')
    from . import QNativeIpcKeyPrivate
    return QNativeIpcKeyPrivate._cuteAt(address)

  @key.GET
  def _getKey(self) -> str:
    """
    Reads Qt's data member 'QString QNativeIpcKey::key'.
    """
    #  reads the data member QString QNativeIpcKey::key
    return self.uglySide.call('ritual_get_13QNativeIpcKey3key')

  @typeAndFlags.GET
  def _getTypeAndFlags(self) -> TypeAndFlags:
    """
    Reads Qt's data member 'QNativeIpcKey::TypeAndFlags
    QNativeIpcKey::typeAndFlags' in place: what it gives stands for the
    member itself, and a change made through it changes this QNativeIpcKey.
    It keeps this object alive while it is held.
    """
    #  reads the data member TypeAndFlags QNativeIpcKey::typeAndFlags
    address = self.uglySide.call('ritual_get_13QNativeIpcKey12typeAndFlags')
    return QNativeIpcKey.TypeAndFlags._cuteInside(address, self)

  def isEmpty(self) -> bool:
    """
    Calls Qt's 'bool QNativeIpcKey::isEmpty() const'.

    Qt's own words: https://doc.qt.io/qt-6/qnativeipckey.html#isEmpty
    """
    #  bool QNativeIpcKey::isEmpty() const
    return self.uglySide.call('ritual_ZNK13QNativeIpcKey7isEmptyEv')

  def isValid(self) -> bool:
    """
    Calls Qt's 'bool QNativeIpcKey::isValid() const'.

    Qt's own words: https://doc.qt.io/qt-6/qnativeipckey.html#isValid
    """
    #  bool QNativeIpcKey::isValid() const
    return self.uglySide.call('ritual_ZNK13QNativeIpcKey7isValidEv')

  def type(self) -> Type:
    """
    Calls Qt's 'Type QNativeIpcKey::type() const'.

    Qt's own words: https://doc.qt.io/qt-6/qnativeipckey.html#type

    Returns
    -------

    Type
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that 'Type(number)' gives.
    """
    #  Type QNativeIpcKey::type() const
    return QNativeIpcKey.Type(self.uglySide.call(
        'ritual_ZNK13QNativeIpcKey4typeEv',
    ))

  def nativeKey(self) -> str:
    """
    Calls Qt's 'QString QNativeIpcKey::nativeKey() const'.

    Qt's own words: https://doc.qt.io/qt-6/qnativeipckey.html#nativeKey

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QNativeIpcKey::nativeKey() const
    return self.uglySide.call('ritual_ZNK13QNativeIpcKey9nativeKeyEv')

  def toString(self) -> str:
    """
    Calls Qt's 'QString QNativeIpcKey::toString() const'.

    Qt's own words: https://doc.qt.io/qt-6/qnativeipckey.html#toString

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QNativeIpcKey::toString() const
    return self.uglySide.call('ritual_ZNK13QNativeIpcKey8toStringEv')

  def isSlowPath(self) -> bool:
    """
    Calls Qt's 'bool QNativeIpcKey::isSlowPath() const'.

    Qt's own words: https://doc.qt.io/qt-6/qnativeipckey.html#isSlowPath
    """
    #  bool QNativeIpcKey::isSlowPath() const
    return self.uglySide.call('ritual_ZNK13QNativeIpcKey10isSlowPathEv')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @d.SET
  def _setD(self, value: QNativeIpcKeyPrivate) -> None:
    """
    Writes Qt's data member 'QNativeIpcKeyPrivate * QNativeIpcKey::d'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from . import QNativeIpcKeyPrivate
    if not isinstance(value, (QNativeIpcKeyPrivate, NoneType)):
      raise TypeException('d', value, QNativeIpcKeyPrivate, NoneType)
    #  writes the data member QNativeIpcKeyPrivate * QNativeIpcKey::d
    self.uglySide.call(
        'ritual_set_13QNativeIpcKey1d', self._addressOf(value),
    )

  @key.SET
  def _setKey(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QNativeIpcKey::key'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('key', value, str)
    #  writes the data member QString QNativeIpcKey::key
    self.uglySide.call('ritual_set_13QNativeIpcKey3key', value)

  @typeAndFlags.SET
  def _setTypeAndFlags(self, value: TypeAndFlags) -> None:
    """
    Writes Qt's data member 'QNativeIpcKey::TypeAndFlags
    QNativeIpcKey::typeAndFlags'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, QNativeIpcKey.TypeAndFlags):
      raise TypeException('typeAndFlags', value, QNativeIpcKey.TypeAndFlags)
    #  writes the data member TypeAndFlags QNativeIpcKey::typeAndFlags
    self.uglySide.call(
        'ritual_set_13QNativeIpcKey12typeAndFlags', self._valueOf(value),
    )

  @overload(Type)
  def setType(self, type: Type) -> None:
    """
    Calls Qt's 'void QNativeIpcKey::setType(Type type)'.

    Qt's own words: https://doc.qt.io/qt-6/qnativeipckey.html#setType

    Parameters
    ----------

    type : Type
      Passed on as its number.
    """
    #  void QNativeIpcKey::setType(Type type)
    self.uglySide.call(
        'ritual_ZN13QNativeIpcKey7setTypeENS_4TypeE', type.value,
    )

  @overload(str)
  def setNativeKey(self, newKey: str) -> None:
    """
    Calls Qt's 'void QNativeIpcKey::setNativeKey(const QString &newKey)'.

    Qt's own words: https://doc.qt.io/qt-6/qnativeipckey.html#setNativeKey

    Parameters
    ----------

    newKey : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void QNativeIpcKey::setNativeKey(const QString &newKey)
    self.uglySide.call(
        'ritual_ZN13QNativeIpcKey12setNativeKeyERK7QString', newKey,
    )

  @overload(Type)
  def setType_internal(self, type: Type) -> None:
    """
    Calls Qt's 'void QNativeIpcKey::setType_internal(Type a0)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qnativeipckey.html#setType_internal

    Parameters
    ----------

    type : Type
      Passed on as its number.
    """
    #  void QNativeIpcKey::setType_internal(Type a0)
    self.uglySide.call(
        'ritual_ZN13QNativeIpcKey16setType_internalENS_4TypeE', type.value,
    )

  @overload(str)
  def setNativeKey_internal(self, a0: str) -> None:
    """
    Calls Qt's 'void QNativeIpcKey::setNativeKey_internal(const QString
    &a0)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qnativeipckey.html#setNativeKey_internal

    Parameters
    ----------

    a0 : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void QNativeIpcKey::setNativeKey_internal(const QString &a0)
    self.uglySide.call(
        'ritual_ZN13QNativeIpcKey21setNativeKey_internalERK7QString', a0,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QNativeIpcKey:
    """
    Gives a new QNativeIpcKey made by Qt's copy constructor: a C++
    QNativeIpcKey of its own, which Python owns, holding what this one holds.
    """
    return QNativeIpcKey(self)

  def __deepcopy__(self, memo: dict) -> QNativeIpcKey:
    """As '__copy__': C++ copies a QNativeIpcKey whole."""
    return QNativeIpcKey(self)

  @overload(THIS)
  def __eq__(self, rhs: QNativeIpcKey) -> bool:
    """
    Calls Qt's 'bool operator==(const QNativeIpcKey &lhs, const QNativeIpcKey
    &rhs)'.

    Qt's own words: https://doc.qt.io/qt-6/qnativeipckey.html#operator==

    Parameters
    ----------

    rhs : QNativeIpcKey
      Passed on as a value: Qt reads the C++ QNativeIpcKey, which stays
      Python's own.
    """
    #  bool operator==(const QNativeIpcKey &lhs, const QNativeIpcKey &rhs)
    return Rituals.callFrom(
        'QtCore', 'ritual_ZeqRK13QNativeIpcKeyS1_',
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
  def __ne__(self, rhs: QNativeIpcKey) -> bool:
    """
    Calls Qt's 'bool operator!=(const QNativeIpcKey &lhs, const QNativeIpcKey
    &rhs)'.

    Qt's own words: https://doc.qt.io/qt-6/qnativeipckey.html#operator!=

    Parameters
    ----------

    rhs : QNativeIpcKey
      Passed on as a value: Qt reads the C++ QNativeIpcKey, which stays
      Python's own.
    """
    #  bool operator!=(const QNativeIpcKey &lhs, const QNativeIpcKey &rhs)
    return Rituals.callFrom(
        'QtCore', 'ritual_ZneRK13QNativeIpcKeyS1_',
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

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'QNativeIpcKey::QNativeIpcKey()', which is
    called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qnativeipckey.html#QNativeIpcKey
    """
    #  QNativeIpcKey::QNativeIpcKey()
    self._noteCreation(QNativeIpcKey, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN13QNativeIpcKeyC1Ev',
    ))

  @overload(Type)
  def __init__(self, type: Type) -> None:
    """
    Notes what was given, for Qt's 'QNativeIpcKey::QNativeIpcKey(Type type)',
    which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qnativeipckey.html#QNativeIpcKey

    Parameters
    ----------

    type : Type
      Passed on as its number.
    """
    #  QNativeIpcKey::QNativeIpcKey(Type type)
    self._noteCreation(QNativeIpcKey, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN13QNativeIpcKeyC1ENS_4TypeE', type.value,
    ))

  @overload(str)
  @overload(str, Type)
  def __init__(self, k: str, type: Type = Type(256)) -> None:
    """
    Notes what was given, for Qt's 'QNativeIpcKey::QNativeIpcKey(const
    QString &k, Type type)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qnativeipckey.html#QNativeIpcKey

    Parameters
    ----------

    k : str
      Passed on as it is: a QString is made of it for the call.

    type : Type
      Passed on as its number. May be left out, as in Qt: it is then
      Type(256).
    """
    #  QNativeIpcKey::QNativeIpcKey(const QString &k, Type type)
    self._noteCreation(QNativeIpcKey, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN13QNativeIpcKeyC1ERK7QStringNS_4TypeE',
        k, type.value,
    ))

  @overload(THIS)
  def __init__(self, other: QNativeIpcKey) -> None:
    """
    Notes what was given, for Qt's 'QNativeIpcKey::QNativeIpcKey(const
    QNativeIpcKey &other)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qnativeipckey.html#QNativeIpcKey

    Parameters
    ----------

    other : QNativeIpcKey
      Passed on as a value: Qt reads the C++ QNativeIpcKey, which stays
      Python's own.
    """
    #  QNativeIpcKey::QNativeIpcKey(const QNativeIpcKey &other)
    self._noteCreation(QNativeIpcKey, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN13QNativeIpcKeyC1ERKS_', self._valueOf(other),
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

  @overload(THIS)
  def swap(self, other: QNativeIpcKey) -> None:
    """
    Calls Qt's 'void QNativeIpcKey::swap(QNativeIpcKey &other)'.

    Qt's own words: https://doc.qt.io/qt-6/qnativeipckey.html#swap

    Parameters
    ----------

    other : QNativeIpcKey
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.
    """
    #  void QNativeIpcKey::swap(QNativeIpcKey &other)
    self.uglySide.call(
        'ritual_ZN13QNativeIpcKey4swapERS_', self._addressOf(other),
    )

  @overload(THIS)
  def copy_internal(self, other: QNativeIpcKey) -> None:
    """
    Calls Qt's 'void QNativeIpcKey::copy_internal(const QNativeIpcKey
    &other)'.

    Qt's own words: https://doc.qt.io/qt-6/qnativeipckey.html#copy_internal

    Parameters
    ----------

    other : QNativeIpcKey
      Passed on as a value: Qt reads the C++ QNativeIpcKey, which stays
      Python's own.
    """
    #  void QNativeIpcKey::copy_internal(const QNativeIpcKey &other)
    self.uglySide.call(
        'ritual_ZN13QNativeIpcKey13copy_internalERKS_', self._valueOf(other),
    )

  @overload(THIS)
  def assign_internal(self, other: QNativeIpcKey) -> Optional[QNativeIpcKey]:
    """
    Calls Qt's 'QNativeIpcKey &QNativeIpcKey::assign_internal(const
    QNativeIpcKey &other)'.

    Qt's own words: https://doc.qt.io/qt-6/qnativeipckey.html#assign_internal

    Parameters
    ----------

    other : QNativeIpcKey
      Passed on as a value: Qt reads the C++ QNativeIpcKey, which stays
      Python's own.

    Returns
    -------

    Optional[QNativeIpcKey]
      The cute object standing for Qt's own object, which Qt keeps owning.
      None when Qt gave back no object.
    """
    #  QNativeIpcKey &QNativeIpcKey::assign_internal(const QNativeIpcKey
    #      &other)
    address = self.uglySide.call(
        'ritual_ZN13QNativeIpcKey15assign_internalERKS_',
        self._valueOf(other),
    )
    return QNativeIpcKey._cuteAt(address)

  def destroy_internal(self) -> None:
    """
    Calls Qt's 'void QNativeIpcKey::destroy_internal()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qnativeipckey.html#destroy_internal
    """
    #  void QNativeIpcKey::destroy_internal()
    self.uglySide.call('ritual_ZN13QNativeIpcKey16destroy_internalEv')

  @overload(THIS)
  def move_internal(self, other: QNativeIpcKey) -> None:
    """
    Calls Qt's 'void QNativeIpcKey::move_internal(QNativeIpcKey &&other)'.
    Written by hand: where C++ moves 'other' in and leaves it empty, Python
    hands Qt a new copy of it, made by Qt's copy constructor
    ('QNativeIpcKey(other)'), and 'other' stays as it was. The copy is
    Python's own, and is removed by Qt's destructor once the call is done.

    Qt's move constructor calls this, for a key holding private data, after
    its inline lines have moved what there is to move; Qt's own does
    nothing more, so the call changes neither key.

    Qt's own words: https://doc.qt.io/qt-6/qnativeipckey.html#move_internal

    Parameters
    ----------

    other : QNativeIpcKey
      Copied, and the copy handed to Qt as the key moved in; the C++
      QNativeIpcKey of 'other' stays Python's own, as it was. Text is made
      a key first, as C++ makes one of a QString unasked.
    """
    #  void QNativeIpcKey::move_internal(QNativeIpcKey &&other)
    moved = QNativeIpcKey(other)
    self.uglySide.call(
        'ritual_ZN13QNativeIpcKey13move_internalEOS_', self._valueOf(moved),
    )
