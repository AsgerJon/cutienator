"""
QMetaAssociation binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCore/qmetacontainer.h, Qt 6.12.0. Changes made here are lost, save
#  'fromContainer', written by hand on 2026-12-06, and '__eq__', '__ne__',
#  written by hand on 2026-12-17, and 'fromContainer', written by hand on
#  2026-12-17, and 'containsKey', 'createIteratorAtKey',
#  'createConstIteratorAtKey', 'insertKey', 'removeKey', 'setMappedAtKey',
#  'setMappedAtIterator', 'mappedAtKey', 'keyAtIterator',
#  'keyAtConstIterator', 'mappedAtIterator', 'mappedAtConstIterator', written
#  by hand on 2026-12-19, and kept by hand; see bin/dev_tooling/by_hand.txt.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from ..cute import WAIT
from ..cute import CuteContainer

from ..occult import Rituals
from . import QMetaContainer
#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from . import QMetaType


class QMetaAssociation(QMetaContainer):
  """
  The cute side of Qt's QMetaAssociation: a plain Python object standing in
  front of one C++ QMetaAssociation.

  It is built on the cute 'QMetaContainer', as Qt's QMetaAssociation is built
  on Qt's QMetaContainer, and has everything that class has.

  C++ hands a QMetaAssociation around as a copy, so every C++
  QMetaAssociation behind a cute one is Python's own: it is removed, by the
  ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QMetaAssociation that has a ritual and that Python
  can call so far, 28 names in all: 'keyMetaType', 'mappedMetaType',
  'canInsertKey', 'insertKey', 'canRemoveKey', 'removeKey', 'canContainsKey',
  'containsKey', 'canGetMappedAtKey', 'mappedAtKey', 'canSetMappedAtKey',
  'setMappedAtKey', 'canGetKeyAtIterator', 'keyAtIterator',
  'canGetKeyAtConstIterator', 'keyAtConstIterator', 'canGetMappedAtIterator',
  'mappedAtIterator', 'canGetMappedAtConstIterator', 'mappedAtConstIterator',
  'canSetMappedAtIterator', 'setMappedAtIterator', 'canCreateIteratorAtKey',
  'createIteratorAtKey', 'canCreateConstIteratorAtKey',
  'createConstIteratorAtKey', '__eq__', '__ne__'. It can be made from Python,
  in 3 ways; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QMetaAssociation::~QMetaAssociation()': the destructor: Python
    removes its C++ QMetaAssociation by it, and has no other use for it.

  What has no ritual
  ------------------

  1 of the 35 functions Qt declares: 1 a template.

  What to expect
  --------------

  - The C++ QMetaAssociation is created at the first use, not by
    'QMetaAssociation(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QMetaAssociation back gives a copy the ritual made
    for Python, in a new cute QMetaAssociation.
  - Qt's templates choosing a type at the call, 'fromContainer', are written
    by hand: the type is an argument, as 'fromContainer<QMap<QString,
    QVariant>>()' is 'fromContainer(QMap[str, QVariant])'.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QMetaAssociation'

  #  Qt's '~QMetaAssociation()'. Naming it makes this a value class: Python
  #  owns every C++ QMetaAssociation behind a cute one, and removes it by
  #  this ritual.
  __delete_ritual__ = 'ritual_ZN16QMetaAssociationD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def keyMetaType(self) -> QMetaType:
    """
    Calls Qt's 'QMetaType QMetaAssociation::keyMetaType() const'.

    Qt's own words: https://doc.qt.io/qt-6/qmetaassociation.html#keyMetaType

    Returns
    -------

    QMetaType
      A new cute QMetaType around the copy Qt gave back. Python owns it.
    """
    #  QMetaType QMetaAssociation::keyMetaType() const
    address = self.uglySide.call(
        'ritual_ZNK16QMetaAssociation11keyMetaTypeEv',
    )
    from . import QMetaType
    return QMetaType._cuteOwning(address)

  def mappedMetaType(self) -> QMetaType:
    """
    Calls Qt's 'QMetaType QMetaAssociation::mappedMetaType() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qmetaassociation.html#mappedMetaType

    Returns
    -------

    QMetaType
      A new cute QMetaType around the copy Qt gave back. Python owns it.
    """
    #  QMetaType QMetaAssociation::mappedMetaType() const
    address = self.uglySide.call(
        'ritual_ZNK16QMetaAssociation14mappedMetaTypeEv',
    )
    from . import QMetaType
    return QMetaType._cuteOwning(address)

  def canInsertKey(self) -> bool:
    """
    Calls Qt's 'bool QMetaAssociation::canInsertKey() const'.

    Qt's own words: https://doc.qt.io/qt-6/qmetaassociation.html#canInsertKey
    """
    #  bool QMetaAssociation::canInsertKey() const
    return self.uglySide.call('ritual_ZNK16QMetaAssociation12canInsertKeyEv')

  def canRemoveKey(self) -> bool:
    """
    Calls Qt's 'bool QMetaAssociation::canRemoveKey() const'.

    Qt's own words: https://doc.qt.io/qt-6/qmetaassociation.html#canRemoveKey
    """
    #  bool QMetaAssociation::canRemoveKey() const
    return self.uglySide.call('ritual_ZNK16QMetaAssociation12canRemoveKeyEv')

  def canContainsKey(self) -> bool:
    """
    Calls Qt's 'bool QMetaAssociation::canContainsKey() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qmetaassociation.html#canContainsKey
    """
    #  bool QMetaAssociation::canContainsKey() const
    return self.uglySide.call(
        'ritual_ZNK16QMetaAssociation14canContainsKeyEv',
    )

  @overload(object, object)
  def containsKey(self, container: object, key: object) -> bool:
    """
    Calls Qt's 'bool QMetaAssociation::containsKey(const void *container,
    const void *key) const'.

    Qt's own words: https://doc.qt.io/qt-6/qmetaassociation.html#containsKey

    Parameters
    ----------

    container : object
      The address of a container Qt made, as an int, as 'data()' of a
      QVariant holding one gives one: Qt reads and changes it by code of its
      own without a look, so memory of Python is refused. An int is passed on
      as it is, as in C++. None is refused: Qt reads there without a look.

    key : object
      Memory Qt reads as a key of 'keyMetaType()', without a look. For a type
      of plain values (numbers, QPoint, QSize, a pointer...): any object with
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
      Memory of Python where Qt takes a container or an iterator it made, or
      an object of a type it copies, moves and removes by code of its own, or
      of a type Qt does not know: only an address Qt gave is taken there.

    ValueError
      The memory holds fewer bytes than the type, or None is given where Qt
      reads or writes it without a look.
    """
    #  bool QMetaAssociation::containsKey(const void *container, const void
    #      *key) const
    container = self._memoryOf(container, None, False)
    key = self._memoryOf(key, None, False)
    self._cuteContainer(container, 'QMetaAssociation::containsKey')
    self.keyMetaType()._cuteHeld(
        key, 'QMetaAssociation::containsKey', 'key', False)
    return self.uglySide.call(
        'ritual_ZNK16QMetaAssociation11containsKeyEPKvS1_',
        container[0], key[0],
    )

  def canGetMappedAtKey(self) -> bool:
    """
    Calls Qt's 'bool QMetaAssociation::canGetMappedAtKey() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qmetaassociation.html#canGetMappedAtKey
    """
    #  bool QMetaAssociation::canGetMappedAtKey() const
    return self.uglySide.call(
        'ritual_ZNK16QMetaAssociation17canGetMappedAtKeyEv',
    )

  def canSetMappedAtKey(self) -> bool:
    """
    Calls Qt's 'bool QMetaAssociation::canSetMappedAtKey() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qmetaassociation.html#canSetMappedAtKey
    """
    #  bool QMetaAssociation::canSetMappedAtKey() const
    return self.uglySide.call(
        'ritual_ZNK16QMetaAssociation17canSetMappedAtKeyEv',
    )

  def canGetKeyAtIterator(self) -> bool:
    """
    Calls Qt's 'bool QMetaAssociation::canGetKeyAtIterator() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qmetaassociation.html#canGetKeyAtIterator
    """
    #  bool QMetaAssociation::canGetKeyAtIterator() const
    return self.uglySide.call(
        'ritual_ZNK16QMetaAssociation19canGetKeyAtIteratorEv',
    )

  def canGetKeyAtConstIterator(self) -> bool:
    """
    Calls Qt's 'bool QMetaAssociation::canGetKeyAtConstIterator() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qmetaassociation.html#canGetKeyAtConstIterator
    """
    #  bool QMetaAssociation::canGetKeyAtConstIterator() const
    return self.uglySide.call(
        'ritual_ZNK16QMetaAssociation24canGetKeyAtConstIteratorEv',
    )

  def canGetMappedAtIterator(self) -> bool:
    """
    Calls Qt's 'bool QMetaAssociation::canGetMappedAtIterator() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qmetaassociation.html#canGetMappedAtIterator
    """
    #  bool QMetaAssociation::canGetMappedAtIterator() const
    return self.uglySide.call(
        'ritual_ZNK16QMetaAssociation22canGetMappedAtIteratorEv',
    )

  def canGetMappedAtConstIterator(self) -> bool:
    """
    Calls Qt's 'bool QMetaAssociation::canGetMappedAtConstIterator() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qmetaassociation.html#canGetMappedAtConstIterator
    """
    #  bool QMetaAssociation::canGetMappedAtConstIterator() const
    return self.uglySide.call(
        'ritual_ZNK16QMetaAssociation27canGetMappedAtConstIteratorEv',
    )

  def canSetMappedAtIterator(self) -> bool:
    """
    Calls Qt's 'bool QMetaAssociation::canSetMappedAtIterator() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qmetaassociation.html#canSetMappedAtIterator
    """
    #  bool QMetaAssociation::canSetMappedAtIterator() const
    return self.uglySide.call(
        'ritual_ZNK16QMetaAssociation22canSetMappedAtIteratorEv',
    )

  def canCreateIteratorAtKey(self) -> bool:
    """
    Calls Qt's 'bool QMetaAssociation::canCreateIteratorAtKey() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qmetaassociation.html#canCreateIteratorAtKey
    """
    #  bool QMetaAssociation::canCreateIteratorAtKey() const
    return self.uglySide.call(
        'ritual_ZNK16QMetaAssociation22canCreateIteratorAtKeyEv',
    )

  @overload(object, object)
  def createIteratorAtKey(
      self,
      container: object,
      key: object,
  ) -> Optional[int]:
    """
    Calls Qt's 'void *QMetaAssociation::createIteratorAtKey(void *container,
    const void *key) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qmetaassociation.html#createIteratorAtKey

    Parameters
    ----------

    container : object
      The address of a container Qt made, as an int, as 'data()' of a
      QVariant holding one gives one: Qt reads and changes it by code of its
      own without a look, so memory of Python is refused. An int is passed on
      as it is, as in C++. None is refused: Qt reads there without a look.

    key : object
      Memory Qt reads as a key of 'keyMetaType()', without a look. For a type
      of plain values (numbers, QPoint, QSize, a pointer...): any object with
      the buffer protocol, as bytes, a bytearray, a memoryview or an
      array.array, of at least 'sizeOf()' bytes of the type; a smaller one is
      refused. For a type Qt copies, moves and removes by code of its own
      (QString, QList...), only the address of one Qt made is taken, as an
      int ('QMetaType.create()' gives one), and memory of Python is refused.
      An int is taken as an address and passed on as it is, as in C++. None
      is refused: Qt reads there without a look.

    Returns
    -------

    Optional[int]
      The address Qt gave back, a 'void *', as a number; None when Qt gave
      back no address.

    Raises
    ------

    TypeError
      Memory of Python where Qt takes a container or an iterator it made, or
      an object of a type it copies, moves and removes by code of its own, or
      of a type Qt does not know: only an address Qt gave is taken there.

    ValueError
      The memory holds fewer bytes than the type, or None is given where Qt
      reads or writes it without a look.
    """
    #  void *QMetaAssociation::createIteratorAtKey(void *container, const
    #      void *key) const
    container = self._memoryOf(container, None, True)
    key = self._memoryOf(key, None, False)
    self._cuteContainer(container, 'QMetaAssociation::createIteratorAtKey')
    self.keyMetaType()._cuteHeld(
        key, 'QMetaAssociation::createIteratorAtKey', 'key', False)
    return self.uglySide.call(
        'ritual_ZNK16QMetaAssociation19createIteratorAtKeyEPvPKv',
        container[0], key[0],
    )

  def canCreateConstIteratorAtKey(self) -> bool:
    """
    Calls Qt's 'bool QMetaAssociation::canCreateConstIteratorAtKey() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qmetaassociation.html#canCreateConstIteratorAtKey
    """
    #  bool QMetaAssociation::canCreateConstIteratorAtKey() const
    return self.uglySide.call(
        'ritual_ZNK16QMetaAssociation27canCreateConstIteratorAtKeyEv',
    )

  @overload(object, object)
  def createConstIteratorAtKey(
      self,
      container: object,
      key: object,
  ) -> Optional[int]:
    """
    Calls Qt's 'void *QMetaAssociation::createConstIteratorAtKey(const void
    *container, const void *key) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qmetaassociation.html#createConstIteratorAtKey

    Parameters
    ----------

    container : object
      The address of a container Qt made, as an int, as 'data()' of a
      QVariant holding one gives one: Qt reads and changes it by code of its
      own without a look, so memory of Python is refused. An int is passed on
      as it is, as in C++. None is refused: Qt reads there without a look.

    key : object
      Memory Qt reads as a key of 'keyMetaType()', without a look. For a type
      of plain values (numbers, QPoint, QSize, a pointer...): any object with
      the buffer protocol, as bytes, a bytearray, a memoryview or an
      array.array, of at least 'sizeOf()' bytes of the type; a smaller one is
      refused. For a type Qt copies, moves and removes by code of its own
      (QString, QList...), only the address of one Qt made is taken, as an
      int ('QMetaType.create()' gives one), and memory of Python is refused.
      An int is taken as an address and passed on as it is, as in C++. None
      is refused: Qt reads there without a look.

    Returns
    -------

    Optional[int]
      The address Qt gave back, a 'void *', as a number; None when Qt gave
      back no address.

    Raises
    ------

    TypeError
      Memory of Python where Qt takes a container or an iterator it made, or
      an object of a type it copies, moves and removes by code of its own, or
      of a type Qt does not know: only an address Qt gave is taken there.

    ValueError
      The memory holds fewer bytes than the type, or None is given where Qt
      reads or writes it without a look.
    """
    #  void *QMetaAssociation::createConstIteratorAtKey(const void
    #      *container, const void *key) const
    container = self._memoryOf(container, None, False)
    key = self._memoryOf(key, None, False)
    self._cuteContainer(
        container, 'QMetaAssociation::createConstIteratorAtKey')
    self.keyMetaType()._cuteHeld(
        key, 'QMetaAssociation::createConstIteratorAtKey', 'key', False)
    return self.uglySide.call(
        'ritual_ZNK16QMetaAssociation24createConstIteratorAtKeyEPKvS1_',
        container[0], key[0],
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(object, object, object)
  def setMappedAtKey(
      self,
      container: object,
      key: object,
      mapped: object,
  ) -> None:
    """
    Calls Qt's 'void QMetaAssociation::setMappedAtKey(void *container, const
    void *key, const void *mapped) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qmetaassociation.html#setMappedAtKey

    Parameters
    ----------

    container : object
      The address of a container Qt made, as an int, as 'data()' of a
      QVariant holding one gives one: Qt reads and changes it by code of its
      own without a look, so memory of Python is refused. An int is passed on
      as it is, as in C++. None is refused: Qt reads there without a look.

    key : object
      Memory Qt reads as a key of 'keyMetaType()', without a look. For a type
      of plain values (numbers, QPoint, QSize, a pointer...): any object with
      the buffer protocol, as bytes, a bytearray, a memoryview or an
      array.array, of at least 'sizeOf()' bytes of the type; a smaller one is
      refused. For a type Qt copies, moves and removes by code of its own
      (QString, QList...), only the address of one Qt made is taken, as an
      int ('QMetaType.create()' gives one), and memory of Python is refused.
      An int is taken as an address and passed on as it is, as in C++. None
      is refused: Qt reads there without a look.

    mapped : object
      Memory Qt reads as a value of 'mappedMetaType()', without a look. For a
      type of plain values (numbers, QPoint, QSize, a pointer...): any object
      with the buffer protocol, as bytes, a bytearray, a memoryview or an
      array.array, of at least 'sizeOf()' bytes of the type; a smaller one is
      refused. For a type Qt copies, moves and removes by code of its own
      (QString, QList...), only the address of one Qt made is taken, as an
      int ('QMetaType.create()' gives one), and memory of Python is refused.
      An int is taken as an address and passed on as it is, as in C++. None
      is refused: Qt reads there without a look.

    Raises
    ------

    TypeError
      Memory of Python where Qt takes a container or an iterator it made, or
      an object of a type it copies, moves and removes by code of its own, or
      of a type Qt does not know: only an address Qt gave is taken there.

    ValueError
      The memory holds fewer bytes than the type, or None is given where Qt
      reads or writes it without a look.
    """
    #  void QMetaAssociation::setMappedAtKey(void *container, const void
    #      *key, const void *mapped) const
    container = self._memoryOf(container, None, True)
    key = self._memoryOf(key, None, False)
    mapped = self._memoryOf(mapped, None, False)
    self._cuteContainer(container, 'QMetaAssociation::setMappedAtKey')
    self.keyMetaType()._cuteHeld(
        key, 'QMetaAssociation::setMappedAtKey', 'key', False)
    self.mappedMetaType()._cuteHeld(
        mapped, 'QMetaAssociation::setMappedAtKey', 'mapped', False)
    self.uglySide.call(
        'ritual_ZNK16QMetaAssociation14setMappedAtKeyEPvPKvS2_',
        container[0], key[0], mapped[0],
    )

  @overload(object, object)
  def setMappedAtIterator(self, iterator: object, mapped: object) -> None:
    """
    Calls Qt's 'void QMetaAssociation::setMappedAtIterator(const void
    *iterator, const void *mapped) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qmetaassociation.html#setMappedAtIterator

    Parameters
    ----------

    iterator : object
      The address of an iterator Qt made, as an int, as 'begin()' or 'end()'
      gives one: Qt reads and changes it by code of its own without a look,
      so memory of Python is refused. An int is passed on as it is, as in
      C++. None is refused: Qt reads there without a look.

    mapped : object
      Memory Qt reads as a value of 'mappedMetaType()', without a look. For a
      type of plain values (numbers, QPoint, QSize, a pointer...): any object
      with the buffer protocol, as bytes, a bytearray, a memoryview or an
      array.array, of at least 'sizeOf()' bytes of the type; a smaller one is
      refused. For a type Qt copies, moves and removes by code of its own
      (QString, QList...), only the address of one Qt made is taken, as an
      int ('QMetaType.create()' gives one), and memory of Python is refused.
      An int is taken as an address and passed on as it is, as in C++. None
      is refused: Qt reads there without a look.

    Raises
    ------

    TypeError
      Memory of Python where Qt takes a container or an iterator it made, or
      an object of a type it copies, moves and removes by code of its own, or
      of a type Qt does not know: only an address Qt gave is taken there.

    ValueError
      The memory holds fewer bytes than the type, or None is given where Qt
      reads or writes it without a look.
    """
    #  void QMetaAssociation::setMappedAtIterator(const void *iterator, const
    #      void *mapped) const
    iterator = self._memoryOf(iterator, None, False)
    mapped = self._memoryOf(mapped, None, False)
    self._cuteIterator(iterator, 'QMetaAssociation::setMappedAtIterator')
    self.mappedMetaType()._cuteHeld(
        mapped, 'QMetaAssociation::setMappedAtIterator', 'mapped', False)
    self.uglySide.call(
        'ritual_ZNK16QMetaAssociation19setMappedAtIteratorEPKvS1_',
        iterator[0], mapped[0],
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QMetaAssociation:
    """
    Gives a new QMetaAssociation made by Qt's copy constructor: a C++
    QMetaAssociation of its own, which Python owns, holding what this one
    holds.
    """
    return QMetaAssociation(self)

  def __deepcopy__(self, memo: dict) -> QMetaAssociation:
    """As '__copy__': C++ copies a QMetaAssociation whole."""
    return QMetaAssociation(self)

  @overload(THIS)
  def __eq__(self, rhs: QMetaAssociation) -> bool:
    """
    Calls Qt's 'bool operator==(const QMetaAssociation &lhs, const
    QMetaAssociation &rhs)'.

    Qt's own words: https://doc.qt.io/qt-6/qmetaassociation.html#operator==

    Parameters
    ----------

    rhs : QMetaAssociation
      Passed on as a value: Qt reads the C++ QMetaAssociation, which stays
      Python's own.
    """
    #  bool operator==(const QMetaAssociation &lhs, const QMetaAssociation
    #      &rhs)
    return Rituals.callFrom(
        'QtCore', 'ritual_ZeqRK16QMetaAssociationS1_',
        self._valueOf(self), self._valueOf(rhs),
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
  def __ne__(self, rhs: QMetaAssociation) -> bool:
    """
    Calls Qt's 'bool operator!=(const QMetaAssociation &lhs, const
    QMetaAssociation &rhs)'.

    Qt's own words: https://doc.qt.io/qt-6/qmetaassociation.html#operator!=

    Parameters
    ----------

    rhs : QMetaAssociation
      Passed on as a value: Qt reads the C++ QMetaAssociation, which stays
      Python's own.
    """
    #  bool operator!=(const QMetaAssociation &lhs, const QMetaAssociation
    #      &rhs)
    return Rituals.callFrom(
        'QtCore', 'ritual_ZneRK16QMetaAssociationS1_',
        self._valueOf(self), self._valueOf(rhs),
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
    Notes what was given, for Qt's 'QMetaAssociation::QMetaAssociation()',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qmetaassociation.html#QMetaAssociation
    """
    #  QMetaAssociation::QMetaAssociation()
    self._noteCreation(QMetaAssociation, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN16QMetaAssociationC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QMetaAssociation) -> None:
    """
    Calls Qt's 'QMetaAssociation::QMetaAssociation(const QMetaAssociation
    &other)' at once, as C++ does: Qt reads what it is handed as it is now.

    Qt's own words:
    https://doc.qt.io/qt-6/qmetaassociation.html#QMetaAssociation

    Parameters
    ----------

    other : QMetaAssociation
      Passed on as a value: Qt reads the C++ QMetaAssociation, which stays
      Python's own.
    """
    #  QMetaAssociation::QMetaAssociation(const QMetaAssociation &other)
    self._noteCreation(QMetaAssociation, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN16QMetaAssociationC1ERKS_', self._valueOf(other),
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

  @overload(object, object)
  def insertKey(self, container: object, key: object) -> None:
    """
    Calls Qt's 'void QMetaAssociation::insertKey(void *container, const void
    *key) const'.

    Qt's own words: https://doc.qt.io/qt-6/qmetaassociation.html#insertKey

    Parameters
    ----------

    container : object
      The address of a container Qt made, as an int, as 'data()' of a
      QVariant holding one gives one: Qt reads and changes it by code of its
      own without a look, so memory of Python is refused. An int is passed on
      as it is, as in C++. None is refused: Qt reads there without a look.

    key : object
      Memory Qt reads as a key of 'keyMetaType()', without a look. For a type
      of plain values (numbers, QPoint, QSize, a pointer...): any object with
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
      Memory of Python where Qt takes a container or an iterator it made, or
      an object of a type it copies, moves and removes by code of its own, or
      of a type Qt does not know: only an address Qt gave is taken there.

    ValueError
      The memory holds fewer bytes than the type, or None is given where Qt
      reads or writes it without a look.
    """
    #  void QMetaAssociation::insertKey(void *container, const void *key)
    #      const
    container = self._memoryOf(container, None, True)
    key = self._memoryOf(key, None, False)
    self._cuteContainer(container, 'QMetaAssociation::insertKey')
    self.keyMetaType()._cuteHeld(
        key, 'QMetaAssociation::insertKey', 'key', False)
    self.uglySide.call(
        'ritual_ZNK16QMetaAssociation9insertKeyEPvPKv', container[0], key[0],
    )

  @overload(object, object)
  def removeKey(self, container: object, key: object) -> None:
    """
    Calls Qt's 'void QMetaAssociation::removeKey(void *container, const void
    *key) const'.

    Qt's own words: https://doc.qt.io/qt-6/qmetaassociation.html#removeKey

    Parameters
    ----------

    container : object
      The address of a container Qt made, as an int, as 'data()' of a
      QVariant holding one gives one: Qt reads and changes it by code of its
      own without a look, so memory of Python is refused. An int is passed on
      as it is, as in C++. None is refused: Qt reads there without a look.

    key : object
      Memory Qt reads as a key of 'keyMetaType()', without a look. For a type
      of plain values (numbers, QPoint, QSize, a pointer...): any object with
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
      Memory of Python where Qt takes a container or an iterator it made, or
      an object of a type it copies, moves and removes by code of its own, or
      of a type Qt does not know: only an address Qt gave is taken there.

    ValueError
      The memory holds fewer bytes than the type, or None is given where Qt
      reads or writes it without a look.
    """
    #  void QMetaAssociation::removeKey(void *container, const void *key)
    #      const
    container = self._memoryOf(container, None, True)
    key = self._memoryOf(key, None, False)
    self._cuteContainer(container, 'QMetaAssociation::removeKey')
    self.keyMetaType()._cuteHeld(
        key, 'QMetaAssociation::removeKey', 'key', False)
    self.uglySide.call(
        'ritual_ZNK16QMetaAssociation9removeKeyEPvPKv', container[0], key[0],
    )

  @overload(object, object, object)
  def mappedAtKey(
      self,
      container: object,
      key: object,
      mapped: object,
  ) -> None:
    """
    Calls Qt's 'void QMetaAssociation::mappedAtKey(const void *container,
    const void *key, void *mapped) const'.

    Qt's own words: https://doc.qt.io/qt-6/qmetaassociation.html#mappedAtKey

    Parameters
    ----------

    container : object
      The address of a container Qt made, as an int, as 'data()' of a
      QVariant holding one gives one: Qt reads and changes it by code of its
      own without a look, so memory of Python is refused. An int is passed on
      as it is, as in C++. None is refused: Qt reads there without a look.

    key : object
      Memory Qt reads as a key of 'keyMetaType()', without a look. For a type
      of plain values (numbers, QPoint, QSize, a pointer...): any object with
      the buffer protocol, as bytes, a bytearray, a memoryview or an
      array.array, of at least 'sizeOf()' bytes of the type; a smaller one is
      refused. For a type Qt copies, moves and removes by code of its own
      (QString, QList...), only the address of one Qt made is taken, as an
      int ('QMetaType.create()' gives one), and memory of Python is refused.
      An int is taken as an address and passed on as it is, as in C++. None
      is refused: Qt reads there without a look.

    mapped : object
      Memory Qt writes into, without a look, as a value of 'mappedMetaType()'
      that is there. For a type of plain values (numbers, QPoint, QSize, a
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
      Memory of Python where Qt takes a container or an iterator it made, or
      an object of a type it copies, moves and removes by code of its own, or
      of a type Qt does not know: only an address Qt gave is taken there.

    ValueError
      The memory holds fewer bytes than the type, or None is given where Qt
      reads or writes it without a look.
    """
    #  void QMetaAssociation::mappedAtKey(const void *container, const void
    #      *key, void *mapped) const
    container = self._memoryOf(container, None, False)
    key = self._memoryOf(key, None, False)
    mapped = self._memoryOf(mapped, None, True)
    self._cuteContainer(container, 'QMetaAssociation::mappedAtKey')
    self.keyMetaType()._cuteHeld(
        key, 'QMetaAssociation::mappedAtKey', 'key', False)
    self.mappedMetaType()._cuteHeld(
        mapped, 'QMetaAssociation::mappedAtKey', 'mapped', False)
    self.uglySide.call(
        'ritual_ZNK16QMetaAssociation11mappedAtKeyEPKvS1_Pv',
        container[0], key[0], mapped[0],
    )

  @overload(object, object)
  def keyAtIterator(self, iterator: object, key: object) -> None:
    """
    Calls Qt's 'void QMetaAssociation::keyAtIterator(const void *iterator,
    void *key) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qmetaassociation.html#keyAtIterator

    Parameters
    ----------

    iterator : object
      The address of an iterator Qt made, as an int, as 'begin()' or 'end()'
      gives one: Qt reads and changes it by code of its own without a look,
      so memory of Python is refused. An int is passed on as it is, as in
      C++. None is refused: Qt reads there without a look.

    key : object
      Memory Qt writes into, without a look, as a key of 'keyMetaType()' that
      is there. For a type of plain values (numbers, QPoint, QSize, a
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
      Memory of Python where Qt takes a container or an iterator it made, or
      an object of a type it copies, moves and removes by code of its own, or
      of a type Qt does not know: only an address Qt gave is taken there.

    ValueError
      The memory holds fewer bytes than the type, or None is given where Qt
      reads or writes it without a look.
    """
    #  void QMetaAssociation::keyAtIterator(const void *iterator, void *key)
    #      const
    iterator = self._memoryOf(iterator, None, False)
    key = self._memoryOf(key, None, True)
    self._cuteIterator(iterator, 'QMetaAssociation::keyAtIterator')
    self.keyMetaType()._cuteHeld(
        key, 'QMetaAssociation::keyAtIterator', 'key', False)
    self.uglySide.call(
        'ritual_ZNK16QMetaAssociation13keyAtIteratorEPKvPv',
        iterator[0], key[0],
    )

  @overload(object, object)
  def keyAtConstIterator(self, iterator: object, key: object) -> None:
    """
    Calls Qt's 'void QMetaAssociation::keyAtConstIterator(const void
    *iterator, void *key) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qmetaassociation.html#keyAtConstIterator

    Parameters
    ----------

    iterator : object
      The address of an iterator Qt made, as an int, as 'begin()' or 'end()'
      gives one: Qt reads and changes it by code of its own without a look,
      so memory of Python is refused. An int is passed on as it is, as in
      C++. None is refused: Qt reads there without a look.

    key : object
      Memory Qt writes into, without a look, as a key of 'keyMetaType()' that
      is there. For a type of plain values (numbers, QPoint, QSize, a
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
      Memory of Python where Qt takes a container or an iterator it made, or
      an object of a type it copies, moves and removes by code of its own, or
      of a type Qt does not know: only an address Qt gave is taken there.

    ValueError
      The memory holds fewer bytes than the type, or None is given where Qt
      reads or writes it without a look.
    """
    #  void QMetaAssociation::keyAtConstIterator(const void *iterator, void
    #      *key) const
    iterator = self._memoryOf(iterator, None, False)
    key = self._memoryOf(key, None, True)
    self._cuteIterator(iterator, 'QMetaAssociation::keyAtConstIterator')
    self.keyMetaType()._cuteHeld(
        key, 'QMetaAssociation::keyAtConstIterator', 'key', False)
    self.uglySide.call(
        'ritual_ZNK16QMetaAssociation18keyAtConstIteratorEPKvPv',
        iterator[0], key[0],
    )

  @overload(object, object)
  def mappedAtIterator(self, iterator: object, mapped: object) -> None:
    """
    Calls Qt's 'void QMetaAssociation::mappedAtIterator(const void *iterator,
    void *mapped) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qmetaassociation.html#mappedAtIterator

    Parameters
    ----------

    iterator : object
      The address of an iterator Qt made, as an int, as 'begin()' or 'end()'
      gives one: Qt reads and changes it by code of its own without a look,
      so memory of Python is refused. An int is passed on as it is, as in
      C++. None is refused: Qt reads there without a look.

    mapped : object
      Memory Qt writes into, without a look, as a value of 'mappedMetaType()'
      that is there. For a type of plain values (numbers, QPoint, QSize, a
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
      Memory of Python where Qt takes a container or an iterator it made, or
      an object of a type it copies, moves and removes by code of its own, or
      of a type Qt does not know: only an address Qt gave is taken there.

    ValueError
      The memory holds fewer bytes than the type, or None is given where Qt
      reads or writes it without a look.
    """
    #  void QMetaAssociation::mappedAtIterator(const void *iterator, void
    #      *mapped) const
    iterator = self._memoryOf(iterator, None, False)
    mapped = self._memoryOf(mapped, None, True)
    self._cuteIterator(iterator, 'QMetaAssociation::mappedAtIterator')
    self.mappedMetaType()._cuteHeld(
        mapped, 'QMetaAssociation::mappedAtIterator', 'mapped', False)
    self.uglySide.call(
        'ritual_ZNK16QMetaAssociation16mappedAtIteratorEPKvPv',
        iterator[0], mapped[0],
    )

  @overload(object, object)
  def mappedAtConstIterator(self, iterator: object, mapped: object) -> None:
    """
    Calls Qt's 'void QMetaAssociation::mappedAtConstIterator(const void
    *iterator, void *mapped) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qmetaassociation.html#mappedAtConstIterator

    Parameters
    ----------

    iterator : object
      The address of an iterator Qt made, as an int, as 'begin()' or 'end()'
      gives one: Qt reads and changes it by code of its own without a look,
      so memory of Python is refused. An int is passed on as it is, as in
      C++. None is refused: Qt reads there without a look.

    mapped : object
      Memory Qt writes into, without a look, as a value of 'mappedMetaType()'
      that is there. For a type of plain values (numbers, QPoint, QSize, a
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
      Memory of Python where Qt takes a container or an iterator it made, or
      an object of a type it copies, moves and removes by code of its own, or
      of a type Qt does not know: only an address Qt gave is taken there.

    ValueError
      The memory holds fewer bytes than the type, or None is given where Qt
      reads or writes it without a look.
    """
    #  void QMetaAssociation::mappedAtConstIterator(const void *iterator,
    #      void *mapped) const
    iterator = self._memoryOf(iterator, None, False)
    mapped = self._memoryOf(mapped, None, True)
    self._cuteIterator(iterator, 'QMetaAssociation::mappedAtConstIterator')
    self.mappedMetaType()._cuteHeld(
        mapped, 'QMetaAssociation::mappedAtConstIterator', 'mapped', False)
    self.uglySide.call(
        'ritual_ZNK16QMetaAssociation21mappedAtConstIteratorEPKvPv',
        iterator[0], mapped[0],
    )

  @staticmethod
  @overload(type)
  def fromContainer(kind: type) -> QMetaAssociation:
    """
    Gives what Qt's meta-type system knows of a specialization of a map or
    of a set as an association, as Qt's template 'QMetaAssociation
    QMetaAssociation::fromContainer<C>()':
    'fromContainer<QMap<QString, QVariant>>()' is
    'fromContainer(QMap[str, QVariant])'. A set has keys and no values:
    'fromContainer(QSet[QUrl])'. Written by hand: a template is
    no single function the generator can call; it stands on the ritual
    of the specialization ('ritual_map_meta_association_...'), which the
    compiler fills in as in C++; see MetaTypeExpert.

    Qt's own words:
    https://doc.qt.io/qt-6/qmetaassociation.html#fromContainer

    Parameters
    ----------

    kind : type
      The specialization.

    Returns
    -------

    QMetaAssociation
      A new cute QMetaAssociation. Python owns it.

    Raises
    ------

    TypeError
      'kind' is no specialization of a map or a set.
    """
    rituals = getattr(kind, '__map_rituals__', None) or getattr(
        kind, '__set_rituals__', None)
    if not rituals:
      infoSpec = """'%s' is no specialization of a map or a set of Qt."""
      raise TypeError(' '.join((infoSpec % kind.__name__).split()))
    ritualName = CuteContainer.getMetaRitual(
        rituals['make'], 'meta_association')
    address = Rituals.callFrom(kind._getPartName(), ritualName)
    return QMetaAssociation._cuteOwning(address)
