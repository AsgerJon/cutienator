"""
QGrpcOperationPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtGrpc/6.12.0/QtGrpc/private/qgrpcoperation_p.h, Qt 6.12.0. Changes made
#  here are lost.
#
#  Qt means QGrpcOperationPrivate to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.keenum import Kee
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, CuteNum, WAIT
from ..occult import Rituals
from ..QtCore import QObjectPrivate

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from ..QtCore import QByteArray
  from ..QtProtobuf import QProtobufMessage
  from . import QGrpcOperation
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QGrpcOperation = WAIT['QGrpcOperation']
  QProtobufMessage = WAIT['QProtobufMessage']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QGrpcOperationPrivate(QObjectPrivate):
  """
  The cute side of Qt's QGrpcOperationPrivate: a plain Python object standing
  in front of one C++ QGrpcOperationPrivate.

  It is built on the cute 'QObjectPrivate', as Qt's QGrpcOperationPrivate is
  built on Qt's QObjectPrivate, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QGrpcOperationPrivate that has a ritual and that
  Python can call so far, 3 names in all: 'q_func', 'get',
  'serializeInitialMessage'. It can be made from Python, in 1 way; see
  '__init__'. The data members of Qt's QGrpcOperationPrivate that Python can
  read are attributes, 3 in all: 'data', 'operationContext', 'state'; see the
  section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'const QGrpcOperation *QGrpcOperationPrivate::q_func() const': takes
    in Python what 'QGrpcOperation *QGrpcOperationPrivate::q_func()' takes.
  - Qt's 'QGrpcOperationPrivate::~QGrpcOperationPrivate()': the destructor:
    Python never removes a C++ QGrpcOperationPrivate.
  - Qt's 'QGrpcOperationPrivate *QGrpcOperationPrivate::get(QGrpcOperation
    *op)': takes in Python what 'const QGrpcOperationPrivate
    *QGrpcOperationPrivate::get(const QGrpcOperation *op)' takes.
  - Qt's 'void QGrpcOperationPrivate::asyncFinishInvalid(QGrpcStatus
    &&status)': takes a type Python has no way to hand over yet.

  What to expect
  --------------

  - The C++ QGrpcOperationPrivate is created at the first use, not by
    'QGrpcOperationPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QGrpcOperationPrivate.
  - Each name of Qt's QGrpcOperationPrivate that has no cute function yet,
    'asyncFinishInvalid', holds a function that raises 'NotImplementedError',
    and its docstring says why.
  """

  #  The enums Qt writes inside QGrpcOperationPrivate, each a class in here
  #  as in C++, and the names Qt has for the combinations of its flags enums.

  class State(CuteNum, scoped=True):
    """
    The enum 'QGrpcOperationPrivate::State' of Qt, with the 3 names Qt gives
    in it. C++ keeps these names inside the enum, so the class that holds the
    enum does not have them.
    """

    Invalid = Kee[int](0)
    Valid = Kee[int](1)
    Finished = Kee[int](2)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(QGrpcOperation)
  @overload(NoneType)
  def get(op: Optional[QGrpcOperation]) -> Optional[QGrpcOperationPrivate]:
    """
    Calls Qt's 'const QGrpcOperationPrivate *QGrpcOperationPrivate::get(const
    QGrpcOperation *op)'.

    Qt's own words: https://doc.qt.io/qt-6/qgrpcoperationprivate.html#get

    Parameters
    ----------

    op : Optional[QGrpcOperation]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    Optional[QGrpcOperationPrivate]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QGrpcOperationPrivate *QGrpcOperationPrivate::get(const
    #      QGrpcOperation *op)
    address = Rituals.callFrom(
        'QtGrpc', 'ritual_ZN21QGrpcOperationPrivate3getEPK14QGrpcOperation',
        CuteMixin._addressOf(op),
    )
    return QGrpcOperationPrivate._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QGrpcOperationPrivate'

  #  A C++ QGrpcOperationPrivate Python makes is of a Cute++ class, in which
  #  Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QGrpcOperationPrivate'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QGrpcOperationPrivate, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  data = Field()
  operationContext = Field()
  state = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @data.GET
  def _getData(self) -> QByteArray:
    """
    Reads Qt's data member 'QByteArray QGrpcOperationPrivate::data' in place:
    what it gives stands for the member itself, and a change made through it
    changes this QGrpcOperationPrivate. It keeps this object alive while it
    is held.
    """
    #  reads the data member QByteArray QGrpcOperationPrivate::data
    address = self.uglySide.call('ritual_get_21QGrpcOperationPrivate4data')
    from ..QtCore import QByteArray
    return QByteArray._cuteInside(address, self)

  @operationContext.GET
  def _getOperationContext(self) -> Optional[QGrpcOperationContext]:
    """
    Reads Qt's data member 'QGrpcOperationContext *
    QGrpcOperationPrivate::operationContext'.
    """
    #  reads the data member QGrpcOperationContext *
    #      QGrpcOperationPrivate::operationContext
    address = self.uglySide.call(
        'ritual_get_21QGrpcOperationPrivate16operationContext',
    )
    from . import QGrpcOperationContext
    return QGrpcOperationContext._cuteAt(address)

  @state.GET
  def _getState(self) -> State:
    """
    Reads Qt's data member 'QGrpcOperationPrivate::State
    QGrpcOperationPrivate::state'.
    """
    #  reads the data member State QGrpcOperationPrivate::state
    return QGrpcOperationPrivate.State(self.uglySide.call(
        'ritual_get_21QGrpcOperationPrivate5state',
    ))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @data.SET
  def _setData(self, value: QByteArray) -> None:
    """
    Writes Qt's data member 'QByteArray QGrpcOperationPrivate::data'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QByteArray
    if not isinstance(value, QByteArray):
      raise TypeException('data', value, QByteArray)
    #  writes the data member QByteArray QGrpcOperationPrivate::data
    self.uglySide.call(
        'ritual_set_21QGrpcOperationPrivate4data', self._valueOf(value),
    )

  @operationContext.SET
  def _setOperationContext(self, value: QGrpcOperationContext) -> None:
    """
    Writes Qt's data member 'QGrpcOperationContext *
    QGrpcOperationPrivate::operationContext'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from . import QGrpcOperationContext
    if not isinstance(value, (QGrpcOperationContext, NoneType)):
      raise TypeException(
          'operationContext', value, QGrpcOperationContext, NoneType)
    #  writes the data member QGrpcOperationContext *
    #      QGrpcOperationPrivate::operationContext
    self.uglySide.call(
        'ritual_set_21QGrpcOperationPrivate16operationContext',
        self._addressOf(value),
    )

  @state.SET
  def _setState(self, value: State) -> None:
    """
    Writes Qt's data member 'QGrpcOperationPrivate::State
    QGrpcOperationPrivate::state'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, QGrpcOperationPrivate.State):
      raise TypeException('state', value, QGrpcOperationPrivate.State)
    #  writes the data member State QGrpcOperationPrivate::state
    self.uglySide.call(
        'ritual_set_21QGrpcOperationPrivate5state', value.value,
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
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QGrpcOperationPrivate::QGrpcOperationPrivate()', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qgrpcoperationprivate.html#QGrpcOperationPrivate
    """
    #  QGrpcOperationPrivate::QGrpcOperationPrivate()
    self._noteCreation(QGrpcOperationPrivate, lambda: Rituals.callFrom(
        'QtGrpc', 'ritual_ZN21QGrpcOperationPrivateC1Ev',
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

  def q_func(self) -> Optional[QGrpcOperation]:
    """
    Calls Qt's 'QGrpcOperation *QGrpcOperationPrivate::q_func()'.

    Qt's own words: https://doc.qt.io/qt-6/qgrpcoperationprivate.html#q_func

    Returns
    -------

    Optional[QGrpcOperation]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QGrpcOperation *QGrpcOperationPrivate::q_func()
    address = self.uglySide.call('ritual_ZN21QGrpcOperationPrivate6q_funcEv')
    from . import QGrpcOperation
    return QGrpcOperation._cuteAt(address)

  @overload(QProtobufMessage)
  def serializeInitialMessage(
      self,
      message: QProtobufMessage,
  ) -> Optional[QByteArray]:
    """
    Calls Qt's 'std::optional<QByteArray>
    QGrpcOperationPrivate::serializeInitialMessage(const QProtobufMessage
    &message)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgrpcoperationprivate.html#serializeInitialMessage

    Parameters
    ----------

    message : QProtobufMessage
      Passed on as a value: Qt reads the C++ QProtobufMessage, which stays
      Python's own.

    Returns
    -------

    Optional[QByteArray]
      A new cute QByteArray around the copy Qt gave back. Python owns it.
      None where Qt gave back none.
    """
    #  std::optional<QByteArray>
    #      QGrpcOperationPrivate::serializeInitialMessage(const
    #      QProtobufMessage &message)
    address = self.uglySide.call(
        'ritual_ZN21QGrpcOperationPrivate23serializeInitialMessageERK16QPro'
        'tobufMessage',
        self._valueOf(message),
    )
    if address is None:
      return None
    from ..QtCore import QByteArray
    return QByteArray._cuteOwning(address)

  @staticmethod
  def asyncFinishInvalid(*__, **_) -> Never:
    """
    Qt's 'void QGrpcOperationPrivate::asyncFinishInvalid(QGrpcStatus
    &&status)': takes a type Python has no way to hand over yet.
    """
    raise NotImplementedError(
        "'QGrpcOperationPrivate.asyncFinishInvalid' has no cute function "
        "yet. Qt's 'void "
        "QGrpcOperationPrivate::asyncFinishInvalid(QGrpcStatus &&status)': "
        "takes a type Python has no way to hand over yet.")
