"""
QDynamicMetaObjectData binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCore/6.12.0/QtCore/private/qobject_p.h, Qt 6.12.0. Changes made here are
#  lost.
#
#  Qt means QDynamicMetaObjectData to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

import ctypes
from typing import TYPE_CHECKING

from worktoy.dispatch import overload

from ..cute import CuteMixin, MetaCute, WAIT
from . import QMetaObject

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from . import QObject
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QObject = WAIT['QObject']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QDynamicMetaObjectData(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QDynamicMetaObjectData: a plain Python object
  standing in front of one C++ QDynamicMetaObjectData.

  What exists
  -----------

  Every function of Qt's QDynamicMetaObjectData that has a ritual and that
  Python can call so far, 3 names in all: 'objectDestroyed',
  'toDynamicMetaObject', 'metaCall'. None can be made from Python: one comes
  out of a function of another class that gives one back.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QDynamicMetaObjectData::~QDynamicMetaObjectData()': the destructor:
    Python never removes a C++ QDynamicMetaObjectData.

  What has no ritual
  ------------------

  1 of the 5 functions Qt declares: 1 the class is abstract, so C++ cannot
  make one, and the C++ class of ours does not fill in every function it
  leaves open.

  What to expect
  --------------

  - The C++ QDynamicMetaObjectData is created at the first use, not by
    'QDynamicMetaObjectData(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QDynamicMetaObjectData.
  - Each name of Qt's QDynamicMetaObjectData that has no cute function yet,
    '__init__', holds a function that raises 'NotImplementedError', and its
    docstring says why.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QDynamicMetaObjectData'

  #  A C++ QDynamicMetaObjectData Python makes is of a C++ class of ours, in
  #  which Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QDynamicMetaObjectData'

  #  The functions Qt calls itself that QDynamicMetaObjectData is the first
  #  to declare and that cannot be handed to Python yet, each as Qt declares
  #  it. A class of a program that writes one of them anew is refused, since
  #  Qt would never call what it wrote; see 'CuteMixin._refuseLeftOut'.
  __virtual_left_out__ = {
      'metaCall': (
          'int QDynamicMetaObjectData::metaCall(QObject *, '
          'QMetaObject::Call, int, void **)',
      ),
  }

  #  The functions Qt calls itself that QDynamicMetaObjectData is the first
  #  to declare. A class of a program built on it can write one anew, and Qt
  #  then calls that. For each name: the key C++ knows the function by, what
  #  it gives, and what it takes.
  __virtual_functions__ = {
      'objectDestroyed': (
          ('_ZN22QDynamicMetaObjectData15objectDestroyedEP7QObject',
           ('nothing', 'nothing', ''),
           (
               ('address', 'address', 'QtCore:QObject'),
           )),
      ),
      'toDynamicMetaObject': (
          ('_ZN22QDynamicMetaObjectData19toDynamicMetaObjectEP7QObject',
           ('address', 'address', 'QtCore:QMetaObject'),
           (
               ('address', 'address', 'QtCore:QObject'),
           )),
      ),
  }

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

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  def __init__(*__, **_) -> Never:
    """
    Qt's 'QDynamicMetaObjectData::QDynamicMetaObjectData()': the class is
    abstract, so C++ cannot make one, and the C++ class of ours does not fill
    in every function it leaves open.
    """
    raise NotImplementedError(
        "'QDynamicMetaObjectData.__init__' has no cute function yet. Qt's "
        "'QDynamicMetaObjectData::QDynamicMetaObjectData()': the class is "
        "abstract, so C++ cannot make one, and the C++ class of ours does "
        "not fill in every function it leaves open.")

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

  @overload(QObject)
  @overload(NoneType)
  def objectDestroyed(self, object: Optional[QObject]) -> None:
    """
    Calls Qt's 'void QDynamicMetaObjectData::objectDestroyed(QObject *a0)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdynamicmetaobjectdata.html#objectDestroyed

    Parameters
    ----------

    object : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QDynamicMetaObjectData::objectDestroyed(QObject *a0)
    ritual = 'ritual_ZN22QDynamicMetaObjectData15objectDestroyedEP7QObject'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN22QDynamicMetaObjectData15objectDestroyedEP7QObject')
    self._callAs(
        'QDynamicMetaObjectData', ritual, self._addressOf(object, 'QObject'),
    )

  @overload(QObject)
  @overload(NoneType)
  def toDynamicMetaObject(
      self,
      a0: Optional[QObject],
  ) -> Optional[QMetaObject]:
    """
    Calls Qt's 'QMetaObject
    *QDynamicMetaObjectData::toDynamicMetaObject(QObject *a0)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdynamicmetaobjectdata.html#toDynamicMetaObject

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
    #  QMetaObject *QDynamicMetaObjectData::toDynamicMetaObject(QObject *a0)
    address = self._callAs(
        'QDynamicMetaObjectData',
        'ritual_ZN22QDynamicMetaObjectData19toDynamicMetaObjectEP7QObject',
        self._addressOf(a0, 'QObject'),
    )
    return QMetaObject._cuteAt(address)

  @overload(QObject, QMetaObject.Call, int, object)
  @overload(NoneType, QMetaObject.Call, int, object)
  def metaCall(
      self,
      a0: Optional[QObject],
      a1: QMetaObject.Call,
      _id: int,
      a3: object,
  ) -> int:
    """
    Calls Qt's 'int QDynamicMetaObjectData::metaCall(QObject *a0,
    QMetaObject::Call a1, int _id, void **a3)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdynamicmetaobjectdata.html#metaCall

    Parameters
    ----------

    a0 : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    a1 : QMetaObject.Call
      Passed on as its number.

    _id : int
      Passed on as it is.

    a3 : object
      Memory Qt writes: a writable object with the buffer protocol, as a
      bytearray, a writable memoryview or an array.array, as large as Qt
      needs: Python cannot know how much Qt writes there. Qt is handed where
      it begins. An int is taken as an address and passed on as it is, and
      None as no address.
    """
    #  int QDynamicMetaObjectData::metaCall(QObject *a0, QMetaObject::Call
    #      a1, int _id, void **a3)
    a3 = self._memoryOf(a3, ctypes.c_void_p, True)
    return self._callAs(
        'QDynamicMetaObjectData',
        'ritual_ZN22QDynamicMetaObjectData8metaCallEP7QObjectN11QMetaObject'
        '4CallEiPPv',
        self._addressOf(a0, 'QObject'), a1.value, _id, a3[0],
    )
