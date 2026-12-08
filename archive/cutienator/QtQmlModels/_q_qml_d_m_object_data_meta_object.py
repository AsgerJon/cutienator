"""
QQmlDMObjectDataMetaObject binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQmlModels/6.12.0/QtQmlModels/private/qqmldmobjectdata_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means QQmlDMObjectDataMetaObject to be private: it declares the class
#  in a header it calls private. cutienator does not care. Qt hands objects
#  of the class out all the same, and a class we are handed is a class we
#  have.
from __future__ import annotations

import ctypes
from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import WAIT
from ..QtCore import QAbstractDynamicMetaObject, QMetaObject

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from ..QtCore import QObject
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QObject = WAIT['QObject']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QQmlDMObjectDataMetaObject(QAbstractDynamicMetaObject):
  """
  The cute side of Qt's QQmlDMObjectDataMetaObject: a plain Python object
  standing in front of one C++ QQmlDMObjectDataMetaObject.

  It is built on the cute 'QAbstractDynamicMetaObject', as Qt's
  QQmlDMObjectDataMetaObject is built on Qt's QAbstractDynamicMetaObject, and
  has everything that class has.

  C++ hands a QQmlDMObjectDataMetaObject around as a copy, so every C++
  QQmlDMObjectDataMetaObject behind a cute one is Python's own: it is
  removed, by the ritual named in '__delete_ritual__', when the cute object
  goes.

  What exists
  -----------

  Every function of Qt's QQmlDMObjectDataMetaObject that has a ritual and
  that Python can call so far, 2 names in all: 'metaCall', 'createProperty'.
  None can be made from Python: one comes out of a function of another class
  that gives one back. The data members of Qt's QQmlDMObjectDataMetaObject
  that Python can read are attributes, 2 in all: 'm_data', 'm_type'; see the
  section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QQmlDMObjectDataMetaObject::~QQmlDMObjectDataMetaObject()': the
    destructor: Python removes its C++ QQmlDMObjectDataMetaObject by it, and
    has no other use for it.

  What has no ritual
  ------------------

  2 of the 5 functions Qt declares: 2 leans on 'QQmlDMObjectData.

  What to expect
  --------------

  - The C++ QQmlDMObjectDataMetaObject is created at the first use, not by
    'QQmlDMObjectDataMetaObject(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QQmlDMObjectDataMetaObject back gives a copy the
    ritual made for Python, in a new cute QQmlDMObjectDataMetaObject.
  - Each name of Qt's QQmlDMObjectDataMetaObject that has no cute function
    yet, '__init__', holds a function that raises 'NotImplementedError', and
    its docstring says why.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQmlDMObjectDataMetaObject'

  #  A C++ QQmlDMObjectDataMetaObject Python makes is of a Cute++ class, in
  #  which Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QQmlDMObjectDataMetaObject'

  #  Qt's '~QQmlDMObjectDataMetaObject()'. Naming it makes this a value
  #  class: Python owns every C++ QQmlDMObjectDataMetaObject behind a cute
  #  one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN26QQmlDMObjectDataMetaObjectD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQmlDMObjectDataMetaObject, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  m_data = Field()
  m_type = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_data.GET
  def _getM_data(self) -> Optional[QQmlDMObjectData]:
    """
    Reads Qt's data member 'QQmlDMObjectData *
    QQmlDMObjectDataMetaObject::m_data'.
    """
    #  reads the data member QQmlDMObjectData *
    #      QQmlDMObjectDataMetaObject::m_data
    address = self.uglySide.call(
        'ritual_get_26QQmlDMObjectDataMetaObject6m_data',
    )
    from . import QQmlDMObjectData
    return QQmlDMObjectData._cuteAt(address)

  @m_type.GET
  def _getM_type(self) -> Optional[VDMObjectDelegateDataType]:
    """
    Reads Qt's data member 'VDMObjectDelegateDataType *
    QQmlDMObjectDataMetaObject::m_type'.
    """
    #  reads the data member VDMObjectDelegateDataType *
    #      QQmlDMObjectDataMetaObject::m_type
    address = self.uglySide.call(
        'ritual_get_26QQmlDMObjectDataMetaObject6m_type',
    )
    from . import VDMObjectDelegateDataType
    return VDMObjectDelegateDataType._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_data.SET
  def _setM_data(self, value: QQmlDMObjectData) -> None:
    """
    Writes Qt's data member 'QQmlDMObjectData *
    QQmlDMObjectDataMetaObject::m_data'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    from . import QQmlDMObjectData
    if not isinstance(value, (QQmlDMObjectData, NoneType)):
      raise TypeException('m_data', value, QQmlDMObjectData, NoneType)
    #  writes the data member QQmlDMObjectData *
    #      QQmlDMObjectDataMetaObject::m_data
    self.uglySide.call(
        'ritual_set_26QQmlDMObjectDataMetaObject6m_data',
        self._addressOf(value),
    )

  @m_type.SET
  def _setM_type(self, value: VDMObjectDelegateDataType) -> None:
    """
    Writes Qt's data member 'VDMObjectDelegateDataType *
    QQmlDMObjectDataMetaObject::m_type'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    from . import VDMObjectDelegateDataType
    if not isinstance(value, (VDMObjectDelegateDataType, NoneType)):
      raise TypeException(
          'm_type', value, VDMObjectDelegateDataType, NoneType)
    #  writes the data member VDMObjectDelegateDataType *
    #      QQmlDMObjectDataMetaObject::m_type
    self.uglySide.call(
        'ritual_set_26QQmlDMObjectDataMetaObject6m_type',
        self._addressOf(value),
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
    - Qt's 'QQmlDMObjectDataMetaObject::QQmlDMObjectDataMetaObject(
      QQmlDMObjectData *data, VDMObjectDelegateDataType *type)': leans on
      'QQmlDMObjectData::modelDataChanged()', which Qt's source does not mark
      for use from outside Qt and has no code for that could be taken.
    - Qt's 'QQmlDMObjectDataMetaObject::QQmlDMObjectDataMetaObject(const
      QQmlDMObjectDataMetaObject &other)': leans on
      'QQmlDMObjectData::modelDataChanged()', which Qt's source does not mark
      for use from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QQmlDMObjectDataMetaObject.__init__' has no cute function yet. "
        "Qt's "
        "'QQmlDMObjectDataMetaObject::QQmlDMObjectDataMetaObject(QQmlDMObjec"
        "tData *data, VDMObjectDelegateDataType *type)': leans on "
        "'QQmlDMObjectData::modelDataChanged()', which Qt's source does not "
        "mark for use from outside Qt and has no code for that could be "
        "taken. Qt's "
        "'QQmlDMObjectDataMetaObject::QQmlDMObjectDataMetaObject(const "
        "QQmlDMObjectDataMetaObject &other)': leans on "
        "'QQmlDMObjectData::modelDataChanged()', which Qt's source does not "
        "mark for use from outside Qt and has no code for that could be "
        "taken.")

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

  @overload(QObject, QMetaObject.Call, int, object)
  @overload(NoneType, QMetaObject.Call, int, object)
  def metaCall(
      self,
      o: Optional[QObject],
      call: QMetaObject.Call,
      id: int,
      arguments: object,
  ) -> int:
    """
    Calls Qt's 'int QQmlDMObjectDataMetaObject::metaCall(QObject *o,
    QMetaObject::Call call, int id, void **arguments)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmldmobjectdatametaobject.html#metaCall

    Parameters
    ----------

    o : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    call : QMetaObject.Call
      Passed on as its number.

    id : int
      Passed on as it is.

    arguments : object
      Memory Qt writes: a writable object with the buffer protocol, as a
      bytearray, a writable memoryview or an array.array, as large as Qt
      needs: Python cannot know how much Qt writes there. Qt is handed where
      it begins. An int is taken as an address and passed on as it is, and
      None as no address.
    """
    #  int QQmlDMObjectDataMetaObject::metaCall(QObject *o, QMetaObject::Call
    #      call, int id, void **arguments)
    arguments = self._memoryOf(arguments, ctypes.c_void_p, True)
    ritual = (
        'ritual_ZN26QQmlDMObjectDataMetaObject8metaCallEP7QObjectN11QMetaOb'
        'ject4CallEiPPv')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN26QQmlDMObjectDataMetaObject8metaCallEP7QObjectN11Q'
          'MetaObject4CallEiPPv')
    return self.uglySide.call(
        ritual, self._addressOf(o, 'QObject'), call.value, id, arguments[0],
    )

  @overload(str, str)
  @overload(str, NoneType)
  @overload(NoneType, str)
  @overload(NoneType, NoneType)
  def createProperty(self, name: Optional[str], a1: Optional[str]) -> int:
    """
    Calls Qt's 'int QQmlDMObjectDataMetaObject::createProperty(const char
    *name, const char *a1)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmldmobjectdatametaobject.html#createProperty

    Parameters
    ----------

    name : Optional[str]
      Passed on as the bytes of the text. None is passed on as no text.

    a1 : Optional[str]
      Passed on as the bytes of the text. None is passed on as no text.
    """
    #  int QQmlDMObjectDataMetaObject::createProperty(const char *name, const
    #      char *a1)
    return self.uglySide.call(
        'ritual_ZN26QQmlDMObjectDataMetaObject14createPropertyEPKcS1_',
        self._bytesOf(name), self._bytesOf(a1),
    )
