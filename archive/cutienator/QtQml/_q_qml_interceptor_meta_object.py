"""
QQmlInterceptorMetaObject binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQml/6.12.0/QtQml/private/qqmlvmemetaobject_p.h, Qt 6.12.0. Changes made
#  here are lost.
#
#  Qt means QQmlInterceptorMetaObject to be private: it declares the class in
#  a header it calls private. cutienator does not care. Qt hands objects of
#  the class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

import ctypes
from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.keenum import Kee
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, CuteNum, WAIT
from ..occult import Rituals
from ..QtCore import QDynamicMetaObjectData, QMetaObject
from . import QQmlPropertyCache

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QObject
  from . import QQmlPropertyIndex, QQmlPropertyValueInterceptor
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QObject = WAIT['QObject']
  QQmlPropertyIndex = WAIT['QQmlPropertyIndex']
  QQmlPropertyValueInterceptor = WAIT['QQmlPropertyValueInterceptor']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QQmlInterceptorMetaObject(QDynamicMetaObjectData):
  """
  The cute side of Qt's QQmlInterceptorMetaObject: a plain Python object
  standing in front of one C++ QQmlInterceptorMetaObject.

  It is built on the cute 'QDynamicMetaObjectData', as Qt's
  QQmlInterceptorMetaObject is built on Qt's QDynamicMetaObjectData, and has
  everything that class has.

  C++ hands a QQmlInterceptorMetaObject around as a copy, so every C++
  QQmlInterceptorMetaObject behind a cute one is Python's own: it is removed,
  by the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QQmlInterceptorMetaObject that has a ritual and that
  Python can call so far, 11 names in all: 'registerInterceptor', 'get',
  'toDynamicMetaObject', 'propertyCache', 'setPropertyCache', 'intercepts',
  'invalidate', 'setInterceptionMode', 'metaCall', 'intercept',
  'doIntercept'. It can be made from Python, in 2 ways; see '__init__'. The
  data members of Qt's QQmlInterceptorMetaObject that Python can read are
  attributes, 2 in all: 'cache', 'interceptors'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QQmlInterceptorMetaObject::~QQmlInterceptorMetaObject()': the
    destructor: Python removes its C++ QQmlInterceptorMetaObject by it, and
    has no other use for it.

  What to expect
  --------------

  - The C++ QQmlInterceptorMetaObject is created at the first use, not by
    'QQmlInterceptorMetaObject(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QQmlInterceptorMetaObject back gives a copy the
    ritual made for Python, in a new cute QQmlInterceptorMetaObject.
  """

  #  The enums Qt writes inside QQmlInterceptorMetaObject, each a class in
  #  here as in C++, and the names Qt has for the combinations of its flags
  #  enums.

  class InterceptionBehavior(CuteNum):
    """
    The enum 'QQmlInterceptorMetaObject::InterceptionBehavior' of Qt, with
    the 2 names Qt gives in it.
    """

    Intercept = Kee[int](0)
    SkipInterception = Kee[int](1)

  class MetaObjectValidity(CuteNum):
    """
    The enum 'QQmlInterceptorMetaObject::MetaObjectValidity' of Qt, with the
    2 names Qt gives in it.
    """

    MetaObjectValid = Kee[int](0)
    MetaObjectInvalid = Kee[int](1)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(QObject)
  @overload(NoneType)
  def get(obj: Optional[QObject]) -> Optional[QQmlInterceptorMetaObject]:
    """
    Calls Qt's 'QQmlInterceptorMetaObject
    *QQmlInterceptorMetaObject::get(QObject *obj)'.

    Qt's own words: https://doc.qt.io/qt-6/qqmlinterceptormetaobject.html#get

    Parameters
    ----------

    obj : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    Optional[QQmlInterceptorMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QQmlInterceptorMetaObject *QQmlInterceptorMetaObject::get(QObject
    #      *obj)
    address = Rituals.callFrom(
        'QtQml', 'ritual_ZN25QQmlInterceptorMetaObject3getEP7QObject',
        CuteMixin._addressOf(obj, 'QObject'),
    )
    return QQmlInterceptorMetaObject._cuteAt(address)

  @staticmethod
  @overload(QObject, InterceptionBehavior)
  @overload(NoneType, InterceptionBehavior)
  def setInterceptionMode(
      object: Optional[QObject],
      behavior: InterceptionBehavior,
  ) -> None:
    """
    Calls Qt's 'void QQmlInterceptorMetaObject::setInterceptionMode(QObject
    *object, InterceptionBehavior behavior)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlinterceptormetaobject.html#setInterceptionMode

    Parameters
    ----------

    object : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    behavior : InterceptionBehavior
      Passed on as its number.
    """
    #  void QQmlInterceptorMetaObject::setInterceptionMode(QObject *object,
    #      InterceptionBehavior behavior)
    Rituals.callFrom(
        'QtQml',
        'ritual_ZN25QQmlInterceptorMetaObject19setInterceptionModeEP7QObjec'
        'tNS_20InterceptionBehaviorE',
        CuteMixin._addressOf(object, 'QObject'), behavior.value,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQmlInterceptorMetaObject'

  #  A C++ QQmlInterceptorMetaObject Python makes is of a Cute++ class, in
  #  which Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QQmlInterceptorMetaObject'

  #  Qt's '~QQmlInterceptorMetaObject()'. Naming it makes this a value class:
  #  Python owns every C++ QQmlInterceptorMetaObject behind a cute one, and
  #  removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN25QQmlInterceptorMetaObjectD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQmlInterceptorMetaObject, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  cache = Field()
  interceptors = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @cache.GET
  def _getCache(self) -> QQmlPropertyCache.ConstPtr:
    """
    Reads Qt's data member 'QQmlPropertyCache::ConstPtr
    QQmlInterceptorMetaObject::cache' in place: what it gives stands for the
    member itself, and a change made through it changes this
    QQmlInterceptorMetaObject. It keeps this object alive while it is held.
    """
    #  reads the data member QQmlPropertyCache::ConstPtr
    #      QQmlInterceptorMetaObject::cache
    address = self.uglySide.call(
        'ritual_get_25QQmlInterceptorMetaObject5cache',
    )
    return QQmlPropertyCache.ConstPtr._cuteInside(address, self)

  @interceptors.GET
  def _getInterceptors(self) -> Optional[QQmlPropertyValueInterceptor]:
    """
    Reads Qt's data member 'QQmlPropertyValueInterceptor *
    QQmlInterceptorMetaObject::interceptors'.
    """
    #  reads the data member QQmlPropertyValueInterceptor *
    #      QQmlInterceptorMetaObject::interceptors
    address = self.uglySide.call(
        'ritual_get_25QQmlInterceptorMetaObject12interceptors',
    )
    from . import QQmlPropertyValueInterceptor
    return QQmlPropertyValueInterceptor._cuteAt(address)

  def propertyCache(self) -> QQmlPropertyCache.ConstPtr:
    """
    Calls Qt's 'QQmlPropertyCache::ConstPtr
    QQmlInterceptorMetaObject::propertyCache() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlinterceptormetaobject.html#propertyCache

    Returns
    -------

    QQmlPropertyCache.ConstPtr
      A new cute QQmlPropertyCache::ConstPtr around the copy Qt gave back.
      Python owns it.
    """
    #  QQmlPropertyCache::ConstPtr QQmlInterceptorMetaObject::propertyCache()
    #      const
    address = self.uglySide.call(
        'ritual_ZNK25QQmlInterceptorMetaObject13propertyCacheEv',
    )
    return QQmlPropertyCache.ConstPtr._cuteOwning(address)

  @overload(QQmlPropertyIndex)
  def intercepts(self, propertyIndex: QQmlPropertyIndex) -> bool:
    """
    Calls Qt's 'bool QQmlInterceptorMetaObject::intercepts(QQmlPropertyIndex
    propertyIndex) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlinterceptormetaobject.html#intercepts

    Parameters
    ----------

    propertyIndex : QQmlPropertyIndex
      Passed on as a value: Qt reads the C++ QQmlPropertyIndex, which stays
      Python's own.
    """
    #  bool QQmlInterceptorMetaObject::intercepts(QQmlPropertyIndex
    #      propertyIndex) const
    return self.uglySide.call(
        'ritual_ZNK25QQmlInterceptorMetaObject10interceptsE17QQmlPropertyIn'
        'dex',
        self._valueOf(propertyIndex),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @cache.SET
  def _setCache(self, value: QQmlPropertyCache.ConstPtr) -> None:
    """
    Writes Qt's data member 'QQmlPropertyCache::ConstPtr
    QQmlInterceptorMetaObject::cache'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, QQmlPropertyCache.ConstPtr):
      raise TypeException('cache', value, QQmlPropertyCache.ConstPtr)
    #  writes the data member QQmlPropertyCache::ConstPtr
    #      QQmlInterceptorMetaObject::cache
    self.uglySide.call(
        'ritual_set_25QQmlInterceptorMetaObject5cache', self._valueOf(value),
    )

  @interceptors.SET
  def _setInterceptors(self, value: QQmlPropertyValueInterceptor) -> None:
    """
    Writes Qt's data member 'QQmlPropertyValueInterceptor *
    QQmlInterceptorMetaObject::interceptors'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from . import QQmlPropertyValueInterceptor
    if not isinstance(value, (QQmlPropertyValueInterceptor, NoneType)):
      raise TypeException(
          'interceptors', value, QQmlPropertyValueInterceptor, NoneType)
    #  writes the data member QQmlPropertyValueInterceptor *
    #      QQmlInterceptorMetaObject::interceptors
    self.uglySide.call(
        'ritual_set_25QQmlInterceptorMetaObject12interceptors',
        self._addressOf(value, 'QQmlPropertyValueInterceptor'),
    )

  @overload(QQmlPropertyCache.ConstPtr)
  def setPropertyCache(self, newCache: QQmlPropertyCache.ConstPtr) -> None:
    """
    Calls Qt's 'void QQmlInterceptorMetaObject::setPropertyCache(const
    QQmlPropertyCache::ConstPtr &newCache)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlinterceptormetaobject.html#setPropertyCache

    Parameters
    ----------

    newCache : QQmlPropertyCache.ConstPtr
      Passed on as a value: Qt reads the C++ QQmlPropertyCache::ConstPtr,
      which stays Python's own.
    """
    #  void QQmlInterceptorMetaObject::setPropertyCache(const
    #      QQmlPropertyCache::ConstPtr &newCache)
    self.uglySide.call(
        'ritual_ZN25QQmlInterceptorMetaObject16setPropertyCacheERKN17QQmlPr'
        'opertyCache8ConstPtrE',
        self._valueOf(newCache),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QQmlInterceptorMetaObject:
    """
    Gives a new QQmlInterceptorMetaObject made by Qt's copy constructor: a
    C++ QQmlInterceptorMetaObject of its own, which Python owns, holding what
    this one holds.
    """
    return QQmlInterceptorMetaObject(self)

  def __deepcopy__(self, memo: dict) -> QQmlInterceptorMetaObject:
    """As '__copy__': C++ copies a QQmlInterceptorMetaObject whole."""
    return QQmlInterceptorMetaObject(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(QObject, QQmlPropertyCache.ConstPtr)
  @overload(NoneType, QQmlPropertyCache.ConstPtr)
  def __init__(
      self,
      obj: Optional[QObject],
      cache: QQmlPropertyCache.ConstPtr,
  ) -> None:
    """
    Notes what was given, for Qt's
    'QQmlInterceptorMetaObject::QQmlInterceptorMetaObject(QObject *obj, const
    QQmlPropertyCache::ConstPtr &cache)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlinterceptormetaobject.html

    Parameters
    ----------

    obj : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    cache : QQmlPropertyCache.ConstPtr
      Passed on as a value: Qt reads the C++ QQmlPropertyCache::ConstPtr,
      which stays Python's own.
    """
    #  QQmlInterceptorMetaObject::QQmlInterceptorMetaObject(QObject *obj,
    #      const QQmlPropertyCache::ConstPtr &cache)
    self._noteCreation(QQmlInterceptorMetaObject, lambda: Rituals.callFrom(
        'QtQml',
        'ritual_ZN25QQmlInterceptorMetaObjectC1EP7QObjectRKN17QQmlPropertyC'
        'ache8ConstPtrE',
        self._addressOf(obj, 'QObject'), self._valueOf(cache),
    ))

  @overload(THIS)
  def __init__(self, other: QQmlInterceptorMetaObject) -> None:
    """
    Notes what was given, for Qt's
    'QQmlInterceptorMetaObject::QQmlInterceptorMetaObject(const
    QQmlInterceptorMetaObject &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlinterceptormetaobject.html

    Parameters
    ----------

    other : QQmlInterceptorMetaObject
      Passed on as a value: Qt reads the C++ QQmlInterceptorMetaObject, which
      stays Python's own.
    """
    #  QQmlInterceptorMetaObject::QQmlInterceptorMetaObject(const
    #      QQmlInterceptorMetaObject &other)
    self._noteCreation(QQmlInterceptorMetaObject, lambda: Rituals.callFrom(
        'QtQml', 'ritual_ZN25QQmlInterceptorMetaObjectC1ERKS_',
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

  @overload(QQmlPropertyIndex, QQmlPropertyValueInterceptor)
  @overload(QQmlPropertyIndex, NoneType)
  def registerInterceptor(
      self,
      index: QQmlPropertyIndex,
      interceptor: Optional[QQmlPropertyValueInterceptor],
  ) -> None:
    """
    Calls Qt's 'void
    QQmlInterceptorMetaObject::registerInterceptor(QQmlPropertyIndex index,
    QQmlPropertyValueInterceptor *interceptor)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlinterceptormetaobject.html#registerInterceptor

    Parameters
    ----------

    index : QQmlPropertyIndex
      Passed on as a value: Qt reads the C++ QQmlPropertyIndex, which stays
      Python's own.

    interceptor : Optional[QQmlPropertyValueInterceptor]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQmlInterceptorMetaObject::registerInterceptor(QQmlPropertyIndex
    #      index, QQmlPropertyValueInterceptor *interceptor)
    self.uglySide.call(
        'ritual_ZN25QQmlInterceptorMetaObject19registerInterceptorE17QQmlPr'
        'opertyIndexP28QQmlPropertyValueInterceptor',
        self._valueOf(index), self._addressOf(interceptor,
        'QQmlPropertyValueInterceptor'),
    )

  @overload(QObject)
  @overload(NoneType)
  def toDynamicMetaObject(
      self,
      o: Optional[QObject],
  ) -> Optional[QMetaObject]:
    """
    Calls Qt's 'QMetaObject
    *QQmlInterceptorMetaObject::toDynamicMetaObject(QObject *o)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlinterceptormetaobject.html#toDynamicMetaObject

    Parameters
    ----------

    o : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QMetaObject *QQmlInterceptorMetaObject::toDynamicMetaObject(QObject
    #      *o)
    ritual = (
        'ritual_ZN25QQmlInterceptorMetaObject19toDynamicMetaObjectEP7QObjec'
        't')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN25QQmlInterceptorMetaObject19toDynamicMetaObjectEP7'
          'QObject')
    address = self.uglySide.call(ritual, self._addressOf(o, 'QObject'))
    return QMetaObject._cuteAt(address)

  def invalidate(self) -> None:
    """
    Calls Qt's 'void QQmlInterceptorMetaObject::invalidate()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlinterceptormetaobject.html#invalidate
    """
    #  void QQmlInterceptorMetaObject::invalidate()
    self.uglySide.call('ritual_ZN25QQmlInterceptorMetaObject10invalidateEv')

  @overload(QObject, QMetaObject.Call, int, object)
  @overload(NoneType, QMetaObject.Call, int, object)
  def metaCall(
      self,
      o: Optional[QObject],
      c: QMetaObject.Call,
      id: int,
      a: object,
  ) -> int:
    """
    Calls Qt's 'int QQmlInterceptorMetaObject::metaCall(QObject *o,
    QMetaObject::Call c, int id, void **a)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlinterceptormetaobject.html#metaCall

    Parameters
    ----------

    o : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    c : QMetaObject.Call
      Passed on as its number.

    id : int
      Passed on as it is.

    a : object
      Memory Qt writes: a writable object with the buffer protocol, as a
      bytearray, a writable memoryview or an array.array, as large as Qt
      needs: Python cannot know how much Qt writes there. Qt is handed where
      it begins. An int is taken as an address and passed on as it is, and
      None as no address.
    """
    #  int QQmlInterceptorMetaObject::metaCall(QObject *o, QMetaObject::Call
    #      c, int id, void **a)
    a = self._memoryOf(a, ctypes.c_void_p, True)
    ritual = (
        'ritual_ZN25QQmlInterceptorMetaObject8metaCallEP7QObjectN11QMetaObj'
        'ect4CallEiPPv')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN25QQmlInterceptorMetaObject8metaCallEP7QObjectN11QM'
          'etaObject4CallEiPPv')
    return self.uglySide.call(
        ritual, self._addressOf(o, 'QObject'), c.value, id, a[0],
    )

  @overload(QMetaObject.Call, int, object)
  def intercept(self, c: QMetaObject.Call, id: int, a: object) -> bool:
    """
    Calls Qt's 'bool QQmlInterceptorMetaObject::intercept(QMetaObject::Call
    c, int id, void **a)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlinterceptormetaobject.html#intercept

    Parameters
    ----------

    c : QMetaObject.Call
      Passed on as its number.

    id : int
      Passed on as it is.

    a : object
      Memory Qt writes: a writable object with the buffer protocol, as a
      bytearray, a writable memoryview or an array.array, as large as Qt
      needs: Python cannot know how much Qt writes there. Qt is handed where
      it begins. An int is taken as an address and passed on as it is, and
      None as no address.
    """
    #  bool QQmlInterceptorMetaObject::intercept(QMetaObject::Call c, int id,
    #      void **a)
    a = self._memoryOf(a, ctypes.c_void_p, True)
    return self.uglySide.call(
        'ritual_ZN25QQmlInterceptorMetaObject9interceptEN11QMetaObject4Call'
        'EiPPv',
        c.value, id, a[0],
    )

  @overload(QMetaObject.Call, int, object)
  def doIntercept(self, c: QMetaObject.Call, id: int, a: object) -> bool:
    """
    Calls Qt's 'bool QQmlInterceptorMetaObject::doIntercept(QMetaObject::Call
    c, int id, void **a)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlinterceptormetaobject.html#doIntercept

    Parameters
    ----------

    c : QMetaObject.Call
      Passed on as its number.

    id : int
      Passed on as it is.

    a : object
      Memory Qt writes: a writable object with the buffer protocol, as a
      bytearray, a writable memoryview or an array.array, as large as Qt
      needs: Python cannot know how much Qt writes there. Qt is handed where
      it begins. An int is taken as an address and passed on as it is, and
      None as no address.
    """
    #  bool QQmlInterceptorMetaObject::doIntercept(QMetaObject::Call c, int
    #      id, void **a)
    a = self._memoryOf(a, ctypes.c_void_p, True)
    return self.uglySide.call(
        'ritual_ZN25QQmlInterceptorMetaObject11doInterceptEN11QMetaObject4C'
        'allEiPPv',
        c.value, id, a[0],
    )
