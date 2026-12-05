"""
QQmlSA::MethodPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQmlCompiler/6.12.0/QtQmlCompiler/private/qqmlsa_p.h, Qt 6.12.0. Changes
#  made here are lost.
#
#  Qt means QQmlSA::MethodPrivate to be private: it declares the class in a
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
from . import QQmlSA

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from . import QQmlJSMetaMethod
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QQmlJSMetaMethod = WAIT['QQmlJSMetaMethod']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class MethodPrivate(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QQmlSA::MethodPrivate: a plain Python object standing
  in front of one C++ QQmlSA::MethodPrivate.

  C++ hands a QQmlSA::MethodPrivate around as a copy, so every C++
  QQmlSA::MethodPrivate behind a cute one is Python's own: it is removed, by
  the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QQmlSA::MethodPrivate that has a ritual and that
  Python can call so far, 6 names in all: 'q_func', 'methodName',
  'sourceLocation', 'methodType', 'createMethod', 'method'. It can be made
  from Python, in 3 ways; see '__init__'. The data members of Qt's
  QQmlSA::MethodPrivate that Python can read are attributes, 2 in all:
  'm_method', 'q_ptr'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'const Method *QQmlSA::MethodPrivate::q_func() const': takes in
    Python what 'Method *QQmlSA::MethodPrivate::q_func()' takes.
  - Qt's 'QQmlSA::MethodPrivate::~MethodPrivate()': the destructor: Python
    removes its C++ QQmlSA::MethodPrivate by it, and has no other use for it.

  What to expect
  --------------

  - The C++ QQmlSA::MethodPrivate is created at the first use, not by
    'QQmlSA::MethodPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QQmlSA::MethodPrivate back gives a copy the ritual
    made for Python, in a new cute QQmlSA::MethodPrivate.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(QQmlJSMetaMethod)
  def createMethod(jsMethod: QQmlJSMetaMethod) -> QQmlSA.Method:
    """
    Calls Qt's 'QQmlSA::Method QQmlSA::MethodPrivate::createMethod(const
    QQmlJSMetaMethod &a0)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlsa-methodprivate.html#createMethod

    Parameters
    ----------

    jsMethod : QQmlJSMetaMethod
      Passed on as a value: Qt reads the C++ QQmlJSMetaMethod, which stays
      Python's own.

    Returns
    -------

    QQmlSA.Method
      A new cute QQmlSA::Method around the copy Qt gave back. Python owns it.
    """
    #  QQmlSA::Method QQmlSA::MethodPrivate::createMethod(const
    #      QQmlJSMetaMethod &a0)
    address = Rituals.callFrom(
        'QtQmlCompiler',
        'ritual_ZN6QQmlSA13MethodPrivate12createMethodERK16QQmlJSMetaMethod',
        CuteMixin._valueOf(jsMethod),
    )
    return QQmlSA.Method._cuteOwning(address)

  @staticmethod
  @overload(WAIT['QQmlSA.Method'])
  def method(method: QQmlSA.Method) -> QQmlJSMetaMethod:
    """
    Calls Qt's 'QQmlJSMetaMethod QQmlSA::MethodPrivate::method(const
    QQmlSA::Method &a0)'.

    Qt's own words: https://doc.qt.io/qt-6/qqmlsa-methodprivate.html#method

    Parameters
    ----------

    method : QQmlSA.Method
      Passed on as a value: Qt reads the C++ QQmlSA::Method, which stays
      Python's own.

    Returns
    -------

    QQmlJSMetaMethod
      A new cute QQmlJSMetaMethod around the copy Qt gave back. Python owns
      it.
    """
    #  QQmlJSMetaMethod QQmlSA::MethodPrivate::method(const QQmlSA::Method
    #      &a0)
    address = Rituals.callFrom(
        'QtQmlCompiler',
        'ritual_ZN6QQmlSA13MethodPrivate6methodERKNS_6MethodE',
        CuteMixin._valueOf(method),
    )
    from . import QQmlJSMetaMethod
    return QQmlJSMetaMethod._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQmlSA::MethodPrivate'

  #  Qt's '~QQmlSA::MethodPrivate()'. Naming it makes this a value class:
  #  Python owns every C++ QQmlSA::MethodPrivate behind a cute one, and
  #  removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN6QQmlSA13MethodPrivateD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQmlSA::MethodPrivate, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  m_method = Field()
  q_ptr = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_method.GET
  def _getM_method(self) -> QQmlJSMetaMethod:
    """
    Reads Qt's data member 'QQmlJSMetaMethod QQmlSA::MethodPrivate::m_method'
    in place: what it gives stands for the member itself, and a change made
    through it changes this QQmlSA::MethodPrivate. It keeps this object alive
    while it is held.
    """
    #  reads the data member QQmlJSMetaMethod QQmlSA::MethodPrivate::m_method
    address = self.uglySide.call(
        'ritual_get_6QQmlSA13MethodPrivate8m_method',
    )
    from . import QQmlJSMetaMethod
    return QQmlJSMetaMethod._cuteInside(address, self)

  @q_ptr.GET
  def _getQ_ptr(self) -> Optional[QQmlSA.Method]:
    """
    Reads Qt's data member 'QQmlSA::Method * QQmlSA::MethodPrivate::q_ptr'.
    """
    #  reads the data member Method * QQmlSA::MethodPrivate::q_ptr
    address = self.uglySide.call('ritual_get_6QQmlSA13MethodPrivate5q_ptr')
    return QQmlSA.Method._cuteAt(address)

  def methodName(self) -> str:
    """
    Calls Qt's 'QString QQmlSA::MethodPrivate::methodName() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlsa-methodprivate.html#methodName

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QQmlSA::MethodPrivate::methodName() const
    return self.uglySide.call(
        'ritual_ZNK6QQmlSA13MethodPrivate10methodNameEv',
    )

  def sourceLocation(self) -> QQmlSA.SourceLocation:
    """
    Calls Qt's 'QQmlSA::SourceLocation
    QQmlSA::MethodPrivate::sourceLocation() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlsa-methodprivate.html#sourceLocation

    Returns
    -------

    QQmlSA.SourceLocation
      A new cute QQmlSA::SourceLocation around the copy Qt gave back. Python
      owns it.
    """
    #  QQmlSA::SourceLocation QQmlSA::MethodPrivate::sourceLocation() const
    address = self.uglySide.call(
        'ritual_ZNK6QQmlSA13MethodPrivate14sourceLocationEv',
    )
    return QQmlSA.SourceLocation._cuteOwning(address)

  def methodType(self) -> QQmlSA.MethodType:
    """
    Calls Qt's 'MethodType QQmlSA::MethodPrivate::methodType() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlsa-methodprivate.html#methodType

    Returns
    -------

    QQmlSA.MethodType
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that
      'QQmlSA.MethodType(number)' gives.
    """
    #  MethodType QQmlSA::MethodPrivate::methodType() const
    return QQmlSA.MethodType(self.uglySide.call(
        'ritual_ZNK6QQmlSA13MethodPrivate10methodTypeEv',
    ))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_method.SET
  def _setM_method(self, value: QQmlJSMetaMethod) -> None:
    """
    Writes Qt's data member 'QQmlJSMetaMethod
    QQmlSA::MethodPrivate::m_method'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from . import QQmlJSMetaMethod
    if not isinstance(value, QQmlJSMetaMethod):
      raise TypeException('m_method', value, QQmlJSMetaMethod)
    #  writes the data member QQmlJSMetaMethod
    #      QQmlSA::MethodPrivate::m_method
    self.uglySide.call(
        'ritual_set_6QQmlSA13MethodPrivate8m_method', self._valueOf(value),
    )

  @q_ptr.SET
  def _setQ_ptr(self, value: QQmlSA.Method) -> None:
    """
    Writes Qt's data member 'QQmlSA::Method * QQmlSA::MethodPrivate::q_ptr'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (QQmlSA.Method, NoneType)):
      raise TypeException('q_ptr', value, QQmlSA.Method, NoneType)
    #  writes the data member Method * QQmlSA::MethodPrivate::q_ptr
    self.uglySide.call(
        'ritual_set_6QQmlSA13MethodPrivate5q_ptr', self._addressOf(value),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> MethodPrivate:
    """
    Gives a new QQmlSA::MethodPrivate made by Qt's copy constructor: a C++
    QQmlSA::MethodPrivate of its own, which Python owns, holding what this
    one holds.
    """
    return MethodPrivate(self)

  def __deepcopy__(self, memo: dict) -> MethodPrivate:
    """As '__copy__': C++ copies a QQmlSA::MethodPrivate whole."""
    return MethodPrivate(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(WAIT['QQmlSA.Method'])
  @overload(NoneType)
  def __init__(self, iface: Optional[QQmlSA.Method]) -> None:
    """
    Notes what was given, for Qt's
    'QQmlSA::MethodPrivate::MethodPrivate(Method *a0)', which is called at
    the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlsa-methodprivate.html#MethodPrivate

    Parameters
    ----------

    iface : Optional[QQmlSA.Method]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  QQmlSA::MethodPrivate::MethodPrivate(Method *a0)
    self._noteCreation(MethodPrivate, lambda: Rituals.callFrom(
        'QtQmlCompiler', 'ritual_ZN6QQmlSA13MethodPrivateC1EPNS_6MethodE',
        self._addressOf(iface),
    ))

  @overload(WAIT['QQmlSA.Method'], THIS)
  @overload(NoneType, THIS)
  def __init__(
      self,
      iface: Optional[QQmlSA.Method],
      other: MethodPrivate,
  ) -> None:
    """
    Notes what was given, for Qt's
    'QQmlSA::MethodPrivate::MethodPrivate(Method *a0, const MethodPrivate
    &a1)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlsa-methodprivate.html#MethodPrivate

    Parameters
    ----------

    iface : Optional[QQmlSA.Method]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    other : MethodPrivate
      Passed on as a value: Qt reads the C++ QQmlSA::MethodPrivate, which
      stays Python's own.
    """
    #  QQmlSA::MethodPrivate::MethodPrivate(Method *a0, const MethodPrivate
    #      &a1)
    self._noteCreation(MethodPrivate, lambda: Rituals.callFrom(
        'QtQmlCompiler',
        'ritual_ZN6QQmlSA13MethodPrivateC1EPNS_6MethodERKS0_',
        self._addressOf(iface), self._valueOf(other),
    ))

  @overload(THIS)
  def __init__(self, other: MethodPrivate) -> None:
    """
    Notes what was given, for Qt's
    'QQmlSA::MethodPrivate::MethodPrivate(const QQmlSA::MethodPrivate
    &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlsa-methodprivate.html#MethodPrivate

    Parameters
    ----------

    other : MethodPrivate
      Passed on as a value: Qt reads the C++ QQmlSA::MethodPrivate, which
      stays Python's own.
    """
    #  QQmlSA::MethodPrivate::MethodPrivate(const QQmlSA::MethodPrivate
    #      &other)
    self._noteCreation(MethodPrivate, lambda: Rituals.callFrom(
        'QtQmlCompiler', 'ritual_ZN6QQmlSA13MethodPrivateC1ERKS0_',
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

  def q_func(self) -> Optional[QQmlSA.Method]:
    """
    Calls Qt's 'Method *QQmlSA::MethodPrivate::q_func()'.

    Qt's own words: https://doc.qt.io/qt-6/qqmlsa-methodprivate.html#q_func

    Returns
    -------

    Optional[QQmlSA.Method]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  Method *QQmlSA::MethodPrivate::q_func()
    address = self.uglySide.call('ritual_ZN6QQmlSA13MethodPrivate6q_funcEv')
    return QQmlSA.Method._cuteAt(address)
