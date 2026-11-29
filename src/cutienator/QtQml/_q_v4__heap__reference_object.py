"""
QV4::Heap::ReferenceObject binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQml/6.12.0/QtQml/private/qv4referenceobject_p.h, Qt 6.12.0. Changes made
#  here are lost.
#
#  Qt means QV4::Heap::ReferenceObject to be private: it declares the class
#  in a header it calls private. cutienator does not care. Qt hands objects
#  of the class out all the same, and a class we are handed is a class we
#  have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, CuteFlags, WAIT
from ..occult import Rituals
from . import QV4

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from ..QtCore import QObject
  from . import QQmlEngine
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QObject = WAIT['QObject']
  QQmlEngine = WAIT['QQmlEngine']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class ReferenceObject(QV4.Heap.Object, QV4.Heap.ReferenceObjectData):
  """
  The cute side of Qt's QV4::Heap::ReferenceObject: a plain Python object
  standing in front of one C++ QV4::Heap::ReferenceObject.

  It is built on the cute 'QV4::Heap::Object', as Qt's
  QV4::Heap::ReferenceObject is built on Qt's QV4::Heap::Object, and has
  everything that class has. It is built on the cute
  'QV4::Heap::ReferenceObjectData' as well, as Qt's
  QV4::Heap::ReferenceObject is built on Qt's QV4::Heap::ReferenceObjectData
  too, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QV4::Heap::ReferenceObject that has a ritual and
  that Python can call so far, 24 names in all: 'markObjects', 'init',
  'flags', 'object', 'setObject', 'property', 'canWriteBack', 'isVariant',
  'enforcesLocation', 'setLocation', 'function', 'statementIndex',
  'isAttachedToProperty', 'isReference', 'isDirty', 'setDirty',
  'isAlwaysDirty', 'setAlwaysDirty', 'isConnected', 'destroy',
  'connectToNotifySignal', 'connectToBindable', 'hasFlag', 'setFlag'. None
  can be made from Python: one comes out of a function of another class that
  gives one back. The data members of Qt's QV4::Heap::ReferenceObject that
  Python can read are attributes, 6 in all: 'm_function', 'm_property',
  'm_statementIndex', 'm_flags', 'referenceEndpoint', 'bindableNotifier'; see
  the section 'NAMESPACE'.

  What has no ritual
  ------------------

  1 of the 25 functions Qt declares: 1 the compiler refuses its ritual as it
  would be written here.

  What to expect
  --------------

  - The C++ QV4::Heap::ReferenceObject is created at the first use, not by
    'QV4::Heap::ReferenceObject(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QV4::Heap::ReferenceObject.
  - Each name of Qt's QV4::Heap::ReferenceObject that has no cute function
    yet, '__init__', holds a function that raises 'NotImplementedError', and
    its docstring says why.
  """

  #  The enums Qt writes inside QV4::Heap::ReferenceObject, each a class in
  #  here as in C++, and the names Qt has for the combinations of its flags
  #  enums.

  class Flag(CuteFlags, number='unsigned char'):
    """
    The flags enum 'QV4::Heap::ReferenceObject::Flag' of Qt, with the 6 names
    Qt gives in it. Qt names the type of its combinations
    'QV4::Heap::ReferenceObject::Flags'.
    """

    NoFlag = 0x0
    CanWriteBack = 0x1
    IsVariant = 0x2
    EnforcesLocation = 0x4
    IsDirty = 0x8
    IsAlwaysDirty = 0x10

  Flags = Flag

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(QV4.Heap.Base, WAIT['QV4.MarkStack'])
  @overload(QV4.Heap.Base, NoneType)
  @overload(NoneType, WAIT['QV4.MarkStack'])
  @overload(NoneType, NoneType)
  def markObjects(
      b: Optional[QV4.Heap.Base],
      stack: Optional[QV4.MarkStack],
  ) -> None:
    """
    Calls Qt's 'void QV4::Heap::ReferenceObject::markObjects(Heap::Base *b,
    MarkStack *stack)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-heap-referenceobject.html#markObjects

    Parameters
    ----------

    b : Optional[QV4.Heap.Base]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    stack : Optional[QV4.MarkStack]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QV4::Heap::ReferenceObject::markObjects(Heap::Base *b, MarkStack
    #      *stack)
    Rituals.call(
        'ritual_ZN3QV44Heap15ReferenceObject11markObjectsEPNS0_4BaseEPNS_9M'
        'arkStackE',
        CuteMixin._addressOf(b), CuteMixin._addressOf(stack),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QV4::Heap::ReferenceObject'

  #  Qt's QV4::Heap::ReferenceObject is built on more than one class. The
  #  part of a C++ QV4::Heap::ReferenceObject that belongs to a class after
  #  the first begins somewhere inside the object, and the ritual named for
  #  that class gives where; see 'CuteMixin._addressAs'.
  __cast_rituals__ = {
      'QV4::Heap::ReferenceObjectData':
          'ritual_cast_QV4_Heap_ReferenceObject_QV4_Heap_ReferenceObjectData',
  }

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QV4::Heap::ReferenceObject, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  m_function = Field()
  m_property = Field()
  m_statementIndex = Field()
  m_flags = Field()
  referenceEndpoint = Field()
  bindableNotifier = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_function.GET
  def _getM_function(self) -> Optional[QV4.Function]:
    """
    Reads Qt's data member 'const QV4::Function *
    QV4::Heap::ReferenceObject::m_function'.
    """
    #  reads the data member const Function *
    #      QV4::Heap::ReferenceObject::m_function
    address = self.uglySide.call(
        'ritual_get_3QV44Heap15ReferenceObject10m_function',
    )
    return QV4.Function._cuteAt(address)

  @m_property.GET
  def _getM_property(self) -> int:
    """
    Reads Qt's data member 'int QV4::Heap::ReferenceObject::m_property'.
    """
    #  reads the data member int QV4::Heap::ReferenceObject::m_property
    return self.uglySide.call(
        'ritual_get_3QV44Heap15ReferenceObject10m_property',
    )

  @m_statementIndex.GET
  def _getM_statementIndex(self) -> int:
    """
    Reads Qt's data member 'quint16
    QV4::Heap::ReferenceObject::m_statementIndex'.
    """
    #  reads the data member quint16
    #      QV4::Heap::ReferenceObject::m_statementIndex
    return self.uglySide.call(
        'ritual_get_3QV44Heap15ReferenceObject16m_statementIndex',
    )

  @m_flags.GET
  def _getM_flags(self) -> int:
    """
    Reads Qt's data member 'quint8 QV4::Heap::ReferenceObject::m_flags'.
    """
    #  reads the data member quint8 QV4::Heap::ReferenceObject::m_flags
    return self.uglySide.call(
        'ritual_get_3QV44Heap15ReferenceObject7m_flags',
    )

  @referenceEndpoint.GET
  def _getReferenceEndpoint(
      self,
  ) -> Optional[QV4.Heap.ReferenceObjectEndpoint]:
    """
    Reads Qt's data member 'QV4::Heap::ReferenceObjectEndpoint *
    QV4::Heap::ReferenceObject::referenceEndpoint'.
    """
    #  reads the data member ReferenceObjectEndpoint *
    #      QV4::Heap::ReferenceObject::referenceEndpoint
    address = self.uglySide.call(
        'ritual_get_3QV44Heap15ReferenceObject17referenceEndpoint',
    )
    return QV4.Heap.ReferenceObjectEndpoint._cuteAt(address)

  @bindableNotifier.GET
  def _getBindableNotifier(self) -> Optional[QPropertyNotifier]:
    """
    Reads Qt's data member 'QPropertyNotifier *
    QV4::Heap::ReferenceObject::bindableNotifier'.
    """
    #  reads the data member QPropertyNotifier *
    #      QV4::Heap::ReferenceObject::bindableNotifier
    address = self.uglySide.call(
        'ritual_get_3QV44Heap15ReferenceObject16bindableNotifier',
    )
    from ..QtCore import QPropertyNotifier
    return QPropertyNotifier._cuteAt(address)

  def flags(self) -> Flags:
    """
    Calls Qt's 'Flags QV4::Heap::ReferenceObject::flags() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-heap-referenceobject.html#flags

    Returns
    -------

    Flags
      The value standing for the combination Qt gave back.
    """
    #  Flags QV4::Heap::ReferenceObject::flags() const
    return ReferenceObject.Flags(self.uglySide.call(
        'ritual_ZNK3QV44Heap15ReferenceObject5flagsEv',
    ))

  def object(self) -> Optional[QV4.Heap.Object]:
    """
    Calls Qt's 'Object *QV4::Heap::ReferenceObject::object() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-heap-referenceobject.html#object

    Returns
    -------

    Optional[QV4.Heap.Object]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  Object *QV4::Heap::ReferenceObject::object() const
    address = self.uglySide.call(
        'ritual_ZNK3QV44Heap15ReferenceObject6objectEv',
    )
    return QV4.Heap.Object._cuteAt(address)

  def property(self) -> int:
    """
    Calls Qt's 'int QV4::Heap::ReferenceObject::property() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-heap-referenceobject.html#property
    """
    #  int QV4::Heap::ReferenceObject::property() const
    return self.uglySide.call(
        'ritual_ZNK3QV44Heap15ReferenceObject8propertyEv',
    )

  def canWriteBack(self) -> bool:
    """
    Calls Qt's 'bool QV4::Heap::ReferenceObject::canWriteBack() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-heap-referenceobject.html#canWriteBack
    """
    #  bool QV4::Heap::ReferenceObject::canWriteBack() const
    return self.uglySide.call(
        'ritual_ZNK3QV44Heap15ReferenceObject12canWriteBackEv',
    )

  def isVariant(self) -> bool:
    """
    Calls Qt's 'bool QV4::Heap::ReferenceObject::isVariant() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-heap-referenceobject.html#isVariant
    """
    #  bool QV4::Heap::ReferenceObject::isVariant() const
    return self.uglySide.call(
        'ritual_ZNK3QV44Heap15ReferenceObject9isVariantEv',
    )

  def enforcesLocation(self) -> bool:
    """
    Calls Qt's 'bool QV4::Heap::ReferenceObject::enforcesLocation() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-heap-referenceobject.html#enforcesLocation
    """
    #  bool QV4::Heap::ReferenceObject::enforcesLocation() const
    return self.uglySide.call(
        'ritual_ZNK3QV44Heap15ReferenceObject16enforcesLocationEv',
    )

  def function(self) -> Optional[QV4.Function]:
    """
    Calls Qt's 'const Function *QV4::Heap::ReferenceObject::function()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-heap-referenceobject.html#function

    Returns
    -------

    Optional[QV4.Function]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const Function *QV4::Heap::ReferenceObject::function() const
    address = self.uglySide.call(
        'ritual_ZNK3QV44Heap15ReferenceObject8functionEv',
    )
    return QV4.Function._cuteAt(address)

  def statementIndex(self) -> int:
    """
    Calls Qt's 'quint16 QV4::Heap::ReferenceObject::statementIndex() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-heap-referenceobject.html#statementIndex
    """
    #  quint16 QV4::Heap::ReferenceObject::statementIndex() const
    return self.uglySide.call(
        'ritual_ZNK3QV44Heap15ReferenceObject14statementIndexEv',
    )

  def isAttachedToProperty(self) -> bool:
    """
    Calls Qt's 'bool QV4::Heap::ReferenceObject::isAttachedToProperty()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-heap-referenceobject.html#isAttachedToProperty
    """
    #  bool QV4::Heap::ReferenceObject::isAttachedToProperty() const
    return self.uglySide.call(
        'ritual_ZNK3QV44Heap15ReferenceObject20isAttachedToPropertyEv',
    )

  def isReference(self) -> bool:
    """
    Calls Qt's 'bool QV4::Heap::ReferenceObject::isReference() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-heap-referenceobject.html#isReference
    """
    #  bool QV4::Heap::ReferenceObject::isReference() const
    return self.uglySide.call(
        'ritual_ZNK3QV44Heap15ReferenceObject11isReferenceEv',
    )

  def isDirty(self) -> bool:
    """
    Calls Qt's 'bool QV4::Heap::ReferenceObject::isDirty() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-heap-referenceobject.html#isDirty
    """
    #  bool QV4::Heap::ReferenceObject::isDirty() const
    return self.uglySide.call(
        'ritual_ZNK3QV44Heap15ReferenceObject7isDirtyEv',
    )

  def isAlwaysDirty(self) -> bool:
    """
    Calls Qt's 'bool QV4::Heap::ReferenceObject::isAlwaysDirty() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-heap-referenceobject.html#isAlwaysDirty
    """
    #  bool QV4::Heap::ReferenceObject::isAlwaysDirty() const
    return self.uglySide.call(
        'ritual_ZNK3QV44Heap15ReferenceObject13isAlwaysDirtyEv',
    )

  @overload(Flag)
  def hasFlag(self, flag: Flag) -> bool:
    """
    Calls Qt's 'bool QV4::Heap::ReferenceObject::hasFlag(Flag flag) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-heap-referenceobject.html#hasFlag

    Parameters
    ----------

    flag : Flag
      Passed on as its number.
    """
    #  bool QV4::Heap::ReferenceObject::hasFlag(Flag flag) const
    return self.uglySide.call(
        'ritual_ZNK3QV44Heap15ReferenceObject7hasFlagENS1_4FlagE',
        flag.value,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_function.SET
  def _setM_function(self, value: QV4.Function) -> None:
    """
    Writes Qt's data member 'const QV4::Function *
    QV4::Heap::ReferenceObject::m_function'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, (QV4.Function, NoneType)):
      raise TypeException('m_function', value, QV4.Function, NoneType)
    #  writes the data member const Function *
    #      QV4::Heap::ReferenceObject::m_function
    self.uglySide.call(
        'ritual_set_3QV44Heap15ReferenceObject10m_function',
        self._addressOf(value),
    )

  @m_property.SET
  def _setM_property(self, value: int) -> None:
    """
    Writes Qt's data member 'int QV4::Heap::ReferenceObject::m_property'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_property', value, int)
    #  writes the data member int QV4::Heap::ReferenceObject::m_property
    self.uglySide.call(
        'ritual_set_3QV44Heap15ReferenceObject10m_property', value,
    )

  @m_statementIndex.SET
  def _setM_statementIndex(self, value: int) -> None:
    """
    Writes Qt's data member 'quint16
    QV4::Heap::ReferenceObject::m_statementIndex'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_statementIndex', value, int)
    #  writes the data member quint16
    #      QV4::Heap::ReferenceObject::m_statementIndex
    self.uglySide.call(
        'ritual_set_3QV44Heap15ReferenceObject16m_statementIndex', value,
    )

  @m_flags.SET
  def _setM_flags(self, value: int) -> None:
    """
    Writes Qt's data member 'quint8 QV4::Heap::ReferenceObject::m_flags'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_flags', value, int)
    #  writes the data member quint8 QV4::Heap::ReferenceObject::m_flags
    self.uglySide.call(
        'ritual_set_3QV44Heap15ReferenceObject7m_flags', value,
    )

  @referenceEndpoint.SET
  def _setReferenceEndpoint(
      self,
      value: QV4.Heap.ReferenceObjectEndpoint,
  ) -> None:
    """
    Writes Qt's data member 'QV4::Heap::ReferenceObjectEndpoint *
    QV4::Heap::ReferenceObject::referenceEndpoint'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (QV4.Heap.ReferenceObjectEndpoint, NoneType)):
      raise TypeException(
          'referenceEndpoint', value, QV4.Heap.ReferenceObjectEndpoint, NoneType)
    #  writes the data member ReferenceObjectEndpoint *
    #      QV4::Heap::ReferenceObject::referenceEndpoint
    self.uglySide.call(
        'ritual_set_3QV44Heap15ReferenceObject17referenceEndpoint',
        self._addressOf(value),
    )

  @bindableNotifier.SET
  def _setBindableNotifier(self, value: QPropertyNotifier) -> None:
    """
    Writes Qt's data member 'QPropertyNotifier *
    QV4::Heap::ReferenceObject::bindableNotifier'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from ..QtCore import QPropertyNotifier
    if not isinstance(value, (QPropertyNotifier, NoneType)):
      raise TypeException(
          'bindableNotifier', value, QPropertyNotifier, NoneType)
    #  writes the data member QPropertyNotifier *
    #      QV4::Heap::ReferenceObject::bindableNotifier
    self.uglySide.call(
        'ritual_set_3QV44Heap15ReferenceObject16bindableNotifier',
        self._addressOf(value),
    )

  @overload(QV4.Heap.Object)
  @overload(NoneType)
  def setObject(self, object: Optional[QV4.Heap.Object]) -> None:
    """
    Calls Qt's 'void QV4::Heap::ReferenceObject::setObject(Object *object)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-heap-referenceobject.html#setObject

    Parameters
    ----------

    object : Optional[QV4.Heap.Object]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QV4::Heap::ReferenceObject::setObject(Object *object)
    self.uglySide.call(
        'ritual_ZN3QV44Heap15ReferenceObject9setObjectEPNS0_6ObjectE',
        self._addressOf(object),
    )

  @overload(WAIT['QV4.Function'], int)
  @overload(NoneType, int)
  def setLocation(
      self,
      function: Optional[QV4.Function],
      statement: int,
  ) -> None:
    """
    Calls Qt's 'void QV4::Heap::ReferenceObject::setLocation(const Function
    *function, quint16 statement)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-heap-referenceobject.html#setLocation

    Parameters
    ----------

    function : Optional[QV4.Function]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    statement : int
      Passed on as it is.
    """
    #  void QV4::Heap::ReferenceObject::setLocation(const Function *function,
    #      quint16 statement)
    self.uglySide.call(
        'ritual_ZN3QV44Heap15ReferenceObject11setLocationEPKNS_8FunctionEt',
        self._addressOf(function), statement,
    )

  @overload(bool)
  def setDirty(self, dirty: bool) -> None:
    """
    Calls Qt's 'void QV4::Heap::ReferenceObject::setDirty(bool dirty)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-heap-referenceobject.html#setDirty

    Parameters
    ----------

    dirty : bool
      Passed on as it is.
    """
    #  void QV4::Heap::ReferenceObject::setDirty(bool dirty)
    self.uglySide.call(
        'ritual_ZN3QV44Heap15ReferenceObject8setDirtyEb', dirty,
    )

  @overload(bool)
  def setAlwaysDirty(self, alwaysDirty: bool) -> None:
    """
    Calls Qt's 'void QV4::Heap::ReferenceObject::setAlwaysDirty(bool
    alwaysDirty)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-heap-referenceobject.html#setAlwaysDirty

    Parameters
    ----------

    alwaysDirty : bool
      Passed on as it is.
    """
    #  void QV4::Heap::ReferenceObject::setAlwaysDirty(bool alwaysDirty)
    self.uglySide.call(
        'ritual_ZN3QV44Heap15ReferenceObject14setAlwaysDirtyEb', alwaysDirty,
    )

  @overload(Flag, bool)
  def setFlag(self, flag: Flag, set: bool) -> None:
    """
    Calls Qt's 'void QV4::Heap::ReferenceObject::setFlag(Flag flag, bool
    set)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-heap-referenceobject.html#setFlag

    Parameters
    ----------

    flag : Flag
      Passed on as its number.

    set : bool
      Passed on as it is.
    """
    #  void QV4::Heap::ReferenceObject::setFlag(Flag flag, bool set)
    self.uglySide.call(
        'ritual_ZN3QV44Heap15ReferenceObject7setFlagENS1_4FlagEb',
        flag.value, set,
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

  @staticmethod
  def __init__(*__, **_) -> Never:
    """
    Qt's 'QV4::Heap::ReferenceObject::ReferenceObject()': the compiler
    refuses its ritual as it would be written here: call to deleted function
    'operator new'.
    """
    raise NotImplementedError(
        "'QV4.Heap.ReferenceObject.__init__' has no cute function yet. Qt's "
        "'QV4::Heap::ReferenceObject::ReferenceObject()': the compiler "
        "refuses its ritual as it would be written here: call to deleted "
        "function 'operator new'.")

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

  @overload(QV4.Heap.Object, int, Flags)
  @overload(NoneType, int, Flags)
  def init(
      self,
      object: Optional[QV4.Heap.Object],
      property: int,
      flags: Flags,
  ) -> None:
    """
    Calls Qt's 'void QV4::Heap::ReferenceObject::init(Object *object, int
    property, Flags flags)'.

    Qt's own words: https://doc.qt.io/qt-6/qv4-heap-referenceobject.html#init

    Parameters
    ----------

    object : Optional[QV4.Heap.Object]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    property : int
      Passed on as it is.

    flags : Flags
      Passed on as its number.
    """
    #  void QV4::Heap::ReferenceObject::init(Object *object, int property,
    #      Flags flags)
    self.uglySide.call(
        'ritual_ZN3QV44Heap15ReferenceObject4initEPNS0_6ObjectEi6QFlagsINS1'
        '_4FlagEE',
        self._addressOf(object), property, flags.value,
    )

  def isConnected(self) -> bool:
    """
    Calls Qt's 'bool QV4::Heap::ReferenceObject::isConnected()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-heap-referenceobject.html#isConnected
    """
    #  bool QV4::Heap::ReferenceObject::isConnected()
    return self.uglySide.call(
        'ritual_ZN3QV44Heap15ReferenceObject11isConnectedEv',
    )

  def destroy(self) -> None:
    """
    Calls Qt's 'void QV4::Heap::ReferenceObject::destroy()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-heap-referenceobject.html#destroy
    """
    #  void QV4::Heap::ReferenceObject::destroy()
    self.uglySide.call('ritual_ZN3QV44Heap15ReferenceObject7destroyEv')

  @overload(QObject, int, QQmlEngine)
  @overload(QObject, int, NoneType)
  @overload(NoneType, int, QQmlEngine)
  @overload(NoneType, int, NoneType)
  def connectToNotifySignal(
      self,
      obj: Optional[QObject],
      property: int,
      engine: Optional[QQmlEngine],
  ) -> None:
    """
    Calls Qt's 'void
    QV4::Heap::ReferenceObject::connectToNotifySignal(QObject *obj, int
    property, QQmlEngine *engine)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-heap-referenceobject.html

    Parameters
    ----------

    obj : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    property : int
      Passed on as it is.

    engine : Optional[QQmlEngine]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QV4::Heap::ReferenceObject::connectToNotifySignal(QObject *obj,
    #      int property, QQmlEngine *engine)
    self.uglySide.call(
        'ritual_ZN3QV44Heap15ReferenceObject21connectToNotifySignalEP7QObje'
        'ctiP10QQmlEngine',
        self._addressOf(obj, 'QObject'), property, self._addressOf(engine),
    )

  @overload(QObject, int, QQmlEngine)
  @overload(QObject, int, NoneType)
  @overload(NoneType, int, QQmlEngine)
  @overload(NoneType, int, NoneType)
  def connectToBindable(
      self,
      obj: Optional[QObject],
      property: int,
      engine: Optional[QQmlEngine],
  ) -> None:
    """
    Calls Qt's 'void QV4::Heap::ReferenceObject::connectToBindable(QObject
    *obj, int property, QQmlEngine *engine)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-heap-referenceobject.html#connectToBindable

    Parameters
    ----------

    obj : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    property : int
      Passed on as it is.

    engine : Optional[QQmlEngine]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QV4::Heap::ReferenceObject::connectToBindable(QObject *obj, int
    #      property, QQmlEngine *engine)
    self.uglySide.call(
        'ritual_ZN3QV44Heap15ReferenceObject17connectToBindableEP7QObjectiP'
        '10QQmlEngine',
        self._addressOf(obj, 'QObject'), property, self._addressOf(engine),
    )
