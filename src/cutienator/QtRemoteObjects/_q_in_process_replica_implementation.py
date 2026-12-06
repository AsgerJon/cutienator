"""
QInProcessReplicaImplementation binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtRemoteObjects/6.12.0/QtRemoteObjects/private/qremoteobjectreplica_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means QInProcessReplicaImplementation to be private: it declares the
#  class in a header it calls private. cutienator does not care. Qt hands
#  objects of the class out all the same, and a class we are handed is a
#  class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field

from ..cute import WAIT
from ..QtCore import QList, QMetaObject
from . import QRemoteObjectReplicaImplementation

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from ..QtCore import QVariant
  from . import QRemoteObjectPendingCall
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QVariant = WAIT['QVariant']


class QInProcessReplicaImplementation(QRemoteObjectReplicaImplementation):
  """
  The cute side of Qt's QInProcessReplicaImplementation: a plain Python
  object standing in front of one C++ QInProcessReplicaImplementation.

  It is built on the cute 'QRemoteObjectReplicaImplementation', as Qt's
  QInProcessReplicaImplementation is built on Qt's
  QRemoteObjectReplicaImplementation, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QInProcessReplicaImplementation that has a ritual
  and that Python can call so far, 3 names in all: 'isShortCircuit',
  '_q_send', '_q_sendWithReply'. None can be made from Python: one comes out
  of a function of another class that gives one back. The data members of
  Qt's QInProcessReplicaImplementation that Python can read are attributes, 1
  in all: 'connectionToSource'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void QInProcessReplicaImplementation::setProperties(QVariantList
    &&a0)': takes a type Python has no way to hand over yet.
  - Qt's 'writes the data member QPointer<QRemoteObjectSourceBase>
    QInProcessReplicaImplementation::connectionToSource': a data member of a
    type Python has no way to hand over yet.

  What has no ritual
  ------------------

  4 of the 8 functions Qt declares: 3 leans on 'QRemoteObjectSourceBase; 1
  leans on 'QRemoteObjectPackets.

  What to expect
  --------------

  - The C++ QInProcessReplicaImplementation is created at the first use, not
    by 'QInProcessReplicaImplementation(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QInProcessReplicaImplementation.
  - Qt tells when it has removed the C++ QInProcessReplicaImplementation.
    Every call on the cute object, and every use of it as an argument, then
    raises 'RuntimeError', and nothing reaches C++.
  - Each name of Qt's QInProcessReplicaImplementation that has no cute
    function yet, '__init__', holds a function that raises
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
  __qt_class__ = 'QInProcessReplicaImplementation'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QInProcessReplicaImplementation, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  connectionToSource = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @connectionToSource.GET
  def _getConnectionToSource(self) -> Optional[QRemoteObjectSourceBase]:
    """
    Reads Qt's data member 'QPointer<QRemoteObjectSourceBase>
    QInProcessReplicaImplementation::connectionToSource'.
    """
    #  reads the data member QPointer<QRemoteObjectSourceBase>
    #      QInProcessReplicaImplementation::connectionToSource
    address = self.uglySide.call(
        'ritual_get_31QInProcessReplicaImplementation18connectionToSource',
    )
    from . import QRemoteObjectSourceBase
    return QRemoteObjectSourceBase._cuteAt(address)

  def isShortCircuit(self) -> bool:
    """
    Calls Qt's 'bool QInProcessReplicaImplementation::isShortCircuit()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qinprocessreplicaimplementation.html
    """
    #  bool QInProcessReplicaImplementation::isShortCircuit() const
    return self.uglySide.call(
        'ritual_ZNK31QInProcessReplicaImplementation14isShortCircuitEv',
    )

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
    'QInProcessReplicaImplementation::QInProcessReplicaImplementation(const
    QString &name, const QMetaObject *a1, QRemoteObjectNode *a2)': leans on
    'QRemoteObjectSourceBase::qobjectPropertyOffset', which Qt's source does
    not mark for use from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QInProcessReplicaImplementation.__init__' has no cute function "
        "yet. Qt's "
        "'QInProcessReplicaImplementation::QInProcessReplicaImplementation(c"
        "onst QString &name, const QMetaObject *a1, QRemoteObjectNode "
        "*a2)': leans on 'QRemoteObjectSourceBase::qobjectPropertyOffset', "
        "which Qt's source does not mark for use from outside Qt and has no "
        "code for that could be taken.")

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

  @overload(QMetaObject.Call, int, QList[QVariant])
  def _q_send(
      self,
      call: QMetaObject.Call,
      index: int,
      args: QList[QVariant],
  ) -> None:
    """
    Calls Qt's 'void
    QInProcessReplicaImplementation::_q_send(QMetaObject::Call call, int
    index, const QVariantList &args)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qinprocessreplicaimplementation.html#_q_send

    Parameters
    ----------

    call : QMetaObject.Call
      Passed on as its number.

    index : int
      Passed on as it is.

    args : QList[QVariant]
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.
    """
    #  void QInProcessReplicaImplementation::_q_send(QMetaObject::Call call,
    #      int index, const QVariantList &args)
    self.uglySide.call(
        'ritual_ZN31QInProcessReplicaImplementation7_q_sendEN11QMetaObject4'
        'CallEiRK5QListI8QVariantE',
        call.value, index, self._valueOf(args),
    )

  @overload(QMetaObject.Call, int, QList[QVariant])
  def _q_sendWithReply(
      self,
      call: QMetaObject.Call,
      index: int,
      args: QList[QVariant],
  ) -> QRemoteObjectPendingCall:
    """
    Calls Qt's 'QRemoteObjectPendingCall
    QInProcessReplicaImplementation::_q_sendWithReply(QMetaObject::Call call,
    int index, const QVariantList &args)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qinprocessreplicaimplementation.html

    Parameters
    ----------

    call : QMetaObject.Call
      Passed on as its number.

    index : int
      Passed on as it is.

    args : QList[QVariant]
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.

    Returns
    -------

    QRemoteObjectPendingCall
      A new cute QRemoteObjectPendingCall around the copy Qt gave back.
      Python owns it.
    """
    #  QRemoteObjectPendingCall
    #      QInProcessReplicaImplementation::_q_sendWithReply(QMetaObject::
    #      Call call, int index, const QVariantList &args)
    address = self.uglySide.call(
        'ritual_ZN31QInProcessReplicaImplementation16_q_sendWithReplyEN11QM'
        'etaObject4CallEiRK5QListI8QVariantE',
        call.value, index, self._valueOf(args),
    )
    from . import QRemoteObjectPendingCall
    return QRemoteObjectPendingCall._cuteOwning(address)
