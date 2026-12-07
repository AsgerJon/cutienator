"""
QQmlProxyMetaObject binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQml/6.12.0/QtQml/private/qqmlproxymetaobject_p.h, Qt 6.12.0. Changes
#  made here are lost.
#
#  Qt means QQmlProxyMetaObject to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

import ctypes
import builtins
from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals
from ..QtCore import QDynamicMetaObjectData, QList, QMetaObject

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QObject
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QObject = WAIT['QObject']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QQmlProxyMetaObject(QDynamicMetaObjectData):
  """
  The cute side of Qt's QQmlProxyMetaObject: a plain Python object standing
  in front of one C++ QQmlProxyMetaObject.

  It is built on the cute 'QDynamicMetaObjectData', as Qt's
  QQmlProxyMetaObject is built on Qt's QDynamicMetaObjectData, and has
  everything that class has.

  C++ hands a QQmlProxyMetaObject around as a copy, so every C++
  QQmlProxyMetaObject behind a cute one is Python's own: it is removed, by
  the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QQmlProxyMetaObject that has a ritual and that
  Python can call so far, 5 names in all: 'extensionObjectId', 'metaCall',
  'toDynamicMetaObject', 'objectDestroyed', 'getProxy'. It can be made from
  Python, in 2 ways; see '__init__'. The data members of Qt's
  QQmlProxyMetaObject that Python can read are attributes, 5 in all:
  'metaObjects', 'proxies', 'parent', 'metaObject', 'object'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QQmlProxyMetaObject::~QQmlProxyMetaObject()': the destructor:
    Python removes its C++ QQmlProxyMetaObject by it, and has no other use
    for it.
  - Qt's 'writes the data member const QList<ProxyData> *
    QQmlProxyMetaObject::metaObjects': a data member of a type Python has no
    way to hand over yet.
  - Qt's 'writes the data member QObject ** QQmlProxyMetaObject::proxies': a
    data member of a type Python has no way to hand over yet.

  What to expect
  --------------

  - The C++ QQmlProxyMetaObject is created at the first use, not by
    'QQmlProxyMetaObject(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QQmlProxyMetaObject back gives a copy the ritual made
    for Python, in a new cute QQmlProxyMetaObject.
  """

  #  The classes Qt writes inside QQmlProxyMetaObject, each a class in here
  #  as in C++.

  class ProxyData(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QQmlProxyMetaObject::ProxyData: a plain Python
    object standing in front of one C++ QQmlProxyMetaObject::ProxyData.

    C++ hands a QQmlProxyMetaObject::ProxyData around as a copy, so every C++
    QQmlProxyMetaObject::ProxyData behind a cute one is Python's own: it is
    removed, by the ritual named in '__delete_ritual__', when the cute object
    goes.

    What exists
    -----------

    No function of Qt's QQmlProxyMetaObject::ProxyData yet. It can be made
    from Python, in 2 ways; see '__init__'. The data members of Qt's
    QQmlProxyMetaObject::ProxyData that Python can read are attributes, 4 in
    all: 'metaObject', 'createFunc', 'propertyOffset', 'methodOffset'; see
    the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QQmlProxyMetaObject::ProxyData::~ProxyData()': the destructor:
      Python removes its C++ QQmlProxyMetaObject::ProxyData by it, and has no
      other use for it.
    - Qt's 'writes the data member CreateFunc
      QQmlProxyMetaObject::ProxyData::createFunc': a data member of a type
      Python has no way to hand over yet.

    What to expect
    --------------

    - The C++ QQmlProxyMetaObject::ProxyData is created at the first use, not
      by 'QQmlProxyMetaObject::ProxyData(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QQmlProxyMetaObject::ProxyData back gives a copy
      the ritual made for Python, in a new cute
      QQmlProxyMetaObject::ProxyData.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QQmlProxyMetaObject::ProxyData'

    #  Qt's '~QQmlProxyMetaObject::ProxyData()'. Naming it makes this a value
    #  class: Python owns every C++ QQmlProxyMetaObject::ProxyData behind a
    #  cute one, and removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN19QQmlProxyMetaObject9ProxyDataD1Ev'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QQmlProxyMetaObject::ProxyData, each read and
    #  written by rituals of its own. A member that is a value of a class is
    #  read in place: what reading it gives stands for the member itself, so
    #  a change made through it changes this object, as in C++. One that
    #  cannot be changed has no function writing it, and writing it is
    #  refused.
    metaObject = Field()
    createFunc = Field()
    propertyOffset = Field()
    methodOffset = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @metaObject.GET
    def _getMetaObject(self) -> Optional[QMetaObject]:
      """
      Reads Qt's data member 'QMetaObject *
      QQmlProxyMetaObject::ProxyData::metaObject'.
      """
      #  reads the data member QMetaObject *
      #      QQmlProxyMetaObject::ProxyData::metaObject
      address = self.uglySide.call(
          'ritual_get_19QQmlProxyMetaObject9ProxyData10metaObject',
      )
      from ..QtCore import QMetaObject
      return QMetaObject._cuteAt(address)

    @createFunc.GET
    def _getCreateFunc(self) -> Optional[int]:
      """
      Reads Qt's data member 'QQmlProxyMetaObject::ProxyData::CreateFunc
      QQmlProxyMetaObject::ProxyData::createFunc'.
      """
      #  reads the data member CreateFunc
      #      QQmlProxyMetaObject::ProxyData::createFunc
      return self.uglySide.call(
          'ritual_get_19QQmlProxyMetaObject9ProxyData10createFunc',
      )

    @propertyOffset.GET
    def _getPropertyOffset(self) -> int:
      """
      Reads Qt's data member 'int
      QQmlProxyMetaObject::ProxyData::propertyOffset'.
      """
      #  reads the data member int
      #      QQmlProxyMetaObject::ProxyData::propertyOffset
      return self.uglySide.call(
          'ritual_get_19QQmlProxyMetaObject9ProxyData14propertyOffset',
      )

    @methodOffset.GET
    def _getMethodOffset(self) -> int:
      """
      Reads Qt's data member 'int
      QQmlProxyMetaObject::ProxyData::methodOffset'.
      """
      #  reads the data member int
      #      QQmlProxyMetaObject::ProxyData::methodOffset
      return self.uglySide.call(
          'ritual_get_19QQmlProxyMetaObject9ProxyData12methodOffset',
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @metaObject.SET
    def _setMetaObject(self, value: QMetaObject) -> None:
      """
      Writes Qt's data member 'QMetaObject *
      QQmlProxyMetaObject::ProxyData::metaObject'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      from ..QtCore import QMetaObject
      if not isinstance(value, (QMetaObject, NoneType)):
        raise TypeException('metaObject', value, QMetaObject, NoneType)
      #  writes the data member QMetaObject *
      #      QQmlProxyMetaObject::ProxyData::metaObject
      self.uglySide.call(
          'ritual_set_19QQmlProxyMetaObject9ProxyData10metaObject',
          self._addressOf(value, 'QMetaObject'),
      )

    @propertyOffset.SET
    def _setPropertyOffset(self, value: int) -> None:
      """
      Writes Qt's data member 'int
      QQmlProxyMetaObject::ProxyData::propertyOffset'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('propertyOffset', value, int)
      #  writes the data member int
      #      QQmlProxyMetaObject::ProxyData::propertyOffset
      self.uglySide.call(
          'ritual_set_19QQmlProxyMetaObject9ProxyData14propertyOffset',
          value,
      )

    @methodOffset.SET
    def _setMethodOffset(self, value: int) -> None:
      """
      Writes Qt's data member 'int
      QQmlProxyMetaObject::ProxyData::methodOffset'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('methodOffset', value, int)
      #  writes the data member int
      #      QQmlProxyMetaObject::ProxyData::methodOffset
      self.uglySide.call(
          'ritual_set_19QQmlProxyMetaObject9ProxyData12methodOffset', value,
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> ProxyData:
      """
      Gives a new QQmlProxyMetaObject::ProxyData made by Qt's copy
      constructor: a C++ QQmlProxyMetaObject::ProxyData of its own, which
      Python owns, holding what this one holds.
      """
      return QQmlProxyMetaObject.ProxyData(self)

    def __deepcopy__(self, memo: dict) -> ProxyData:
      """As '__copy__': C++ copies a QQmlProxyMetaObject::ProxyData whole."""
      return QQmlProxyMetaObject.ProxyData(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QQmlProxyMetaObject::ProxyData::ProxyData()', which is called at the
      first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qqmlproxymetaobject-proxydata.html#ProxyData
      """
      #  QQmlProxyMetaObject::ProxyData::ProxyData()
      self._noteCreation(
          QQmlProxyMetaObject.ProxyData, lambda: Rituals.callFrom(
              'QtQml', 'ritual_ZN19QQmlProxyMetaObject9ProxyDataC1Ev',
          ))

    @overload(THIS)
    def __init__(self, other: QQmlProxyMetaObject.ProxyData) -> None:
      """
      Notes what was given, for Qt's
      'QQmlProxyMetaObject::ProxyData::ProxyData(const
      QQmlProxyMetaObject::ProxyData &other)', which is called at the first
      use.

      Qt's own words:
      https://doc.qt.io/qt-6/qqmlproxymetaobject-proxydata.html#ProxyData

      Parameters
      ----------

      other : QQmlProxyMetaObject.ProxyData
        Passed on as a value: Qt reads the C++
        QQmlProxyMetaObject::ProxyData, which stays Python's own.
      """
      #  QQmlProxyMetaObject::ProxyData::ProxyData(const
      #      QQmlProxyMetaObject::ProxyData &other)
      self._noteCreation(
          QQmlProxyMetaObject.ProxyData, lambda: Rituals.callFrom(
              'QtQml', 'ritual_ZN19QQmlProxyMetaObject9ProxyDataC1ERKS0_',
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

  #  Qt's 'QList<QQmlProxyMetaObject::ProxyData>': the list of
  #  QQmlProxyMetaObject::ProxyData, which 'QList[ProxyData]' gives. It is
  #  made here, so that there is one as soon as there can be a
  #  QQmlProxyMetaObject::ProxyData.
  QList.createSpecialization(
      ProxyData, 'value',
      make='ritual_list_make_QQmlProxyMetaObject__ProxyData',
      add='ritual_list_add_QQmlProxyMetaObject__ProxyData',
      size='ritual_list_size_QQmlProxyMetaObject__ProxyData',
      at='ritual_list_at_QQmlProxyMetaObject__ProxyData',
      drop='ritual_list_drop_QQmlProxyMetaObject__ProxyData',
  )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(int)
  def extensionObjectId(id: int) -> int:
    """
    Calls Qt's 'int QQmlProxyMetaObject::extensionObjectId(int id)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlproxymetaobject.html#extensionObjectId

    Parameters
    ----------

    id : int
      Passed on as it is.
    """
    #  int QQmlProxyMetaObject::extensionObjectId(int id)
    return Rituals.callFrom(
        'QtQml', 'ritual_ZN19QQmlProxyMetaObject17extensionObjectIdEi', id,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQmlProxyMetaObject'

  #  A C++ QQmlProxyMetaObject Python makes is of a Cute++ class, in which
  #  Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QQmlProxyMetaObject'

  #  Qt's '~QQmlProxyMetaObject()'. Naming it makes this a value class:
  #  Python owns every C++ QQmlProxyMetaObject behind a cute one, and removes
  #  it by this ritual.
  __delete_ritual__ = 'ritual_ZN19QQmlProxyMetaObjectD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQmlProxyMetaObject, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  metaObjects = Field()
  proxies = Field()
  parent = Field()
  metaObject = Field()
  object = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @metaObjects.GET
  def _getMetaObjects(self) -> Optional[int]:
    """
    Reads Qt's data member 'const QList<QQmlProxyMetaObject::ProxyData> *
    QQmlProxyMetaObject::metaObjects'.
    """
    #  reads the data member const QList<ProxyData> *
    #      QQmlProxyMetaObject::metaObjects
    return self.uglySide.call(
        'ritual_get_19QQmlProxyMetaObject11metaObjects',
    )

  @proxies.GET
  def _getProxies(self) -> Optional[int]:
    """
    Reads Qt's data member 'QObject ** QQmlProxyMetaObject::proxies'.
    """
    #  reads the data member QObject ** QQmlProxyMetaObject::proxies
    return self.uglySide.call('ritual_get_19QQmlProxyMetaObject7proxies')

  @parent.GET
  def _getParent(self) -> Optional[QDynamicMetaObjectData]:
    """
    Reads Qt's data member 'QDynamicMetaObjectData *
    QQmlProxyMetaObject::parent'.
    """
    #  reads the data member QDynamicMetaObjectData *
    #      QQmlProxyMetaObject::parent
    address = self.uglySide.call('ritual_get_19QQmlProxyMetaObject6parent')
    return QDynamicMetaObjectData._cuteAt(address)

  @metaObject.GET
  def _getMetaObject(self) -> Optional[QMetaObject]:
    """
    Reads Qt's data member 'QMetaObject * QQmlProxyMetaObject::metaObject'.
    """
    #  reads the data member QMetaObject * QQmlProxyMetaObject::metaObject
    address = self.uglySide.call(
        'ritual_get_19QQmlProxyMetaObject10metaObject',
    )
    return QMetaObject._cuteAt(address)

  @object.GET
  def _getObject(self) -> Optional[QObject]:
    """
    Reads Qt's data member 'QObject * QQmlProxyMetaObject::object'.
    """
    #  reads the data member QObject * QQmlProxyMetaObject::object
    address = self.uglySide.call('ritual_get_19QQmlProxyMetaObject6object')
    from ..QtCore import QObject
    return QObject._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @parent.SET
  def _setParent(self, value: QDynamicMetaObjectData) -> None:
    """
    Writes Qt's data member 'QDynamicMetaObjectData *
    QQmlProxyMetaObject::parent'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, (QDynamicMetaObjectData, NoneType)):
      raise TypeException('parent', value, QDynamicMetaObjectData, NoneType)
    #  writes the data member QDynamicMetaObjectData *
    #      QQmlProxyMetaObject::parent
    self.uglySide.call(
        'ritual_set_19QQmlProxyMetaObject6parent',
        self._addressOf(value, 'QDynamicMetaObjectData'),
    )

  @metaObject.SET
  def _setMetaObject(self, value: QMetaObject) -> None:
    """
    Writes Qt's data member 'QMetaObject * QQmlProxyMetaObject::metaObject'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (QMetaObject, NoneType)):
      raise TypeException('metaObject', value, QMetaObject, NoneType)
    #  writes the data member QMetaObject * QQmlProxyMetaObject::metaObject
    self.uglySide.call(
        'ritual_set_19QQmlProxyMetaObject10metaObject',
        self._addressOf(value, 'QMetaObject'),
    )

  @object.SET
  def _setObject(self, value: QObject) -> None:
    """
    Writes Qt's data member 'QObject * QQmlProxyMetaObject::object'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QObject
    if not isinstance(value, (QObject, NoneType)):
      raise TypeException('object', value, QObject, NoneType)
    #  writes the data member QObject * QQmlProxyMetaObject::object
    self.uglySide.call(
        'ritual_set_19QQmlProxyMetaObject6object',
        self._addressOf(value, 'QObject'),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QQmlProxyMetaObject:
    """
    Gives a new QQmlProxyMetaObject made by Qt's copy constructor: a C++
    QQmlProxyMetaObject of its own, which Python owns, holding what this one
    holds.
    """
    return QQmlProxyMetaObject(self)

  def __deepcopy__(self, memo: dict) -> QQmlProxyMetaObject:
    """As '__copy__': C++ copies a QQmlProxyMetaObject whole."""
    return QQmlProxyMetaObject(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(THIS)
  def __init__(self, other: QQmlProxyMetaObject) -> None:
    """
    Notes what was given, for Qt's
    'QQmlProxyMetaObject::QQmlProxyMetaObject(const QQmlProxyMetaObject
    &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlproxymetaobject.html#QQmlProxyMetaObject

    Parameters
    ----------

    other : QQmlProxyMetaObject
      Passed on as a value: Qt reads the C++ QQmlProxyMetaObject, which stays
      Python's own.
    """
    #  QQmlProxyMetaObject::QQmlProxyMetaObject(const QQmlProxyMetaObject
    #      &other)
    self._noteCreation(QQmlProxyMetaObject, lambda: Rituals.callFrom(
        'QtQml', 'ritual_ZN19QQmlProxyMetaObjectC1ERKS_',
        self._valueOf(other),
    ))

  @overload(QObject, int)
  @overload(QObject, NoneType)
  @overload(NoneType, int)
  @overload(NoneType, NoneType)
  def __init__(self, obj: Optional[QObject], mList: Optional[int]) -> None:
    """
    Notes what was given, for Qt's
    'QQmlProxyMetaObject::QQmlProxyMetaObject(QObject *a0, const
    QList<ProxyData> *a1)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlproxymetaobject.html#QQmlProxyMetaObject

    Parameters
    ----------

    obj : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    mList : Optional[int]
      The address of a 'QList<QQmlProxyMetaObject::ProxyData>', which no cute
      class stands for, as a number: an int, passed on as it is. None is
      passed on as no address.
    """
    #  QQmlProxyMetaObject::QQmlProxyMetaObject(QObject *a0, const
    #      QList<ProxyData> *a1)
    self._noteCreation(QQmlProxyMetaObject, lambda: Rituals.callFrom(
        'QtQml',
        'ritual_ZN19QQmlProxyMetaObjectC1EP7QObjectPK5QListINS_9ProxyDataEE',
        self._addressOf(obj, 'QObject'), mList,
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

  @overload(QObject, QMetaObject.Call, int, builtins.object)
  @overload(NoneType, QMetaObject.Call, int, builtins.object)
  def metaCall(
      self,
      o: Optional[QObject],
      _c: QMetaObject.Call,
      _id: int,
      _a: object,
  ) -> int:
    """
    Calls Qt's 'int QQmlProxyMetaObject::metaCall(QObject *o,
    QMetaObject::Call _c, int _id, void **_a)'.

    Qt's own words: https://doc.qt.io/qt-6/qqmlproxymetaobject.html#metaCall

    Parameters
    ----------

    o : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    _c : QMetaObject.Call
      Passed on as its number.

    _id : int
      Passed on as it is.

    _a : object
      Memory Qt writes: a writable object with the buffer protocol, as a
      bytearray, a writable memoryview or an array.array, as large as Qt
      needs: Python cannot know how much Qt writes there. Qt is handed where
      it begins. An int is taken as an address and passed on as it is, and
      None as no address.
    """
    #  int QQmlProxyMetaObject::metaCall(QObject *o, QMetaObject::Call _c,
    #      int _id, void **_a)
    _a = self._memoryOf(_a, ctypes.c_void_p, True)
    ritual = (
        'ritual_ZN19QQmlProxyMetaObject8metaCallEP7QObjectN11QMetaObject4Ca'
        'llEiPPv')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN19QQmlProxyMetaObject8metaCallEP7QObjectN11QMetaObj'
          'ect4CallEiPPv')
    return self.uglySide.call(
        ritual, self._addressOf(o, 'QObject'), _c.value, _id, _a[0],
    )

  @overload(QObject)
  @overload(NoneType)
  def toDynamicMetaObject(
      self,
      a0: Optional[QObject],
  ) -> Optional[QMetaObject]:
    """
    Calls Qt's 'QMetaObject *QQmlProxyMetaObject::toDynamicMetaObject(QObject
    *a0)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlproxymetaobject.html#toDynamicMetaObject

    Parameters
    ----------

    a0 : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QMetaObject *QQmlProxyMetaObject::toDynamicMetaObject(QObject *a0)
    ritual = 'ritual_ZN19QQmlProxyMetaObject19toDynamicMetaObjectEP7QObject'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN19QQmlProxyMetaObject19toDynamicMetaObjectEP7QObjec'
          't')
    address = self.uglySide.call(ritual, self._addressOf(a0, 'QObject'))
    return QMetaObject._cuteAt(address)

  @overload(QObject)
  @overload(NoneType)
  def objectDestroyed(self, object: Optional[QObject]) -> None:
    """
    Calls Qt's 'void QQmlProxyMetaObject::objectDestroyed(QObject *object)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlproxymetaobject.html#objectDestroyed

    Parameters
    ----------

    object : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQmlProxyMetaObject::objectDestroyed(QObject *object)
    ritual = 'ritual_ZN19QQmlProxyMetaObject15objectDestroyedEP7QObject'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN19QQmlProxyMetaObject15objectDestroyedEP7QObject')
    self.uglySide.call(ritual, self._addressOf(object, 'QObject'))

  @overload(int)
  def getProxy(self, index: int) -> Optional[QObject]:
    """
    Calls Qt's 'QObject *QQmlProxyMetaObject::getProxy(int index)'.

    Qt's own words: https://doc.qt.io/qt-6/qqmlproxymetaobject.html#getProxy

    Parameters
    ----------

    index : int
      Passed on as it is.

    Returns
    -------

    Optional[QObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QObject *QQmlProxyMetaObject::getProxy(int index)
    address = self.uglySide.call(
        'ritual_ZN19QQmlProxyMetaObject8getProxyEi', index,
    )
    from ..QtCore import QObject
    return QObject._cuteAt(address)
