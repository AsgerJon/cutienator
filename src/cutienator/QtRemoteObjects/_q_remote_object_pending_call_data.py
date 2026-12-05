"""
QRemoteObjectPendingCallData binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtRemoteObjects/6.12.0/QtRemoteObjects/private/qremoteobjectpendingcall_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means QRemoteObjectPendingCallData to be private: it declares the class
#  in a header it calls private. cutienator does not care. Qt hands objects
#  of the class out all the same, and a class we are handed is a class we
#  have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import WAIT
from ..occult import Rituals
from ..QtCore import QSharedData
from . import QRemoteObjectPendingCall

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from . import QRemoteObjectReplicaImplementation
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QRemoteObjectReplicaImplementation = WAIT['QRemoteObjectReplicaImplementation']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QRemoteObjectPendingCallData(QSharedData):
  """
  The cute side of Qt's QRemoteObjectPendingCallData: a plain Python object
  standing in front of one C++ QRemoteObjectPendingCallData.

  It is built on the cute 'QSharedData', as Qt's QRemoteObjectPendingCallData
  is built on Qt's QSharedData, and has everything that class has.

  What exists
  -----------

  No function of Qt's QRemoteObjectPendingCallData yet. It can be made from
  Python, in 1 way; see '__init__'. The data members of Qt's
  QRemoteObjectPendingCallData that Python can read are attributes, 4 in all:
  'replica', 'serialId', 'returnValue', 'error'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QRemoteObjectPendingCallData::~QRemoteObjectPendingCallData()': the
    destructor: Python never removes a C++ QRemoteObjectPendingCallData.

  What to expect
  --------------

  - The C++ QRemoteObjectPendingCallData is created at the first use, not by
    'QRemoteObjectPendingCallData(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QRemoteObjectPendingCallData.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QRemoteObjectPendingCallData'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QRemoteObjectPendingCallData, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  replica = Field()
  serialId = Field()
  returnValue = Field()
  error = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @replica.GET
  def _getReplica(self) -> Optional[QRemoteObjectReplicaImplementation]:
    """
    Reads Qt's data member 'QRemoteObjectReplicaImplementation *
    QRemoteObjectPendingCallData::replica'.
    """
    #  reads the data member QRemoteObjectReplicaImplementation *
    #      QRemoteObjectPendingCallData::replica
    address = self.uglySide.call(
        'ritual_get_28QRemoteObjectPendingCallData7replica',
    )
    from . import QRemoteObjectReplicaImplementation
    return QRemoteObjectReplicaImplementation._cuteAt(address)

  @serialId.GET
  def _getSerialId(self) -> int:
    """
    Reads Qt's data member 'int QRemoteObjectPendingCallData::serialId'.
    """
    #  reads the data member int QRemoteObjectPendingCallData::serialId
    return self.uglySide.call(
        'ritual_get_28QRemoteObjectPendingCallData8serialId',
    )

  @returnValue.GET
  def _getReturnValue(self) -> QVariant:
    """
    Reads Qt's data member 'QVariant
    QRemoteObjectPendingCallData::returnValue' in place: what it gives stands
    for the member itself, and a change made through it changes this
    QRemoteObjectPendingCallData. It keeps this object alive while it is
    held.
    """
    #  reads the data member QVariant
    #      QRemoteObjectPendingCallData::returnValue
    address = self.uglySide.call(
        'ritual_get_28QRemoteObjectPendingCallData11returnValue',
    )
    from ..QtCore import QVariant
    return QVariant._cuteInside(address, self)

  @error.GET
  def _getError(self) -> QRemoteObjectPendingCall.Error:
    """
    Reads Qt's data member 'QRemoteObjectPendingCall::Error
    QRemoteObjectPendingCallData::error'.
    """
    #  reads the data member QRemoteObjectPendingCall::Error
    #      QRemoteObjectPendingCallData::error
    return QRemoteObjectPendingCall.Error(self.uglySide.call(
        'ritual_get_28QRemoteObjectPendingCallData5error',
    ))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @replica.SET
  def _setReplica(self, value: QRemoteObjectReplicaImplementation) -> None:
    """
    Writes Qt's data member 'QRemoteObjectReplicaImplementation *
    QRemoteObjectPendingCallData::replica'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from . import QRemoteObjectReplicaImplementation
    if not isinstance(value, (QRemoteObjectReplicaImplementation, NoneType)):
      raise TypeException(
          'replica', value, QRemoteObjectReplicaImplementation, NoneType)
    #  writes the data member QRemoteObjectReplicaImplementation *
    #      QRemoteObjectPendingCallData::replica
    self.uglySide.call(
        'ritual_set_28QRemoteObjectPendingCallData7replica',
        self._addressOf(value),
    )

  @serialId.SET
  def _setSerialId(self, value: int) -> None:
    """
    Writes Qt's data member 'int QRemoteObjectPendingCallData::serialId'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('serialId', value, int)
    #  writes the data member int QRemoteObjectPendingCallData::serialId
    self.uglySide.call(
        'ritual_set_28QRemoteObjectPendingCallData8serialId', value,
    )

  @returnValue.SET
  def _setReturnValue(self, value: QVariant) -> None:
    """
    Writes Qt's data member 'QVariant
    QRemoteObjectPendingCallData::returnValue'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from ..QtCore import QVariant
    if not isinstance(value, QVariant):
      raise TypeException('returnValue', value, QVariant)
    #  writes the data member QVariant
    #      QRemoteObjectPendingCallData::returnValue
    self.uglySide.call(
        'ritual_set_28QRemoteObjectPendingCallData11returnValue',
        self._valueOf(value),
    )

  @error.SET
  def _setError(self, value: QRemoteObjectPendingCall.Error) -> None:
    """
    Writes Qt's data member 'QRemoteObjectPendingCall::Error
    QRemoteObjectPendingCallData::error'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    if not isinstance(value, QRemoteObjectPendingCall.Error):
      raise TypeException('error', value, QRemoteObjectPendingCall.Error)
    #  writes the data member QRemoteObjectPendingCall::Error
    #      QRemoteObjectPendingCallData::error
    self.uglySide.call(
        'ritual_set_28QRemoteObjectPendingCallData5error', value.value,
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

  @overload()
  @overload(int)
  @overload(int, QRemoteObjectReplicaImplementation)
  @overload(int, NoneType)
  def __init__(
      self,
      serialId: int = -1,
      replica: Optional[QRemoteObjectReplicaImplementation] = None,
  ) -> None:
    """
    Notes what was given, for Qt's
    'QRemoteObjectPendingCallData::QRemoteObjectPendingCallData(int serialId,
    QRemoteObjectReplicaImplementation *replica)', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qremoteobjectpendingcalldata.html

    Parameters
    ----------

    serialId : int
      Passed on as it is. May be left out, as in Qt: it is then -1.

    replica : Optional[QRemoteObjectReplicaImplementation]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.
    """
    #  QRemoteObjectPendingCallData::QRemoteObjectPendingCallData(int
    #      serialId, QRemoteObjectReplicaImplementation *replica)
    self._noteCreation(
        QRemoteObjectPendingCallData, lambda: Rituals.callFrom(
            'QtRemoteObjects',
            'ritual_ZN28QRemoteObjectPendingCallDataC1EiP34QRemoteObjectRep'
            'licaImplementation',
            serialId, self._addressOf(replica),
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
