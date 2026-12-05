"""
QPixmapCache binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtGui/qpixmapcache.h, Qt 6.12.0. Changes made here are lost.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from . import QPixmap
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QPixmap = WAIT['QPixmap']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QPixmapCache(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QPixmapCache: a plain Python object standing in front
  of one C++ QPixmapCache.

  C++ hands a QPixmapCache around as a copy, so every C++ QPixmapCache behind
  a cute one is Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QPixmapCache that has a ritual and that Python can
  call so far, 7 names in all: 'cacheLimit', 'setCacheLimit', 'find',
  'insert', 'replace', 'remove', 'clear'. It can be made from Python, in 2
  ways; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QPixmapCache::~QPixmapCache()': the destructor: Python removes its
    C++ QPixmapCache by it, and has no other use for it.

  What to expect
  --------------

  - The C++ QPixmapCache is created at the first use, not by
    'QPixmapCache(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QPixmapCache back gives a copy the ritual made for
    Python, in a new cute QPixmapCache.
  """

  #  The classes Qt writes inside QPixmapCache, each a class in here as in
  #  C++.

  class Key(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QPixmapCache::Key: a plain Python object standing
    in front of one C++ QPixmapCache::Key.

    C++ hands a QPixmapCache::Key around as a copy, so every C++
    QPixmapCache::Key behind a cute one is Python's own: it is removed, by
    the ritual named in '__delete_ritual__', when the cute object goes.

    What exists
    -----------

    Every function of Qt's QPixmapCache::Key that has a ritual and that
    Python can call so far, 5 names in all: '__eq__', '__ne__', 'swap',
    'isValid', 'hash'. It can be made from Python, in 2 ways; see '__init__'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QPixmapCache::Key::Key(Key &&other)': takes a type Python has no
      way to hand over yet.
    - Qt's 'Key &QPixmapCache::Key::operator=(Key &&other)': assignment:
      Python binds a name and has no operator for it.
    - Qt's 'QPixmapCache::Key::~Key()': the destructor: Python removes its
      C++ QPixmapCache::Key by it, and has no other use for it.
    - Qt's 'Key &QPixmapCache::Key::operator=(const Key &other)': assignment:
      Python binds a name and has no operator for it.
    - Qt's 'reads the data member KeyData * QPixmapCache::Key::d': gives
      'QPixmapCache::KeyData', which stands beside this class inside
      'QPixmapCache' and cannot be named from here.

    What to expect
    --------------

    - The C++ QPixmapCache::Key is created at the first use, not by
      'QPixmapCache::Key(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QPixmapCache::Key back gives a copy the ritual made
      for Python, in a new cute QPixmapCache::Key.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QPixmapCache::Key'

    #  Qt's '~QPixmapCache::Key()'. Naming it makes this a value class:
    #  Python owns every C++ QPixmapCache::Key behind a cute one, and removes
    #  it by this ritual.
    __delete_ritual__ = 'ritual_ZN12QPixmapCache3KeyD1Ev'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def isValid(self) -> bool:
      """
      Calls Qt's 'bool QPixmapCache::Key::isValid() const'.

      Qt's own words: https://doc.qt.io/qt-6/qpixmapcache-key.html#isValid
      """
      #  bool QPixmapCache::Key::isValid() const
      return self.uglySide.call('ritual_ZNK12QPixmapCache3Key7isValidEv')

    @overload(int)
    def hash(self, seed: int) -> int:
      """
      Calls Qt's 'size_t QPixmapCache::Key::hash(size_t seed) const'.

      Qt's own words: https://doc.qt.io/qt-6/qpixmapcache-key.html#hash

      Parameters
      ----------

      seed : int
        Passed on as it is.
      """
      #  size_t QPixmapCache::Key::hash(size_t seed) const
      return self.uglySide.call('ritual_ZNK12QPixmapCache3Key4hashEm', seed)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> Key:
      """
      Gives a new QPixmapCache::Key made by Qt's copy constructor: a C++
      QPixmapCache::Key of its own, which Python owns, holding what this one
      holds.
      """
      return QPixmapCache.Key(self)

    def __deepcopy__(self, memo: dict) -> Key:
      """As '__copy__': C++ copies a QPixmapCache::Key whole."""
      return QPixmapCache.Key(self)

    @overload(THIS)
    def __eq__(self, key: QPixmapCache.Key) -> bool:
      """
      Calls Qt's 'bool QPixmapCache::Key::operator==(const Key &key) const'.

      Qt's own words: https://doc.qt.io/qt-6/qpixmapcache-key.html#operator==

      Parameters
      ----------

      key : QPixmapCache.Key
        Passed on as a value: Qt reads the C++ QPixmapCache::Key, which stays
        Python's own.
      """
      #  bool QPixmapCache::Key::operator==(const Key &key) const
      return self.uglySide.call(
          'ritual_ZNK12QPixmapCache3KeyeqERKS0_', self._valueOf(key),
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
    def __ne__(self, key: QPixmapCache.Key) -> bool:
      """
      Calls Qt's 'bool QPixmapCache::Key::operator!=(const Key &key) const'.

      Qt's own words: https://doc.qt.io/qt-6/qpixmapcache-key.html#operator!=

      Parameters
      ----------

      key : QPixmapCache.Key
        Passed on as a value: Qt reads the C++ QPixmapCache::Key, which stays
        Python's own.
      """
      #  bool QPixmapCache::Key::operator!=(const Key &key) const
      return self.uglySide.call(
          'ritual_ZNK12QPixmapCache3KeyneERKS0_', self._valueOf(key),
      )

    @overload.fallback
    def __ne__(self, *args: object) -> object:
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
      Notes what was given, for Qt's 'QPixmapCache::Key::Key()', which is
      called at the first use.

      Qt's own words: https://doc.qt.io/qt-6/qpixmapcache-key.html#Key
      """
      #  QPixmapCache::Key::Key()
      self._noteCreation(QPixmapCache.Key, lambda: Rituals.callFrom(
          'QtGui', 'ritual_ZN12QPixmapCache3KeyC1Ev',
      ))

    @overload(THIS)
    def __init__(self, other: QPixmapCache.Key) -> None:
      """
      Notes what was given, for Qt's 'QPixmapCache::Key::Key(const Key
      &other)', which is called at the first use.

      Qt's own words: https://doc.qt.io/qt-6/qpixmapcache-key.html#Key

      Parameters
      ----------

      other : QPixmapCache.Key
        Passed on as a value: Qt reads the C++ QPixmapCache::Key, which stays
        Python's own.
      """
      #  QPixmapCache::Key::Key(const Key &other)
      self._noteCreation(QPixmapCache.Key, lambda: Rituals.callFrom(
          'QtGui', 'ritual_ZN12QPixmapCache3KeyC1ERKS0_',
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
    def swap(self, other: QPixmapCache.Key) -> None:
      """
      Calls Qt's 'void QPixmapCache::Key::swap(Key &other)'.

      Qt's own words: https://doc.qt.io/qt-6/qpixmapcache-key.html#swap

      Parameters
      ----------

      other : QPixmapCache.Key
        Passed on as the address of its C++ object, which Qt reads and may
        change: the change is seen in the object.
      """
      #  void QPixmapCache::Key::swap(Key &other)
      self.uglySide.call(
          'ritual_ZN12QPixmapCache3Key4swapERS0_', self._addressOf(other),
      )

  class KeyData(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QPixmapCache::KeyData: a plain Python object
    standing in front of one C++ QPixmapCache::KeyData.

    C++ hands a QPixmapCache::KeyData around as a copy, so every C++
    QPixmapCache::KeyData behind a cute one is Python's own: it is removed,
    by the ritual named in '__delete_ritual__', when the cute object goes.

    What exists
    -----------

    No function of Qt's QPixmapCache::KeyData yet. It can be made from
    Python, in 2 ways; see '__init__'. The data members of Qt's
    QPixmapCache::KeyData that Python can read are attributes, 4 in all:
    'stringKey', 'isValid', 'key', 'ref'; see the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QPixmapCache::KeyData::~KeyData()': the destructor: Python
      removes its C++ QPixmapCache::KeyData by it, and has no other use for
      it.

    What to expect
    --------------

    - The C++ QPixmapCache::KeyData is created at the first use, not by
      'QPixmapCache::KeyData(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QPixmapCache::KeyData back gives a copy the ritual
      made for Python, in a new cute QPixmapCache::KeyData.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QPixmapCache::KeyData'

    #  Qt's '~QPixmapCache::KeyData()'. Naming it makes this a value class:
    #  Python owns every C++ QPixmapCache::KeyData behind a cute one, and
    #  removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN12QPixmapCache7KeyDataD1Ev'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QPixmapCache::KeyData, each read and written
    #  by rituals of its own. A member that is a value of a class is read in
    #  place: what reading it gives stands for the member itself, so a change
    #  made through it changes this object, as in C++. One that cannot be
    #  changed has no function writing it, and writing it is refused.
    stringKey = Field()
    isValid = Field()
    key = Field()
    ref = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @stringKey.GET
    def _getStringKey(self) -> str:
      """
      Reads Qt's data member 'QString QPixmapCache::KeyData::stringKey'.
      """
      #  reads the data member QString QPixmapCache::KeyData::stringKey
      return self.uglySide.call(
          'ritual_get_12QPixmapCache7KeyData9stringKey',
      )

    @isValid.GET
    def _getIsValid(self) -> bool:
      """
      Reads Qt's data member 'bool QPixmapCache::KeyData::isValid'.
      """
      #  reads the data member bool QPixmapCache::KeyData::isValid
      return self.uglySide.call('ritual_get_12QPixmapCache7KeyData7isValid')

    @key.GET
    def _getKey(self) -> int:
      """
      Reads Qt's data member 'int QPixmapCache::KeyData::key'.
      """
      #  reads the data member int QPixmapCache::KeyData::key
      return self.uglySide.call('ritual_get_12QPixmapCache7KeyData3key')

    @ref.GET
    def _getRef(self) -> int:
      """
      Reads Qt's data member 'int QPixmapCache::KeyData::ref'.
      """
      #  reads the data member int QPixmapCache::KeyData::ref
      return self.uglySide.call('ritual_get_12QPixmapCache7KeyData3ref')

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @stringKey.SET
    def _setStringKey(self, value: str) -> None:
      """
      Writes Qt's data member 'QString QPixmapCache::KeyData::stringKey'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, str):
        raise TypeException('stringKey', value, str)
      #  writes the data member QString QPixmapCache::KeyData::stringKey
      self.uglySide.call(
          'ritual_set_12QPixmapCache7KeyData9stringKey', value,
      )

    @isValid.SET
    def _setIsValid(self, value: bool) -> None:
      """
      Writes Qt's data member 'bool QPixmapCache::KeyData::isValid'. Anything
      but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, bool):
        raise TypeException('isValid', value, bool)
      #  writes the data member bool QPixmapCache::KeyData::isValid
      self.uglySide.call('ritual_set_12QPixmapCache7KeyData7isValid', value)

    @key.SET
    def _setKey(self, value: int) -> None:
      """
      Writes Qt's data member 'int QPixmapCache::KeyData::key'. Anything but
      what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('key', value, int)
      #  writes the data member int QPixmapCache::KeyData::key
      self.uglySide.call('ritual_set_12QPixmapCache7KeyData3key', value)

    @ref.SET
    def _setRef(self, value: int) -> None:
      """
      Writes Qt's data member 'int QPixmapCache::KeyData::ref'. Anything but
      what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('ref', value, int)
      #  writes the data member int QPixmapCache::KeyData::ref
      self.uglySide.call('ritual_set_12QPixmapCache7KeyData3ref', value)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> KeyData:
      """
      Gives a new QPixmapCache::KeyData made by Qt's copy constructor: a C++
      QPixmapCache::KeyData of its own, which Python owns, holding what this
      one holds.
      """
      return QPixmapCache.KeyData(self)

    def __deepcopy__(self, memo: dict) -> KeyData:
      """As '__copy__': C++ copies a QPixmapCache::KeyData whole."""
      return QPixmapCache.KeyData(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's 'QPixmapCache::KeyData::KeyData()',
      which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qpixmapcache-keydata.html#KeyData
      """
      #  QPixmapCache::KeyData::KeyData()
      self._noteCreation(QPixmapCache.KeyData, lambda: Rituals.callFrom(
          'QtGui', 'ritual_ZN12QPixmapCache7KeyDataC1Ev',
      ))

    @overload(THIS)
    def __init__(self, other: QPixmapCache.KeyData) -> None:
      """
      Notes what was given, for Qt's 'QPixmapCache::KeyData::KeyData(const
      KeyData &other)', which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qpixmapcache-keydata.html#KeyData

      Parameters
      ----------

      other : QPixmapCache.KeyData
        Passed on as a value: Qt reads the C++ QPixmapCache::KeyData, which
        stays Python's own.
      """
      #  QPixmapCache::KeyData::KeyData(const KeyData &other)
      self._noteCreation(QPixmapCache.KeyData, lambda: Rituals.callFrom(
          'QtGui', 'ritual_ZN12QPixmapCache7KeyDataC1ERKS0_',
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
  def cacheLimit() -> int:
    """
    Calls Qt's 'int QPixmapCache::cacheLimit()'.

    Qt's own words: https://doc.qt.io/qt-6/qpixmapcache.html#cacheLimit
    """
    #  int QPixmapCache::cacheLimit()
    return Rituals.callFrom('QtGui', 'ritual_ZN12QPixmapCache10cacheLimitEv')

  @staticmethod
  @overload(int)
  def setCacheLimit(n: int) -> None:
    """
    Calls Qt's 'void QPixmapCache::setCacheLimit(int a0)'.

    Qt's own words: https://doc.qt.io/qt-6/qpixmapcache.html#setCacheLimit

    Parameters
    ----------

    n : int
      Passed on as it is.
    """
    #  void QPixmapCache::setCacheLimit(int a0)
    Rituals.callFrom('QtGui', 'ritual_ZN12QPixmapCache13setCacheLimitEi', n)

  @staticmethod
  @overload(str, QPixmap)
  @overload(str, NoneType)
  def find(key: str, pixmap: Optional[QPixmap]) -> bool:
    """
    Calls Qt's 'bool QPixmapCache::find(const QString &key, QPixmap
    *pixmap)'.

    Qt's own words: https://doc.qt.io/qt-6/qpixmapcache.html#find

    Parameters
    ----------

    key : str
      Passed on as it is: a QString is made of it for the call.

    pixmap : Optional[QPixmap]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  bool QPixmapCache::find(const QString &key, QPixmap *pixmap)
    return Rituals.callFrom(
        'QtGui', 'ritual_ZN12QPixmapCache4findERK7QStringP7QPixmap',
        key, CuteMixin._addressOf(pixmap),
    )

  @staticmethod
  @overload(Key, QPixmap)
  @overload(Key, NoneType)
  def find(key: Key, pixmap: Optional[QPixmap]) -> bool:
    """
    Calls Qt's 'bool QPixmapCache::find(const Key &key, QPixmap *pixmap)'.

    Qt's own words: https://doc.qt.io/qt-6/qpixmapcache.html#find

    Parameters
    ----------

    key : Key
      Passed on as a value: Qt reads the C++ QPixmapCache::Key, which stays
      Python's own.

    pixmap : Optional[QPixmap]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  bool QPixmapCache::find(const Key &key, QPixmap *pixmap)
    return Rituals.callFrom(
        'QtGui', 'ritual_ZN12QPixmapCache4findERKNS_3KeyEP7QPixmap',
        CuteMixin._valueOf(key), CuteMixin._addressOf(pixmap),
    )

  @staticmethod
  @overload(str, QPixmap)
  def insert(key: str, pixmap: QPixmap) -> bool:
    """
    Calls Qt's 'bool QPixmapCache::insert(const QString &key, const QPixmap
    &pixmap)'.

    Qt's own words: https://doc.qt.io/qt-6/qpixmapcache.html#insert

    Parameters
    ----------

    key : str
      Passed on as it is: a QString is made of it for the call.

    pixmap : QPixmap
      Passed on as a value: Qt reads the C++ QPixmap, which stays Python's
      own.
    """
    #  bool QPixmapCache::insert(const QString &key, const QPixmap &pixmap)
    return Rituals.callFrom(
        'QtGui', 'ritual_ZN12QPixmapCache6insertERK7QStringRK7QPixmap',
        key, CuteMixin._valueOf(pixmap),
    )

  @staticmethod
  @overload(QPixmap)
  def insert(pixmap: QPixmap) -> Key:
    """
    Calls Qt's 'Key QPixmapCache::insert(const QPixmap &pixmap)'.

    Qt's own words: https://doc.qt.io/qt-6/qpixmapcache.html#insert

    Parameters
    ----------

    pixmap : QPixmap
      Passed on as a value: Qt reads the C++ QPixmap, which stays Python's
      own.

    Returns
    -------

    Key
      A new cute QPixmapCache::Key around the copy Qt gave back. Python owns
      it.
    """
    #  Key QPixmapCache::insert(const QPixmap &pixmap)
    address = Rituals.callFrom(
        'QtGui', 'ritual_ZN12QPixmapCache6insertERK7QPixmap',
        CuteMixin._valueOf(pixmap),
    )
    return QPixmapCache.Key._cuteOwning(address)

  @staticmethod
  @overload(Key, QPixmap)
  def replace(key: Key, pixmap: QPixmap) -> bool:
    """
    Calls Qt's 'bool QPixmapCache::replace(const Key &key, const QPixmap
    &pixmap)'.

    Qt's own words: https://doc.qt.io/qt-6/qpixmapcache.html#replace

    Parameters
    ----------

    key : Key
      Passed on as a value: Qt reads the C++ QPixmapCache::Key, which stays
      Python's own.

    pixmap : QPixmap
      Passed on as a value: Qt reads the C++ QPixmap, which stays Python's
      own.
    """
    #  bool QPixmapCache::replace(const Key &key, const QPixmap &pixmap)
    return Rituals.callFrom(
        'QtGui', 'ritual_ZN12QPixmapCache7replaceERKNS_3KeyERK7QPixmap',
        CuteMixin._valueOf(key), CuteMixin._valueOf(pixmap),
    )

  @staticmethod
  @overload(str)
  def remove(key: str) -> None:
    """
    Calls Qt's 'void QPixmapCache::remove(const QString &key)'.

    Qt's own words: https://doc.qt.io/qt-6/qpixmapcache.html#remove

    Parameters
    ----------

    key : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void QPixmapCache::remove(const QString &key)
    Rituals.callFrom(
        'QtGui', 'ritual_ZN12QPixmapCache6removeERK7QString', key,
    )

  @staticmethod
  @overload(Key)
  def remove(key: Key) -> None:
    """
    Calls Qt's 'void QPixmapCache::remove(const Key &key)'.

    Qt's own words: https://doc.qt.io/qt-6/qpixmapcache.html#remove

    Parameters
    ----------

    key : Key
      Passed on as a value: Qt reads the C++ QPixmapCache::Key, which stays
      Python's own.
    """
    #  void QPixmapCache::remove(const Key &key)
    Rituals.callFrom(
        'QtGui', 'ritual_ZN12QPixmapCache6removeERKNS_3KeyE',
        CuteMixin._valueOf(key),
    )

  @staticmethod
  def clear() -> None:
    """
    Calls Qt's 'void QPixmapCache::clear()'.

    Qt's own words: https://doc.qt.io/qt-6/qpixmapcache.html#clear
    """
    #  void QPixmapCache::clear()
    Rituals.callFrom('QtGui', 'ritual_ZN12QPixmapCache5clearEv')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QPixmapCache'

  #  Qt's '~QPixmapCache()'. Naming it makes this a value class: Python owns
  #  every C++ QPixmapCache behind a cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN12QPixmapCacheD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QPixmapCache:
    """
    Gives a new QPixmapCache made by Qt's copy constructor: a C++
    QPixmapCache of its own, which Python owns, holding what this one holds.
    """
    return QPixmapCache(self)

  def __deepcopy__(self, memo: dict) -> QPixmapCache:
    """As '__copy__': C++ copies a QPixmapCache whole."""
    return QPixmapCache(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'QPixmapCache::QPixmapCache()', which is
    called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qpixmapcache.html#QPixmapCache
    """
    #  QPixmapCache::QPixmapCache()
    self._noteCreation(QPixmapCache, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN12QPixmapCacheC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QPixmapCache) -> None:
    """
    Notes what was given, for Qt's 'QPixmapCache::QPixmapCache(const
    QPixmapCache &other)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qpixmapcache.html#QPixmapCache

    Parameters
    ----------

    other : QPixmapCache
      Passed on as a value: Qt reads the C++ QPixmapCache, which stays
      Python's own.
    """
    #  QPixmapCache::QPixmapCache(const QPixmapCache &other)
    self._noteCreation(QPixmapCache, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN12QPixmapCacheC1ERKS_', self._valueOf(other),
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
