"""
QCoapConnectionPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCoap/6.12.0/QtCoap/private/qcoapconnection_p.h, Qt 6.12.0. Changes made
#  here are lost.
#
#  Qt means QCoapConnectionPrivate to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import WAIT
from ..occult import Rituals
from ..QtCore import QObjectPrivate
from . import QtCoap, QCoapConnection

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QByteArray
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QByteArray = WAIT['QByteArray']


class QCoapConnectionPrivate(QObjectPrivate):
  """
  The cute side of Qt's QCoapConnectionPrivate: a plain Python object
  standing in front of one C++ QCoapConnectionPrivate.

  It is built on the cute 'QObjectPrivate', as Qt's QCoapConnectionPrivate is
  built on Qt's QObjectPrivate, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QCoapConnectionPrivate that has a ritual and that
  Python can call so far, 2 names in all: 'sendRequest', 'q_func'. It can be
  made from Python, in 1 way; see '__init__'. The data members of Qt's
  QCoapConnectionPrivate that Python can read are attributes, 4 in all:
  'securityConfiguration', 'securityMode', 'state', 'udpNetworkInterface';
  see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QCoapConnectionPrivate::~QCoapConnectionPrivate()': the destructor:
    Python never removes a C++ QCoapConnectionPrivate.
  - Qt's 'const QCoapConnection *QCoapConnectionPrivate::q_func() const':
    takes in Python what 'QCoapConnection *QCoapConnectionPrivate::q_func()'
    takes.

  What to expect
  --------------

  - The C++ QCoapConnectionPrivate is created at the first use, not by
    'QCoapConnectionPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QCoapConnectionPrivate.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QCoapConnectionPrivate'

  #  What C++ makes a QCoapConnectionPrivate of, unasked, where a
  #  QCoapConnectionPrivate is taken: the one argument of each constructor Qt
  #  does not declare 'explicit'. A call given one of these where a
  #  QCoapConnectionPrivate is taken makes one of it; see 'CuteSpace'.
  __implicit_from__ = ('QtCoap.SecurityMode',)

  #  A C++ QCoapConnectionPrivate Python makes is of a Cute++ class, in which
  #  Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QCoapConnectionPrivate'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QCoapConnectionPrivate, each read and written
  #  by rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  securityConfiguration = Field()
  securityMode = Field()
  state = Field()
  udpNetworkInterface = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @securityConfiguration.GET
  def _getSecurityConfiguration(self) -> QCoapSecurityConfiguration:
    """
    Reads Qt's data member 'QCoapSecurityConfiguration
    QCoapConnectionPrivate::securityConfiguration' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QCoapConnectionPrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QCoapSecurityConfiguration
    #      QCoapConnectionPrivate::securityConfiguration
    address = self.uglySide.call(
        'ritual_get_22QCoapConnectionPrivate21securityConfiguration',
    )
    from . import QCoapSecurityConfiguration
    return QCoapSecurityConfiguration._cuteInside(address, self)

  @securityMode.GET
  def _getSecurityMode(self) -> QtCoap.SecurityMode:
    """
    Reads Qt's data member 'QtCoap::SecurityMode
    QCoapConnectionPrivate::securityMode'.
    """
    #  reads the data member QtCoap::SecurityMode
    #      QCoapConnectionPrivate::securityMode
    return QtCoap.SecurityMode(self.uglySide.call(
        'ritual_get_22QCoapConnectionPrivate12securityMode',
    ))

  @state.GET
  def _getState(self) -> QCoapConnection.ConnectionState:
    """
    Reads Qt's data member 'QCoapConnection::ConnectionState
    QCoapConnectionPrivate::state'.
    """
    #  reads the data member QCoapConnection::ConnectionState
    #      QCoapConnectionPrivate::state
    return QCoapConnection.ConnectionState(self.uglySide.call(
        'ritual_get_22QCoapConnectionPrivate5state',
    ))

  @udpNetworkInterface.GET
  def _getUdpNetworkInterface(self) -> QNetworkInterface:
    """
    Reads Qt's data member 'QNetworkInterface
    QCoapConnectionPrivate::udpNetworkInterface' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QCoapConnectionPrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QNetworkInterface
    #      QCoapConnectionPrivate::udpNetworkInterface
    address = self.uglySide.call(
        'ritual_get_22QCoapConnectionPrivate19udpNetworkInterface',
    )
    from ..QtNetwork import QNetworkInterface
    return QNetworkInterface._cuteInside(address, self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @securityConfiguration.SET
  def _setSecurityConfiguration(
      self,
      value: QCoapSecurityConfiguration,
  ) -> None:
    """
    Writes Qt's data member 'QCoapSecurityConfiguration
    QCoapConnectionPrivate::securityConfiguration'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from . import QCoapSecurityConfiguration
    if not isinstance(value, QCoapSecurityConfiguration):
      raise TypeException(
          'securityConfiguration', value, QCoapSecurityConfiguration)
    #  writes the data member QCoapSecurityConfiguration
    #      QCoapConnectionPrivate::securityConfiguration
    self.uglySide.call(
        'ritual_set_22QCoapConnectionPrivate21securityConfiguration',
        self._valueOf(value),
    )

  @securityMode.SET
  def _setSecurityMode(self, value: QtCoap.SecurityMode) -> None:
    """
    Writes Qt's data member 'QtCoap::SecurityMode
    QCoapConnectionPrivate::securityMode'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    if not isinstance(value, QtCoap.SecurityMode):
      raise TypeException('securityMode', value, QtCoap.SecurityMode)
    #  writes the data member QtCoap::SecurityMode
    #      QCoapConnectionPrivate::securityMode
    self.uglySide.call(
        'ritual_set_22QCoapConnectionPrivate12securityMode', value.value,
    )

  @state.SET
  def _setState(self, value: QCoapConnection.ConnectionState) -> None:
    """
    Writes Qt's data member 'QCoapConnection::ConnectionState
    QCoapConnectionPrivate::state'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, QCoapConnection.ConnectionState):
      raise TypeException('state', value, QCoapConnection.ConnectionState)
    #  writes the data member QCoapConnection::ConnectionState
    #      QCoapConnectionPrivate::state
    self.uglySide.call(
        'ritual_set_22QCoapConnectionPrivate5state', value.value,
    )

  @udpNetworkInterface.SET
  def _setUdpNetworkInterface(self, value: QNetworkInterface) -> None:
    """
    Writes Qt's data member 'QNetworkInterface
    QCoapConnectionPrivate::udpNetworkInterface'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from ..QtNetwork import QNetworkInterface
    if not isinstance(value, QNetworkInterface):
      raise TypeException('udpNetworkInterface', value, QNetworkInterface)
    #  writes the data member QNetworkInterface
    #      QCoapConnectionPrivate::udpNetworkInterface
    self.uglySide.call(
        'ritual_set_22QCoapConnectionPrivate19udpNetworkInterface',
        self._valueOf(value),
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
  @overload(QtCoap.SecurityMode)
  def __init__(
      self,
      security: QtCoap.SecurityMode = QtCoap.SecurityMode.NoSecurity,
  ) -> None:
    """
    Notes what was given, for Qt's
    'QCoapConnectionPrivate::QCoapConnectionPrivate(QtCoap::SecurityMode
    security)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qcoapconnectionprivate.html#QCoapConnectionPrivate

    Parameters
    ----------

    security : QtCoap.SecurityMode
      Passed on as its number. May be left out, as in Qt: it is then
      QtCoap.SecurityMode.NoSecurity.
    """
    #  QCoapConnectionPrivate::QCoapConnectionPrivate(QtCoap::SecurityMode
    #      security)
    self._noteCreation(QCoapConnectionPrivate, lambda: Rituals.callFrom(
        'QtCoap',
        'ritual_ZN22QCoapConnectionPrivateC1EN6QtCoap12SecurityModeE',
        security.value,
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

  @overload(QByteArray, str, int)
  def sendRequest(self, request: QByteArray, host: str, port: int) -> None:
    """
    Calls Qt's 'void QCoapConnectionPrivate::sendRequest(const QByteArray
    &request, const QString &host, quint16 port)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcoapconnectionprivate.html#sendRequest

    Parameters
    ----------

    request : QByteArray
      Passed on as a value: Qt reads the C++ QByteArray, which stays Python's
      own.

    host : str
      Passed on as it is: a QString is made of it for the call.

    port : int
      Passed on as it is.
    """
    #  void QCoapConnectionPrivate::sendRequest(const QByteArray &request,
    #      const QString &host, quint16 port)
    self.uglySide.call(
        'ritual_ZN22QCoapConnectionPrivate11sendRequestERK10QByteArrayRK7QS'
        'tringt',
        self._valueOf(request), host, port,
    )

  def q_func(self) -> Optional[QCoapConnection]:
    """
    Calls Qt's 'QCoapConnection *QCoapConnectionPrivate::q_func()'.

    Qt's own words: https://doc.qt.io/qt-6/qcoapconnectionprivate.html#q_func

    Returns
    -------

    Optional[QCoapConnection]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QCoapConnection *QCoapConnectionPrivate::q_func()
    address = self.uglySide.call(
        'ritual_ZN22QCoapConnectionPrivate6q_funcEv',
    )
    return QCoapConnection._cuteAt(address)
