"""
QAbstractDynamicMetaObject binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCore/6.12.0/QtCore/private/qobject_p.h, Qt 6.12.0. Changes made here are
#  lost.
#
#  Qt means QAbstractDynamicMetaObject to be private: it declares the class
#  in a header it calls private. cutienator does not care. Qt hands objects
#  of the class out all the same, and a class we are handed is a class we
#  have.
from __future__ import annotations

import ctypes
from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload

from ..cute import WAIT
from ..occult import Rituals
from . import QDynamicMetaObjectData, QMetaObject

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from . import QObject
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QObject = WAIT['QObject']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QAbstractDynamicMetaObject(QDynamicMetaObjectData, QMetaObject):
  """
  The cute side of Qt's QAbstractDynamicMetaObject: a plain Python object
  standing in front of one C++ QAbstractDynamicMetaObject.

  It is built on the cute 'QDynamicMetaObjectData', as Qt's
  QAbstractDynamicMetaObject is built on Qt's QDynamicMetaObjectData, and has
  everything that class has. It is built on the cute 'QMetaObject' as well,
  as Qt's QAbstractDynamicMetaObject is built on Qt's QMetaObject too, and
  has everything that class has.

  C++ hands a QAbstractDynamicMetaObject around as a copy, so every C++
  QAbstractDynamicMetaObject behind a cute one is Python's own: it is
  removed, by the ritual named in '__delete_ritual__', when the cute object
  goes.

  What exists
  -----------

  Every function of Qt's QAbstractDynamicMetaObject that has a ritual and
  that Python can call so far, 3 names in all: 'toDynamicMetaObject',
  'createProperty', 'metaCall'. It can be made from Python, in 2 ways; see
  '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QAbstractDynamicMetaObject::~QAbstractDynamicMetaObject()': the
    destructor: Python removes its C++ QAbstractDynamicMetaObject by it, and
    has no other use for it.

  What to expect
  --------------

  - The C++ QAbstractDynamicMetaObject is created at the first use, not by
    'QAbstractDynamicMetaObject(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QAbstractDynamicMetaObject back gives a copy the
    ritual made for Python, in a new cute QAbstractDynamicMetaObject.
  - A class of a program built on QAbstractDynamicMetaObject writes a
    function of '__virtual_functions__' in the shape of the cute function of
    its name. Where Qt hands text as C has it, it is handed a 'str'; where Qt
    hands memory, an address as a whole number, bytes as 'bytes', or memory
    to fill as a memoryview for the call alone; a number Qt takes back
    through its address it gives back after its result. See
    'CuteMixin._turnHanded'.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QAbstractDynamicMetaObject'

  #  Qt's QAbstractDynamicMetaObject is built on more than one class. The
  #  part of a C++ QAbstractDynamicMetaObject that belongs to a class after
  #  the first begins somewhere inside the object, and the ritual named for
  #  that class gives where; see 'CuteMixin._addressAs'.
  __cast_rituals__ = {
      'QMetaObject': 'ritual_cast_QAbstractDynamicMetaObject_QMetaObject',
  }

  #  A C++ QAbstractDynamicMetaObject Python makes is of a Cute++ class, in
  #  which Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QAbstractDynamicMetaObject'

  #  The functions Qt calls itself that QAbstractDynamicMetaObject is the
  #  first to declare. A class of a program built on it can write one anew,
  #  and Qt then calls that. For each name: the key C++ knows the function
  #  by, what it gives, and what it takes.
  __virtual_functions__ = {
      'createProperty': (
          ('_ZN26QAbstractDynamicMetaObject14createPropertyEPKcS1_',
           ('int', 'number', ''),
           (
               ('address', 'chars', ''),
               ('address', 'chars', ''),
           )),
      ),
      'metaCall': (
          ('_ZN26QAbstractDynamicMetaObject8metaCallEN11QMetaObject4CallEiP'
           'Pv',
           ('int', 'number', ''),
           (
               ('int', 'enum', 'QtCore:QMetaObject.Call'),
               ('int', 'number', ''),
               ('address', 'memory', ''),
           )),
      ),
  }

  #  Qt's '~QAbstractDynamicMetaObject()'. Naming it makes this a value
  #  class: Python owns every C++ QAbstractDynamicMetaObject behind a cute
  #  one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN26QAbstractDynamicMetaObjectD1Ev'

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

  def __copy__(self) -> QAbstractDynamicMetaObject:
    """
    Gives a new QAbstractDynamicMetaObject made by Qt's copy constructor: a
    C++ QAbstractDynamicMetaObject of its own, which Python owns, holding
    what this one holds.
    """
    return QAbstractDynamicMetaObject(self)

  def __deepcopy__(self, memo: dict) -> QAbstractDynamicMetaObject:
    """As '__copy__': C++ copies a QAbstractDynamicMetaObject whole."""
    return QAbstractDynamicMetaObject(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QAbstractDynamicMetaObject::QAbstractDynamicMetaObject()', which is
    called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractdynamicmetaobject.html
    """
    #  QAbstractDynamicMetaObject::QAbstractDynamicMetaObject()
    self._noteCreation(QAbstractDynamicMetaObject, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN26QAbstractDynamicMetaObjectC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QAbstractDynamicMetaObject) -> None:
    """
    Notes what was given, for Qt's
    'QAbstractDynamicMetaObject::QAbstractDynamicMetaObject(const
    QAbstractDynamicMetaObject &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractdynamicmetaobject.html

    Parameters
    ----------

    other : QAbstractDynamicMetaObject
      Passed on as a value: Qt reads the C++ QAbstractDynamicMetaObject,
      which stays Python's own.
    """
    #  QAbstractDynamicMetaObject::QAbstractDynamicMetaObject(const
    #      QAbstractDynamicMetaObject &other)
    self._noteCreation(QAbstractDynamicMetaObject, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN26QAbstractDynamicMetaObjectC1ERKS_',
        self._valueOf(other, 'QAbstractDynamicMetaObject'),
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

  @overload(QObject)
  @overload(NoneType)
  def toDynamicMetaObject(
      self,
      a0: Optional[QObject],
  ) -> Optional[QMetaObject]:
    """
    Calls Qt's 'QMetaObject
    *QAbstractDynamicMetaObject::toDynamicMetaObject(QObject *a0)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractdynamicmetaobject.html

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
    #  QMetaObject *QAbstractDynamicMetaObject::toDynamicMetaObject(QObject
    #      *a0)
    ritual = (
        'ritual_ZN26QAbstractDynamicMetaObject19toDynamicMetaObjectEP7QObje'
        'ct')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN26QAbstractDynamicMetaObject19toDynamicMetaObjectEP'
          '7QObject')
    address = self._callAs(
        'QAbstractDynamicMetaObject', ritual, self._addressOf(a0, 'QObject'),
    )
    return QMetaObject._cuteAt(address)

  @overload(str, str)
  @overload(str, NoneType)
  @overload(NoneType, str)
  @overload(NoneType, NoneType)
  def createProperty(self, a0: Optional[str], a1: Optional[str]) -> int:
    """
    Calls Qt's 'int QAbstractDynamicMetaObject::createProperty(const char
    *a0, const char *a1)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractdynamicmetaobject.html#createProperty

    Parameters
    ----------

    a0 : Optional[str]
      Passed on as the bytes of the text. None is passed on as no text.

    a1 : Optional[str]
      Passed on as the bytes of the text. None is passed on as no text.
    """
    #  int QAbstractDynamicMetaObject::createProperty(const char *a0, const
    #      char *a1)
    ritual = 'ritual_ZN26QAbstractDynamicMetaObject14createPropertyEPKcS1_'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN26QAbstractDynamicMetaObject14createPropertyEPKcS1_')
    return self._callAs(
        'QAbstractDynamicMetaObject', ritual,
        self._bytesOf(a0), self._bytesOf(a1),
    )

  @overload(QObject, QMetaObject.Call, int, object)
  @overload(NoneType, QMetaObject.Call, int, object)
  def metaCall(
      self,
      a0: Optional[QObject],
      c: QMetaObject.Call,
      _id: int,
      a: object,
  ) -> int:
    """
    Calls Qt's 'int QAbstractDynamicMetaObject::metaCall(QObject *a0,
    QMetaObject::Call c, int _id, void **a)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractdynamicmetaobject.html#metaCall

    Parameters
    ----------

    a0 : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    c : QMetaObject.Call
      Passed on as its number.

    _id : int
      Passed on as it is.

    a : object
      Memory Qt writes: a writable object with the buffer protocol, as a
      bytearray, a writable memoryview or an array.array, as large as Qt
      needs: Python cannot know how much Qt writes there. Qt is handed where
      it begins. An int is taken as an address and passed on as it is, and
      None as no address.
    """
    #  int QAbstractDynamicMetaObject::metaCall(QObject *a0,
    #      QMetaObject::Call c, int _id, void **a)
    a = self._memoryOf(a, ctypes.c_void_p, True)
    ritual = (
        'ritual_ZN26QAbstractDynamicMetaObject8metaCallEP7QObjectN11QMetaOb'
        'ject4CallEiPPv')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN26QAbstractDynamicMetaObject8metaCallEP7QObjectN11Q'
          'MetaObject4CallEiPPv')
    return self._callAs(
        'QAbstractDynamicMetaObject', ritual,
        self._addressOf(a0, 'QObject'), c.value, _id, a[0],
    )

  @overload(QMetaObject.Call, int, object)
  def metaCall(self, a0: QMetaObject.Call, _id: int, a2: object) -> int:
    """
    Calls Qt's 'int QAbstractDynamicMetaObject::metaCall(QMetaObject::Call
    a0, int _id, void **a2)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractdynamicmetaobject.html#metaCall

    Parameters
    ----------

    a0 : QMetaObject.Call
      Passed on as its number.

    _id : int
      Passed on as it is.

    a2 : object
      Memory Qt writes: a writable object with the buffer protocol, as a
      bytearray, a writable memoryview or an array.array, as large as Qt
      needs: Python cannot know how much Qt writes there. Qt is handed where
      it begins. An int is taken as an address and passed on as it is, and
      None as no address.
    """
    #  int QAbstractDynamicMetaObject::metaCall(QMetaObject::Call a0, int
    #      _id, void **a2)
    a2 = self._memoryOf(a2, ctypes.c_void_p, True)
    ritual = (
        'ritual_ZN26QAbstractDynamicMetaObject8metaCallEN11QMetaObject4Call'
        'EiPPv')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN26QAbstractDynamicMetaObject8metaCallEN11QMetaObjec'
          't4CallEiPPv')
    return self._callAs(
        'QAbstractDynamicMetaObject', ritual, a0.value, _id, a2[0],
    )
