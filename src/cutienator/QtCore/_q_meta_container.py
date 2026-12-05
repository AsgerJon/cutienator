"""
QMetaContainer binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCore/qmetacontainer.h, Qt 6.12.0. Changes made here are lost.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals
from . import QtMetaContainerPrivate

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QMetaContainer(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QMetaContainer: a plain Python object standing in
  front of one C++ QMetaContainer.

  C++ hands a QMetaContainer around as a copy, so every C++ QMetaContainer
  behind a cute one is Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QMetaContainer that has a ritual and that Python can
  call so far, 24 names in all: 'hasInputIterator', 'hasForwardIterator',
  'hasBidirectionalIterator', 'hasRandomAccessIterator', 'hasSize', 'size',
  'canClear', 'clear', 'hasIterator', 'begin', 'end', 'destroyIterator',
  'compareIterator', 'copyIterator', 'advanceIterator', 'diffIterator',
  'hasConstIterator', 'constBegin', 'constEnd', 'destroyConstIterator',
  'compareConstIterator', 'copyConstIterator', 'advanceConstIterator',
  'diffConstIterator'. It can be made from Python, in 3 ways; see '__init__'.
  The data members of Qt's QMetaContainer that Python can read are
  attributes, 1 in all: 'd_ptr'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QMetaContainer::~QMetaContainer()': the destructor: Python removes
    its C++ QMetaContainer by it, and has no other use for it.

  What to expect
  --------------

  - The C++ QMetaContainer is created at the first use, not by
    'QMetaContainer(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QMetaContainer back gives a copy the ritual made for
    Python, in a new cute QMetaContainer.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QMetaContainer'

  #  Qt's '~QMetaContainer()'. Naming it makes this a value class: Python
  #  owns every C++ QMetaContainer behind a cute one, and removes it by this
  #  ritual.
  __delete_ritual__ = 'ritual_ZN14QMetaContainerD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QMetaContainer, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  d_ptr = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @d_ptr.GET
  def _getD_ptr(
      self,
  ) -> Optional[QtMetaContainerPrivate.QMetaContainerInterface]:
    """
    Reads Qt's data member 'const
    QtMetaContainerPrivate::QMetaContainerInterface * QMetaContainer::d_ptr'.
    """
    #  reads the data member const
    #      QtMetaContainerPrivate::QMetaContainerInterface *
    #      QMetaContainer::d_ptr
    address = self.uglySide.call('ritual_get_14QMetaContainer5d_ptr')
    return QtMetaContainerPrivate.QMetaContainerInterface._cuteAt(address)

  def hasInputIterator(self) -> bool:
    """
    Calls Qt's 'bool QMetaContainer::hasInputIterator() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qmetacontainer.html#hasInputIterator
    """
    #  bool QMetaContainer::hasInputIterator() const
    return self.uglySide.call(
        'ritual_ZNK14QMetaContainer16hasInputIteratorEv',
    )

  def hasForwardIterator(self) -> bool:
    """
    Calls Qt's 'bool QMetaContainer::hasForwardIterator() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qmetacontainer.html#hasForwardIterator
    """
    #  bool QMetaContainer::hasForwardIterator() const
    return self.uglySide.call(
        'ritual_ZNK14QMetaContainer18hasForwardIteratorEv',
    )

  def hasBidirectionalIterator(self) -> bool:
    """
    Calls Qt's 'bool QMetaContainer::hasBidirectionalIterator() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qmetacontainer.html#hasBidirectionalIterator
    """
    #  bool QMetaContainer::hasBidirectionalIterator() const
    return self.uglySide.call(
        'ritual_ZNK14QMetaContainer24hasBidirectionalIteratorEv',
    )

  def hasRandomAccessIterator(self) -> bool:
    """
    Calls Qt's 'bool QMetaContainer::hasRandomAccessIterator() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qmetacontainer.html#hasRandomAccessIterator
    """
    #  bool QMetaContainer::hasRandomAccessIterator() const
    return self.uglySide.call(
        'ritual_ZNK14QMetaContainer23hasRandomAccessIteratorEv',
    )

  def hasSize(self) -> bool:
    """
    Calls Qt's 'bool QMetaContainer::hasSize() const'.

    Qt's own words: https://doc.qt.io/qt-6/qmetacontainer.html#hasSize
    """
    #  bool QMetaContainer::hasSize() const
    return self.uglySide.call('ritual_ZNK14QMetaContainer7hasSizeEv')

  @overload(object)
  def size(self, container: object) -> int:
    """
    Calls Qt's 'qsizetype QMetaContainer::size(const void *container) const'.

    Qt's own words: https://doc.qt.io/qt-6/qmetacontainer.html#size

    Parameters
    ----------

    container : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. An int is taken as an address
      and passed on as it is, and None as no address.
    """
    #  qsizetype QMetaContainer::size(const void *container) const
    container = self._memoryOf(container, None, False)
    return self.uglySide.call(
        'ritual_ZNK14QMetaContainer4sizeEPKv', container[0],
    )

  def canClear(self) -> bool:
    """
    Calls Qt's 'bool QMetaContainer::canClear() const'.

    Qt's own words: https://doc.qt.io/qt-6/qmetacontainer.html#canClear
    """
    #  bool QMetaContainer::canClear() const
    return self.uglySide.call('ritual_ZNK14QMetaContainer8canClearEv')

  def hasIterator(self) -> bool:
    """
    Calls Qt's 'bool QMetaContainer::hasIterator() const'.

    Qt's own words: https://doc.qt.io/qt-6/qmetacontainer.html#hasIterator
    """
    #  bool QMetaContainer::hasIterator() const
    return self.uglySide.call('ritual_ZNK14QMetaContainer11hasIteratorEv')

  @overload(object)
  def begin(self, container: object) -> Optional[int]:
    """
    Calls Qt's 'void *QMetaContainer::begin(void *container) const'.

    Qt's own words: https://doc.qt.io/qt-6/qmetacontainer.html#begin

    Parameters
    ----------

    container : object
      Memory Qt writes: a writable object with the buffer protocol, as a
      bytearray, a writable memoryview or an array.array, as large as Qt
      needs: Python cannot know how much Qt writes there. Qt is handed where
      it begins. An int is taken as an address and passed on as it is, and
      None as no address.

    Returns
    -------

    Optional[int]
      The address Qt gave back, a 'void *', as a number; None when Qt gave
      back no address.
    """
    #  void *QMetaContainer::begin(void *container) const
    container = self._memoryOf(container, None, True)
    return self.uglySide.call(
        'ritual_ZNK14QMetaContainer5beginEPv', container[0],
    )

  @overload(object)
  def end(self, container: object) -> Optional[int]:
    """
    Calls Qt's 'void *QMetaContainer::end(void *container) const'.

    Qt's own words: https://doc.qt.io/qt-6/qmetacontainer.html#end

    Parameters
    ----------

    container : object
      Memory Qt writes: a writable object with the buffer protocol, as a
      bytearray, a writable memoryview or an array.array, as large as Qt
      needs: Python cannot know how much Qt writes there. Qt is handed where
      it begins. An int is taken as an address and passed on as it is, and
      None as no address.

    Returns
    -------

    Optional[int]
      The address Qt gave back, a 'void *', as a number; None when Qt gave
      back no address.
    """
    #  void *QMetaContainer::end(void *container) const
    container = self._memoryOf(container, None, True)
    return self.uglySide.call(
        'ritual_ZNK14QMetaContainer3endEPv', container[0],
    )

  @overload(object, object)
  def compareIterator(self, i: object, j: object) -> bool:
    """
    Calls Qt's 'bool QMetaContainer::compareIterator(const void *i, const
    void *j) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qmetacontainer.html#compareIterator

    Parameters
    ----------

    i : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. An int is taken as an address
      and passed on as it is, and None as no address.

    j : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. An int is taken as an address
      and passed on as it is, and None as no address.
    """
    #  bool QMetaContainer::compareIterator(const void *i, const void *j)
    #      const
    i = self._memoryOf(i, None, False)
    j = self._memoryOf(j, None, False)
    return self.uglySide.call(
        'ritual_ZNK14QMetaContainer15compareIteratorEPKvS1_', i[0], j[0],
    )

  @overload(object, object)
  def diffIterator(self, i: object, j: object) -> int:
    """
    Calls Qt's 'qsizetype QMetaContainer::diffIterator(const void *i, const
    void *j) const'.

    Qt's own words: https://doc.qt.io/qt-6/qmetacontainer.html#diffIterator

    Parameters
    ----------

    i : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. An int is taken as an address
      and passed on as it is, and None as no address.

    j : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. An int is taken as an address
      and passed on as it is, and None as no address.
    """
    #  qsizetype QMetaContainer::diffIterator(const void *i, const void *j)
    #      const
    i = self._memoryOf(i, None, False)
    j = self._memoryOf(j, None, False)
    return self.uglySide.call(
        'ritual_ZNK14QMetaContainer12diffIteratorEPKvS1_', i[0], j[0],
    )

  def hasConstIterator(self) -> bool:
    """
    Calls Qt's 'bool QMetaContainer::hasConstIterator() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qmetacontainer.html#hasConstIterator
    """
    #  bool QMetaContainer::hasConstIterator() const
    return self.uglySide.call(
        'ritual_ZNK14QMetaContainer16hasConstIteratorEv',
    )

  @overload(object)
  def constBegin(self, container: object) -> Optional[int]:
    """
    Calls Qt's 'void *QMetaContainer::constBegin(const void *container)
    const'.

    Qt's own words: https://doc.qt.io/qt-6/qmetacontainer.html#constBegin

    Parameters
    ----------

    container : object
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
    #  void *QMetaContainer::constBegin(const void *container) const
    container = self._memoryOf(container, None, False)
    return self.uglySide.call(
        'ritual_ZNK14QMetaContainer10constBeginEPKv', container[0],
    )

  @overload(object)
  def constEnd(self, container: object) -> Optional[int]:
    """
    Calls Qt's 'void *QMetaContainer::constEnd(const void *container) const'.

    Qt's own words: https://doc.qt.io/qt-6/qmetacontainer.html#constEnd

    Parameters
    ----------

    container : object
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
    #  void *QMetaContainer::constEnd(const void *container) const
    container = self._memoryOf(container, None, False)
    return self.uglySide.call(
        'ritual_ZNK14QMetaContainer8constEndEPKv', container[0],
    )

  @overload(object, object)
  def compareConstIterator(self, i: object, j: object) -> bool:
    """
    Calls Qt's 'bool QMetaContainer::compareConstIterator(const void *i,
    const void *j) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qmetacontainer.html#compareConstIterator

    Parameters
    ----------

    i : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. An int is taken as an address
      and passed on as it is, and None as no address.

    j : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. An int is taken as an address
      and passed on as it is, and None as no address.
    """
    #  bool QMetaContainer::compareConstIterator(const void *i, const void
    #      *j) const
    i = self._memoryOf(i, None, False)
    j = self._memoryOf(j, None, False)
    return self.uglySide.call(
        'ritual_ZNK14QMetaContainer20compareConstIteratorEPKvS1_',
        i[0], j[0],
    )

  @overload(object, object)
  def diffConstIterator(self, i: object, j: object) -> int:
    """
    Calls Qt's 'qsizetype QMetaContainer::diffConstIterator(const void *i,
    const void *j) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qmetacontainer.html#diffConstIterator

    Parameters
    ----------

    i : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. An int is taken as an address
      and passed on as it is, and None as no address.

    j : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. An int is taken as an address
      and passed on as it is, and None as no address.
    """
    #  qsizetype QMetaContainer::diffConstIterator(const void *i, const void
    #      *j) const
    i = self._memoryOf(i, None, False)
    j = self._memoryOf(j, None, False)
    return self.uglySide.call(
        'ritual_ZNK14QMetaContainer17diffConstIteratorEPKvS1_', i[0], j[0],
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @d_ptr.SET
  def _setD_ptr(
      self,
      value: QtMetaContainerPrivate.QMetaContainerInterface,
  ) -> None:
    """
    Writes Qt's data member 'const
    QtMetaContainerPrivate::QMetaContainerInterface * QMetaContainer::d_ptr'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (QtMetaContainerPrivate.QMetaContainerInterface, NoneType)):
      raise TypeException(
          'd_ptr', value, QtMetaContainerPrivate.QMetaContainerInterface, NoneType)
    #  writes the data member const
    #      QtMetaContainerPrivate::QMetaContainerInterface *
    #      QMetaContainer::d_ptr
    self.uglySide.call(
        'ritual_set_14QMetaContainer5d_ptr', self._addressOf(value),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QMetaContainer:
    """
    Gives a new QMetaContainer made by Qt's copy constructor: a C++
    QMetaContainer of its own, which Python owns, holding what this one
    holds.
    """
    return QMetaContainer(self)

  def __deepcopy__(self, memo: dict) -> QMetaContainer:
    """As '__copy__': C++ copies a QMetaContainer whole."""
    return QMetaContainer(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'QMetaContainer::QMetaContainer()', which
    is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qmetacontainer.html#QMetaContainer
    """
    #  QMetaContainer::QMetaContainer()
    self._noteCreation(QMetaContainer, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN14QMetaContainerC1Ev',
    ))

  @overload(WAIT['QtMetaContainerPrivate.QMetaContainerInterface'])
  @overload(NoneType)
  def __init__(
      self,
      d: Optional[QtMetaContainerPrivate.QMetaContainerInterface],
  ) -> None:
    """
    Notes what was given, for Qt's 'QMetaContainer::QMetaContainer(const
    QtMetaContainerPrivate::QMetaContainerInterface *d)', which is called at
    the first use.

    Qt's own words: https://doc.qt.io/qt-6/qmetacontainer.html#QMetaContainer

    Parameters
    ----------

    d : Optional[QtMetaContainerPrivate.QMetaContainerInterface]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  QMetaContainer::QMetaContainer(const
    #      QtMetaContainerPrivate::QMetaContainerInterface *d)
    self._noteCreation(QMetaContainer, lambda: Rituals.callFrom(
        'QtCore',
        'ritual_ZN14QMetaContainerC1EPKN22QtMetaContainerPrivate23QMetaCont'
        'ainerInterfaceE',
        self._addressOf(d),
    ))

  @overload(THIS)
  def __init__(self, other: QMetaContainer) -> None:
    """
    Notes what was given, for Qt's 'QMetaContainer::QMetaContainer(const
    QMetaContainer &other)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qmetacontainer.html#QMetaContainer

    Parameters
    ----------

    other : QMetaContainer
      Passed on as a value: Qt reads the C++ QMetaContainer, which stays
      Python's own.
    """
    #  QMetaContainer::QMetaContainer(const QMetaContainer &other)
    self._noteCreation(QMetaContainer, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN14QMetaContainerC1ERKS_', self._valueOf(other),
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

  @overload(object)
  def clear(self, container: object) -> None:
    """
    Calls Qt's 'void QMetaContainer::clear(void *container) const'.

    Qt's own words: https://doc.qt.io/qt-6/qmetacontainer.html#clear

    Parameters
    ----------

    container : object
      Memory Qt writes: a writable object with the buffer protocol, as a
      bytearray, a writable memoryview or an array.array, as large as Qt
      needs: Python cannot know how much Qt writes there. Qt is handed where
      it begins. An int is taken as an address and passed on as it is, and
      None as no address.
    """
    #  void QMetaContainer::clear(void *container) const
    container = self._memoryOf(container, None, True)
    self.uglySide.call('ritual_ZNK14QMetaContainer5clearEPv', container[0])

  @overload(object)
  def destroyIterator(self, iterator: object) -> None:
    """
    Calls Qt's 'void QMetaContainer::destroyIterator(const void *iterator)
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qmetacontainer.html#destroyIterator

    Parameters
    ----------

    iterator : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. An int is taken as an address
      and passed on as it is, and None as no address.
    """
    #  void QMetaContainer::destroyIterator(const void *iterator) const
    iterator = self._memoryOf(iterator, None, False)
    self.uglySide.call(
        'ritual_ZNK14QMetaContainer15destroyIteratorEPKv', iterator[0],
    )

  @overload(object, object)
  def copyIterator(self, target: object, source: object) -> None:
    """
    Calls Qt's 'void QMetaContainer::copyIterator(void *target, const void
    *source) const'.

    Qt's own words: https://doc.qt.io/qt-6/qmetacontainer.html#copyIterator

    Parameters
    ----------

    target : object
      Memory Qt writes: a writable object with the buffer protocol, as a
      bytearray, a writable memoryview or an array.array, as large as Qt
      needs: Python cannot know how much Qt writes there. Qt is handed where
      it begins. An int is taken as an address and passed on as it is, and
      None as no address.

    source : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. An int is taken as an address
      and passed on as it is, and None as no address.
    """
    #  void QMetaContainer::copyIterator(void *target, const void *source)
    #      const
    target = self._memoryOf(target, None, True)
    source = self._memoryOf(source, None, False)
    self.uglySide.call(
        'ritual_ZNK14QMetaContainer12copyIteratorEPvPKv',
        target[0], source[0],
    )

  @overload(object, int)
  def advanceIterator(self, iterator: object, step: int) -> None:
    """
    Calls Qt's 'void QMetaContainer::advanceIterator(void *iterator,
    qsizetype step) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qmetacontainer.html#advanceIterator

    Parameters
    ----------

    iterator : object
      Memory Qt writes: a writable object with the buffer protocol, as a
      bytearray, a writable memoryview or an array.array, as large as Qt
      needs: Python cannot know how much Qt writes there. Qt is handed where
      it begins. An int is taken as an address and passed on as it is, and
      None as no address.

    step : int
      Passed on as it is.
    """
    #  void QMetaContainer::advanceIterator(void *iterator, qsizetype step)
    #      const
    iterator = self._memoryOf(iterator, None, True)
    self.uglySide.call(
        'ritual_ZNK14QMetaContainer15advanceIteratorEPvx', iterator[0], step,
    )

  @overload(object)
  def destroyConstIterator(self, iterator: object) -> None:
    """
    Calls Qt's 'void QMetaContainer::destroyConstIterator(const void
    *iterator) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qmetacontainer.html#destroyConstIterator

    Parameters
    ----------

    iterator : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. An int is taken as an address
      and passed on as it is, and None as no address.
    """
    #  void QMetaContainer::destroyConstIterator(const void *iterator) const
    iterator = self._memoryOf(iterator, None, False)
    self.uglySide.call(
        'ritual_ZNK14QMetaContainer20destroyConstIteratorEPKv', iterator[0],
    )

  @overload(object, object)
  def copyConstIterator(self, target: object, source: object) -> None:
    """
    Calls Qt's 'void QMetaContainer::copyConstIterator(void *target, const
    void *source) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qmetacontainer.html#copyConstIterator

    Parameters
    ----------

    target : object
      Memory Qt writes: a writable object with the buffer protocol, as a
      bytearray, a writable memoryview or an array.array, as large as Qt
      needs: Python cannot know how much Qt writes there. Qt is handed where
      it begins. An int is taken as an address and passed on as it is, and
      None as no address.

    source : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. An int is taken as an address
      and passed on as it is, and None as no address.
    """
    #  void QMetaContainer::copyConstIterator(void *target, const void
    #      *source) const
    target = self._memoryOf(target, None, True)
    source = self._memoryOf(source, None, False)
    self.uglySide.call(
        'ritual_ZNK14QMetaContainer17copyConstIteratorEPvPKv',
        target[0], source[0],
    )

  @overload(object, int)
  def advanceConstIterator(self, iterator: object, step: int) -> None:
    """
    Calls Qt's 'void QMetaContainer::advanceConstIterator(void *iterator,
    qsizetype step) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qmetacontainer.html#advanceConstIterator

    Parameters
    ----------

    iterator : object
      Memory Qt writes: a writable object with the buffer protocol, as a
      bytearray, a writable memoryview or an array.array, as large as Qt
      needs: Python cannot know how much Qt writes there. Qt is handed where
      it begins. An int is taken as an address and passed on as it is, and
      None as no address.

    step : int
      Passed on as it is.
    """
    #  void QMetaContainer::advanceConstIterator(void *iterator, qsizetype
    #      step) const
    iterator = self._memoryOf(iterator, None, True)
    self.uglySide.call(
        'ritual_ZNK14QMetaContainer20advanceConstIteratorEPvx',
        iterator[0], step,
    )
