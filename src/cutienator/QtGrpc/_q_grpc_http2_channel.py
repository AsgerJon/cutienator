"""
QGrpcHttp2Channel binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtGrpc/qgrpchttp2channel.h, Qt 6.12.0. Changes made here are lost, save
#  '__init__', '__doc__', written by hand on 2026-12-14, and kept by hand;
#  see bin/dev_tooling/by_hand.txt.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload

from ..cute import WAIT
from ..occult import Rituals
from . import QAbstractGrpcChannel

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QUrl
  from ..QtProtobuf import QAbstractProtobufSerializer
  from . import QGrpcChannelOptions
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QGrpcChannelOptions = WAIT['QGrpcChannelOptions']
  QUrl = WAIT['QUrl']


class QGrpcHttp2Channel(QAbstractGrpcChannel):
  """
  The cute side of Qt's QGrpcHttp2Channel: a plain Python object standing in
  front of one C++ QGrpcHttp2Channel.

  It is built on the cute 'QAbstractGrpcChannel', as Qt's QGrpcHttp2Channel
  is built on Qt's QAbstractGrpcChannel, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QGrpcHttp2Channel that has a ritual and that Python
  can call so far, 2 names in all: 'hostUri', 'serializer'. It can be made
  from Python, in 2 ways; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QGrpcHttp2Channel::~QGrpcHttp2Channel()': the destructor: Python
    removes a C++ QGrpcHttp2Channel it made by it, and has no other use for
    it.

  What has no ritual
  ------------------

  10 of the 15 functions Qt declares: 4 not a gap; 4 forbidden; 2 the
  compiler refuses its ritual as it would be written here.

  What to expect
  --------------

  - The C++ QGrpcHttp2Channel is created by 'QGrpcHttp2Channel(...)' at
    once, and is Python's own: it is removed when the cute object goes. By
    hand since 2026-12-14 (the ledger's P48): until then a channel made
    here was nobody's, and every function of Qt taking a channel as a
    shared pointer, as 'QGrpcClientBase.attachChannel', refused it.
  - A function of Qt taking the channel as a shared pointer takes it over:
    the pointer removes it when its last copy goes, the one the cute
    object holds among them, and Python removes it no more.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A QGrpcHttp2Channel Qt hands out is Qt's: Python never removes it.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QGrpcHttp2Channel'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def hostUri(self) -> QUrl:
    """
    Calls Qt's 'QUrl QGrpcHttp2Channel::hostUri() const'.

    Qt's own words: https://doc.qt.io/qt-6/qgrpchttp2channel.html#hostUri

    Returns
    -------

    QUrl
      A new cute QUrl around the copy Qt gave back. Python owns it.
    """
    #  QUrl QGrpcHttp2Channel::hostUri() const
    address = self.uglySide.call('ritual_ZNK17QGrpcHttp2Channel7hostUriEv')
    from ..QtCore import QUrl
    return QUrl._cuteOwning(address)

  def serializer(self) -> Optional[QAbstractProtobufSerializer]:
    """
    Calls Qt's 'std::shared_ptr<QAbstractProtobufSerializer>
    QGrpcHttp2Channel::serializer() const'.

    Qt's own words: https://doc.qt.io/qt-6/qgrpchttp2channel.html#serializer

    Returns
    -------

    Optional[QAbstractProtobufSerializer]
      The cute object the std::shared_ptr<QAbstractProtobufSerializer> Qt
      gave back points at, which holds a copy of it, so the object lives as
      long as Python holds it; None when it points at none.
    """
    #  std::shared_ptr<QAbstractProtobufSerializer>
    #      QGrpcHttp2Channel::serializer() const
    address = self.uglySide.call(
        'ritual_ZNK17QGrpcHttp2Channel10serializerEv',
    )
    from ..QtProtobuf import QAbstractProtobufSerializer
    return QAbstractProtobufSerializer._cuteShared(
        address,
        'QtGrpc',
        'QGrpcHttp2Channel__ssp_QAbstractProtobufSerializer')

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

  @overload(QUrl)
  def __init__(self, hostUri: QUrl) -> None:
    """
    Calls Qt's 'QGrpcHttp2Channel::QGrpcHttp2Channel(const QUrl &hostUri)'
    at once, and makes the channel Python's own: Python removes it when
    the cute object goes, unless a shared pointer took it over. Written by
    hand on 2026-12-14 (the ledger's P48): the class names no
    '__delete_ritual__', since a channel Qt hands out is Qt's, so one made
    here was nobody's, and what takes a shared pointer refused it.

    Qt's own words:
    https://doc.qt.io/qt-6/qgrpchttp2channel.html#QGrpcHttp2Channel

    Parameters
    ----------

    hostUri : QUrl
      Passed on as a value: Qt reads the C++ QUrl, which stays Python's own.
    """
    #  QGrpcHttp2Channel::QGrpcHttp2Channel(const QUrl &hostUri)
    self._noteCreation(QGrpcHttp2Channel, lambda: Rituals.callFrom(
        'QtGrpc', 'ritual_ZN17QGrpcHttp2ChannelC1ERK4QUrl',
        self._valueOf(hostUri),
    ))
    #  QGrpcHttp2Channel::~QGrpcHttp2Channel()
    self.uglySide.setDeleteRitual('ritual_ZN17QGrpcHttp2ChannelD1Ev')

  @overload(QUrl, QGrpcChannelOptions)
  def __init__(self, hostUri: QUrl, options: QGrpcChannelOptions) -> None:
    """
    Calls Qt's 'QGrpcHttp2Channel::QGrpcHttp2Channel(const QUrl &hostUri,
    const QGrpcChannelOptions &options)' at once, and makes the channel
    Python's own, as the constructor taking a QUrl alone does. Written by
    hand on 2026-12-14 (the ledger's P48).

    Qt's own words:
    https://doc.qt.io/qt-6/qgrpchttp2channel.html#QGrpcHttp2Channel

    Parameters
    ----------

    hostUri : QUrl
      Passed on as a value: Qt reads the C++ QUrl, which stays Python's own.

    options : QGrpcChannelOptions
      Passed on as a value: Qt reads the C++ QGrpcChannelOptions, which stays
      Python's own.
    """
    #  QGrpcHttp2Channel::QGrpcHttp2Channel(const QUrl &hostUri, const
    #      QGrpcChannelOptions &options)
    self._noteCreation(QGrpcHttp2Channel, lambda: Rituals.callFrom(
        'QtGrpc',
        'ritual_ZN17QGrpcHttp2ChannelC1ERK4QUrlRK19QGrpcChannelOptions',
        self._valueOf(hostUri), self._valueOf(options),
    ))
    #  QGrpcHttp2Channel::~QGrpcHttp2Channel()
    self.uglySide.setDeleteRitual('ritual_ZN17QGrpcHttp2ChannelD1Ev')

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
