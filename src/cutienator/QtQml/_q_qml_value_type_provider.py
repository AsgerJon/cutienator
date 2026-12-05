"""
QQmlValueTypeProvider binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQml/6.12.0/QtQml/private/qqmlglobal_p.h, Qt 6.12.0. Changes made here
#  are lost.
#
#  Qt means QQmlValueTypeProvider to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

import ctypes
from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals
from . import QV4

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QMetaObject, QMetaType, QVariant
  from . import QJSValue, QQmlType
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QJSValue = WAIT['QJSValue']
  QMetaObject = WAIT['QMetaObject']
  QMetaType = WAIT['QMetaType']
  QQmlType = WAIT['QQmlType']
  QVariant = WAIT['QVariant']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QQmlValueTypeProvider(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QQmlValueTypeProvider: a plain Python object standing
  in front of one C++ QQmlValueTypeProvider.

  C++ hands a QQmlValueTypeProvider around as a copy, so every C++
  QQmlValueTypeProvider behind a cute one is Python's own: it is removed, by
  the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QQmlValueTypeProvider that has a ritual and that
  Python can call so far, 4 names in all: 'populateValueType',
  'heapCreateValueType', 'constructValueType', 'createValueType'. It can be
  made from Python, in 2 ways; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QQmlValueTypeProvider::~QQmlValueTypeProvider()': the destructor:
    Python removes its C++ QQmlValueTypeProvider by it, and has no other use
    for it.

  What to expect
  --------------

  - The C++ QQmlValueTypeProvider is created at the first use, not by
    'QQmlValueTypeProvider(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QQmlValueTypeProvider back gives a copy the ritual
    made for Python, in a new cute QQmlValueTypeProvider.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(
      QMetaType, object, WAIT['QV4.Value'], WAIT['QV4.ExecutionEngine'],
  )
  @overload(QMetaType, object, WAIT['QV4.Value'], NoneType)
  def populateValueType(
      targetMetaType: QMetaType,
      target: object,
      source: QV4.Value,
      engine: Optional[QV4.ExecutionEngine],
  ) -> bool:
    """
    Calls Qt's 'bool QQmlValueTypeProvider::populateValueType(QMetaType
    targetMetaType, void *target, const QV4::Value &source,
    QV4::ExecutionEngine *engine)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlvaluetypeprovider.html#populateValueType

    Parameters
    ----------

    targetMetaType : QMetaType
      Passed on as a value: Qt reads the C++ QMetaType, which stays Python's
      own.

    target : object
      Memory Qt writes: a writable object with the buffer protocol, as a
      bytearray, a writable memoryview or an array.array, as large as Qt
      needs: Python cannot know how much Qt writes there. Qt is handed where
      it begins. An int is taken as an address and passed on as it is, and
      None as no address.

    source : QV4.Value
      Passed on as a value: Qt reads the C++ QV4::Value, which stays Python's
      own.

    engine : Optional[QV4.ExecutionEngine]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  bool QQmlValueTypeProvider::populateValueType(QMetaType
    #      targetMetaType, void *target, const QV4::Value &source,
    #      QV4::ExecutionEngine *engine)
    target = CuteMixin._memoryOf(target, None, True)
    return Rituals.callFrom(
        'QtQml',
        'ritual_ZN21QQmlValueTypeProvider17populateValueTypeE9QMetaTypePvRK'
        'N3QV45ValueEPNS2_15ExecutionEngineE',
        CuteMixin._valueOf(targetMetaType), target[0],
        CuteMixin._valueOf(source), CuteMixin._addressOf(engine),
    )

  @staticmethod
  @overload(
      QMetaType, object, QMetaType, object, WAIT['QV4.ExecutionEngine'],
  )
  @overload(QMetaType, object, QMetaType, object, NoneType)
  def populateValueType(
      targetMetaType: QMetaType,
      target: object,
      sourceMetaType: QMetaType,
      source: object,
      engine: Optional[QV4.ExecutionEngine],
  ) -> bool:
    """
    Calls Qt's 'bool QQmlValueTypeProvider::populateValueType(QMetaType
    targetMetaType, void *target, QMetaType sourceMetaType, void *source,
    QV4::ExecutionEngine *engine)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlvaluetypeprovider.html#populateValueType

    Parameters
    ----------

    targetMetaType : QMetaType
      Passed on as a value: Qt reads the C++ QMetaType, which stays Python's
      own.

    target : object
      Memory Qt writes: a writable object with the buffer protocol, as a
      bytearray, a writable memoryview or an array.array, as large as Qt
      needs: Python cannot know how much Qt writes there. Qt is handed where
      it begins. An int is taken as an address and passed on as it is, and
      None as no address.

    sourceMetaType : QMetaType
      Passed on as a value: Qt reads the C++ QMetaType, which stays Python's
      own.

    source : object
      Memory Qt writes: a writable object with the buffer protocol, as a
      bytearray, a writable memoryview or an array.array, as large as Qt
      needs: Python cannot know how much Qt writes there. Qt is handed where
      it begins. An int is taken as an address and passed on as it is, and
      None as no address.

    engine : Optional[QV4.ExecutionEngine]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  bool QQmlValueTypeProvider::populateValueType(QMetaType
    #      targetMetaType, void *target, QMetaType sourceMetaType, void
    #      *source, QV4::ExecutionEngine *engine)
    target = CuteMixin._memoryOf(target, None, True)
    source = CuteMixin._memoryOf(source, None, True)
    return Rituals.callFrom(
        'QtQml',
        'ritual_ZN21QQmlValueTypeProvider17populateValueTypeE9QMetaTypePvS0'
        '_S1_PN3QV415ExecutionEngineE',
        CuteMixin._valueOf(targetMetaType), target[0],
        CuteMixin._valueOf(sourceMetaType), source[0],
        CuteMixin._addressOf(engine),
    )

  @staticmethod
  @overload(QQmlType, WAIT['QV4.Value'], WAIT['QV4.ExecutionEngine'])
  @overload(QQmlType, WAIT['QV4.Value'], NoneType)
  def heapCreateValueType(
      targetType: QQmlType,
      source: QV4.Value,
      engine: Optional[QV4.ExecutionEngine],
  ) -> Optional[int]:
    """
    Calls Qt's 'void *QQmlValueTypeProvider::heapCreateValueType(const
    QQmlType &targetType, const QV4::Value &source, QV4::ExecutionEngine
    *engine)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlvaluetypeprovider.html#heapCreateValueType

    Parameters
    ----------

    targetType : QQmlType
      Passed on as a value: Qt reads the C++ QQmlType, which stays Python's
      own.

    source : QV4.Value
      Passed on as a value: Qt reads the C++ QV4::Value, which stays Python's
      own.

    engine : Optional[QV4.ExecutionEngine]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    Optional[int]
      The address Qt gave back, a 'void *', as a number; None when Qt gave
      back no address.
    """
    #  void *QQmlValueTypeProvider::heapCreateValueType(const QQmlType
    #      &targetType, const QV4::Value &source, QV4::ExecutionEngine
    #      *engine)
    return Rituals.callFrom(
        'QtQml',
        'ritual_ZN21QQmlValueTypeProvider19heapCreateValueTypeERK8QQmlTypeR'
        'KN3QV45ValueEPNS3_15ExecutionEngineE',
        CuteMixin._valueOf(targetType), CuteMixin._valueOf(source),
        CuteMixin._addressOf(engine),
    )

  @staticmethod
  @overload(QMetaType, QMetaObject, int, object)
  @overload(QMetaType, NoneType, int, object)
  def constructValueType(
      targetMetaType: QMetaType,
      targetMetaObject: Optional[QMetaObject],
      ctorIndex: int,
      args: object,
  ) -> QVariant:
    """
    Calls Qt's 'QVariant QQmlValueTypeProvider::constructValueType(QMetaType
    targetMetaType, const QMetaObject *targetMetaObject, int ctorIndex, void
    **args)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlvaluetypeprovider.html#constructValueType

    Parameters
    ----------

    targetMetaType : QMetaType
      Passed on as a value: Qt reads the C++ QMetaType, which stays Python's
      own.

    targetMetaObject : Optional[QMetaObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    ctorIndex : int
      Passed on as it is.

    args : object
      Memory Qt writes: a writable object with the buffer protocol, as a
      bytearray, a writable memoryview or an array.array, as large as Qt
      needs: Python cannot know how much Qt writes there. Qt is handed where
      it begins. An int is taken as an address and passed on as it is, and
      None as no address.

    Returns
    -------

    QVariant
      A new cute QVariant around the copy Qt gave back. Python owns it.
    """
    #  QVariant QQmlValueTypeProvider::constructValueType(QMetaType
    #      targetMetaType, const QMetaObject *targetMetaObject, int
    #      ctorIndex, void **args)
    args = CuteMixin._memoryOf(args, ctypes.c_void_p, True)
    address = Rituals.callFrom(
        'QtQml',
        'ritual_ZN21QQmlValueTypeProvider18constructValueTypeE9QMetaTypePK1'
        '1QMetaObjectiPPv',
        CuteMixin._valueOf(targetMetaType),
        CuteMixin._addressOf(targetMetaObject, 'QMetaObject'), ctorIndex,
        args[0],
    )
    from ..QtCore import QVariant
    return QVariant._cuteOwning(address)

  @staticmethod
  @overload(QJSValue, QMetaType)
  def createValueType(s: QJSValue, metaType: QMetaType) -> QVariant:
    """
    Calls Qt's 'QVariant QQmlValueTypeProvider::createValueType(const
    QJSValue &a0, QMetaType a1)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlvaluetypeprovider.html#createValueType

    Parameters
    ----------

    s : QJSValue
      Passed on as a value: Qt reads the C++ QJSValue, which stays Python's
      own.

    metaType : QMetaType
      Passed on as a value: Qt reads the C++ QMetaType, which stays Python's
      own.

    Returns
    -------

    QVariant
      A new cute QVariant around the copy Qt gave back. Python owns it.
    """
    #  QVariant QQmlValueTypeProvider::createValueType(const QJSValue &a0,
    #      QMetaType a1)
    address = Rituals.callFrom(
        'QtQml',
        'ritual_ZN21QQmlValueTypeProvider15createValueTypeERK8QJSValue9QMet'
        'aType',
        CuteMixin._valueOf(s), CuteMixin._valueOf(metaType),
    )
    from ..QtCore import QVariant
    return QVariant._cuteOwning(address)

  @staticmethod
  @overload(str, QMetaType)
  def createValueType(s: str, metaType: QMetaType) -> QVariant:
    """
    Calls Qt's 'QVariant QQmlValueTypeProvider::createValueType(const QString
    &a0, QMetaType a1)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlvaluetypeprovider.html#createValueType

    Parameters
    ----------

    s : str
      Passed on as it is: a QString is made of it for the call.

    metaType : QMetaType
      Passed on as a value: Qt reads the C++ QMetaType, which stays Python's
      own.

    Returns
    -------

    QVariant
      A new cute QVariant around the copy Qt gave back. Python owns it.
    """
    #  QVariant QQmlValueTypeProvider::createValueType(const QString &a0,
    #      QMetaType a1)
    address = Rituals.callFrom(
        'QtQml',
        'ritual_ZN21QQmlValueTypeProvider15createValueTypeERK7QString9QMeta'
        'Type',
        s, CuteMixin._valueOf(metaType),
    )
    from ..QtCore import QVariant
    return QVariant._cuteOwning(address)

  @staticmethod
  @overload(WAIT['QV4.Value'], QMetaType, WAIT['QV4.ExecutionEngine'])
  @overload(WAIT['QV4.Value'], QMetaType, NoneType)
  def createValueType(
      s: QV4.Value,
      metaType: QMetaType,
      engine: Optional[QV4.ExecutionEngine],
  ) -> QVariant:
    """
    Calls Qt's 'QVariant QQmlValueTypeProvider::createValueType(const
    QV4::Value &a0, QMetaType a1, QV4::ExecutionEngine *a2)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlvaluetypeprovider.html#createValueType

    Parameters
    ----------

    s : QV4.Value
      Passed on as a value: Qt reads the C++ QV4::Value, which stays Python's
      own.

    metaType : QMetaType
      Passed on as a value: Qt reads the C++ QMetaType, which stays Python's
      own.

    engine : Optional[QV4.ExecutionEngine]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    QVariant
      A new cute QVariant around the copy Qt gave back. Python owns it.
    """
    #  QVariant QQmlValueTypeProvider::createValueType(const QV4::Value &a0,
    #      QMetaType a1, QV4::ExecutionEngine *a2)
    address = Rituals.callFrom(
        'QtQml',
        'ritual_ZN21QQmlValueTypeProvider15createValueTypeERKN3QV45ValueE9Q'
        'MetaTypePNS0_15ExecutionEngineE',
        CuteMixin._valueOf(s), CuteMixin._valueOf(metaType),
        CuteMixin._addressOf(engine),
    )
    from ..QtCore import QVariant
    return QVariant._cuteOwning(address)

  @staticmethod
  @overload(QVariant, QMetaType, WAIT['QV4.ExecutionEngine'])
  @overload(QVariant, QMetaType, NoneType)
  def createValueType(
      s: QVariant,
      metaType: QMetaType,
      engine: Optional[QV4.ExecutionEngine],
  ) -> QVariant:
    """
    Calls Qt's 'QVariant QQmlValueTypeProvider::createValueType(const
    QVariant &a0, QMetaType a1, QV4::ExecutionEngine *a2)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlvaluetypeprovider.html#createValueType

    Parameters
    ----------

    s : QVariant
      Passed on as a value: Qt reads the C++ QVariant, which stays Python's
      own.

    metaType : QMetaType
      Passed on as a value: Qt reads the C++ QMetaType, which stays Python's
      own.

    engine : Optional[QV4.ExecutionEngine]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    QVariant
      A new cute QVariant around the copy Qt gave back. Python owns it.
    """
    #  QVariant QQmlValueTypeProvider::createValueType(const QVariant &a0,
    #      QMetaType a1, QV4::ExecutionEngine *a2)
    address = Rituals.callFrom(
        'QtQml',
        'ritual_ZN21QQmlValueTypeProvider15createValueTypeERK8QVariant9QMet'
        'aTypePN3QV415ExecutionEngineE',
        CuteMixin._valueOf(s), CuteMixin._valueOf(metaType),
        CuteMixin._addressOf(engine),
    )
    from ..QtCore import QVariant
    return QVariant._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQmlValueTypeProvider'

  #  Qt's '~QQmlValueTypeProvider()'. Naming it makes this a value class:
  #  Python owns every C++ QQmlValueTypeProvider behind a cute one, and
  #  removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN21QQmlValueTypeProviderD1Ev'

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

  def __copy__(self) -> QQmlValueTypeProvider:
    """
    Gives a new QQmlValueTypeProvider made by Qt's copy constructor: a C++
    QQmlValueTypeProvider of its own, which Python owns, holding what this
    one holds.
    """
    return QQmlValueTypeProvider(self)

  def __deepcopy__(self, memo: dict) -> QQmlValueTypeProvider:
    """As '__copy__': C++ copies a QQmlValueTypeProvider whole."""
    return QQmlValueTypeProvider(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QQmlValueTypeProvider::QQmlValueTypeProvider()', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlvaluetypeprovider.html#QQmlValueTypeProvider
    """
    #  QQmlValueTypeProvider::QQmlValueTypeProvider()
    self._noteCreation(QQmlValueTypeProvider, lambda: Rituals.callFrom(
        'QtQml', 'ritual_ZN21QQmlValueTypeProviderC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QQmlValueTypeProvider) -> None:
    """
    Notes what was given, for Qt's
    'QQmlValueTypeProvider::QQmlValueTypeProvider(const QQmlValueTypeProvider
    &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlvaluetypeprovider.html#QQmlValueTypeProvider

    Parameters
    ----------

    other : QQmlValueTypeProvider
      Passed on as a value: Qt reads the C++ QQmlValueTypeProvider, which
      stays Python's own.
    """
    #  QQmlValueTypeProvider::QQmlValueTypeProvider(const
    #      QQmlValueTypeProvider &other)
    self._noteCreation(QQmlValueTypeProvider, lambda: Rituals.callFrom(
        'QtQml', 'ritual_ZN21QQmlValueTypeProviderC1ERKS_',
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
