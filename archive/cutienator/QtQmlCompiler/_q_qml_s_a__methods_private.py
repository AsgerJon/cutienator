"""
QQmlSA::MethodsPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQmlCompiler/6.12.0/QtQmlCompiler/private/qqmlsa_p.h, Qt 6.12.0. Changes
#  made here are lost.
#
#  Qt means QQmlSA::MethodsPrivate to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals
from ..QtCore import QMultiHash
from . import QQmlSA

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from . import QQmlJSMetaMethod
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QQmlJSMetaMethod = WAIT['QQmlJSMetaMethod']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class MethodsPrivate(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QQmlSA::MethodsPrivate: a plain Python object
  standing in front of one C++ QQmlSA::MethodsPrivate.

  C++ hands a QQmlSA::MethodsPrivate around as a copy, so every C++
  QQmlSA::MethodsPrivate behind a cute one is Python's own: it is removed, by
  the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QQmlSA::MethodsPrivate that has a ritual and that
  Python can call so far, 2 names in all: 'q_func', 'createMethods'. It can
  be made from Python, in 3 ways; see '__init__'. The data members of Qt's
  QQmlSA::MethodsPrivate that Python can read are attributes, 1 in all:
  'q_ptr'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'const QQmlSA::Method::Methods *QQmlSA::MethodsPrivate::q_func()
    const': takes in Python what 'QQmlSA::Method::Methods
    *QQmlSA::MethodsPrivate::q_func()' takes.
  - Qt's 'QQmlSA::MethodsPrivate::MethodsPrivate(QQmlSA::Method::Methods *a0,
    MethodsPrivate &&a1)': takes a type Python has no way to hand over yet.
  - Qt's 'QQmlSA::MethodsPrivate::~MethodsPrivate()': the destructor: Python
    removes its C++ QQmlSA::MethodsPrivate by it, and has no other use for
    it.
  - Qt's 'QMultiHash<QString, Method>::const_iterator
    QQmlSA::MethodsPrivate::constBegin() const': gives an iterator of C++,
    'QMultiHash<QString, QQmlSA::Method>::const_iterator', which has no cute
    class: '__iter__' goes through the elements where the class has 'at' and
    'size'.
  - Qt's 'QMultiHash<QString, Method>::const_iterator
    QQmlSA::MethodsPrivate::constEnd() const': gives an iterator of C++,
    'QMultiHash<QString, QQmlSA::Method>::const_iterator', which has no cute
    class: '__iter__' goes through the elements where the class has 'at' and
    'size'.

  What to expect
  --------------

  - The C++ QQmlSA::MethodsPrivate is created at the first use, not by
    'QQmlSA::MethodsPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QQmlSA::MethodsPrivate back gives a copy the ritual
    made for Python, in a new cute QQmlSA::MethodsPrivate.
  - Each name of Qt's QQmlSA::MethodsPrivate that has no cute function yet,
    'constBegin', 'constEnd', holds a function that raises
    'NotImplementedError', and its docstring says why.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(QMultiHash[str, QQmlJSMetaMethod])
  def createMethods(
      hash: QMultiHash[str, QQmlJSMetaMethod],
  ) -> QQmlSA.Method.Methods:
    """
    Calls Qt's 'QQmlSA::Method::Methods
    QQmlSA::MethodsPrivate::createMethods(const QMultiHash<QString,
    QQmlJSMetaMethod> &a0)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlsa-methodsprivate.html#createMethods

    Parameters
    ----------

    hash : QMultiHash[str, QQmlJSMetaMethod]
      Passed on as a map of Qt: Qt reads the C++ map, which stays Python's
      own. A dict of Python is made into one first, and refused when a key or
      a value does not fit.

    Returns
    -------

    QQmlSA.Method.Methods
      A new cute QQmlSA::Method::Methods around the copy Qt gave back. Python
      owns it.
    """
    #  QQmlSA::Method::Methods QQmlSA::MethodsPrivate::createMethods(const
    #      QMultiHash<QString, QQmlJSMetaMethod> &a0)
    address = Rituals.callFrom(
        'QtQmlCompiler',
        'ritual_ZN6QQmlSA14MethodsPrivate13createMethodsERK10QMultiHashI7QS'
        'tring16QQmlJSMetaMethodE',
        CuteMixin._valueOf(hash),
    )
    return QQmlSA.Method.Methods._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQmlSA::MethodsPrivate'

  #  Qt's '~QQmlSA::MethodsPrivate()'. Naming it makes this a value class:
  #  Python owns every C++ QQmlSA::MethodsPrivate behind a cute one, and
  #  removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN6QQmlSA14MethodsPrivateD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQmlSA::MethodsPrivate, each read and written
  #  by rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  q_ptr = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @q_ptr.GET
  def _getQ_ptr(self) -> Optional[QQmlSA.Method.Methods]:
    """
    Reads Qt's data member 'QQmlSA::Method::Methods *
    QQmlSA::MethodsPrivate::q_ptr'.
    """
    #  reads the data member QQmlSA::Method::Methods *
    #      QQmlSA::MethodsPrivate::q_ptr
    address = self.uglySide.call('ritual_get_6QQmlSA14MethodsPrivate5q_ptr')
    return QQmlSA.Method.Methods._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @q_ptr.SET
  def _setQ_ptr(self, value: QQmlSA.Method.Methods) -> None:
    """
    Writes Qt's data member 'QQmlSA::Method::Methods *
    QQmlSA::MethodsPrivate::q_ptr'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, (QQmlSA.Method.Methods, NoneType)):
      raise TypeException('q_ptr', value, QQmlSA.Method.Methods, NoneType)
    #  writes the data member QQmlSA::Method::Methods *
    #      QQmlSA::MethodsPrivate::q_ptr
    self.uglySide.call(
        'ritual_set_6QQmlSA14MethodsPrivate5q_ptr', self._addressOf(value),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> MethodsPrivate:
    """
    Gives a new QQmlSA::MethodsPrivate made by Qt's copy constructor: a C++
    QQmlSA::MethodsPrivate of its own, which Python owns, holding what this
    one holds.
    """
    return MethodsPrivate(self)

  def __deepcopy__(self, memo: dict) -> MethodsPrivate:
    """As '__copy__': C++ copies a QQmlSA::MethodsPrivate whole."""
    return MethodsPrivate(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(QQmlSA.Method.Methods)
  @overload(NoneType)
  def __init__(self, iface: Optional[QQmlSA.Method.Methods]) -> None:
    """
    Notes what was given, for Qt's
    'QQmlSA::MethodsPrivate::MethodsPrivate(QQmlSA::Method::Methods *a0)',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlsa-methodsprivate.html#MethodsPrivate

    Parameters
    ----------

    iface : Optional[QQmlSA.Method.Methods]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  QQmlSA::MethodsPrivate::MethodsPrivate(QQmlSA::Method::Methods *a0)
    self._noteCreation(MethodsPrivate, lambda: Rituals.callFrom(
        'QtQmlCompiler',
        'ritual_ZN6QQmlSA14MethodsPrivateC1EPNS_6Method7MethodsE',
        self._addressOf(iface),
    ))

  @overload(QQmlSA.Method.Methods, THIS)
  @overload(NoneType, THIS)
  def __init__(
      self,
      iface: Optional[QQmlSA.Method.Methods],
      other: MethodsPrivate,
  ) -> None:
    """
    Notes what was given, for Qt's
    'QQmlSA::MethodsPrivate::MethodsPrivate(QQmlSA::Method::Methods *a0,
    const MethodsPrivate &a1)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlsa-methodsprivate.html#MethodsPrivate

    Parameters
    ----------

    iface : Optional[QQmlSA.Method.Methods]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    other : MethodsPrivate
      Passed on as a value: Qt reads the C++ QQmlSA::MethodsPrivate, which
      stays Python's own.
    """
    #  QQmlSA::MethodsPrivate::MethodsPrivate(QQmlSA::Method::Methods *a0,
    #      const MethodsPrivate &a1)
    self._noteCreation(MethodsPrivate, lambda: Rituals.callFrom(
        'QtQmlCompiler',
        'ritual_ZN6QQmlSA14MethodsPrivateC1EPNS_6Method7MethodsERKS0_',
        self._addressOf(iface), self._valueOf(other),
    ))

  @overload(THIS)
  def __init__(self, other: MethodsPrivate) -> None:
    """
    Notes what was given, for Qt's
    'QQmlSA::MethodsPrivate::MethodsPrivate(const QQmlSA::MethodsPrivate
    &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlsa-methodsprivate.html#MethodsPrivate

    Parameters
    ----------

    other : MethodsPrivate
      Passed on as a value: Qt reads the C++ QQmlSA::MethodsPrivate, which
      stays Python's own.
    """
    #  QQmlSA::MethodsPrivate::MethodsPrivate(const QQmlSA::MethodsPrivate
    #      &other)
    self._noteCreation(MethodsPrivate, lambda: Rituals.callFrom(
        'QtQmlCompiler', 'ritual_ZN6QQmlSA14MethodsPrivateC1ERKS0_',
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

  def q_func(self) -> Optional[QQmlSA.Method.Methods]:
    """
    Calls Qt's 'QQmlSA::Method::Methods *QQmlSA::MethodsPrivate::q_func()'.

    Qt's own words: https://doc.qt.io/qt-6/qqmlsa-methodsprivate.html#q_func

    Returns
    -------

    Optional[QQmlSA.Method.Methods]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QQmlSA::Method::Methods *QQmlSA::MethodsPrivate::q_func()
    address = self.uglySide.call('ritual_ZN6QQmlSA14MethodsPrivate6q_funcEv')
    return QQmlSA.Method.Methods._cuteAt(address)

  @staticmethod
  def constBegin(*__, **_) -> Never:
    """
    Qt's 'QMultiHash<QString, Method>::const_iterator
    QQmlSA::MethodsPrivate::constBegin() const': gives an iterator of C++,
    'QMultiHash<QString, QQmlSA::Method>::const_iterator', which has no cute
    class: '__iter__' goes through the elements where the class has 'at' and
    'size'.
    """
    raise NotImplementedError(
        "'QQmlSA.MethodsPrivate.constBegin' has no cute function yet. Qt's "
        "'QMultiHash<QString, Method>::const_iterator "
        "QQmlSA::MethodsPrivate::constBegin() const': gives an iterator of "
        "C++, 'QMultiHash<QString, QQmlSA::Method>::const_iterator', which "
        "has no cute class: '__iter__' goes through the elements where the "
        "class has 'at' and 'size'.")

  @staticmethod
  def constEnd(*__, **_) -> Never:
    """
    Qt's 'QMultiHash<QString, Method>::const_iterator
    QQmlSA::MethodsPrivate::constEnd() const': gives an iterator of C++,
    'QMultiHash<QString, QQmlSA::Method>::const_iterator', which has no cute
    class: '__iter__' goes through the elements where the class has 'at' and
    'size'.
    """
    raise NotImplementedError(
        "'QQmlSA.MethodsPrivate.constEnd' has no cute function yet. Qt's "
        "'QMultiHash<QString, Method>::const_iterator "
        "QQmlSA::MethodsPrivate::constEnd() const': gives an iterator of "
        "C++, 'QMultiHash<QString, QQmlSA::Method>::const_iterator', which "
        "has no cute class: '__iter__' goes through the elements where the "
        "class has 'at' and 'size'.")
