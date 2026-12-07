"""
QDBusContext binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtDBus/qdbuscontext.h, Qt 6.12.0. Changes made here are lost, save
#  'calledFromDBus', 'connection', 'message', 'isDelayedReply',
#  'setDelayedReply', 'sendErrorReply', '_servedCall', written by hand on
#  2026-12-04 and kept by hand; see bin/dev_tooling/by_hand.txt.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals
from . import QDBusError

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, Optional

  from . import QDBusConnection, QDBusMessage

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QDBusContext(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QDBusContext: a plain Python object standing in front
  of one C++ QDBusContext.

  C++ hands a QDBusContext around as a copy, so every C++ QDBusContext behind
  a cute one is Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QDBusContext that has a ritual and that Python can
  call so far, 6 names in all: 'calledFromDBus', 'connection', 'message',
  'isDelayedReply', 'setDelayedReply', 'sendErrorReply'. It can be made from
  Python, in 2 ways; see '__init__'. The data members of Qt's QDBusContext
  that Python can read are attributes, 1 in all: 'd_ptr'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QDBusContext::~QDBusContext()': the destructor: Python removes its
    C++ QDBusContext by it, and has no other use for it.

  What to expect
  --------------

  - The C++ QDBusContext is created at the first use, not by
    'QDBusContext(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QDBusContext back gives a copy the ritual made for
    Python, in a new cute QDBusContext.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QDBusContext'

  #  Qt's '~QDBusContext()'. Naming it makes this a value class: Python owns
  #  every C++ QDBusContext behind a cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN12QDBusContextD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QDBusContext, each read and written by rituals
  #  of its own. A member that is a value of a class is read in place: what
  #  reading it gives stands for the member itself, so a change made through
  #  it changes this object, as in C++. One that cannot be changed has no
  #  function writing it, and writing it is refused.
  d_ptr = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @d_ptr.GET
  def _getD_ptr(self) -> Optional[QDBusContextPrivate]:
    """
    Reads Qt's data member 'QDBusContextPrivate * QDBusContext::d_ptr'.
    """
    #  reads the data member QDBusContextPrivate * QDBusContext::d_ptr
    address = self._callAs('QDBusContext', 'ritual_get_12QDBusContext5d_ptr')
    from . import QDBusContextPrivate
    return QDBusContextPrivate._cuteAt(address)

  def calledFromDBus(self) -> bool:
    """
    Calls Qt's 'bool QDBusContext::calledFromDBus() const'.

    Qt's own words: https://doc.qt.io/qt-6/qdbuscontext.html#calledFromDBus
    """
    #  bool QDBusContext::calledFromDBus() const
    #  Written by hand: an object of a class of a program is served by
    #  'DBusExporter', which holds the call; see '_servedCall'.
    from ._d_bus_call import DBusCall
    from ._d_bus_exporter import DBusExporter
    if DBusCall.of(self) is not None:
      return True
    if DBusExporter.isOfProgram(self):
      return False
    return self._callAs(
        'QDBusContext', 'ritual_ZNK12QDBusContext14calledFromDBusEv',
    )

  def connection(self) -> QDBusConnection:
    """
    Calls Qt's 'QDBusConnection QDBusContext::connection() const'.

    Qt's own words: https://doc.qt.io/qt-6/qdbuscontext.html#connection

    Returns
    -------

    QDBusConnection
      A new cute QDBusConnection around the copy Qt gave back. Python owns
      it.
    """
    #  QDBusConnection QDBusContext::connection() const
    call = self._servedCall('connection')
    if call is not None:
      return call.connection()
    address = self._callAs(
        'QDBusContext', 'ritual_ZNK12QDBusContext10connectionEv',
    )
    from . import QDBusConnection
    return QDBusConnection._cuteOwning(address)

  def message(self) -> QDBusMessage:
    """
    Calls Qt's 'const QDBusMessage &QDBusContext::message() const'.

    Qt's own words: https://doc.qt.io/qt-6/qdbuscontext.html#message

    Returns
    -------

    QDBusMessage
      A new cute QDBusMessage around the copy Qt gave back. Python owns it.
    """
    #  const QDBusMessage &QDBusContext::message() const
    call = self._servedCall('message')
    if call is not None:
      return call.message()
    address = self._callAs(
        'QDBusContext', 'ritual_ZNK12QDBusContext7messageEv',
    )
    from . import QDBusMessage
    return QDBusMessage._cuteOwning(address)

  def isDelayedReply(self) -> bool:
    """
    Calls Qt's 'bool QDBusContext::isDelayedReply() const'.

    Qt's own words: https://doc.qt.io/qt-6/qdbuscontext.html#isDelayedReply
    """
    #  bool QDBusContext::isDelayedReply() const
    call = self._servedCall('isDelayedReply')
    if call is not None:
      return call.isDelayedReply()
    return self._callAs(
        'QDBusContext', 'ritual_ZNK12QDBusContext14isDelayedReplyEv',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @d_ptr.SET
  def _setD_ptr(self, value: QDBusContextPrivate) -> None:
    """
    Writes Qt's data member 'QDBusContextPrivate * QDBusContext::d_ptr'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from . import QDBusContextPrivate
    if not isinstance(value, (QDBusContextPrivate, NoneType)):
      raise TypeException('d_ptr', value, QDBusContextPrivate, NoneType)
    #  writes the data member QDBusContextPrivate * QDBusContext::d_ptr
    self._callAs(
        'QDBusContext', 'ritual_set_12QDBusContext5d_ptr',
        self._addressOf(value),
    )

  @overload(bool)
  def setDelayedReply(self, enable: bool) -> None:
    """
    Calls Qt's 'void QDBusContext::setDelayedReply(bool enable) const'.

    Qt's own words: https://doc.qt.io/qt-6/qdbuscontext.html#setDelayedReply

    Parameters
    ----------

    enable : bool
      Passed on as it is.
    """
    #  void QDBusContext::setDelayedReply(bool enable) const
    call = self._servedCall('setDelayedReply')
    if call is not None:
      call.setDelayedReply(enable)
      return
    self._callAs(
        'QDBusContext', 'ritual_ZNK12QDBusContext15setDelayedReplyEb',
        enable,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QDBusContext:
    """
    Gives a new QDBusContext made by Qt's copy constructor: a C++
    QDBusContext of its own, which Python owns, holding what this one holds.
    """
    return QDBusContext(self)

  def __deepcopy__(self, memo: dict) -> QDBusContext:
    """As '__copy__': C++ copies a QDBusContext whole."""
    return QDBusContext(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'QDBusContext::QDBusContext()', which is
    called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qdbuscontext.html#QDBusContext
    """
    #  QDBusContext::QDBusContext()
    self._noteCreation(QDBusContext, lambda: Rituals.callFrom(
        'QtDBus', 'ritual_ZN12QDBusContextC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QDBusContext) -> None:
    """
    Notes what was given, for Qt's 'QDBusContext::QDBusContext(const
    QDBusContext &other)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qdbuscontext.html#QDBusContext

    Parameters
    ----------

    other : QDBusContext
      Passed on as a value: Qt reads the C++ QDBusContext, which stays
      Python's own.
    """
    #  QDBusContext::QDBusContext(const QDBusContext &other)
    self._noteCreation(QDBusContext, lambda: Rituals.callFrom(
        'QtDBus', 'ritual_ZN12QDBusContextC1ERKS_',
        self._valueOf(other, 'QDBusContext'),
    ))

  def _servedCall(self, name: str) -> Any:
    """
    Gives the call of D-Bus this object is serving, held by
    'DBusExporter' while a slot of a class of a program runs; None for
    an object of a class of Qt, which Qt serves and holds the call of.

    Written by hand: Qt's own functions read the call from the C++
    object, and for an object of a class of a program, which Qt does
    not serve, they read memory that holds no call and crash.

    Raises
    ------

    RuntimeError
      No call is being served: 'name' is only for the slot answering a
      call of D-Bus.
    """
    from ._d_bus_call import DBusCall
    from ._d_bus_exporter import DBusExporter
    call = DBusCall.of(self)
    if call is not None:
      return call
    if not DBusExporter.isOfProgram(self) and self._callAs(
        'QDBusContext', 'ritual_ZNK12QDBusContext14calledFromDBusEv'):
      return None
    infoSpec = """'%s' of QDBusContext tells of the call of D-Bus the
    object is answering, and '%s' answers none now: call it in a slot
    called over D-Bus, or check 'calledFromDBus' first."""
    info = infoSpec % (name, type(self).__name__)
    raise RuntimeError(' '.join(info.split()))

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

  @overload(str)
  @overload(str, str)
  def sendErrorReply(self, name: str, msg: str = '') -> None:
    """
    Calls Qt's 'void QDBusContext::sendErrorReply(const QString &name, const
    QString &msg) const'.

    Qt's own words: https://doc.qt.io/qt-6/qdbuscontext.html#sendErrorReply

    Parameters
    ----------

    name : str
      Passed on as it is: a QString is made of it for the call.

    msg : str
      Passed on as it is: a QString is made of it for the call. May be left
      out, as in Qt: it is then ''.
    """
    #  void QDBusContext::sendErrorReply(const QString &name, const QString
    #      &msg) const
    call = self._servedCall('sendErrorReply')
    if call is not None:
      call.sendErrorReply(name, msg)
      return
    self._callAs(
        'QDBusContext',
        'ritual_ZNK12QDBusContext14sendErrorReplyERK7QStringS2_',
        name, msg,
    )

  @overload(QDBusError.ErrorType)
  @overload(QDBusError.ErrorType, str)
  def sendErrorReply(
      self,
      type: QDBusError.ErrorType,
      msg: str = '',
  ) -> None:
    """
    Calls Qt's 'void QDBusContext::sendErrorReply(QDBusError::ErrorType type,
    const QString &msg) const'.

    Qt's own words: https://doc.qt.io/qt-6/qdbuscontext.html#sendErrorReply

    Parameters
    ----------

    type : QDBusError.ErrorType
      Passed on as its number.

    msg : str
      Passed on as it is: a QString is made of it for the call. May be left
      out, as in Qt: it is then ''.
    """
    #  void QDBusContext::sendErrorReply(QDBusError::ErrorType type, const
    #      QString &msg) const
    call = self._servedCall('sendErrorReply')
    if call is not None:
      call.sendErrorReply(QDBusError.errorString(type), msg)
      return
    self._callAs(
        'QDBusContext',
        'ritual_ZNK12QDBusContext14sendErrorReplyEN10QDBusError9ErrorTypeER'
        'K7QString',
        type.value, msg,
    )
