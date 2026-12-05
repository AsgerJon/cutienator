"""
QHttpServerResponderPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtHttpServer/6.12.0/QtHttpServer/private/qhttpserverresponder_p.h, Qt
#  6.12.0. Changes made here are lost.
#
#  Qt means QHttpServerResponderPrivate to be private: it declares the class
#  in a header it calls private. cutienator does not care. Qt hands objects
#  of the class out all the same, and a class we are handed is a class we
#  have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals
from ..QtCore import QHash
from . import QHttpServerResponder

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QByteArray, QIODevice
  from ..QtNetwork import QHttpHeaders
  from . import QHttpServerStream
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QByteArray = WAIT['QByteArray']
  QHttpHeaders = WAIT['QHttpHeaders']
  QHttpServerStream = WAIT['QHttpServerStream']
  QIODevice = WAIT['QIODevice']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QHttpServerResponderPrivate(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QHttpServerResponderPrivate: a plain Python object
  standing in front of one C++ QHttpServerResponderPrivate.

  C++ hands a QHttpServerResponderPrivate around as a copy, so every C++
  QHttpServerResponderPrivate behind a cute one is Python's own: it is
  removed, by the ritual named in '__delete_ritual__', when the cute object
  goes.

  What exists
  -----------

  Every function of Qt's QHttpServerResponderPrivate that has a ritual and
  that Python can call so far, 5 names in all: 'write', 'writeBeginChunked',
  'writeChunk', 'writeEndChunked', 'cancel'. It can be made from Python, in 2
  ways; see '__init__'. The data members of Qt's QHttpServerResponderPrivate
  that Python can read are attributes, 2 in all: 'stream', 'm_streamId'; see
  the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QHttpServerResponderPrivate::~QHttpServerResponderPrivate()': the
    destructor: Python removes its C++ QHttpServerResponderPrivate by it, and
    has no other use for it.

  What to expect
  --------------

  - The C++ QHttpServerResponderPrivate is created at the first use, not by
    'QHttpServerResponderPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QHttpServerResponderPrivate back gives a copy the
    ritual made for Python, in a new cute QHttpServerResponderPrivate.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QHttpServerResponderPrivate'

  #  What C++ makes a QHttpServerResponderPrivate of, unasked, where a
  #  QHttpServerResponderPrivate is taken: the one argument of each
  #  constructor Qt does not declare 'explicit'. A call given one of these
  #  where a QHttpServerResponderPrivate is taken makes one of it; see
  #  'CuteSpace'.
  __implicit_from__ = ('QHttpServerStream',)

  #  Qt's '~QHttpServerResponderPrivate()'. Naming it makes this a value
  #  class: Python owns every C++ QHttpServerResponderPrivate behind a cute
  #  one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN27QHttpServerResponderPrivateD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QHttpServerResponderPrivate, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  stream = Field()
  m_streamId = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @stream.GET
  def _getStream(self) -> Optional[QHttpServerStream]:
    """
    Reads Qt's data member 'QHttpServerStream *
    QHttpServerResponderPrivate::stream'.
    """
    #  reads the data member QHttpServerStream *const
    #      QHttpServerResponderPrivate::stream
    address = self.uglySide.call(
        'ritual_get_27QHttpServerResponderPrivate6stream',
    )
    from . import QHttpServerStream
    return QHttpServerStream._cuteAt(address)

  @m_streamId.GET
  def _getM_streamId(self) -> int:
    """
    Reads Qt's data member 'quint32 QHttpServerResponderPrivate::m_streamId'.
    """
    #  reads the data member quint32 QHttpServerResponderPrivate::m_streamId
    return self.uglySide.call(
        'ritual_get_27QHttpServerResponderPrivate10m_streamId',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_streamId.SET
  def _setM_streamId(self, value: int) -> None:
    """
    Writes Qt's data member 'quint32
    QHttpServerResponderPrivate::m_streamId'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_streamId', value, int)
    #  writes the data member quint32 QHttpServerResponderPrivate::m_streamId
    self.uglySide.call(
        'ritual_set_27QHttpServerResponderPrivate10m_streamId', value,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QHttpServerResponderPrivate:
    """
    Gives a new QHttpServerResponderPrivate made by Qt's copy constructor: a
    C++ QHttpServerResponderPrivate of its own, which Python owns, holding
    what this one holds.
    """
    return QHttpServerResponderPrivate(self)

  def __deepcopy__(self, memo: dict) -> QHttpServerResponderPrivate:
    """As '__copy__': C++ copies a QHttpServerResponderPrivate whole."""
    return QHttpServerResponderPrivate(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(QHttpServerStream)
  @overload(NoneType)
  def __init__(self, stream: Optional[QHttpServerStream]) -> None:
    """
    Notes what was given, for Qt's
    'QHttpServerResponderPrivate::QHttpServerResponderPrivate(
    QHttpServerStream *stream)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qhttpserverresponderprivate.html

    Parameters
    ----------

    stream : Optional[QHttpServerStream]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  QHttpServerResponderPrivate::QHttpServerResponderPrivate(
    #      QHttpServerStream *stream)
    self._noteCreation(QHttpServerResponderPrivate, lambda: Rituals.callFrom(
        'QtHttpServer',
        'ritual_ZN27QHttpServerResponderPrivateC1EP17QHttpServerStream',
        self._addressOf(stream),
    ))

  @overload(THIS)
  def __init__(self, other: QHttpServerResponderPrivate) -> None:
    """
    Notes what was given, for Qt's
    'QHttpServerResponderPrivate::QHttpServerResponderPrivate(const
    QHttpServerResponderPrivate &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qhttpserverresponderprivate.html

    Parameters
    ----------

    other : QHttpServerResponderPrivate
      Passed on as a value: Qt reads the C++ QHttpServerResponderPrivate,
      which stays Python's own.
    """
    #  QHttpServerResponderPrivate::QHttpServerResponderPrivate(const
    #      QHttpServerResponderPrivate &other)
    self._noteCreation(QHttpServerResponderPrivate, lambda: Rituals.callFrom(
        'QtHttpServer', 'ritual_ZN27QHttpServerResponderPrivateC1ERKS_',
        self._valueOf(other),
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

  @overload(QByteArray, QHttpHeaders, QHttpServerResponder.StatusCode)
  def write(
      self,
      body: QByteArray,
      headers: QHttpHeaders,
      status: QHttpServerResponder.StatusCode,
  ) -> None:
    """
    Calls Qt's 'void QHttpServerResponderPrivate::write(const QByteArray
    &body, const QHttpHeaders &headers, QHttpServerResponder::StatusCode
    status)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qhttpserverresponderprivate.html#write

    Parameters
    ----------

    body : QByteArray
      Passed on as a value: Qt reads the C++ QByteArray, which stays Python's
      own.

    headers : QHttpHeaders
      Passed on as a value: Qt reads the C++ QHttpHeaders, which stays
      Python's own.

    status : QHttpServerResponder.StatusCode
      Passed on as its number.
    """
    #  void QHttpServerResponderPrivate::write(const QByteArray &body, const
    #      QHttpHeaders &headers, QHttpServerResponder::StatusCode status)
    self.uglySide.call(
        'ritual_ZN27QHttpServerResponderPrivate5writeERK10QByteArrayRK12QHt'
        'tpHeadersN20QHttpServerResponder10StatusCodeE',
        self._valueOf(body), self._valueOf(headers), status.value,
    )

  @overload(QHttpServerResponder.StatusCode)
  def write(self, status: QHttpServerResponder.StatusCode) -> None:
    """
    Calls Qt's 'void
    QHttpServerResponderPrivate::write(QHttpServerResponder::StatusCode
    status)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qhttpserverresponderprivate.html#write

    Parameters
    ----------

    status : QHttpServerResponder.StatusCode
      Passed on as its number.
    """
    #  void QHttpServerResponderPrivate::write(QHttpServerResponder::
    #      StatusCode status)
    self.uglySide.call(
        'ritual_ZN27QHttpServerResponderPrivate5writeEN20QHttpServerRespond'
        'er10StatusCodeE',
        status.value,
    )

  @overload(QIODevice, QHttpHeaders, QHttpServerResponder.StatusCode)
  @overload(NoneType, QHttpHeaders, QHttpServerResponder.StatusCode)
  def write(
      self,
      data: Optional[QIODevice],
      headers: QHttpHeaders,
      status: QHttpServerResponder.StatusCode,
  ) -> None:
    """
    Calls Qt's 'void QHttpServerResponderPrivate::write(QIODevice *data,
    const QHttpHeaders &headers, QHttpServerResponder::StatusCode status)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qhttpserverresponderprivate.html#write

    Parameters
    ----------

    data : Optional[QIODevice]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    headers : QHttpHeaders
      Passed on as a value: Qt reads the C++ QHttpHeaders, which stays
      Python's own.

    status : QHttpServerResponder.StatusCode
      Passed on as its number.
    """
    #  void QHttpServerResponderPrivate::write(QIODevice *data, const
    #      QHttpHeaders &headers, QHttpServerResponder::StatusCode status)
    self.uglySide.call(
        'ritual_ZN27QHttpServerResponderPrivate5writeEP9QIODeviceRK12QHttpH'
        'eadersN20QHttpServerResponder10StatusCodeE',
        self._addressOf(data), self._valueOf(headers), status.value,
    )

  @overload(QHttpHeaders, QHttpServerResponder.StatusCode)
  def writeBeginChunked(
      self,
      headers: QHttpHeaders,
      status: QHttpServerResponder.StatusCode,
  ) -> None:
    """
    Calls Qt's 'void QHttpServerResponderPrivate::writeBeginChunked(const
    QHttpHeaders &headers, QHttpServerResponder::StatusCode status)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qhttpserverresponderprivate.html#writeBeginChunked

    Parameters
    ----------

    headers : QHttpHeaders
      Passed on as a value: Qt reads the C++ QHttpHeaders, which stays
      Python's own.

    status : QHttpServerResponder.StatusCode
      Passed on as its number.
    """
    #  void QHttpServerResponderPrivate::writeBeginChunked(const QHttpHeaders
    #      &headers, QHttpServerResponder::StatusCode status)
    self.uglySide.call(
        'ritual_ZN27QHttpServerResponderPrivate17writeBeginChunkedERK12QHtt'
        'pHeadersN20QHttpServerResponder10StatusCodeE',
        self._valueOf(headers), status.value,
    )

  @overload(QByteArray)
  def writeChunk(self, body: QByteArray) -> None:
    """
    Calls Qt's 'void QHttpServerResponderPrivate::writeChunk(const QByteArray
    &body)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qhttpserverresponderprivate.html#writeChunk

    Parameters
    ----------

    body : QByteArray
      Passed on as a value: Qt reads the C++ QByteArray, which stays Python's
      own.
    """
    #  void QHttpServerResponderPrivate::writeChunk(const QByteArray &body)
    self.uglySide.call(
        'ritual_ZN27QHttpServerResponderPrivate10writeChunkERK10QByteArray',
        self._valueOf(body),
    )

  @overload(QByteArray, QHttpHeaders)
  def writeEndChunked(
      self,
      data: QByteArray,
      trailers: QHttpHeaders,
  ) -> None:
    """
    Calls Qt's 'void QHttpServerResponderPrivate::writeEndChunked(const
    QByteArray &data, const QHttpHeaders &trailers)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qhttpserverresponderprivate.html#writeEndChunked

    Parameters
    ----------

    data : QByteArray
      Passed on as a value: Qt reads the C++ QByteArray, which stays Python's
      own.

    trailers : QHttpHeaders
      Passed on as a value: Qt reads the C++ QHttpHeaders, which stays
      Python's own.
    """
    #  void QHttpServerResponderPrivate::writeEndChunked(const QByteArray
    #      &data, const QHttpHeaders &trailers)
    self.uglySide.call(
        'ritual_ZN27QHttpServerResponderPrivate15writeEndChunkedERK10QByteA'
        'rrayRK12QHttpHeaders',
        self._valueOf(data), self._valueOf(trailers),
    )

  def cancel(self) -> None:
    """
    Calls Qt's 'void QHttpServerResponderPrivate::cancel()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qhttpserverresponderprivate.html#cancel
    """
    #  void QHttpServerResponderPrivate::cancel()
    self.uglySide.call('ritual_ZN27QHttpServerResponderPrivate6cancelEv')


#  Qt's 'QHash<quint32, QHttpServerResponderPrivate *>', which
#  'QHash['quint32', QHttpServerResponderPrivate]' gives. It is completed
#  here, in the file of the class whose rituals it has.
QHash.createSpecialization(
    'quint32', QHttpServerResponderPrivate, 'address',
    make='ritual_map_make_QHash_quint32_QHttpServerResponderPrivate_ptr',
    put='ritual_map_put_QHash_quint32_QHttpServerResponderPrivate_ptr',
    size='ritual_map_size_QHash_quint32_QHttpServerResponderPrivate_ptr',
    key='ritual_map_key_QHash_quint32_QHttpServerResponderPrivate_ptr',
    value='ritual_map_value_QHash_quint32_QHttpServerResponderPrivate_ptr',
    has='ritual_map_has_QHash_quint32_QHttpServerResponderPrivate_ptr',
    get='ritual_map_get_QHash_quint32_QHttpServerResponderPrivate_ptr',
    drop='ritual_map_drop_QHash_quint32_QHttpServerResponderPrivate_ptr',
)
