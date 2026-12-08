"""
QQmlSA::BindingsPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQmlCompiler/6.12.0/QtQmlCompiler/private/qqmlsa_p.h, Qt 6.12.0. Changes
#  made here are lost.
#
#  Qt means QQmlSA::BindingsPrivate to be private: it declares the class in a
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

  from . import QQmlJSMetaPropertyBinding
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QQmlJSMetaPropertyBinding = WAIT['QQmlJSMetaPropertyBinding']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class BindingsPrivate(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QQmlSA::BindingsPrivate: a plain Python object
  standing in front of one C++ QQmlSA::BindingsPrivate.

  C++ hands a QQmlSA::BindingsPrivate around as a copy, so every C++
  QQmlSA::BindingsPrivate behind a cute one is Python's own: it is removed,
  by the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QQmlSA::BindingsPrivate that has a ritual and that
  Python can call so far, 2 names in all: 'q_func', 'createBindings'. It can
  be made from Python, in 3 ways; see '__init__'. The data members of Qt's
  QQmlSA::BindingsPrivate that Python can read are attributes, 1 in all:
  'q_ptr'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'const QQmlSA::Binding::Bindings *QQmlSA::BindingsPrivate::q_func()
    const': takes in Python what 'QQmlSA::Binding::Bindings
    *QQmlSA::BindingsPrivate::q_func()' takes.
  - Qt's 'QQmlSA::BindingsPrivate::BindingsPrivate(QQmlSA::Binding::Bindings
    *a0, BindingsPrivate &&a1)': takes a type Python has no way to hand over
    yet.
  - Qt's 'QQmlSA::BindingsPrivate::~BindingsPrivate()': the destructor:
    Python removes its C++ QQmlSA::BindingsPrivate by it, and has no other
    use for it.
  - Qt's 'QMultiHash<QString, Binding>::const_iterator
    QQmlSA::BindingsPrivate::constBegin() const': gives an iterator of C++,
    'QMultiHash<QString, QQmlSA::Binding>::const_iterator', which has no cute
    class: '__iter__' goes through the elements where the class has 'at' and
    'size'.
  - Qt's 'QMultiHash<QString, Binding>::const_iterator
    QQmlSA::BindingsPrivate::constEnd() const': gives an iterator of C++,
    'QMultiHash<QString, QQmlSA::Binding>::const_iterator', which has no cute
    class: '__iter__' goes through the elements where the class has 'at' and
    'size'.
  - Qt's 'QQmlSA::Binding::Bindings
    QQmlSA::BindingsPrivate::createBindings(std::pair<QMultiHash<QString,
    QQmlJSMetaPropertyBinding>::const_iterator, QMultiHash<QString,
    QQmlJSMetaPropertyBinding>::const_iterator> a0)': takes a type Python has
    no way to hand over yet.

  What to expect
  --------------

  - The C++ QQmlSA::BindingsPrivate is created at the first use, not by
    'QQmlSA::BindingsPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QQmlSA::BindingsPrivate back gives a copy the ritual
    made for Python, in a new cute QQmlSA::BindingsPrivate.
  - Each name of Qt's QQmlSA::BindingsPrivate that has no cute function yet,
    'constBegin', 'constEnd', holds a function that raises
    'NotImplementedError', and its docstring says why.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(QMultiHash[str, QQmlJSMetaPropertyBinding])
  def createBindings(
      a0: QMultiHash[str, QQmlJSMetaPropertyBinding],
  ) -> QQmlSA.Binding.Bindings:
    """
    Calls Qt's 'QQmlSA::Binding::Bindings
    QQmlSA::BindingsPrivate::createBindings(const QMultiHash<QString,
    QQmlJSMetaPropertyBinding> &a0)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlsa-bindingsprivate.html#createBindings

    Parameters
    ----------

    a0 : QMultiHash[str, QQmlJSMetaPropertyBinding]
      Passed on as a map of Qt: Qt reads the C++ map, which stays Python's
      own. A dict of Python is made into one first, and refused when a key or
      a value does not fit.

    Returns
    -------

    QQmlSA.Binding.Bindings
      A new cute QQmlSA::Binding::Bindings around the copy Qt gave back.
      Python owns it.
    """
    #  QQmlSA::Binding::Bindings
    #      QQmlSA::BindingsPrivate::createBindings(const QMultiHash<QString,
    #      QQmlJSMetaPropertyBinding> &a0)
    address = Rituals.callFrom(
        'QtQmlCompiler',
        'ritual_ZN6QQmlSA15BindingsPrivate14createBindingsERK10QMultiHashI7'
        'QString25QQmlJSMetaPropertyBindingE',
        CuteMixin._valueOf(a0),
    )
    return QQmlSA.Binding.Bindings._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQmlSA::BindingsPrivate'

  #  Qt's '~QQmlSA::BindingsPrivate()'. Naming it makes this a value class:
  #  Python owns every C++ QQmlSA::BindingsPrivate behind a cute one, and
  #  removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN6QQmlSA15BindingsPrivateD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQmlSA::BindingsPrivate, each read and written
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
  def _getQ_ptr(self) -> Optional[QQmlSA.Binding.Bindings]:
    """
    Reads Qt's data member 'QQmlSA::Binding::Bindings *
    QQmlSA::BindingsPrivate::q_ptr'.
    """
    #  reads the data member QQmlSA::Binding::Bindings *
    #      QQmlSA::BindingsPrivate::q_ptr
    address = self.uglySide.call('ritual_get_6QQmlSA15BindingsPrivate5q_ptr')
    return QQmlSA.Binding.Bindings._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @q_ptr.SET
  def _setQ_ptr(self, value: QQmlSA.Binding.Bindings) -> None:
    """
    Writes Qt's data member 'QQmlSA::Binding::Bindings *
    QQmlSA::BindingsPrivate::q_ptr'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, (QQmlSA.Binding.Bindings, NoneType)):
      raise TypeException('q_ptr', value, QQmlSA.Binding.Bindings, NoneType)
    #  writes the data member QQmlSA::Binding::Bindings *
    #      QQmlSA::BindingsPrivate::q_ptr
    self.uglySide.call(
        'ritual_set_6QQmlSA15BindingsPrivate5q_ptr', self._addressOf(value),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> BindingsPrivate:
    """
    Gives a new QQmlSA::BindingsPrivate made by Qt's copy constructor: a C++
    QQmlSA::BindingsPrivate of its own, which Python owns, holding what this
    one holds.
    """
    return BindingsPrivate(self)

  def __deepcopy__(self, memo: dict) -> BindingsPrivate:
    """As '__copy__': C++ copies a QQmlSA::BindingsPrivate whole."""
    return BindingsPrivate(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(QQmlSA.Binding.Bindings)
  @overload(NoneType)
  def __init__(self, iface: Optional[QQmlSA.Binding.Bindings]) -> None:
    """
    Notes what was given, for Qt's
    'QQmlSA::BindingsPrivate::BindingsPrivate(QQmlSA::Binding::Bindings
    *a0)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlsa-bindingsprivate.html#BindingsPrivate

    Parameters
    ----------

    iface : Optional[QQmlSA.Binding.Bindings]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  QQmlSA::BindingsPrivate::BindingsPrivate(QQmlSA::Binding::Bindings
    #      *a0)
    self._noteCreation(BindingsPrivate, lambda: Rituals.callFrom(
        'QtQmlCompiler',
        'ritual_ZN6QQmlSA15BindingsPrivateC1EPNS_7Binding8BindingsE',
        self._addressOf(iface),
    ))

  @overload(QQmlSA.Binding.Bindings, THIS)
  @overload(NoneType, THIS)
  def __init__(
      self,
      iface: Optional[QQmlSA.Binding.Bindings],
      other: BindingsPrivate,
  ) -> None:
    """
    Notes what was given, for Qt's
    'QQmlSA::BindingsPrivate::BindingsPrivate(QQmlSA::Binding::Bindings *a0,
    const BindingsPrivate &a1)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlsa-bindingsprivate.html#BindingsPrivate

    Parameters
    ----------

    iface : Optional[QQmlSA.Binding.Bindings]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    other : BindingsPrivate
      Passed on as a value: Qt reads the C++ QQmlSA::BindingsPrivate, which
      stays Python's own.
    """
    #  QQmlSA::BindingsPrivate::BindingsPrivate(QQmlSA::Binding::Bindings
    #      *a0, const BindingsPrivate &a1)
    self._noteCreation(BindingsPrivate, lambda: Rituals.callFrom(
        'QtQmlCompiler',
        'ritual_ZN6QQmlSA15BindingsPrivateC1EPNS_7Binding8BindingsERKS0_',
        self._addressOf(iface), self._valueOf(other),
    ))

  @overload(THIS)
  def __init__(self, other: BindingsPrivate) -> None:
    """
    Notes what was given, for Qt's
    'QQmlSA::BindingsPrivate::BindingsPrivate(const QQmlSA::BindingsPrivate
    &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlsa-bindingsprivate.html#BindingsPrivate

    Parameters
    ----------

    other : BindingsPrivate
      Passed on as a value: Qt reads the C++ QQmlSA::BindingsPrivate, which
      stays Python's own.
    """
    #  QQmlSA::BindingsPrivate::BindingsPrivate(const QQmlSA::BindingsPrivate
    #      &other)
    self._noteCreation(BindingsPrivate, lambda: Rituals.callFrom(
        'QtQmlCompiler', 'ritual_ZN6QQmlSA15BindingsPrivateC1ERKS0_',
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

  def q_func(self) -> Optional[QQmlSA.Binding.Bindings]:
    """
    Calls Qt's 'QQmlSA::Binding::Bindings
    *QQmlSA::BindingsPrivate::q_func()'.

    Qt's own words: https://doc.qt.io/qt-6/qqmlsa-bindingsprivate.html#q_func

    Returns
    -------

    Optional[QQmlSA.Binding.Bindings]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QQmlSA::Binding::Bindings *QQmlSA::BindingsPrivate::q_func()
    address = self.uglySide.call(
        'ritual_ZN6QQmlSA15BindingsPrivate6q_funcEv',
    )
    return QQmlSA.Binding.Bindings._cuteAt(address)

  @staticmethod
  def constBegin(*__, **_) -> Never:
    """
    Qt's 'QMultiHash<QString, Binding>::const_iterator
    QQmlSA::BindingsPrivate::constBegin() const': gives an iterator of C++,
    'QMultiHash<QString, QQmlSA::Binding>::const_iterator', which has no cute
    class: '__iter__' goes through the elements where the class has 'at' and
    'size'.
    """
    raise NotImplementedError(
        "'QQmlSA.BindingsPrivate.constBegin' has no cute function yet. Qt's "
        "'QMultiHash<QString, Binding>::const_iterator "
        "QQmlSA::BindingsPrivate::constBegin() const': gives an iterator of "
        "C++, 'QMultiHash<QString, QQmlSA::Binding>::const_iterator', which "
        "has no cute class: '__iter__' goes through the elements where the "
        "class has 'at' and 'size'.")

  @staticmethod
  def constEnd(*__, **_) -> Never:
    """
    Qt's 'QMultiHash<QString, Binding>::const_iterator
    QQmlSA::BindingsPrivate::constEnd() const': gives an iterator of C++,
    'QMultiHash<QString, QQmlSA::Binding>::const_iterator', which has no cute
    class: '__iter__' goes through the elements where the class has 'at' and
    'size'.
    """
    raise NotImplementedError(
        "'QQmlSA.BindingsPrivate.constEnd' has no cute function yet. Qt's "
        "'QMultiHash<QString, Binding>::const_iterator "
        "QQmlSA::BindingsPrivate::constEnd() const': gives an iterator of "
        "C++, 'QMultiHash<QString, QQmlSA::Binding>::const_iterator', which "
        "has no cute class: '__iter__' goes through the elements where the "
        "class has 'at' and 'size'.")
