"""
QV4::MetaTypesStackFrame binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQml/6.12.0/QtQml/private/qv4stackframe_p.h, Qt 6.12.0. Changes made here
#  are lost.
#
#  Qt means QV4::MetaTypesStackFrame to be private: it declares the class in
#  a header it calls private. cutienator does not care. Qt hands objects of
#  the class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

import ctypes
from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload

from ..cute import WAIT
from ..occult import Rituals
from . import QQmlPrivate, QV4

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QMetaType, QObject
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QMetaType = WAIT['QMetaType']
  QObject = WAIT['QObject']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class MetaTypesStackFrame(QV4.CppStackFrame):
  """
  The cute side of Qt's QV4::MetaTypesStackFrame: a plain Python object
  standing in front of one C++ QV4::MetaTypesStackFrame.

  It is built on the cute 'QV4::CppStackFrame', as Qt's
  QV4::MetaTypesStackFrame is built on Qt's QV4::CppStackFrame, and has
  everything that class has.

  C++ hands a QV4::MetaTypesStackFrame around as a copy, so every C++
  QV4::MetaTypesStackFrame behind a cute one is Python's own: it is removed,
  by the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QV4::MetaTypesStackFrame that has a ritual and that
  Python can call so far, 15 names in all: 'init', 'returnType',
  'returnValue', 'isReturnValueUndefined', 'setReturnValueUndefined',
  'argTypes', 'argv', 'returnAndArgTypes', 'returnAndArgValues',
  'thisObject', 'context', 'setContext', 'locals', 'setLocals',
  'callContext'. It can be made from Python, in 2 ways; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QV4::MetaTypesStackFrame::~MetaTypesStackFrame()': the destructor:
    Python removes its C++ QV4::MetaTypesStackFrame by it, and has no other
    use for it.

  What to expect
  --------------

  - The C++ QV4::MetaTypesStackFrame is created at the first use, not by
    'QV4::MetaTypesStackFrame(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QV4::MetaTypesStackFrame back gives a copy the ritual
    made for Python, in a new cute QV4::MetaTypesStackFrame.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QV4::MetaTypesStackFrame'

  #  Qt's '~QV4::MetaTypesStackFrame()'. Naming it makes this a value class:
  #  Python owns every C++ QV4::MetaTypesStackFrame behind a cute one, and
  #  removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN3QV419MetaTypesStackFrameD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def returnType(self) -> QMetaType:
    """
    Calls Qt's 'QMetaType QV4::MetaTypesStackFrame::returnType() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-metatypesstackframe.html#returnType

    Returns
    -------

    QMetaType
      A new cute QMetaType around the copy Qt gave back. Python owns it.
    """
    #  QMetaType QV4::MetaTypesStackFrame::returnType() const
    address = self.uglySide.call(
        'ritual_ZNK3QV419MetaTypesStackFrame10returnTypeEv',
    )
    from ..QtCore import QMetaType
    return QMetaType._cuteOwning(address)

  def returnValue(self) -> Optional[int]:
    """
    Calls Qt's 'void *QV4::MetaTypesStackFrame::returnValue() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-metatypesstackframe.html#returnValue

    Returns
    -------

    Optional[int]
      The address Qt gave back, a 'void *', as a number; None when Qt gave
      back no address.
    """
    #  void *QV4::MetaTypesStackFrame::returnValue() const
    return self.uglySide.call(
        'ritual_ZNK3QV419MetaTypesStackFrame11returnValueEv',
    )

  def isReturnValueUndefined(self) -> bool:
    """
    Calls Qt's 'bool QV4::MetaTypesStackFrame::isReturnValueUndefined()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-metatypesstackframe.html
    """
    #  bool QV4::MetaTypesStackFrame::isReturnValueUndefined() const
    return self.uglySide.call(
        'ritual_ZNK3QV419MetaTypesStackFrame22isReturnValueUndefinedEv',
    )

  def argTypes(self) -> Optional[QMetaType]:
    """
    Calls Qt's 'const QMetaType *QV4::MetaTypesStackFrame::argTypes() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-metatypesstackframe.html#argTypes

    Returns
    -------

    Optional[QMetaType]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaType *QV4::MetaTypesStackFrame::argTypes() const
    address = self.uglySide.call(
        'ritual_ZNK3QV419MetaTypesStackFrame8argTypesEv',
    )
    from ..QtCore import QMetaType
    return QMetaType._cuteAt(address)

  def argv(self) -> Optional[int]:
    """
    Calls Qt's 'void **QV4::MetaTypesStackFrame::argv() const'.

    Qt's own words: https://doc.qt.io/qt-6/qv4-metatypesstackframe.html#argv

    Returns
    -------

    Optional[int]
      The address Qt gave back, a 'void **', as a number; None when Qt gave
      back no address.
    """
    #  void **QV4::MetaTypesStackFrame::argv() const
    return self.uglySide.call('ritual_ZNK3QV419MetaTypesStackFrame4argvEv')

  def returnAndArgTypes(self) -> Optional[QMetaType]:
    """
    Calls Qt's 'const QMetaType
    *QV4::MetaTypesStackFrame::returnAndArgTypes() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-metatypesstackframe.html#returnAndArgTypes

    Returns
    -------

    Optional[QMetaType]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaType *QV4::MetaTypesStackFrame::returnAndArgTypes() const
    address = self.uglySide.call(
        'ritual_ZNK3QV419MetaTypesStackFrame17returnAndArgTypesEv',
    )
    from ..QtCore import QMetaType
    return QMetaType._cuteAt(address)

  def returnAndArgValues(self) -> Optional[int]:
    """
    Calls Qt's 'void **QV4::MetaTypesStackFrame::returnAndArgValues() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-metatypesstackframe.html#returnAndArgValues

    Returns
    -------

    Optional[int]
      The address Qt gave back, a 'void **', as a number; None when Qt gave
      back no address.
    """
    #  void **QV4::MetaTypesStackFrame::returnAndArgValues() const
    return self.uglySide.call(
        'ritual_ZNK3QV419MetaTypesStackFrame18returnAndArgValuesEv',
    )

  def thisObject(self) -> Optional[QObject]:
    """
    Calls Qt's 'QObject *QV4::MetaTypesStackFrame::thisObject() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-metatypesstackframe.html#thisObject

    Returns
    -------

    Optional[QObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QObject *QV4::MetaTypesStackFrame::thisObject() const
    address = self.uglySide.call(
        'ritual_ZNK3QV419MetaTypesStackFrame10thisObjectEv',
    )
    from ..QtCore import QObject
    return QObject._cuteAt(address)

  def context(self) -> Optional[QV4.ExecutionContext]:
    """
    Calls Qt's 'ExecutionContext *QV4::MetaTypesStackFrame::context() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-metatypesstackframe.html#context

    Returns
    -------

    Optional[QV4.ExecutionContext]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  ExecutionContext *QV4::MetaTypesStackFrame::context() const
    address = self.uglySide.call(
        'ritual_ZNK3QV419MetaTypesStackFrame7contextEv',
    )
    return QV4.ExecutionContext._cuteAt(address)

  def locals(self) -> Optional[QQmlPrivate.AOTTrackedLocalsStorage]:
    """
    Calls Qt's 'const QQmlPrivate::AOTTrackedLocalsStorage
    *QV4::MetaTypesStackFrame::locals() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-metatypesstackframe.html#locals

    Returns
    -------

    Optional[QQmlPrivate.AOTTrackedLocalsStorage]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QQmlPrivate::AOTTrackedLocalsStorage
    #      *QV4::MetaTypesStackFrame::locals() const
    address = self.uglySide.call(
        'ritual_ZNK3QV419MetaTypesStackFrame6localsEv',
    )
    return QQmlPrivate.AOTTrackedLocalsStorage._cuteAt(address)

  def callContext(self) -> Optional[QV4.Heap.CallContext]:
    """
    Calls Qt's 'Heap::CallContext *QV4::MetaTypesStackFrame::callContext()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-metatypesstackframe.html#callContext

    Returns
    -------

    Optional[QV4.Heap.CallContext]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  Heap::CallContext *QV4::MetaTypesStackFrame::callContext() const
    address = self.uglySide.call(
        'ritual_ZNK3QV419MetaTypesStackFrame11callContextEv',
    )
    return QV4.Heap.CallContext._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def setReturnValueUndefined(self) -> None:
    """
    Calls Qt's 'void QV4::MetaTypesStackFrame::setReturnValueUndefined()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-metatypesstackframe.html
    """
    #  void QV4::MetaTypesStackFrame::setReturnValueUndefined()
    self.uglySide.call(
        'ritual_ZN3QV419MetaTypesStackFrame23setReturnValueUndefinedEv',
    )

  @overload(WAIT['QV4.ExecutionContext'])
  @overload(NoneType)
  def setContext(self, context: Optional[QV4.ExecutionContext]) -> None:
    """
    Calls Qt's 'void QV4::MetaTypesStackFrame::setContext(ExecutionContext
    *context)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-metatypesstackframe.html#setContext

    Parameters
    ----------

    context : Optional[QV4.ExecutionContext]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QV4::MetaTypesStackFrame::setContext(ExecutionContext *context)
    self.uglySide.call(
        'ritual_ZN3QV419MetaTypesStackFrame10setContextEPNS_16ExecutionCont'
        'extE',
        self._addressOf(context),
    )

  @overload(WAIT['QQmlPrivate.AOTTrackedLocalsStorage'])
  @overload(NoneType)
  def setLocals(
      self,
      locals: Optional[QQmlPrivate.AOTTrackedLocalsStorage],
  ) -> None:
    """
    Calls Qt's 'void QV4::MetaTypesStackFrame::setLocals(const
    QQmlPrivate::AOTTrackedLocalsStorage *locals)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-metatypesstackframe.html#setLocals

    Parameters
    ----------

    locals : Optional[QQmlPrivate.AOTTrackedLocalsStorage]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QV4::MetaTypesStackFrame::setLocals(const
    #      QQmlPrivate::AOTTrackedLocalsStorage *locals)
    self.uglySide.call(
        'ritual_ZN3QV419MetaTypesStackFrame9setLocalsEPKN11QQmlPrivate23AOT'
        'TrackedLocalsStorageE',
        self._addressOf(locals),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> MetaTypesStackFrame:
    """
    Gives a new QV4::MetaTypesStackFrame made by Qt's copy constructor: a C++
    QV4::MetaTypesStackFrame of its own, which Python owns, holding what this
    one holds.
    """
    return MetaTypesStackFrame(self)

  def __deepcopy__(self, memo: dict) -> MetaTypesStackFrame:
    """As '__copy__': C++ copies a QV4::MetaTypesStackFrame whole."""
    return MetaTypesStackFrame(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QV4::MetaTypesStackFrame::MetaTypesStackFrame()', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-metatypesstackframe.html#MetaTypesStackFrame
    """
    #  QV4::MetaTypesStackFrame::MetaTypesStackFrame()
    self._noteCreation(MetaTypesStackFrame, lambda: Rituals.callFrom(
        'QtQml', 'ritual_ZN3QV419MetaTypesStackFrameC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: MetaTypesStackFrame) -> None:
    """
    Notes what was given, for Qt's
    'QV4::MetaTypesStackFrame::MetaTypesStackFrame(const
    QV4::MetaTypesStackFrame &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-metatypesstackframe.html#MetaTypesStackFrame

    Parameters
    ----------

    other : MetaTypesStackFrame
      Passed on as a value: Qt reads the C++ QV4::MetaTypesStackFrame, which
      stays Python's own.
    """
    #  QV4::MetaTypesStackFrame::MetaTypesStackFrame(const
    #      QV4::MetaTypesStackFrame &other)
    self._noteCreation(MetaTypesStackFrame, lambda: Rituals.callFrom(
        'QtQml', 'ritual_ZN3QV419MetaTypesStackFrameC1ERKS0_',
        self._valueOf(other),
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

  @overload(
      WAIT['QV4.Function'], QObject, WAIT['QV4.ExecutionContext'], object,
      QMetaType, int,
  )
  @overload(
      WAIT['QV4.Function'], QObject, WAIT['QV4.ExecutionContext'], object,
      NoneType, int,
  )
  @overload(WAIT['QV4.Function'], QObject, NoneType, object, QMetaType, int)
  @overload(WAIT['QV4.Function'], QObject, NoneType, object, NoneType, int)
  @overload(
      WAIT['QV4.Function'], NoneType, WAIT['QV4.ExecutionContext'], object,
      QMetaType, int,
  )
  @overload(
      WAIT['QV4.Function'], NoneType, WAIT['QV4.ExecutionContext'], object,
      NoneType, int,
  )
  @overload(WAIT['QV4.Function'], NoneType, NoneType, object, QMetaType, int)
  @overload(WAIT['QV4.Function'], NoneType, NoneType, object, NoneType, int)
  @overload(
      NoneType, QObject, WAIT['QV4.ExecutionContext'], object, QMetaType,
      int,
  )
  @overload(
      NoneType, QObject, WAIT['QV4.ExecutionContext'], object, NoneType, int,
  )
  @overload(NoneType, QObject, NoneType, object, QMetaType, int)
  @overload(NoneType, QObject, NoneType, object, NoneType, int)
  @overload(
      NoneType, NoneType, WAIT['QV4.ExecutionContext'], object, QMetaType,
      int,
  )
  @overload(
      NoneType, NoneType, WAIT['QV4.ExecutionContext'], object, NoneType,
      int,
  )
  @overload(NoneType, NoneType, NoneType, object, QMetaType, int)
  @overload(NoneType, NoneType, NoneType, object, NoneType, int)
  def init(
      self,
      v4Function: Optional[QV4.Function],
      thisObject: Optional[QObject],
      context: Optional[QV4.ExecutionContext],
      returnAndArgs: object,
      metaTypes: Optional[QMetaType],
      argc: int,
  ) -> None:
    """
    Calls Qt's 'void QV4::MetaTypesStackFrame::init(Function *v4Function,
    QObject *thisObject, ExecutionContext *context, void **returnAndArgs,
    const QMetaType *metaTypes, int argc)'.

    Qt's own words: https://doc.qt.io/qt-6/qv4-metatypesstackframe.html#init

    Parameters
    ----------

    v4Function : Optional[QV4.Function]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    thisObject : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    context : Optional[QV4.ExecutionContext]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    returnAndArgs : object
      Memory Qt writes: a writable object with the buffer protocol, as a
      bytearray, a writable memoryview or an array.array, as large as Qt
      needs: Python cannot know how much Qt writes there. Qt is handed where
      it begins. An int is taken as an address and passed on as it is, and
      None as no address.

    metaTypes : Optional[QMetaType]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    argc : int
      Passed on as it is.
    """
    #  void QV4::MetaTypesStackFrame::init(Function *v4Function, QObject
    #      *thisObject, ExecutionContext *context, void **returnAndArgs,
    #      const QMetaType *metaTypes, int argc)
    returnAndArgs = self._memoryOf(returnAndArgs, ctypes.c_void_p, True)
    self.uglySide.call(
        'ritual_ZN3QV419MetaTypesStackFrame4initEPNS_8FunctionEP7QObjectPNS'
        '_16ExecutionContextEPPvPK9QMetaTypei',
        self._addressOf(v4Function), self._addressOf(thisObject, 'QObject'),
        self._addressOf(context), returnAndArgs[0],
        self._addressOf(metaTypes), argc,
    )
