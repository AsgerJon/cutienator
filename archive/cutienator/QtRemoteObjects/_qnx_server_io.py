"""
QnxServerIo binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtRemoteObjects/6.12.0/QtRemoteObjects/private/qconnection_qnx_backend_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means QnxServerIo to be private: it declares the class in a header it
#  calls private. cutienator does not care. Qt hands objects of the class out
#  all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field

from ..cute import WAIT
from ..occult import Rituals
from ..QtCore import QObject
from . import QtROServerIoDevice

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QIODevice
  from . import QIOQnxSource
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QIOQnxSource = WAIT['QIOQnxSource']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QnxServerIo(QtROServerIoDevice):
  """
  The cute side of Qt's QnxServerIo: a plain Python object standing in front
  of one C++ QnxServerIo.

  It is built on the cute 'QtROServerIoDevice', as Qt's QnxServerIo is built
  on Qt's QtROServerIoDevice, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QnxServerIo that has a ritual and that Python can
  call so far, 2 names in all: 'connection', 'doClose'. It can be made from
  Python, in 1 way; see '__init__'. The data members of Qt's QnxServerIo that
  Python can read are attributes, 1 in all: 'm_connection'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'writes the data member QSharedPointer<QIOQnxSource>
    QnxServerIo::m_connection': a data member of a type Python has no way to
    hand over yet.

  What to expect
  --------------

  - The C++ QnxServerIo is created at the first use, not by
    'QnxServerIo(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QnxServerIo.
  - Qt tells when it has removed the C++ QnxServerIo. Every call on the cute
    object, and every use of it as an argument, then raises 'RuntimeError',
    and nothing reaches C++.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QnxServerIo'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QnxServerIo, each read and written by rituals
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
  def _getM_connection(self) -> Optional[QIOQnxSource]:
    """
    Reads Qt's data member 'QSharedPointer<QIOQnxSource>
    QnxServerIo::m_connection'.
    """
    #  reads the data member QSharedPointer<QIOQnxSource>
    #      QnxServerIo::m_connection
    address = self.uglySide.call('ritual_get_11QnxServerIo12m_connection')
    from . import QIOQnxSource
    return QIOQnxSource._cuteShared(
        address,
        'QtRemoteObjects',
        'QnxServerIo__qsp_QIOQnxSource')

  def connection(self) -> Optional[QIODevice]:
    """
    Calls Qt's 'QIODevice *QnxServerIo::connection() const'.

    Qt's own words: https://doc.qt.io/qt-6/qnxserverio.html#connection

    Returns
    -------

    Optional[QIODevice]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QIODevice *QnxServerIo::connection() const
    address = self.uglySide.call('ritual_ZNK11QnxServerIo10connectionEv')
    from ..QtCore import QIODevice
    return QIODevice._cuteAt(address)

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

  @overload(QIOQnxSource)
  @overload(NoneType)
  @overload(QIOQnxSource, QObject)
  @overload(QIOQnxSource, NoneType)
  @overload(NoneType, QObject)
  @overload(NoneType, NoneType)
  def __init__(
      self,
      conn: Optional[QIOQnxSource],
      parent: Optional[QObject] = None,
  ) -> None:
    """
    Notes what was given, for Qt's
    'QnxServerIo::QnxServerIo(QSharedPointer<QIOQnxSource> conn, QObject
    *parent)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qnxserverio.html#QnxServerIo

    Parameters
    ----------

    conn : Optional[QIOQnxSource]
      Passed on as a QSharedPointer<QIOQnxSource> Qt shares the object by:
      the one the object holds, or, for an object Python owned alone, a first
      one, which takes the object over. None is passed on as no object.

    parent : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.
    """
    #  QnxServerIo::QnxServerIo(QSharedPointer<QIOQnxSource> conn, QObject
    #      *parent)
    self._noteCreation(QnxServerIo, lambda: Rituals.callFrom(
        'QtRemoteObjects',
        'ritual_ZN11QnxServerIoC1E14QSharedPointerI12QIOQnxSourceEP7QObject',
        self._sharedOf(conn, 'QtRemoteObjects',
        'QnxServerIo__qsp_QIOQnxSource'), self._addressOf(parent, 'QObject'),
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

  def doClose(self) -> None:
    """
    Calls Qt's 'void QnxServerIo::doClose()'.

    Qt's own words: https://doc.qt.io/qt-6/qnxserverio.html#doClose
    """
    #  void QnxServerIo::doClose()
    self.uglySide.call('ritual_ZN11QnxServerIo7doCloseEv')
