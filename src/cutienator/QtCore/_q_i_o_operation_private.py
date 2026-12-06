"""
QIOOperationPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCore/6.12.0/QtCore/private/qiooperation_p_p.h, Qt 6.12.0. Changes made
#  here are lost.
#
#  Qt means QIOOperationPrivate to be private: it declares the class in a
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
from . import QIOOperation, QObjectPrivate, QtPrivate

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QIOOperationPrivate(QObjectPrivate):
  """
  The cute side of Qt's QIOOperationPrivate: a plain Python object standing
  in front of one C++ QIOOperationPrivate.

  It is built on the cute 'QObjectPrivate', as Qt's QIOOperationPrivate is
  built on Qt's QObjectPrivate, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QIOOperationPrivate that has a ritual and that
  Python can call so far, 5 names in all: 'q_func', 'get',
  'appendBytesProcessed', 'operationComplete', 'setError'. It can be made
  from Python, in 1 way; see '__init__'. The data members of Qt's
  QIOOperationPrivate that Python can read are attributes, 6 in all: 'file',
  'offset', 'processed', 'error', 'type', 'state'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'const QIOOperation *QIOOperationPrivate::q_func() const': takes in
    Python what 'QIOOperation *QIOOperationPrivate::q_func()' takes.
  - Qt's 'QIOOperationPrivate::~QIOOperationPrivate()': the destructor:
    Python never removes a C++ QIOOperationPrivate.
  - Qt's 'writes the data member QPointer<QRandomAccessAsyncFile>
    QIOOperationPrivate::file': a data member of a type Python has no way to
    hand over yet.

  What to expect
  --------------

  - The C++ QIOOperationPrivate is created at the first use, not by
    'QIOOperationPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QIOOperationPrivate.
  """

  #  The enums Qt writes inside QIOOperationPrivate, each a class in here as
  #  in C++, and the names Qt has for the combinations of its flags enums.

  class State(CuteNum, scoped=True):
    """
    The enum 'QIOOperationPrivate::State' of Qt, with the 2 names Qt gives in
    it. C++ keeps these names inside the enum, so the class that holds the
    enum does not have them.
    """

    Running = Kee[int](0)
    Finished = Kee[int](1)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(QIOOperation)
  @overload(NoneType)
  def get(op: Optional[QIOOperation]) -> Optional[QIOOperationPrivate]:
    """
    Calls Qt's 'QIOOperationPrivate *QIOOperationPrivate::get(QIOOperation
    *op)'.

    Qt's own words: https://doc.qt.io/qt-6/qiooperationprivate.html#get

    Parameters
    ----------

    op : Optional[QIOOperation]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    Optional[QIOOperationPrivate]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QIOOperationPrivate *QIOOperationPrivate::get(QIOOperation *op)
    address = Rituals.callFrom(
        'QtCore', 'ritual_ZN19QIOOperationPrivate3getEP12QIOOperation',
        CuteMixin._addressOf(op),
    )
    return QIOOperationPrivate._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QIOOperationPrivate'

  #  A C++ QIOOperationPrivate Python makes is of a Cute++ class, in which
  #  Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QIOOperationPrivate'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QIOOperationPrivate, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  file = Field()
  offset = Field()
  processed = Field()
  error = Field()
  type = Field()
  state = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @file.GET
  def _getFile(self) -> Optional[QRandomAccessAsyncFile]:
    """
    Reads Qt's data member 'QPointer<QRandomAccessAsyncFile>
    QIOOperationPrivate::file'.
    """
    #  reads the data member QPointer<QRandomAccessAsyncFile>
    #      QIOOperationPrivate::file
    address = self.uglySide.call('ritual_get_19QIOOperationPrivate4file')
    from . import QRandomAccessAsyncFile
    return QRandomAccessAsyncFile._cuteAt(address)

  @offset.GET
  def _getOffset(self) -> int:
    """
    Reads Qt's data member 'qint64 QIOOperationPrivate::offset'.
    """
    #  reads the data member qint64 QIOOperationPrivate::offset
    return self.uglySide.call('ritual_get_19QIOOperationPrivate6offset')

  @processed.GET
  def _getProcessed(self) -> int:
    """
    Reads Qt's data member 'qint64 QIOOperationPrivate::processed'.
    """
    #  reads the data member qint64 QIOOperationPrivate::processed
    return self.uglySide.call('ritual_get_19QIOOperationPrivate9processed')

  @error.GET
  def _getError(self) -> QIOOperation.Error:
    """
    Reads Qt's data member 'QIOOperation::Error QIOOperationPrivate::error'.
    """
    #  reads the data member QIOOperation::Error QIOOperationPrivate::error
    return QIOOperation.Error(self.uglySide.call(
        'ritual_get_19QIOOperationPrivate5error',
    ))

  @type.GET
  def _getType(self) -> QIOOperation.Type:
    """
    Reads Qt's data member 'QIOOperation::Type QIOOperationPrivate::type'.
    """
    #  reads the data member QIOOperation::Type QIOOperationPrivate::type
    return QIOOperation.Type(self.uglySide.call(
        'ritual_get_19QIOOperationPrivate4type',
    ))

  @state.GET
  def _getState(self) -> State:
    """
    Reads Qt's data member 'QIOOperationPrivate::State
    QIOOperationPrivate::state'.
    """
    #  reads the data member State QIOOperationPrivate::state
    return QIOOperationPrivate.State(self.uglySide.call(
        'ritual_get_19QIOOperationPrivate5state',
    ))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @offset.SET
  def _setOffset(self, value: int) -> None:
    """
    Writes Qt's data member 'qint64 QIOOperationPrivate::offset'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('offset', value, int)
    #  writes the data member qint64 QIOOperationPrivate::offset
    self.uglySide.call('ritual_set_19QIOOperationPrivate6offset', value)

  @processed.SET
  def _setProcessed(self, value: int) -> None:
    """
    Writes Qt's data member 'qint64 QIOOperationPrivate::processed'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('processed', value, int)
    #  writes the data member qint64 QIOOperationPrivate::processed
    self.uglySide.call('ritual_set_19QIOOperationPrivate9processed', value)

  @error.SET
  def _setError(self, value: QIOOperation.Error) -> None:
    """
    Writes Qt's data member 'QIOOperation::Error QIOOperationPrivate::error'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, QIOOperation.Error):
      raise TypeException('error', value, QIOOperation.Error)
    #  writes the data member QIOOperation::Error QIOOperationPrivate::error
    self.uglySide.call('ritual_set_19QIOOperationPrivate5error', value.value)

  @type.SET
  def _setType(self, value: QIOOperation.Type) -> None:
    """
    Writes Qt's data member 'QIOOperation::Type QIOOperationPrivate::type'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, QIOOperation.Type):
      raise TypeException('type', value, QIOOperation.Type)
    #  writes the data member QIOOperation::Type QIOOperationPrivate::type
    self.uglySide.call('ritual_set_19QIOOperationPrivate4type', value.value)

  @state.SET
  def _setState(self, value: State) -> None:
    """
    Writes Qt's data member 'QIOOperationPrivate::State
    QIOOperationPrivate::state'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, QIOOperationPrivate.State):
      raise TypeException('state', value, QIOOperationPrivate.State)
    #  writes the data member State QIOOperationPrivate::state
    self.uglySide.call('ritual_set_19QIOOperationPrivate5state', value.value)

  @overload(QIOOperation.Error)
  def setError(self, err: QIOOperation.Error) -> None:
    """
    Calls Qt's 'void QIOOperationPrivate::setError(QIOOperation::Error err)'.

    Qt's own words: https://doc.qt.io/qt-6/qiooperationprivate.html#setError

    Parameters
    ----------

    err : QIOOperation.Error
      Passed on as its number.
    """
    #  void QIOOperationPrivate::setError(QIOOperation::Error err)
    self.uglySide.call(
        'ritual_ZN19QIOOperationPrivate8setErrorEN12QIOOperation5ErrorE',
        err.value,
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

  @overload(WAIT['QtPrivate.QIOOperationDataStorage'])
  @overload(NoneType)
  def __init__(
      self,
      storage: Optional[QtPrivate.QIOOperationDataStorage],
  ) -> None:
    """
    Notes what was given, for Qt's
    'QIOOperationPrivate::QIOOperationPrivate(QtPrivate::
    QIOOperationDataStorage *storage)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qiooperationprivate.html#QIOOperationPrivate

    Parameters
    ----------

    storage : Optional[QtPrivate.QIOOperationDataStorage]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  QIOOperationPrivate::QIOOperationPrivate(QtPrivate::
    #      QIOOperationDataStorage *storage)
    self._noteCreation(QIOOperationPrivate, lambda: Rituals.callFrom(
        'QtCore',
        'ritual_ZN19QIOOperationPrivateC1EPN9QtPrivate23QIOOperationDataSto'
        'rageE',
        self._addressOf(storage),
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

  def q_func(self) -> Optional[QIOOperation]:
    """
    Calls Qt's 'QIOOperation *QIOOperationPrivate::q_func()'.

    Qt's own words: https://doc.qt.io/qt-6/qiooperationprivate.html#q_func

    Returns
    -------

    Optional[QIOOperation]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QIOOperation *QIOOperationPrivate::q_func()
    address = self.uglySide.call('ritual_ZN19QIOOperationPrivate6q_funcEv')
    return QIOOperation._cuteAt(address)

  @overload(int)
  def appendBytesProcessed(self, num: int) -> None:
    """
    Calls Qt's 'void QIOOperationPrivate::appendBytesProcessed(qint64 num)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qiooperationprivate.html#appendBytesProcessed

    Parameters
    ----------

    num : int
      Passed on as it is.
    """
    #  void QIOOperationPrivate::appendBytesProcessed(qint64 num)
    self.uglySide.call(
        'ritual_ZN19QIOOperationPrivate20appendBytesProcessedEx', num,
    )

  @overload(QIOOperation.Error)
  def operationComplete(self, err: QIOOperation.Error) -> None:
    """
    Calls Qt's 'void
    QIOOperationPrivate::operationComplete(QIOOperation::Error err)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qiooperationprivate.html#operationComplete

    Parameters
    ----------

    err : QIOOperation.Error
      Passed on as its number.
    """
    #  void QIOOperationPrivate::operationComplete(QIOOperation::Error err)
    self.uglySide.call(
        'ritual_ZN19QIOOperationPrivate17operationCompleteEN12QIOOperation5'
        'ErrorE',
        err.value,
    )
