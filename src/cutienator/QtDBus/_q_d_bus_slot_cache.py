"""
QDBusSlotCache binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtDBus/6.12.0/QtDBus/private/qdbusintegrator_p.h, Qt 6.12.0. Changes made
#  here are lost.
#
#  Qt means QDBusSlotCache to be private: it declares the class in a header
#  it calls private. cutienator does not care. Qt hands objects of the class
#  out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals
from ..QtCore import QList
from . import QDBusConnection


class QDBusSlotCache(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QDBusSlotCache: a plain Python object standing in
  front of one C++ QDBusSlotCache.

  C++ hands a QDBusSlotCache around as a copy, so every C++ QDBusSlotCache
  behind a cute one is Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QDBusSlotCache that has a ritual and that Python can
  call so far, 1 name in all: 'swap'. It can be made from Python, in 2 ways;
  see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QDBusSlotCache::~QDBusSlotCache()': the destructor: Python removes
    its C++ QDBusSlotCache by it, and has no other use for it.

  What to expect
  --------------

  - The C++ QDBusSlotCache is created at the first use, not by
    'QDBusSlotCache(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QDBusSlotCache back gives a copy the ritual made for
    Python, in a new cute QDBusSlotCache.
  """

  #  The classes Qt writes inside QDBusSlotCache, each a class in here as in
  #  C++.

  class Data(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QDBusSlotCache::Data: a plain Python object
    standing in front of one C++ QDBusSlotCache::Data.

    C++ hands a QDBusSlotCache::Data around as a copy, so every C++
    QDBusSlotCache::Data behind a cute one is Python's own: it is removed, by
    the ritual named in '__delete_ritual__', when the cute object goes.

    What exists
    -----------

    Every function of Qt's QDBusSlotCache::Data that has a ritual and that
    Python can call so far, 1 name in all: 'swap'. It can be made from
    Python, in 2 ways; see '__init__'. The data members of Qt's
    QDBusSlotCache::Data that Python can read are attributes, 2 in all:
    'slotIdx', 'metaTypes'; see the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QDBusSlotCache::Data::~Data()': the destructor: Python removes
      its C++ QDBusSlotCache::Data by it, and has no other use for it.

    What to expect
    --------------

    - The C++ QDBusSlotCache::Data is created at the first use, not by
      'QDBusSlotCache::Data(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QDBusSlotCache::Data back gives a copy the ritual
      made for Python, in a new cute QDBusSlotCache::Data.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QDBusSlotCache::Data'

    #  Qt's '~QDBusSlotCache::Data()'. Naming it makes this a value class:
    #  Python owns every C++ QDBusSlotCache::Data behind a cute one, and
    #  removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN14QDBusSlotCache4DataD1Ev'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QDBusSlotCache::Data, each read and written
    #  by rituals of its own. A member that is a value of a class is read in
    #  place: what reading it gives stands for the member itself, so a change
    #  made through it changes this object, as in C++. One that cannot be
    #  changed has no function writing it, and writing it is refused.
    slotIdx = Field()
    metaTypes = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @slotIdx.GET
    def _getSlotIdx(self) -> int:
      """
      Reads Qt's data member 'int QDBusSlotCache::Data::slotIdx'.
      """
      #  reads the data member int QDBusSlotCache::Data::slotIdx
      return self.uglySide.call('ritual_get_14QDBusSlotCache4Data7slotIdx')

    @metaTypes.GET
    def _getMetaTypes(self) -> QList[QMetaType]:
      """
      Reads Qt's data member 'QList<QMetaType>
      QDBusSlotCache::Data::metaTypes' in place: what it gives stands for the
      member itself, and a change made through it changes this
      QDBusSlotCache::Data. It keeps this object alive while it is held.
      """
      #  reads the data member QList<QMetaType>
      #      QDBusSlotCache::Data::metaTypes
      address = self.uglySide.call(
          'ritual_get_14QDBusSlotCache4Data9metaTypes',
      )
      from ..QtCore import QMetaType
      return QList[QMetaType]._cuteInside(address, self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @slotIdx.SET
    def _setSlotIdx(self, value: int) -> None:
      """
      Writes Qt's data member 'int QDBusSlotCache::Data::slotIdx'. Anything
      but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('slotIdx', value, int)
      #  writes the data member int QDBusSlotCache::Data::slotIdx
      self.uglySide.call('ritual_set_14QDBusSlotCache4Data7slotIdx', value)

    @metaTypes.SET
    def _setMetaTypes(self, value: QList[QMetaType]) -> None:
      """
      Writes Qt's data member 'QList<QMetaType>
      QDBusSlotCache::Data::metaTypes'. Anything but what the member holds is
      refused with 'TypeException'.
      """
      from ..QtCore import QMetaType
      if isinstance(value, (list, tuple)):
        value = QList[QMetaType](value)
      if not isinstance(value, QList[QMetaType]):
        raise TypeException('metaTypes', value, QList[QMetaType])
      #  writes the data member QList<QMetaType>
      #      QDBusSlotCache::Data::metaTypes
      self.uglySide.call(
          'ritual_set_14QDBusSlotCache4Data9metaTypes', self._valueOf(value),
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> Data:
      """
      Gives a new QDBusSlotCache::Data made by Qt's copy constructor: a C++
      QDBusSlotCache::Data of its own, which Python owns, holding what this
      one holds.
      """
      return QDBusSlotCache.Data(self)

    def __deepcopy__(self, memo: dict) -> Data:
      """As '__copy__': C++ copies a QDBusSlotCache::Data whole."""
      return QDBusSlotCache.Data(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's 'QDBusSlotCache::Data::Data()', which is
      called at the first use.

      Qt's own words: https://doc.qt.io/qt-6/qdbusslotcache-data.html#Data
      """
      #  QDBusSlotCache::Data::Data()
      self._noteCreation(QDBusSlotCache.Data, lambda: Rituals.callFrom(
          'QtDBus', 'ritual_ZN14QDBusSlotCache4DataC1Ev',
      ))

    @overload(THIS)
    def __init__(self, other: QDBusSlotCache.Data) -> None:
      """
      Notes what was given, for Qt's 'QDBusSlotCache::Data::Data(const
      QDBusSlotCache::Data &other)', which is called at the first use.

      Qt's own words: https://doc.qt.io/qt-6/qdbusslotcache-data.html#Data

      Parameters
      ----------

      other : QDBusSlotCache.Data
        Passed on as a value: Qt reads the C++ QDBusSlotCache::Data, which
        stays Python's own.
      """
      #  QDBusSlotCache::Data::Data(const QDBusSlotCache::Data &other)
      self._noteCreation(QDBusSlotCache.Data, lambda: Rituals.callFrom(
          'QtDBus', 'ritual_ZN14QDBusSlotCache4DataC1ERKS0_',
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
    def swap(self, other: QDBusSlotCache.Data) -> None:
      """
      Calls Qt's 'void QDBusSlotCache::Data::swap(Data &other)'.

      Qt's own words: https://doc.qt.io/qt-6/qdbusslotcache-data.html#swap

      Parameters
      ----------

      other : QDBusSlotCache.Data
        Passed on as the address of its C++ object, which Qt reads and may
        change: the change is seen in the object.
      """
      #  void QDBusSlotCache::Data::swap(Data &other)
      self.uglySide.call(
          'ritual_ZN14QDBusSlotCache4Data4swapERS0_', self._addressOf(other),
      )

  class Key(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QDBusSlotCache::Key: a plain Python object standing
    in front of one C++ QDBusSlotCache::Key.

    C++ hands a QDBusSlotCache::Key around as a copy, so every C++
    QDBusSlotCache::Key behind a cute one is Python's own: it is removed, by
    the ritual named in '__delete_ritual__', when the cute object goes.

    What exists
    -----------

    Every function of Qt's QDBusSlotCache::Key that has a ritual and that
    Python can call so far, 1 name in all: '__eq__'. It can be made from
    Python, in 2 ways; see '__init__'. The data members of Qt's
    QDBusSlotCache::Key that Python can read are attributes, 2 in all:
    'memberWithSignature', 'flags'; see the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QDBusSlotCache::Key::~Key()': the destructor: Python removes its
      C++ QDBusSlotCache::Key by it, and has no other use for it.

    What to expect
    --------------

    - The C++ QDBusSlotCache::Key is created at the first use, not by
      'QDBusSlotCache::Key(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QDBusSlotCache::Key back gives a copy the ritual
      made for Python, in a new cute QDBusSlotCache::Key.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QDBusSlotCache::Key'

    #  Qt's '~QDBusSlotCache::Key()'. Naming it makes this a value class:
    #  Python owns every C++ QDBusSlotCache::Key behind a cute one, and
    #  removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN14QDBusSlotCache3KeyD1Ev'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QDBusSlotCache::Key, each read and written by
    #  rituals of its own. A member that is a value of a class is read in
    #  place: what reading it gives stands for the member itself, so a change
    #  made through it changes this object, as in C++. One that cannot be
    #  changed has no function writing it, and writing it is refused.
    memberWithSignature = Field()
    flags = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @memberWithSignature.GET
    def _getMemberWithSignature(self) -> str:
      """
      Reads Qt's data member 'QString
      QDBusSlotCache::Key::memberWithSignature'.
      """
      #  reads the data member QString
      #      QDBusSlotCache::Key::memberWithSignature
      return self.uglySide.call(
          'ritual_get_14QDBusSlotCache3Key19memberWithSignature',
      )

    @flags.GET
    def _getFlags(self) -> QDBusConnection.RegisterOptions:
      """
      Reads Qt's data member 'QDBusConnection::RegisterOptions
      QDBusSlotCache::Key::flags'.
      """
      #  reads the data member QDBusConnection::RegisterOptions
      #      QDBusSlotCache::Key::flags
      return QDBusConnection.RegisterOptions(self.uglySide.call(
          'ritual_get_14QDBusSlotCache3Key5flags',
      ))

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @memberWithSignature.SET
    def _setMemberWithSignature(self, value: str) -> None:
      """
      Writes Qt's data member 'QString
      QDBusSlotCache::Key::memberWithSignature'. Anything but what the member
      holds is refused with 'TypeException'.
      """
      if not isinstance(value, str):
        raise TypeException('memberWithSignature', value, str)
      #  writes the data member QString
      #      QDBusSlotCache::Key::memberWithSignature
      self.uglySide.call(
          'ritual_set_14QDBusSlotCache3Key19memberWithSignature', value,
      )

    @flags.SET
    def _setFlags(self, value: QDBusConnection.RegisterOptions) -> None:
      """
      Writes Qt's data member 'QDBusConnection::RegisterOptions
      QDBusSlotCache::Key::flags'. Anything but what the member holds is
      refused with 'TypeException'.
      """
      if not isinstance(value, QDBusConnection.RegisterOptions):
        raise TypeException('flags', value, QDBusConnection.RegisterOptions)
      #  writes the data member QDBusConnection::RegisterOptions
      #      QDBusSlotCache::Key::flags
      self.uglySide.call(
          'ritual_set_14QDBusSlotCache3Key5flags', value.value,
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> Key:
      """
      Gives a new QDBusSlotCache::Key made by Qt's copy constructor: a C++
      QDBusSlotCache::Key of its own, which Python owns, holding what this
      one holds.
      """
      return QDBusSlotCache.Key(self)

    def __deepcopy__(self, memo: dict) -> Key:
      """As '__copy__': C++ copies a QDBusSlotCache::Key whole."""
      return QDBusSlotCache.Key(self)

    @overload(THIS)
    def __eq__(self, rhs: QDBusSlotCache.Key) -> bool:
      """
      Calls Qt's 'bool operator==(const Key &lhs, const Key &rhs)'.

      Qt's own words:
      https://doc.qt.io/qt-6/qdbusslotcache-key.html#operator==

      Parameters
      ----------

      rhs : QDBusSlotCache.Key
        Passed on as a value: Qt reads the C++ QDBusSlotCache::Key, which
        stays Python's own.
      """
      #  bool operator==(const Key &lhs, const Key &rhs)
      return Rituals.callFrom(
          'QtDBus', 'ritual_ZeqRKN14QDBusSlotCache3KeyES2_',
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
      Notes what was given, for Qt's 'QDBusSlotCache::Key::Key()', which is
      called at the first use.

      Qt's own words: https://doc.qt.io/qt-6/qdbusslotcache-key.html#Key
      """
      #  QDBusSlotCache::Key::Key()
      self._noteCreation(QDBusSlotCache.Key, lambda: Rituals.callFrom(
          'QtDBus', 'ritual_ZN14QDBusSlotCache3KeyC1Ev',
      ))

    @overload(THIS)
    def __init__(self, other: QDBusSlotCache.Key) -> None:
      """
      Notes what was given, for Qt's 'QDBusSlotCache::Key::Key(const
      QDBusSlotCache::Key &other)', which is called at the first use.

      Qt's own words: https://doc.qt.io/qt-6/qdbusslotcache-key.html#Key

      Parameters
      ----------

      other : QDBusSlotCache.Key
        Passed on as a value: Qt reads the C++ QDBusSlotCache::Key, which
        stays Python's own.
      """
      #  QDBusSlotCache::Key::Key(const QDBusSlotCache::Key &other)
      self._noteCreation(QDBusSlotCache.Key, lambda: Rituals.callFrom(
          'QtDBus', 'ritual_ZN14QDBusSlotCache3KeyC1ERKS0_',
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

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QDBusSlotCache'

  #  Qt's '~QDBusSlotCache()'. Naming it makes this a value class: Python
  #  owns every C++ QDBusSlotCache behind a cute one, and removes it by this
  #  ritual.
  __delete_ritual__ = 'ritual_ZN14QDBusSlotCacheD1Ev'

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

  def __copy__(self) -> QDBusSlotCache:
    """
    Gives a new QDBusSlotCache made by Qt's copy constructor: a C++
    QDBusSlotCache of its own, which Python owns, holding what this one
    holds.
    """
    return QDBusSlotCache(self)

  def __deepcopy__(self, memo: dict) -> QDBusSlotCache:
    """As '__copy__': C++ copies a QDBusSlotCache whole."""
    return QDBusSlotCache(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'QDBusSlotCache::QDBusSlotCache()', which
    is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qdbusslotcache.html#QDBusSlotCache
    """
    #  QDBusSlotCache::QDBusSlotCache()
    self._noteCreation(QDBusSlotCache, lambda: Rituals.callFrom(
        'QtDBus', 'ritual_ZN14QDBusSlotCacheC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QDBusSlotCache) -> None:
    """
    Notes what was given, for Qt's 'QDBusSlotCache::QDBusSlotCache(const
    QDBusSlotCache &other)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qdbusslotcache.html#QDBusSlotCache

    Parameters
    ----------

    other : QDBusSlotCache
      Passed on as a value: Qt reads the C++ QDBusSlotCache, which stays
      Python's own.
    """
    #  QDBusSlotCache::QDBusSlotCache(const QDBusSlotCache &other)
    self._noteCreation(QDBusSlotCache, lambda: Rituals.callFrom(
        'QtDBus', 'ritual_ZN14QDBusSlotCacheC1ERKS_', self._valueOf(other),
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
  def swap(self, other: QDBusSlotCache) -> None:
    """
    Calls Qt's 'void QDBusSlotCache::swap(QDBusSlotCache &other)'.

    Qt's own words: https://doc.qt.io/qt-6/qdbusslotcache.html#swap

    Parameters
    ----------

    other : QDBusSlotCache
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.
    """
    #  void QDBusSlotCache::swap(QDBusSlotCache &other)
    self.uglySide.call(
        'ritual_ZN14QDBusSlotCache4swapERS_', self._addressOf(other),
    )
