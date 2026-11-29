"""
TcpServerIo binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtRemoteObjects/6.12.0/QtRemoteObjects/private/qconnection_tcpip_backend_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means TcpServerIo to be private: it declares the class in a header it
#  calls private. cutienator does not care. Qt hands objects of the class out
#  all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from . import QtROServerIoDevice

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from ..QtCore import QIODevice

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class TcpServerIo(QtROServerIoDevice):
  """
  The cute side of Qt's TcpServerIo: a plain Python object standing in front
  of one C++ TcpServerIo.

  It is built on the cute 'QtROServerIoDevice', as Qt's TcpServerIo is built
  on Qt's QtROServerIoDevice, and has everything that class has.

  What exists
  -----------

  Every function of Qt's TcpServerIo that has a ritual and that Python can
  call so far, 2 names in all: 'connection', 'doClose'. None can be made from
  Python: one comes out of a function of another class that gives one back.
  The data members of Qt's TcpServerIo that Python can read are attributes, 1
  in all: 'm_connection'; see the section 'NAMESPACE'.

  What has no ritual
  ------------------

  7 of the 9 functions Qt declares: 4 leans on 'TcpServerIo; 2 not a gap; 1
  leans on 'vtable for TcpServerIo', which Qt's source does not mark for use
  from outside Qt and has no code for that could be taken.

  What to expect
  --------------

  - The C++ TcpServerIo is created at the first use, not by
    'TcpServerIo(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ TcpServerIo.
  - Qt tells when it has removed the C++ TcpServerIo. Every call on the cute
    object, and every use of it as an argument, then raises 'RuntimeError',
    and nothing reaches C++.
  - Each name of Qt's TcpServerIo that has no cute function yet, '__init__',
    holds a function that raises 'NotImplementedError', and its docstring
    says why.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'TcpServerIo'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's TcpServerIo, each read and written by rituals
  #  of its own. A member that is a value of a class is read in place: what
  #  reading it gives stands for the member itself, so a change made through
  #  it changes this object, as in C++. One that cannot be changed has no
  #  function writing it, and writing it is refused.
  m_connection = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_connection.GET
  def _getM_connection(self) -> Optional[QTcpSocket]:
    """
    Reads Qt's data member 'QTcpSocket * TcpServerIo::m_connection'.
    """
    #  reads the data member QTcpSocket * TcpServerIo::m_connection
    address = self.uglySide.call('ritual_get_11TcpServerIo12m_connection')
    from ..QtNetwork import QTcpSocket
    return QTcpSocket._cuteAt(address)

  def connection(self) -> Optional[QIODevice]:
    """
    Calls Qt's 'QIODevice *TcpServerIo::connection() const'.

    Qt's own words: https://doc.qt.io/qt-6/tcpserverio.html#connection

    Returns
    -------

    Optional[QIODevice]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QIODevice *TcpServerIo::connection() const
    address = self.uglySide.call('ritual_ZNK11TcpServerIo10connectionEv')
    from ..QtCore import QIODevice
    return QIODevice._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_connection.SET
  def _setM_connection(self, value: QTcpSocket) -> None:
    """
    Writes Qt's data member 'QTcpSocket * TcpServerIo::m_connection'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtNetwork import QTcpSocket
    if not isinstance(value, (QTcpSocket, NoneType)):
      raise TypeException('m_connection', value, QTcpSocket, NoneType)
    #  writes the data member QTcpSocket * TcpServerIo::m_connection
    self.uglySide.call(
        'ritual_set_11TcpServerIo12m_connection', self._addressOf(value),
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

  @staticmethod
  def __init__(*__, **_) -> Never:
    """
    Qt's 'TcpServerIo::TcpServerIo(QTcpSocket *conn, QObject *parent)': leans
    on 'vtable for TcpServerIo', which Qt's source does not mark for use from
    outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'TcpServerIo.__init__' has no cute function yet. Qt's "
        "'TcpServerIo::TcpServerIo(QTcpSocket *conn, QObject *parent)': "
        "leans on 'vtable for TcpServerIo', which Qt's source does not mark "
        "for use from outside Qt and has no code for that could be taken.")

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

  def doClose(self) -> None:
    """
    Calls Qt's 'void TcpServerIo::doClose()'.

    Qt's own words: https://doc.qt.io/qt-6/tcpserverio.html#doClose
    """
    #  void TcpServerIo::doClose()
    self.uglySide.call('ritual_ZN11TcpServerIo7doCloseEv')
