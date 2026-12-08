"""
QSctpSocketPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtNetwork/6.12.0/QtNetwork/private/qsctpsocket_p.h, Qt 6.12.0. Changes
#  made here are lost.
#
#  Qt means QSctpSocketPrivate to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..occult import Rituals
from . import QTcpSocketPrivate

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from . import QSctpSocket


class QSctpSocketPrivate(QTcpSocketPrivate):
  """
  The cute side of Qt's QSctpSocketPrivate: a plain Python object standing in
  front of one C++ QSctpSocketPrivate.

  It is built on the cute 'QTcpSocketPrivate', as Qt's QSctpSocketPrivate is
  built on Qt's QTcpSocketPrivate, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QSctpSocketPrivate that has a ritual and that Python
  can call so far, 4 names in all: 'q_func', 'canReadNotification',
  'writeToSocket', 'configureCreatedSocket'. It can be made from Python, in 1
  way; see '__init__'. The data members of Qt's QSctpSocketPrivate that
  Python can read are attributes, 2 in all: 'incomingDatagram',
  'maximumChannelCount'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'const QSctpSocket *QSctpSocketPrivate::q_func() const': takes in
    Python what 'QSctpSocket *QSctpSocketPrivate::q_func()' takes.
  - Qt's 'QSctpSocketPrivate::~QSctpSocketPrivate()': the destructor: Python
    never removes a C++ QSctpSocketPrivate.

  What to expect
  --------------

  - The C++ QSctpSocketPrivate is created at the first use, not by
    'QSctpSocketPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QSctpSocketPrivate.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QSctpSocketPrivate'

  #  A C++ QSctpSocketPrivate Python makes is of a Cute++ class, in which
  #  Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QSctpSocketPrivate'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QSctpSocketPrivate, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  incomingDatagram = Field()
  maximumChannelCount = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @incomingDatagram.GET
  def _getIncomingDatagram(self) -> QByteArray:
    """
    Reads Qt's data member 'QByteArray QSctpSocketPrivate::incomingDatagram'
    in place: what it gives stands for the member itself, and a change made
    through it changes this QSctpSocketPrivate. It keeps this object alive
    while it is held.
    """
    #  reads the data member QByteArray QSctpSocketPrivate::incomingDatagram
    address = self.uglySide.call(
        'ritual_get_18QSctpSocketPrivate16incomingDatagram',
    )
    from ..QtCore import QByteArray
    return QByteArray._cuteInside(address, self)

  @maximumChannelCount.GET
  def _getMaximumChannelCount(self) -> int:
    """
    Reads Qt's data member 'int QSctpSocketPrivate::maximumChannelCount'.
    """
    #  reads the data member int QSctpSocketPrivate::maximumChannelCount
    return self.uglySide.call(
        'ritual_get_18QSctpSocketPrivate19maximumChannelCount',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @incomingDatagram.SET
  def _setIncomingDatagram(self, value: QByteArray) -> None:
    """
    Writes Qt's data member 'QByteArray
    QSctpSocketPrivate::incomingDatagram'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    from ..QtCore import QByteArray
    if not isinstance(value, QByteArray):
      raise TypeException('incomingDatagram', value, QByteArray)
    #  writes the data member QByteArray QSctpSocketPrivate::incomingDatagram
    self.uglySide.call(
        'ritual_set_18QSctpSocketPrivate16incomingDatagram',
        self._valueOf(value),
    )

  @maximumChannelCount.SET
  def _setMaximumChannelCount(self, value: int) -> None:
    """
    Writes Qt's data member 'int QSctpSocketPrivate::maximumChannelCount'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('maximumChannelCount', value, int)
    #  writes the data member int QSctpSocketPrivate::maximumChannelCount
    self.uglySide.call(
        'ritual_set_18QSctpSocketPrivate19maximumChannelCount', value,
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
    'QSctpSocketPrivate::QSctpSocketPrivate()', which is called at the first
    use.

    Qt's own words:
    https://doc.qt.io/qt-6/qsctpsocketprivate.html#QSctpSocketPrivate
    """
    #  QSctpSocketPrivate::QSctpSocketPrivate()
    self._noteCreation(QSctpSocketPrivate, lambda: Rituals.callFrom(
        'QtNetwork', 'ritual_ZN18QSctpSocketPrivateC1Ev',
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

  def q_func(self) -> Optional[QSctpSocket]:
    """
    Calls Qt's 'QSctpSocket *QSctpSocketPrivate::q_func()'.

    Qt's own words: https://doc.qt.io/qt-6/qsctpsocketprivate.html#q_func

    Returns
    -------

    Optional[QSctpSocket]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QSctpSocket *QSctpSocketPrivate::q_func()
    address = self.uglySide.call('ritual_ZN18QSctpSocketPrivate6q_funcEv')
    from . import QSctpSocket
    return QSctpSocket._cuteAt(address)

  def canReadNotification(self) -> bool:
    """
    Calls Qt's 'bool QSctpSocketPrivate::canReadNotification()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsctpsocketprivate.html#canReadNotification
    """
    #  bool QSctpSocketPrivate::canReadNotification()
    ritual = 'ritual_ZN18QSctpSocketPrivate19canReadNotificationEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN18QSctpSocketPrivate19canReadNotificationEv'
    return self.uglySide.call(ritual)

  def writeToSocket(self) -> bool:
    """
    Calls Qt's 'bool QSctpSocketPrivate::writeToSocket()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsctpsocketprivate.html#writeToSocket
    """
    #  bool QSctpSocketPrivate::writeToSocket()
    ritual = 'ritual_ZN18QSctpSocketPrivate13writeToSocketEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN18QSctpSocketPrivate13writeToSocketEv'
    return self.uglySide.call(ritual)

  def configureCreatedSocket(self) -> None:
    """
    Calls Qt's 'void QSctpSocketPrivate::configureCreatedSocket()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsctpsocketprivate.html#configureCreatedSocket
    """
    #  void QSctpSocketPrivate::configureCreatedSocket()
    ritual = 'ritual_ZN18QSctpSocketPrivate22configureCreatedSocketEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN18QSctpSocketPrivate22configureCreatedSocketEv'
    self.uglySide.call(ritual)
