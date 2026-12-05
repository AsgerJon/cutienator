"""
QQmlObjectOrGadget binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQml/6.12.0/QtQml/private/qqmlobjectorgadget_p.h, Qt 6.12.0. Changes made
#  here are lost.
#
#  Qt means QQmlObjectOrGadget to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

import ctypes
from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload

from ..cute import WAIT
from ..occult import Rituals
from ..QtCore import QMetaObject
from . import QQmlMetaObject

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


class QQmlObjectOrGadget(QQmlMetaObject):
  """
  The cute side of Qt's QQmlObjectOrGadget: a plain Python object standing in
  front of one C++ QQmlObjectOrGadget.

  It is built on the cute 'QQmlMetaObject', as Qt's QQmlObjectOrGadget is
  built on Qt's QQmlMetaObject, and has everything that class has.

  C++ hands a QQmlObjectOrGadget around as a copy, so every C++
  QQmlObjectOrGadget behind a cute one is Python's own: it is removed, by the
  ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QQmlObjectOrGadget that has a ritual and that Python
  can call so far, 3 names in all: 'metacall', 'isNull', 'qObject'. It can be
  made from Python, in 4 ways; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QQmlObjectOrGadget::~QQmlObjectOrGadget()': the destructor: Python
    removes its C++ QQmlObjectOrGadget by it, and has no other use for it.

  What to expect
  --------------

  - The C++ QQmlObjectOrGadget is created at the first use, not by
    'QQmlObjectOrGadget(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QQmlObjectOrGadget back gives a copy the ritual made
    for Python, in a new cute QQmlObjectOrGadget.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQmlObjectOrGadget'

  #  What C++ makes a QQmlObjectOrGadget of, unasked, where a
  #  QQmlObjectOrGadget is taken: the one argument of each constructor Qt
  #  does not declare 'explicit'. A call given one of these where a
  #  QQmlObjectOrGadget is taken makes one of it; see 'CuteSpace'.
  __implicit_from__ = ('QObject', 'QMetaObject',)

  #  Qt's '~QQmlObjectOrGadget()'. Naming it makes this a value class: Python
  #  owns every C++ QQmlObjectOrGadget behind a cute one, and removes it by
  #  this ritual.
  __delete_ritual__ = 'ritual_ZN18QQmlObjectOrGadgetD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def isNull(self) -> bool:
    """
    Calls Qt's 'bool QQmlObjectOrGadget::isNull() const'.

    Qt's own words: https://doc.qt.io/qt-6/qqmlobjectorgadget.html#isNull
    """
    #  bool QQmlObjectOrGadget::isNull() const
    return self.uglySide.call('ritual_ZNK18QQmlObjectOrGadget6isNullEv')

  def qObject(self) -> Optional[QObject]:
    """
    Calls Qt's 'QObject *QQmlObjectOrGadget::qObject() const'.

    Qt's own words: https://doc.qt.io/qt-6/qqmlobjectorgadget.html#qObject

    Returns
    -------

    Optional[QObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QObject *QQmlObjectOrGadget::qObject() const
    address = self.uglySide.call('ritual_ZNK18QQmlObjectOrGadget7qObjectEv')
    from ..QtCore import QObject
    return QObject._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QQmlObjectOrGadget:
    """
    Gives a new QQmlObjectOrGadget made by Qt's copy constructor: a C++
    QQmlObjectOrGadget of its own, which Python owns, holding what this one
    holds.
    """
    return QQmlObjectOrGadget(self)

  def __deepcopy__(self, memo: dict) -> QQmlObjectOrGadget:
    """As '__copy__': C++ copies a QQmlObjectOrGadget whole."""
    return QQmlObjectOrGadget(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(QObject)
  @overload(NoneType)
  def __init__(self, obj: Optional[QObject]) -> None:
    """
    Notes what was given, for Qt's
    'QQmlObjectOrGadget::QQmlObjectOrGadget(QObject *obj)', which is called
    at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlobjectorgadget.html#QQmlObjectOrGadget

    Parameters
    ----------

    obj : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  QQmlObjectOrGadget::QQmlObjectOrGadget(QObject *obj)
    self._noteCreation(QQmlObjectOrGadget, lambda: Rituals.callFrom(
        'QtQml', 'ritual_ZN18QQmlObjectOrGadgetC1EP7QObject',
        self._addressOf(obj, 'QObject'),
    ))

  @overload(QMetaObject)
  def __init__(self, metaObject: Optional[QMetaObject]) -> None:
    """
    Notes what was given, for Qt's
    'QQmlObjectOrGadget::QQmlObjectOrGadget(const QMetaObject *metaObject)',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlobjectorgadget.html#QQmlObjectOrGadget

    Parameters
    ----------

    metaObject : Optional[QMetaObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  QQmlObjectOrGadget::QQmlObjectOrGadget(const QMetaObject *metaObject)
    self._noteCreation(QQmlObjectOrGadget, lambda: Rituals.callFrom(
        'QtQml', 'ritual_ZN18QQmlObjectOrGadgetC1EPK11QMetaObject',
        self._addressOf(metaObject, 'QMetaObject'),
    ))

  @overload(THIS)
  def __init__(self, other: QQmlObjectOrGadget) -> None:
    """
    Notes what was given, for Qt's
    'QQmlObjectOrGadget::QQmlObjectOrGadget(const QQmlObjectOrGadget
    &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlobjectorgadget.html#QQmlObjectOrGadget

    Parameters
    ----------

    other : QQmlObjectOrGadget
      Passed on as a value: Qt reads the C++ QQmlObjectOrGadget, which stays
      Python's own.
    """
    #  QQmlObjectOrGadget::QQmlObjectOrGadget(const QQmlObjectOrGadget
    #      &other)
    self._noteCreation(QQmlObjectOrGadget, lambda: Rituals.callFrom(
        'QtQml', 'ritual_ZN18QQmlObjectOrGadgetC1ERKS_',
        self._valueOf(other),
    ))

  @overload(QMetaObject, object)
  @overload(NoneType, object)
  def __init__(
      self,
      metaObject: Optional[QMetaObject],
      gadget: object,
  ) -> None:
    """
    Notes what was given, for Qt's
    'QQmlObjectOrGadget::QQmlObjectOrGadget(const QMetaObject *metaObject,
    void *gadget)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlobjectorgadget.html#QQmlObjectOrGadget

    Parameters
    ----------

    metaObject : Optional[QMetaObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    gadget : object
      Memory Qt writes: a writable object with the buffer protocol, as a
      bytearray, a writable memoryview or an array.array, as large as Qt
      needs: Python cannot know how much Qt writes there. Qt is handed where
      it begins. An int is taken as an address and passed on as it is, and
      None as no address.
    """
    #  QQmlObjectOrGadget::QQmlObjectOrGadget(const QMetaObject *metaObject,
    #      void *gadget)
    gadget = self._memoryOf(gadget, None, True)
    self._noteCreation(QQmlObjectOrGadget, lambda: Rituals.callFrom(
        'QtQml', 'ritual_ZN18QQmlObjectOrGadgetC1EPK11QMetaObjectPv',
        self._addressOf(metaObject, 'QMetaObject'), gadget[0],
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

  @overload(QMetaObject.Call, int, object)
  def metacall(
      self,
      type: QMetaObject.Call,
      index: int,
      argv: object,
  ) -> None:
    """
    Calls Qt's 'void QQmlObjectOrGadget::metacall(QMetaObject::Call type, int
    index, void **argv) const'.

    Qt's own words: https://doc.qt.io/qt-6/qqmlobjectorgadget.html#metacall

    Parameters
    ----------

    type : QMetaObject.Call
      Passed on as its number.

    index : int
      Passed on as it is.

    argv : object
      Memory Qt writes: a writable object with the buffer protocol, as a
      bytearray, a writable memoryview or an array.array, as large as Qt
      needs: Python cannot know how much Qt writes there. Qt is handed where
      it begins. An int is taken as an address and passed on as it is, and
      None as no address.
    """
    #  void QQmlObjectOrGadget::metacall(QMetaObject::Call type, int index,
    #      void **argv) const
    argv = self._memoryOf(argv, ctypes.c_void_p, True)
    self.uglySide.call(
        'ritual_ZNK18QQmlObjectOrGadget8metacallEN11QMetaObject4CallEiPPv',
        type.value, index, argv[0],
    )
