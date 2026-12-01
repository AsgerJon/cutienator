"""
QScxmlInternal::StateMachineInfoProxy binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtScxml/6.12.0/QtScxml/private/qscxmlstatemachine_p.h, Qt 6.12.0. Changes
#  made here are lost.
#
#  Qt means QScxmlInternal::StateMachineInfoProxy to be private: it declares
#  the class in a header it calls private. cutienator does not care. Qt hands
#  objects of the class out all the same, and a class we are handed is a
#  class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from ..QtCore import QObject

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from ..QtCore import QMetaObject


class StateMachineInfoProxy(QObject):
  """
  The cute side of Qt's QScxmlInternal::StateMachineInfoProxy: a plain Python
  object standing in front of one C++ QScxmlInternal::StateMachineInfoProxy.

  It is built on the cute 'QObject', as Qt's
  QScxmlInternal::StateMachineInfoProxy is built on Qt's QObject, and has
  everything that class has.

  What exists
  -----------

  Every function of Qt's QScxmlInternal::StateMachineInfoProxy that has a
  ritual and that Python can call so far, 1 name in all: 'metaObject'. None
  can be made from Python: one comes out of a function of another class that
  gives one back.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *QScxmlInternal::StateMachineInfoProxy::qt_metacast(const char
    *a0)': one of Qt's own inner workings.
  - Qt's 'int
    QScxmlInternal::StateMachineInfoProxy::qt_metacall(QMetaObject::Call a0,
    int a1, void **a2)': one of Qt's own inner workings.
  - Qt's 'void QScxmlInternal::StateMachineInfoProxy::statesEntered(const
    QList<QScxmlStateMachineInfo::StateId> &states)': names
    'QList<QScxmlStateMachineInfo::StateId>', which has no cute class yet.
  - Qt's 'void QScxmlInternal::StateMachineInfoProxy::statesExited(const
    QList<QScxmlStateMachineInfo::StateId> &states)': names
    'QList<QScxmlStateMachineInfo::StateId>', which has no cute class yet.
  - Qt's 'void
    QScxmlInternal::StateMachineInfoProxy::transitionsTriggered(const
    QList<QScxmlStateMachineInfo::TransitionId> &transitions)': names
    'QList<QScxmlStateMachineInfo::TransitionId>', which has no cute class
    yet.

  What has no ritual
  ------------------

  4 of the 10 functions Qt declares: 2 not a gap; 2 leans on 'QScxmlInternal.

  What to expect
  --------------

  - The C++ QScxmlInternal::StateMachineInfoProxy is created at the first
    use, not by 'QScxmlInternal::StateMachineInfoProxy(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QScxmlInternal::StateMachineInfoProxy.
  - Qt tells when it has removed the C++
    QScxmlInternal::StateMachineInfoProxy. Every call on the cute object, and
    every use of it as an argument, then raises 'RuntimeError', and nothing
    reaches C++.
  - Each name of Qt's QScxmlInternal::StateMachineInfoProxy that has no cute
    function yet, '__init__', 'statesEntered', 'statesExited',
    'transitionsTriggered', holds a function that raises
    'NotImplementedError', and its docstring says why.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QScxmlInternal::StateMachineInfoProxy'
  #  The signals Qt declares in QScxmlInternal::StateMachineInfoProxy, by
  #  name; 'MetaCute' makes each a 'Signal'.
  __qt_signals__ = ('statesEntered', 'statesExited', 'transitionsTriggered')

  #  A C++ QScxmlInternal::StateMachineInfoProxy Python makes is of a C++
  #  class of ours, in which Python can take functions over. This ritual
  #  hands one over; see 'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QScxmlInternal_StateMachineInfoProxy'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def metaObject(self) -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject
    *QScxmlInternal::StateMachineInfoProxy::metaObject() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qscxmlinternal-statemachineinfoproxy.html

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *QScxmlInternal::StateMachineInfoProxy::metaObject()
    #      const
    address = self.uglySide.call(
        'ritual_ZNK14QScxmlInternal21StateMachineInfoProxy10metaObjectEv',
    )
    from ..QtCore import QMetaObject
    return QMetaObject._cuteAt(address)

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
    Qt's
    'QScxmlInternal::StateMachineInfoProxy::StateMachineInfoProxy(QObject
    *parent)': leans on
    'QScxmlInternal::StateMachineInfoProxy::qt_metacall(QMetaObject::Call,
    int, void**)', which Qt's source does not mark for use from outside Qt
    and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QScxmlInternal.StateMachineInfoProxy.__init__' has no cute "
        "function yet. Qt's "
        "'QScxmlInternal::StateMachineInfoProxy::StateMachineInfoProxy(QObje"
        "ct *parent)': leans on "
        "'QScxmlInternal::StateMachineInfoProxy::qt_metacall(QMetaObject::Ca"
        "ll, int, void**)', which Qt's source does not mark for use from "
        "outside Qt and has no code for that could be taken.")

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

  @staticmethod
  def statesEntered(*__, **_) -> Never:
    """
    Qt's 'void QScxmlInternal::StateMachineInfoProxy::statesEntered(const
    QList<QScxmlStateMachineInfo::StateId> &states)': names
    'QList<QScxmlStateMachineInfo::StateId>', which has no cute class yet.
    """
    raise NotImplementedError(
        "'QScxmlInternal.StateMachineInfoProxy.statesEntered' has no cute "
        "function yet. Qt's 'void "
        "QScxmlInternal::StateMachineInfoProxy::statesEntered(const "
        "QList<QScxmlStateMachineInfo::StateId> &states)': names "
        "'QList<QScxmlStateMachineInfo::StateId>', which has no cute class "
        "yet.")

  @staticmethod
  def statesExited(*__, **_) -> Never:
    """
    Qt's 'void QScxmlInternal::StateMachineInfoProxy::statesExited(const
    QList<QScxmlStateMachineInfo::StateId> &states)': names
    'QList<QScxmlStateMachineInfo::StateId>', which has no cute class yet.
    """
    raise NotImplementedError(
        "'QScxmlInternal.StateMachineInfoProxy.statesExited' has no cute "
        "function yet. Qt's 'void "
        "QScxmlInternal::StateMachineInfoProxy::statesExited(const "
        "QList<QScxmlStateMachineInfo::StateId> &states)': names "
        "'QList<QScxmlStateMachineInfo::StateId>', which has no cute class "
        "yet.")

  @staticmethod
  def transitionsTriggered(*__, **_) -> Never:
    """
    Qt's 'void
    QScxmlInternal::StateMachineInfoProxy::transitionsTriggered(const
    QList<QScxmlStateMachineInfo::TransitionId> &transitions)': names
    'QList<QScxmlStateMachineInfo::TransitionId>', which has no cute class
    yet.
    """
    raise NotImplementedError(
        "'QScxmlInternal.StateMachineInfoProxy.transitionsTriggered' has no "
        "cute function yet. Qt's 'void "
        "QScxmlInternal::StateMachineInfoProxy::transitionsTriggered(const "
        "QList<QScxmlStateMachineInfo::TransitionId> &transitions)': names "
        "'QList<QScxmlStateMachineInfo::TransitionId>', which has no cute "
        "class yet.")
