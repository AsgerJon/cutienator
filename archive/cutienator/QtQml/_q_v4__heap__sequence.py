"""
QV4::Heap::Sequence binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQml/6.12.0/QtQml/private/qv4sequenceobject_p.h, Qt 6.12.0. Changes made
#  here are lost.
#
#  Qt means QV4::Heap::Sequence to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

import builtins
from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import WAIT
from . import QV4

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QMetaSequence, QMetaType, QVariant
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QMetaSequence = WAIT['QMetaSequence']
  QMetaType = WAIT['QMetaType']
  QVariant = WAIT['QVariant']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class Sequence(QV4.Heap.ReferenceObject):
  """
  The cute side of Qt's QV4::Heap::Sequence: a plain Python object standing
  in front of one C++ QV4::Heap::Sequence.

  It is built on the cute 'QV4::Heap::ReferenceObject', as Qt's
  QV4::Heap::Sequence is built on Qt's QV4::Heap::ReferenceObject, and has
  everything that class has.

  What exists
  -----------

  Every function of Qt's QV4::Heap::Sequence that has a ritual and that
  Python can call so far, 16 names in all: 'init', 'detached', 'destroy',
  'storagePointer', 'isStoredInline', 'isReadOnly', 'setVariant',
  'toVariant', 'listType', 'valueMetaType', 'metaSequence', 'initTypes',
  'createElementWrappers', 'createInlineStorage', 'loadReference',
  'storeReference'. None can be made from Python: one comes out of a function
  of another class that gives one back. The data members of Qt's
  QV4::Heap::Sequence that Python can read are attributes, 2 in all:
  'm_listType', 'm_metaSequence'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'const void *QV4::Heap::Sequence::storagePointer() const': takes in
    Python what 'void *QV4::Heap::Sequence::storagePointer()' takes.

  What has no ritual
  ------------------

  1 of the 19 functions Qt declares: 1 forbidden.

  What to expect
  --------------

  - The C++ QV4::Heap::Sequence is created at the first use, not by
    'QV4::Heap::Sequence(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QV4::Heap::Sequence.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QV4::Heap::Sequence'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QV4::Heap::Sequence, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  m_listType = Field()
  m_metaSequence = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_listType.GET
  def _getM_listType(self) -> Optional[QtPrivate.QMetaTypeInterface]:
    """
    Reads Qt's data member 'const QtPrivate::QMetaTypeInterface *
    QV4::Heap::Sequence::m_listType'.
    """
    #  reads the data member const QtPrivate::QMetaTypeInterface *
    #      QV4::Heap::Sequence::m_listType
    address = self.uglySide.call('ritual_get_3QV44Heap8Sequence10m_listType')
    return QtPrivate.QMetaTypeInterface._cuteAt(address)

  @m_metaSequence.GET
  def _getM_metaSequence(
      self,
  ) -> Optional[QtMetaContainerPrivate.QMetaSequenceInterface]:
    """
    Reads Qt's data member 'const
    QtMetaContainerPrivate::QMetaSequenceInterface *
    QV4::Heap::Sequence::m_metaSequence'.
    """
    #  reads the data member const
    #      QtMetaContainerPrivate::QMetaSequenceInterface *
    #      QV4::Heap::Sequence::m_metaSequence
    address = self.uglySide.call(
        'ritual_get_3QV44Heap8Sequence14m_metaSequence',
    )
    return QtMetaContainerPrivate.QMetaSequenceInterface._cuteAt(address)

  def isStoredInline(self) -> bool:
    """
    Calls Qt's 'bool QV4::Heap::Sequence::isStoredInline() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-heap-sequence.html#isStoredInline
    """
    #  bool QV4::Heap::Sequence::isStoredInline() const
    return self.uglySide.call(
        'ritual_ZNK3QV44Heap8Sequence14isStoredInlineEv',
    )

  def isReadOnly(self) -> bool:
    """
    Calls Qt's 'bool QV4::Heap::Sequence::isReadOnly() const'.

    Qt's own words: https://doc.qt.io/qt-6/qv4-heap-sequence.html#isReadOnly
    """
    #  bool QV4::Heap::Sequence::isReadOnly() const
    return self.uglySide.call('ritual_ZNK3QV44Heap8Sequence10isReadOnlyEv')

  def toVariant(self) -> QVariant:
    """
    Calls Qt's 'QVariant QV4::Heap::Sequence::toVariant() const'.

    Qt's own words: https://doc.qt.io/qt-6/qv4-heap-sequence.html#toVariant

    Returns
    -------

    QVariant
      A new cute QVariant around the copy Qt gave back. Python owns it.
    """
    #  QVariant QV4::Heap::Sequence::toVariant() const
    address = self.uglySide.call('ritual_ZNK3QV44Heap8Sequence9toVariantEv')
    from ..QtCore import QVariant
    return QVariant._cuteOwning(address)

  def listType(self) -> QMetaType:
    """
    Calls Qt's 'QMetaType QV4::Heap::Sequence::listType() const'.

    Qt's own words: https://doc.qt.io/qt-6/qv4-heap-sequence.html#listType

    Returns
    -------

    QMetaType
      A new cute QMetaType around the copy Qt gave back. Python owns it.
    """
    #  QMetaType QV4::Heap::Sequence::listType() const
    address = self.uglySide.call('ritual_ZNK3QV44Heap8Sequence8listTypeEv')
    from ..QtCore import QMetaType
    return QMetaType._cuteOwning(address)

  def valueMetaType(self) -> QMetaType:
    """
    Calls Qt's 'QMetaType QV4::Heap::Sequence::valueMetaType() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-heap-sequence.html#valueMetaType

    Returns
    -------

    QMetaType
      A new cute QMetaType around the copy Qt gave back. Python owns it.
    """
    #  QMetaType QV4::Heap::Sequence::valueMetaType() const
    address = self.uglySide.call(
        'ritual_ZNK3QV44Heap8Sequence13valueMetaTypeEv',
    )
    from ..QtCore import QMetaType
    return QMetaType._cuteOwning(address)

  def metaSequence(self) -> QMetaSequence:
    """
    Calls Qt's 'QMetaSequence QV4::Heap::Sequence::metaSequence() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-heap-sequence.html#metaSequence

    Returns
    -------

    QMetaSequence
      A new cute QMetaSequence around the copy Qt gave back. Python owns it.
    """
    #  QMetaSequence QV4::Heap::Sequence::metaSequence() const
    address = self.uglySide.call(
        'ritual_ZNK3QV44Heap8Sequence12metaSequenceEv',
    )
    from ..QtCore import QMetaSequence
    return QMetaSequence._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_listType.SET
  def _setM_listType(self, value: QtPrivate.QMetaTypeInterface) -> None:
    """
    Writes Qt's data member 'const QtPrivate::QMetaTypeInterface *
    QV4::Heap::Sequence::m_listType'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, (QtPrivate.QMetaTypeInterface, NoneType)):
      raise TypeException(
          'm_listType', value, QtPrivate.QMetaTypeInterface, NoneType)
    #  writes the data member const QtPrivate::QMetaTypeInterface *
    #      QV4::Heap::Sequence::m_listType
    self.uglySide.call(
        'ritual_set_3QV44Heap8Sequence10m_listType', self._addressOf(value),
    )

  @m_metaSequence.SET
  def _setM_metaSequence(
      self,
      value: QtMetaContainerPrivate.QMetaSequenceInterface,
  ) -> None:
    """
    Writes Qt's data member 'const
    QtMetaContainerPrivate::QMetaSequenceInterface *
    QV4::Heap::Sequence::m_metaSequence'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    if not isinstance(value, (QtMetaContainerPrivate.QMetaSequenceInterface, NoneType)):
      raise TypeException(
          'm_metaSequence', value, QtMetaContainerPrivate.QMetaSequenceInterface, NoneType)
    #  writes the data member const
    #      QtMetaContainerPrivate::QMetaSequenceInterface *
    #      QV4::Heap::Sequence::m_metaSequence
    self.uglySide.call(
        'ritual_set_3QV44Heap8Sequence14m_metaSequence',
        self._addressOf(value),
    )

  @overload(QVariant)
  def setVariant(self, variant: QVariant) -> bool:
    """
    Calls Qt's 'bool QV4::Heap::Sequence::setVariant(const QVariant
    &variant)'.

    Qt's own words: https://doc.qt.io/qt-6/qv4-heap-sequence.html#setVariant

    Parameters
    ----------

    variant : QVariant
      Passed on as a value: Qt reads the C++ QVariant, which stays Python's
      own.
    """
    #  bool QV4::Heap::Sequence::setVariant(const QVariant &variant)
    return self.uglySide.call(
        'ritual_ZN3QV44Heap8Sequence10setVariantERK8QVariant',
        self._valueOf(variant),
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

  @overload(QMetaType, QMetaSequence, builtins.object)
  def init(
      self,
      listType: QMetaType,
      metaSequence: QMetaSequence,
      container: object,
  ) -> None:
    """
    Calls Qt's 'void QV4::Heap::Sequence::init(QMetaType listType,
    QMetaSequence metaSequence, const void *container)'.

    Qt's own words: https://doc.qt.io/qt-6/qv4-heap-sequence.html#init

    Parameters
    ----------

    listType : QMetaType
      Passed on as a value: Qt reads the C++ QMetaType, which stays Python's
      own.

    metaSequence : QMetaSequence
      Passed on as a value: Qt reads the C++ QMetaSequence, which stays
      Python's own.

    container : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. An int is taken as an address
      and passed on as it is, and None as no address.
    """
    #  void QV4::Heap::Sequence::init(QMetaType listType, QMetaSequence
    #      metaSequence, const void *container)
    container = self._memoryOf(container, None, False)
    self.uglySide.call(
        'ritual_ZN3QV44Heap8Sequence4initE9QMetaType13QMetaSequencePKv',
        self._valueOf(listType), self._valueOf(metaSequence), container[0],
    )

  @overload(
      QMetaType, QMetaSequence, builtins.object, QV4.Heap.Object, int,
      QV4.Heap.ReferenceObject.Flags,
  )
  @overload(
      QMetaType, QMetaSequence, builtins.object, NoneType, int,
      QV4.Heap.ReferenceObject.Flags,
  )
  def init(
      self,
      listType: QMetaType,
      metaSequence: QMetaSequence,
      container: object,
      object: Optional[QV4.Heap.Object],
      propertyIndex: int,
      flags: QV4.Heap.ReferenceObject.Flags,
  ) -> None:
    """
    Calls Qt's 'void QV4::Heap::Sequence::init(QMetaType listType,
    QMetaSequence metaSequence, const void *container, Object *object, int
    propertyIndex, Heap::ReferenceObject::Flags flags)'.

    Qt's own words: https://doc.qt.io/qt-6/qv4-heap-sequence.html#init

    Parameters
    ----------

    listType : QMetaType
      Passed on as a value: Qt reads the C++ QMetaType, which stays Python's
      own.

    metaSequence : QMetaSequence
      Passed on as a value: Qt reads the C++ QMetaSequence, which stays
      Python's own.

    container : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. An int is taken as an address
      and passed on as it is, and None as no address.

    object : Optional[QV4.Heap.Object]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    propertyIndex : int
      Passed on as it is.

    flags : QV4.Heap.ReferenceObject.Flags
      Passed on as its number.
    """
    #  void QV4::Heap::Sequence::init(QMetaType listType, QMetaSequence
    #      metaSequence, const void *container, Object *object, int
    #      propertyIndex, Heap::ReferenceObject::Flags flags)
    container = self._memoryOf(container, None, False)
    self.uglySide.call(
        'ritual_ZN3QV44Heap8Sequence4initE9QMetaType13QMetaSequencePKvPNS0_'
        '6ObjectEi6QFlagsINS0_15ReferenceObject4FlagEE',
        self._valueOf(listType), self._valueOf(metaSequence), container[0],
        self._addressOf(object), propertyIndex, flags.value,
    )

  def detached(self) -> Optional[Sequence]:
    """
    Calls Qt's 'Sequence *QV4::Heap::Sequence::detached()'.

    Qt's own words: https://doc.qt.io/qt-6/qv4-heap-sequence.html#detached

    Returns
    -------

    Optional[Sequence]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  Sequence *QV4::Heap::Sequence::detached()
    address = self.uglySide.call('ritual_ZN3QV44Heap8Sequence8detachedEv')
    return Sequence._cuteAt(address)

  def destroy(self) -> None:
    """
    Calls Qt's 'void QV4::Heap::Sequence::destroy()'.

    Qt's own words: https://doc.qt.io/qt-6/qv4-heap-sequence.html#destroy
    """
    #  void QV4::Heap::Sequence::destroy()
    self.uglySide.call('ritual_ZN3QV44Heap8Sequence7destroyEv')

  def storagePointer(self) -> Optional[int]:
    """
    Calls Qt's 'void *QV4::Heap::Sequence::storagePointer()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-heap-sequence.html#storagePointer

    Returns
    -------

    Optional[int]
      The address Qt gave back, a 'void *', as a number; None when Qt gave
      back no address.
    """
    #  void *QV4::Heap::Sequence::storagePointer()
    return self.uglySide.call(
        'ritual_ZN3QV44Heap8Sequence14storagePointerEv',
    )

  @overload(QMetaType, QMetaSequence)
  def initTypes(
      self,
      listType: QMetaType,
      metaSequence: QMetaSequence,
  ) -> None:
    """
    Calls Qt's 'void QV4::Heap::Sequence::initTypes(QMetaType listType,
    QMetaSequence metaSequence)'.

    Qt's own words: https://doc.qt.io/qt-6/qv4-heap-sequence.html#initTypes

    Parameters
    ----------

    listType : QMetaType
      Passed on as a value: Qt reads the C++ QMetaType, which stays Python's
      own.

    metaSequence : QMetaSequence
      Passed on as a value: Qt reads the C++ QMetaSequence, which stays
      Python's own.
    """
    #  void QV4::Heap::Sequence::initTypes(QMetaType listType, QMetaSequence
    #      metaSequence)
    self.uglySide.call(
        'ritual_ZN3QV44Heap8Sequence9initTypesE9QMetaType13QMetaSequence',
        self._valueOf(listType), self._valueOf(metaSequence),
    )

  @overload(builtins.object)
  def createElementWrappers(self, container: object) -> None:
    """
    Calls Qt's 'void QV4::Heap::Sequence::createElementWrappers(const void
    *container)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-heap-sequence.html#createElementWrappers

    Parameters
    ----------

    container : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. An int is taken as an address
      and passed on as it is, and None as no address.
    """
    #  void QV4::Heap::Sequence::createElementWrappers(const void *container)
    container = self._memoryOf(container, None, False)
    self.uglySide.call(
        'ritual_ZN3QV44Heap8Sequence21createElementWrappersEPKv',
        container[0],
    )

  @overload(builtins.object)
  def createInlineStorage(self, container: object) -> None:
    """
    Calls Qt's 'void QV4::Heap::Sequence::createInlineStorage(const void
    *container)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-heap-sequence.html#createInlineStorage

    Parameters
    ----------

    container : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. An int is taken as an address
      and passed on as it is, and None as no address.
    """
    #  void QV4::Heap::Sequence::createInlineStorage(const void *container)
    container = self._memoryOf(container, None, False)
    self.uglySide.call(
        'ritual_ZN3QV44Heap8Sequence19createInlineStorageEPKv', container[0],
    )

  def loadReference(self) -> bool:
    """
    Calls Qt's 'bool QV4::Heap::Sequence::loadReference()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-heap-sequence.html#loadReference
    """
    #  bool QV4::Heap::Sequence::loadReference()
    return self.uglySide.call('ritual_ZN3QV44Heap8Sequence13loadReferenceEv')

  def storeReference(self) -> bool:
    """
    Calls Qt's 'bool QV4::Heap::Sequence::storeReference()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-heap-sequence.html#storeReference
    """
    #  bool QV4::Heap::Sequence::storeReference()
    return self.uglySide.call(
        'ritual_ZN3QV44Heap8Sequence14storeReferenceEv',
    )
