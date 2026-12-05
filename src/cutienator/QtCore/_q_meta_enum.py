"""
QMetaEnum binding of the Qt C++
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

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional, Tuple

  from . import QByteArray, QMetaObject, QMetaType
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QMetaObject = WAIT['QMetaObject']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QMetaEnum(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QMetaEnum: a plain Python object standing in front of
  one C++ QMetaEnum.

  C++ hands a QMetaEnum around as a copy, so every C++ QMetaEnum behind a
  cute one is Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QMetaEnum that has a ritual and that Python can call
  so far, 19 names in all: 'name', 'enumName', 'metaType', 'isFlag',
  'isScoped', 'is64Bit', 'keyCount', 'key', 'value', 'value64', 'scope',
  'keyToValue', 'keysToValue', 'keyToValue64', 'keysToValue64', 'valueToKey',
  'valueToKeys', 'enclosingMetaObject', 'isValid'. It can be made from
  Python, in 3 ways; see '__init__'. The data members of Qt's QMetaEnum that
  Python can read are attributes, 2 in all: 'mobj', 'data'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QMetaEnum::~QMetaEnum()': the destructor: Python removes its C++
    QMetaEnum by it, and has no other use for it.

  What has no ritual
  ------------------

  2 of the 25 functions Qt declares: 2 a template.

  What to expect
  --------------

  - The C++ QMetaEnum is created at the first use, not by 'QMetaEnum(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QMetaEnum back gives a copy the ritual made for
    Python, in a new cute QMetaEnum.
  - Each name of Qt's QMetaEnum that has no cute function yet, 'fromType',
    'value_helper', holds a function that raises 'NotImplementedError', and
    its docstring says why.
  """

  #  The classes Qt writes inside QMetaEnum, each a class in here as in C++.

  class Data(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QMetaEnum::Data: a plain Python object standing in
    front of one C++ QMetaEnum::Data.

    C++ hands a QMetaEnum::Data around as a copy, so every C++
    QMetaEnum::Data behind a cute one is Python's own: it is removed, by the
    ritual named in '__delete_ritual__', when the cute object goes.

    What exists
    -----------

    Every function of Qt's QMetaEnum::Data that has a ritual and that Python
    can call so far, 6 names in all: 'name', 'alias', 'flags', 'keyCount',
    'data', 'index'. It can be made from Python, in 2 ways; see '__init__'.
    The data members of Qt's QMetaEnum::Data that Python can read are
    attributes, 1 in all: 'd'; see the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QMetaEnum::Data::~Data()': the destructor: Python removes its C++
      QMetaEnum::Data by it, and has no other use for it.
    - Qt's 'writes the data member const uint * QMetaEnum::Data::d': a data
      member of a type Python has no way to hand over yet.

    What to expect
    --------------

    - The C++ QMetaEnum::Data is created at the first use, not by
      'QMetaEnum::Data(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QMetaEnum::Data back gives a copy the ritual made
      for Python, in a new cute QMetaEnum::Data.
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
    __qt_class__ = 'QMetaEnum::Data'

    #  Qt's '~QMetaEnum::Data()'. Naming it makes this a value class: Python
    #  owns every C++ QMetaEnum::Data behind a cute one, and removes it by
    #  this ritual.
    __delete_ritual__ = 'ritual_ZN9QMetaEnum4DataD1Ev'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QMetaEnum::Data, each read and written by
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
      Reads Qt's data member 'const uint * QMetaEnum::Data::d'.
      """
      #  reads the data member const uint * QMetaEnum::Data::d
      return self.uglySide.call('ritual_get_9QMetaEnum4Data1d')

    def name(self) -> int:
      """
      Calls Qt's 'quint32 QMetaEnum::Data::name() const'.

      Qt's own words: https://doc.qt.io/qt-6/qmetaenum-data.html#name
      """
      #  quint32 QMetaEnum::Data::name() const
      return self.uglySide.call('ritual_ZNK9QMetaEnum4Data4nameEv')

    def alias(self) -> int:
      """
      Calls Qt's 'quint32 QMetaEnum::Data::alias() const'.

      Qt's own words: https://doc.qt.io/qt-6/qmetaenum-data.html#alias
      """
      #  quint32 QMetaEnum::Data::alias() const
      return self.uglySide.call('ritual_ZNK9QMetaEnum4Data5aliasEv')

    def flags(self) -> int:
      """
      Calls Qt's 'quint32 QMetaEnum::Data::flags() const'.

      Qt's own words: https://doc.qt.io/qt-6/qmetaenum-data.html#flags
      """
      #  quint32 QMetaEnum::Data::flags() const
      return self.uglySide.call('ritual_ZNK9QMetaEnum4Data5flagsEv')

    def keyCount(self) -> int:
      """
      Calls Qt's 'qint32 QMetaEnum::Data::keyCount() const'.

      Qt's own words: https://doc.qt.io/qt-6/qmetaenum-data.html#keyCount
      """
      #  qint32 QMetaEnum::Data::keyCount() const
      return self.uglySide.call('ritual_ZNK9QMetaEnum4Data8keyCountEv')

    def data(self) -> int:
      """
      Calls Qt's 'quint32 QMetaEnum::Data::data() const'.

      Qt's own words: https://doc.qt.io/qt-6/qmetaenum-data.html#data
      """
      #  quint32 QMetaEnum::Data::data() const
      return self.uglySide.call('ritual_ZNK9QMetaEnum4Data4dataEv')

    @overload(QMetaObject)
    @overload(NoneType)
    def index(self, mobj: Optional[QMetaObject]) -> int:
      """
      Calls Qt's 'int QMetaEnum::Data::index(const QMetaObject *mobj) const'.

      Qt's own words: https://doc.qt.io/qt-6/qmetaenum-data.html#index

      Parameters
      ----------

      mobj : Optional[QMetaObject]
        Passed on as the address of its C++ object. None is passed on as no
        object.
      """
      #  int QMetaEnum::Data::index(const QMetaObject *mobj) const
      return self.uglySide.call(
          'ritual_ZNK9QMetaEnum4Data5indexEPK11QMetaObject',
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
      Gives a new QMetaEnum::Data made by Qt's copy constructor: a C++
      QMetaEnum::Data of its own, which Python owns, holding what this one
      holds.
      """
      return QMetaEnum.Data(self)

    def __deepcopy__(self, memo: dict) -> Data:
      """As '__copy__': C++ copies a QMetaEnum::Data whole."""
      return QMetaEnum.Data(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's 'QMetaEnum::Data::Data()', which is
      called at the first use.

      Qt's own words: https://doc.qt.io/qt-6/qmetaenum-data.html#Data
      """
      #  QMetaEnum::Data::Data()
      self._noteCreation(QMetaEnum.Data, lambda: Rituals.callFrom(
          'QtCore', 'ritual_ZN9QMetaEnum4DataC1Ev',
      ))

    @overload(THIS)
    def __init__(self, other: QMetaEnum.Data) -> None:
      """
      Notes what was given, for Qt's 'QMetaEnum::Data::Data(const
      QMetaEnum::Data &other)', which is called at the first use.

      Qt's own words: https://doc.qt.io/qt-6/qmetaenum-data.html#Data

      Parameters
      ----------

      other : QMetaEnum.Data
        Passed on as a value: Qt reads the C++ QMetaEnum::Data, which stays
        Python's own.
      """
      #  QMetaEnum::Data::Data(const QMetaEnum::Data &other)
      self._noteCreation(QMetaEnum.Data, lambda: Rituals.callFrom(
          'QtCore', 'ritual_ZN9QMetaEnum4DataC1ERKS0_', self._valueOf(other),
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

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QMetaEnum'

  #  Qt's '~QMetaEnum()'. Naming it makes this a value class: Python owns
  #  every C++ QMetaEnum behind a cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN9QMetaEnumD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QMetaEnum, each read and written by rituals of
  #  its own. A member that is a value of a class is read in place: what
  #  reading it gives stands for the member itself, so a change made through
  #  it changes this object, as in C++. One that cannot be changed has no
  #  function writing it, and writing it is refused.
  mobj = Field()
  data = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @mobj.GET
  def _getMobj(self) -> Optional[QMetaObject]:
    """
    Reads Qt's data member 'const QMetaObject * QMetaEnum::mobj'.
    """
    #  reads the data member const QMetaObject * QMetaEnum::mobj
    address = self.uglySide.call('ritual_get_9QMetaEnum4mobj')
    from . import QMetaObject
    return QMetaObject._cuteAt(address)

  @data.GET
  def _getData(self) -> Data:
    """
    Reads Qt's data member 'QMetaEnum::Data QMetaEnum::data' in place: what
    it gives stands for the member itself, and a change made through it
    changes this QMetaEnum. It keeps this object alive while it is held.
    """
    #  reads the data member Data QMetaEnum::data
    address = self.uglySide.call('ritual_get_9QMetaEnum4data')
    return QMetaEnum.Data._cuteInside(address, self)

  def name(self) -> Optional[str]:
    """
    Calls Qt's 'const char *QMetaEnum::name() const'.

    Qt's own words: https://doc.qt.io/qt-6/qmetaenum.html#name

    Returns
    -------

    Optional[str]
      The text Qt gave back. None when Qt gave back no text.
    """
    #  const char *QMetaEnum::name() const
    chars = self.uglySide.call('ritual_ZNK9QMetaEnum4nameEv')
    return None if not chars else ctypes.string_at(chars).decode()

  def enumName(self) -> Optional[str]:
    """
    Calls Qt's 'const char *QMetaEnum::enumName() const'.

    Qt's own words: https://doc.qt.io/qt-6/qmetaenum.html#enumName

    Returns
    -------

    Optional[str]
      The text Qt gave back. None when Qt gave back no text.
    """
    #  const char *QMetaEnum::enumName() const
    chars = self.uglySide.call('ritual_ZNK9QMetaEnum8enumNameEv')
    return None if not chars else ctypes.string_at(chars).decode()

  def metaType(self) -> QMetaType:
    """
    Calls Qt's 'QMetaType QMetaEnum::metaType() const'.

    Qt's own words: https://doc.qt.io/qt-6/qmetaenum.html#metaType

    Returns
    -------

    QMetaType
      A new cute QMetaType around the copy Qt gave back. Python owns it.
    """
    #  QMetaType QMetaEnum::metaType() const
    address = self.uglySide.call('ritual_ZNK9QMetaEnum8metaTypeEv')
    from . import QMetaType
    return QMetaType._cuteOwning(address)

  def isFlag(self) -> bool:
    """
    Calls Qt's 'bool QMetaEnum::isFlag() const'.

    Qt's own words: https://doc.qt.io/qt-6/qmetaenum.html#isFlag
    """
    #  bool QMetaEnum::isFlag() const
    return self.uglySide.call('ritual_ZNK9QMetaEnum6isFlagEv')

  def isScoped(self) -> bool:
    """
    Calls Qt's 'bool QMetaEnum::isScoped() const'.

    Qt's own words: https://doc.qt.io/qt-6/qmetaenum.html#isScoped
    """
    #  bool QMetaEnum::isScoped() const
    return self.uglySide.call('ritual_ZNK9QMetaEnum8isScopedEv')

  def is64Bit(self) -> bool:
    """
    Calls Qt's 'bool QMetaEnum::is64Bit() const'.

    Qt's own words: https://doc.qt.io/qt-6/qmetaenum.html#is64Bit
    """
    #  bool QMetaEnum::is64Bit() const
    return self.uglySide.call('ritual_ZNK9QMetaEnum7is64BitEv')

  def keyCount(self) -> int:
    """
    Calls Qt's 'int QMetaEnum::keyCount() const'.

    Qt's own words: https://doc.qt.io/qt-6/qmetaenum.html#keyCount
    """
    #  int QMetaEnum::keyCount() const
    return self.uglySide.call('ritual_ZNK9QMetaEnum8keyCountEv')

  @overload(int)
  def key(self, index: int) -> Optional[str]:
    """
    Calls Qt's 'const char *QMetaEnum::key(int index) const'.

    Qt's own words: https://doc.qt.io/qt-6/qmetaenum.html#key

    Parameters
    ----------

    index : int
      Passed on as it is.

    Returns
    -------

    Optional[str]
      The text Qt gave back. None when Qt gave back no text.
    """
    #  const char *QMetaEnum::key(int index) const
    chars = self.uglySide.call('ritual_ZNK9QMetaEnum3keyEi', index)
    return None if not chars else ctypes.string_at(chars).decode()

  @overload(int)
  def value(self, index: int) -> int:
    """
    Calls Qt's 'int QMetaEnum::value(int index) const'.

    Qt's own words: https://doc.qt.io/qt-6/qmetaenum.html#value

    Parameters
    ----------

    index : int
      Passed on as it is.
    """
    #  int QMetaEnum::value(int index) const
    return self.uglySide.call('ritual_ZNK9QMetaEnum5valueEi', index)

  @overload(int)
  def value64(self, index: int) -> Optional[int]:
    """
    Calls Qt's 'std::optional<quint64> QMetaEnum::value64(int index) const'.

    Qt's own words: https://doc.qt.io/qt-6/qmetaenum.html#value64

    Parameters
    ----------

    index : int
      Passed on as it is.

    Returns
    -------

    Optional[int]
      What Qt gave back. None where Qt gave back none.
    """
    #  std::optional<quint64> QMetaEnum::value64(int index) const
    address = self.uglySide.call('ritual_ZNK9QMetaEnum7value64Ei', index)
    if address is None:
      return None
    found = ctypes.c_ulonglong.from_address(address).value
    return found

  def scope(self) -> Optional[str]:
    """
    Calls Qt's 'const char *QMetaEnum::scope() const'.

    Qt's own words: https://doc.qt.io/qt-6/qmetaenum.html#scope

    Returns
    -------

    Optional[str]
      The text Qt gave back. None when Qt gave back no text.
    """
    #  const char *QMetaEnum::scope() const
    chars = self.uglySide.call('ritual_ZNK9QMetaEnum5scopeEv')
    return None if not chars else ctypes.string_at(chars).decode()

  @overload(str)
  @overload(NoneType)
  def keyToValue(self, key: Optional[str]) -> Tuple[int, bool]:
    """
    Calls Qt's 'int QMetaEnum::keyToValue(const char *key, bool *ok) const'.

    Qt's own words: https://doc.qt.io/qt-6/qmetaenum.html#keyToValue

    Parameters
    ----------

    key : Optional[str]
      Passed on as the bytes of the text. None is passed on as no text.

    Returns
    -------

    Tuple[int, bool]
      What Qt gave back. Then what Qt left in 'ok'.
    """
    #  int QMetaEnum::keyToValue(const char *key, bool *ok) const
    ok = ctypes.c_bool()
    given = self.uglySide.call(
        'ritual_ZNK9QMetaEnum10keyToValueEPKcPb',
        self._bytesOf(key), ctypes.addressof(ok),
    )
    return given, ok.value

  @overload(str)
  @overload(NoneType)
  def keysToValue(self, keys: Optional[str]) -> Tuple[int, bool]:
    """
    Calls Qt's 'int QMetaEnum::keysToValue(const char *keys, bool *ok)
    const'.

    Qt's own words: https://doc.qt.io/qt-6/qmetaenum.html#keysToValue

    Parameters
    ----------

    keys : Optional[str]
      Passed on as the bytes of the text. None is passed on as no text.

    Returns
    -------

    Tuple[int, bool]
      What Qt gave back. Then what Qt left in 'ok'.
    """
    #  int QMetaEnum::keysToValue(const char *keys, bool *ok) const
    ok = ctypes.c_bool()
    given = self.uglySide.call(
        'ritual_ZNK9QMetaEnum11keysToValueEPKcPb',
        self._bytesOf(keys), ctypes.addressof(ok),
    )
    return given, ok.value

  @overload(str)
  @overload(NoneType)
  def keyToValue64(self, key: Optional[str]) -> Optional[int]:
    """
    Calls Qt's 'std::optional<quint64> QMetaEnum::keyToValue64(const char
    *key) const'.

    Qt's own words: https://doc.qt.io/qt-6/qmetaenum.html#keyToValue64

    Parameters
    ----------

    key : Optional[str]
      Passed on as the bytes of the text. None is passed on as no text.

    Returns
    -------

    Optional[int]
      What Qt gave back. None where Qt gave back none.
    """
    #  std::optional<quint64> QMetaEnum::keyToValue64(const char *key) const
    address = self.uglySide.call(
        'ritual_ZNK9QMetaEnum12keyToValue64EPKc', self._bytesOf(key),
    )
    if address is None:
      return None
    found = ctypes.c_ulonglong.from_address(address).value
    return found

  @overload(str)
  @overload(NoneType)
  def keysToValue64(self, keys: Optional[str]) -> Optional[int]:
    """
    Calls Qt's 'std::optional<quint64> QMetaEnum::keysToValue64(const char
    *keys) const'.

    Qt's own words: https://doc.qt.io/qt-6/qmetaenum.html#keysToValue64

    Parameters
    ----------

    keys : Optional[str]
      Passed on as the bytes of the text. None is passed on as no text.

    Returns
    -------

    Optional[int]
      What Qt gave back. None where Qt gave back none.
    """
    #  std::optional<quint64> QMetaEnum::keysToValue64(const char *keys)
    #      const
    address = self.uglySide.call(
        'ritual_ZNK9QMetaEnum13keysToValue64EPKc', self._bytesOf(keys),
    )
    if address is None:
      return None
    found = ctypes.c_ulonglong.from_address(address).value
    return found

  @overload(int)
  def valueToKey(self, value: int) -> Optional[str]:
    """
    Calls Qt's 'const char *QMetaEnum::valueToKey(quint64 value) const'.

    Qt's own words: https://doc.qt.io/qt-6/qmetaenum.html#valueToKey

    Parameters
    ----------

    value : int
      Passed on as it is.

    Returns
    -------

    Optional[str]
      The text Qt gave back. None when Qt gave back no text.
    """
    #  const char *QMetaEnum::valueToKey(quint64 value) const
    chars = self.uglySide.call('ritual_ZNK9QMetaEnum10valueToKeyEy', value)
    return None if not chars else ctypes.string_at(chars).decode()

  @overload(int)
  def valueToKeys(self, value: int) -> QByteArray:
    """
    Calls Qt's 'QByteArray QMetaEnum::valueToKeys(quint64 value) const'.

    Qt's own words: https://doc.qt.io/qt-6/qmetaenum.html#valueToKeys

    Parameters
    ----------

    value : int
      Passed on as it is.

    Returns
    -------

    QByteArray
      A new cute QByteArray around the copy Qt gave back. Python owns it.
    """
    #  QByteArray QMetaEnum::valueToKeys(quint64 value) const
    address = self.uglySide.call(
        'ritual_ZNK9QMetaEnum11valueToKeysEy', value,
    )
    from . import QByteArray
    return QByteArray._cuteOwning(address)

  def enclosingMetaObject(self) -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject *QMetaEnum::enclosingMetaObject() const'.

    Qt's own words: https://doc.qt.io/qt-6/qmetaenum.html#enclosingMetaObject

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *QMetaEnum::enclosingMetaObject() const
    address = self.uglySide.call(
        'ritual_ZNK9QMetaEnum19enclosingMetaObjectEv',
    )
    from . import QMetaObject
    return QMetaObject._cuteAt(address)

  def isValid(self) -> bool:
    """
    Calls Qt's 'bool QMetaEnum::isValid() const'.

    Qt's own words: https://doc.qt.io/qt-6/qmetaenum.html#isValid
    """
    #  bool QMetaEnum::isValid() const
    return self.uglySide.call('ritual_ZNK9QMetaEnum7isValidEv')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @mobj.SET
  def _setMobj(self, value: QMetaObject) -> None:
    """
    Writes Qt's data member 'const QMetaObject * QMetaEnum::mobj'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    from . import QMetaObject
    if not isinstance(value, (QMetaObject, NoneType)):
      raise TypeException('mobj', value, QMetaObject, NoneType)
    #  writes the data member const QMetaObject * QMetaEnum::mobj
    self.uglySide.call(
        'ritual_set_9QMetaEnum4mobj', self._addressOf(value, 'QMetaObject'),
    )

  @data.SET
  def _setData(self, value: Data) -> None:
    """
    Writes Qt's data member 'QMetaEnum::Data QMetaEnum::data'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, QMetaEnum.Data):
      raise TypeException('data', value, QMetaEnum.Data)
    #  writes the data member Data QMetaEnum::data
    self.uglySide.call('ritual_set_9QMetaEnum4data', self._valueOf(value))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QMetaEnum:
    """
    Gives a new QMetaEnum made by Qt's copy constructor: a C++ QMetaEnum of
    its own, which Python owns, holding what this one holds.
    """
    return QMetaEnum(self)

  def __deepcopy__(self, memo: dict) -> QMetaEnum:
    """As '__copy__': C++ copies a QMetaEnum whole."""
    return QMetaEnum(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'QMetaEnum::QMetaEnum()', which is called
    at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qmetaenum.html#QMetaEnum
    """
    #  QMetaEnum::QMetaEnum()
    self._noteCreation(QMetaEnum, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN9QMetaEnumC1Ev',
    ))

  @overload(QMetaObject, int)
  @overload(NoneType, int)
  def __init__(self, mobj: Optional[QMetaObject], index: int) -> None:
    """
    Notes what was given, for Qt's 'QMetaEnum::QMetaEnum(const QMetaObject
    *mobj, int index)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qmetaenum.html#QMetaEnum

    Parameters
    ----------

    mobj : Optional[QMetaObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    index : int
      Passed on as it is.
    """
    #  QMetaEnum::QMetaEnum(const QMetaObject *mobj, int index)
    self._noteCreation(QMetaEnum, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN9QMetaEnumC1EPK11QMetaObjecti',
        self._addressOf(mobj, 'QMetaObject'), index,
    ))

  @overload(THIS)
  def __init__(self, other: QMetaEnum) -> None:
    """
    Notes what was given, for Qt's 'QMetaEnum::QMetaEnum(const QMetaEnum
    &other)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qmetaenum.html#QMetaEnum

    Parameters
    ----------

    other : QMetaEnum
      Passed on as a value: Qt reads the C++ QMetaEnum, which stays Python's
      own.
    """
    #  QMetaEnum::QMetaEnum(const QMetaEnum &other)
    self._noteCreation(QMetaEnum, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN9QMetaEnumC1ERKS_', self._valueOf(other),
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

  @staticmethod
  def fromType(*__, **_) -> Never:
    """
    Qt's 'QMetaEnum::fromType': a template: a pattern and no single function.
    """
    raise NotImplementedError(
        "'QMetaEnum.fromType' has no cute function yet. Qt's "
        "'QMetaEnum::fromType': a template: a pattern and no single "
        "function.")

  @staticmethod
  def value_helper(*__, **_) -> Never:
    """
    Qt's 'QMetaEnum::value_helper': a template: a pattern and no single
    function.
    """
    raise NotImplementedError(
        "'QMetaEnum.value_helper' has no cute function yet. Qt's "
        "'QMetaEnum::value_helper': a template: a pattern and no single "
        "function.")
