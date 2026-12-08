"""
QAbstractSocketEngineReceiver binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtNetwork/6.12.0/QtNetwork/private/qabstractsocketenginereceiver_p.h, Qt
#  6.12.0. Changes made here are lost.
#
#  Qt means QAbstractSocketEngineReceiver to be private: it declares the
#  class in a header it calls private. cutienator does not care. Qt hands
#  objects of the class out all the same, and a class we are handed is a
#  class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import abstract, overload

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from . import QAuthenticator, QNetworkProxy
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QAuthenticator = WAIT['QAuthenticator']
  QNetworkProxy = WAIT['QNetworkProxy']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QAbstractSocketEngineReceiver(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QAbstractSocketEngineReceiver: a plain Python object
  standing in front of one C++ QAbstractSocketEngineReceiver.

  What exists
  -----------

  Every function of Qt's QAbstractSocketEngineReceiver that has a ritual and
  that Python can call so far, 6 names in all: 'readNotification',
  'writeNotification', 'closeNotification', 'exceptionNotification',
  'connectionNotification', 'proxyAuthenticationRequired'. It can be made
  from Python, in 1 way; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QAbstractSocketEngineReceiver::~QAbstractSocketEngineReceiver()':
    the destructor: Python never removes a C++ QAbstractSocketEngineReceiver.

  What to expect
  --------------

  - The C++ QAbstractSocketEngineReceiver is created at the first use, not by
    'QAbstractSocketEngineReceiver(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QAbstractSocketEngineReceiver.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QAbstractSocketEngineReceiver'

  #  A C++ QAbstractSocketEngineReceiver Python makes is of a Cute++ class,
  #  in which Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QAbstractSocketEngineReceiver'

  #  The functions Qt calls itself that QAbstractSocketEngineReceiver is the
  #  first to declare. A class of a program built on it can write one anew,
  #  and Qt then calls that. For each name: the key C++ knows the function
  #  by, what it gives, and what it takes.
  __virtual_functions__ = {
      'readNotification': (
          ('_ZN29QAbstractSocketEngineReceiver16readNotificationEv',
           ('nothing', 'nothing', ''),
           ()),
      ),
      'writeNotification': (
          ('_ZN29QAbstractSocketEngineReceiver17writeNotificationEv',
           ('nothing', 'nothing', ''),
           ()),
      ),
      'closeNotification': (
          ('_ZN29QAbstractSocketEngineReceiver17closeNotificationEv',
           ('nothing', 'nothing', ''),
           ()),
      ),
      'exceptionNotification': (
          ('_ZN29QAbstractSocketEngineReceiver21exceptionNotificationEv',
           ('nothing', 'nothing', ''),
           ()),
      ),
      'connectionNotification': (
          ('_ZN29QAbstractSocketEngineReceiver22connectionNotificationEv',
           ('nothing', 'nothing', ''),
           ()),
      ),
      'proxyAuthenticationRequired': (
          ('_ZN29QAbstractSocketEngineReceiver27proxyAuthenticationRequired'
           'ERK13QNetworkProxyP14QAuthenticator',
           ('nothing', 'nothing', ''),
           (
               ('address', 'value', 'QtNetwork:QNetworkProxy'),
               ('address', 'address', 'QtNetwork:QAuthenticator'),
           )),
      ),
  }

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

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

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QAbstractSocketEngineReceiver::QAbstractSocketEngineReceiver()', which
    is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractsocketenginereceiver.html
    """
    #  QAbstractSocketEngineReceiver::QAbstractSocketEngineReceiver()
    self._noteCreation(
        QAbstractSocketEngineReceiver, lambda: Rituals.callFrom(
            'QtNetwork', 'ritual_ZN29QAbstractSocketEngineReceiverC1Ev',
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

  @abstract
  def readNotification(self) -> None:
    """
    Qt's 'void QAbstractSocketEngineReceiver::readNotification()', an
    abstract method: a class built on QAbstractSocketEngineReceiver writes
    it, and Qt calls what it wrote. worktoy's '@abstract' makes no object of
    a class that leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractsocketenginereceiver.html
    """

  @abstract
  def writeNotification(self) -> None:
    """
    Qt's 'void QAbstractSocketEngineReceiver::writeNotification()', an
    abstract method: a class built on QAbstractSocketEngineReceiver writes
    it, and Qt calls what it wrote. worktoy's '@abstract' makes no object of
    a class that leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractsocketenginereceiver.html
    """

  @abstract
  def closeNotification(self) -> None:
    """
    Qt's 'void QAbstractSocketEngineReceiver::closeNotification()', an
    abstract method: a class built on QAbstractSocketEngineReceiver writes
    it, and Qt calls what it wrote. worktoy's '@abstract' makes no object of
    a class that leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractsocketenginereceiver.html
    """

  @abstract
  def exceptionNotification(self) -> None:
    """
    Qt's 'void QAbstractSocketEngineReceiver::exceptionNotification()', an
    abstract method: a class built on QAbstractSocketEngineReceiver writes
    it, and Qt calls what it wrote. worktoy's '@abstract' makes no object of
    a class that leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractsocketenginereceiver.html
    """

  @abstract
  def connectionNotification(self) -> None:
    """
    Qt's 'void QAbstractSocketEngineReceiver::connectionNotification()', an
    abstract method: a class built on QAbstractSocketEngineReceiver writes
    it, and Qt calls what it wrote. worktoy's '@abstract' makes no object of
    a class that leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractsocketenginereceiver.html
    """

  @overload(QNetworkProxy, QAuthenticator)
  @overload(QNetworkProxy, NoneType)
  @abstract
  def proxyAuthenticationRequired(
      self,
      proxy: QNetworkProxy,
      authenticator: Optional[QAuthenticator],
  ) -> None:
    """
    Qt's 'void
    QAbstractSocketEngineReceiver::proxyAuthenticationRequired(const
    QNetworkProxy &proxy, QAuthenticator *authenticator)', an abstract
    method: a class built on QAbstractSocketEngineReceiver writes it, and Qt
    calls what it wrote. worktoy's '@abstract' makes no object of a class
    that leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractsocketenginereceiver.html

    Parameters
    ----------

    proxy : QNetworkProxy
      Passed on as a value: Qt reads the C++ QNetworkProxy, which stays
      Python's own.

    authenticator : Optional[QAuthenticator]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
