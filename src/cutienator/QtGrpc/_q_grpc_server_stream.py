"""
QGrpcServerStream binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtGrpc/qgrpcstream.h, Qt 6.12.0. Changes made here are lost,
#  save '__init__', written by hand on 2026-12-06 and kept by hand; see
#  bin/dev_tooling/by_hand.txt.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals
from . import QGrpcOperation

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from ..QtCore import QEvent, QMetaObject
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QEvent = WAIT['QEvent']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QGrpcServerStream(QGrpcOperation):
  """
  The cute side of Qt's QGrpcServerStream: a plain Python object standing in
  front of one C++ QGrpcServerStream.

  It is built on the cute 'QGrpcOperation', as Qt's QGrpcServerStream is
  built on Qt's QGrpcOperation, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QGrpcServerStream that has a ritual and that Python
  can call so far, 4 names in all: 'metaObject', 'tr', 'messageReceived',
  'event'. It can be made from Python, in 1 way; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *QGrpcServerStream::qt_metacast(const char *a0)': one of Qt's
    own inner workings.
  - Qt's 'int QGrpcServerStream::qt_metacall(QMetaObject::Call a0, int a1,
    void **a2)': one of Qt's own inner workings.
  - Qt's 'QGrpcServerStream::~QGrpcServerStream()': the destructor: Python
    never removes a C++ QGrpcServerStream.

  What has no ritual
  ------------------

  6 of the 14 functions Qt declares: 4 forbidden; 2 not a gap.

  What to expect
  --------------

  - The C++ QGrpcServerStream is created at the first use, not by
    'QGrpcServerStream(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QGrpcServerStream.
  - Qt tells when it has removed the C++ QGrpcServerStream. Every call on the
    cute object, and every use of it as an argument, then raises
    'RuntimeError', and nothing reaches C++.
  - '__init__' is written by hand: 'QGrpcServerStream(service, method,
    options, channel, QGrpcServerStream.PrivateConstructor())', the channel,
    Qt's 'std::weak_ptr<QAbstractGrpcChannel>', the cute channel itself or
    None, on the shared pointer the channel holds (see
    'QGrpcClientBase.attachChannel'); the object holds the two cute
    QLatin1String, whose text Qt keeps the views of. An argument of
    another class is refused there with worktoy's 'TypeException'.
  """

  #  The classes Qt writes inside QGrpcServerStream, each a class in here as
  #  in C++.

  class PrivateConstructor(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QGrpcServerStream::PrivateConstructor: a plain
    Python object standing in front of one C++
    QGrpcServerStream::PrivateConstructor.

    C++ hands a QGrpcServerStream::PrivateConstructor around as a copy, so
    every C++ QGrpcServerStream::PrivateConstructor behind a cute one is
    Python's own: it is removed, by the ritual named in '__delete_ritual__',
    when the cute object goes.

    What exists
    -----------

    No function of Qt's QGrpcServerStream::PrivateConstructor yet. It can be
    made from Python, in 2 ways; see '__init__'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QGrpcServerStream::PrivateConstructor::~PrivateConstructor()':
      the destructor: Python removes its C++
      QGrpcServerStream::PrivateConstructor by it, and has no other use for
      it.

    What to expect
    --------------

    - The C++ QGrpcServerStream::PrivateConstructor is created at the first
      use, not by 'QGrpcServerStream::PrivateConstructor(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QGrpcServerStream::PrivateConstructor back gives a
      copy the ritual made for Python, in a new cute
      QGrpcServerStream::PrivateConstructor.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QGrpcServerStream::PrivateConstructor'

    #  Qt's '~QGrpcServerStream::PrivateConstructor()'. Naming it makes this
    #  a value class: Python owns every C++
    #  QGrpcServerStream::PrivateConstructor behind a cute one, and removes
    #  it by this ritual.
    __delete_ritual__ = (
        'ritual_ZN17QGrpcServerStream18PrivateConstructorD1Ev')

    #  Fallback Variables

    #  Private Variables

    #  Public Variables

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> PrivateConstructor:
      """
      Gives a new QGrpcServerStream::PrivateConstructor made by Qt's copy
      constructor: a C++ QGrpcServerStream::PrivateConstructor of its own,
      which Python owns, holding what this one holds.
      """
      return QGrpcServerStream.PrivateConstructor(self)

    def __deepcopy__(self, memo: dict) -> PrivateConstructor:
      """As '__copy__': C++ copies a QGrpcServerStream::PrivateConstructor whole."""
      return QGrpcServerStream.PrivateConstructor(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QGrpcServerStream::PrivateConstructor::PrivateConstructor()', which is
      called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qgrpcserverstream-privateconstructor.html
      """
      #  QGrpcServerStream::PrivateConstructor::PrivateConstructor()
      self._noteCreation(
          QGrpcServerStream.PrivateConstructor, lambda: Rituals.callFrom(
              'QtGrpc',
              'ritual_ZN17QGrpcServerStream18PrivateConstructorC1Ev',
          ))

    @overload(THIS)
    def __init__(self, other: QGrpcServerStream.PrivateConstructor) -> None:
      """
      Notes what was given, for Qt's
      'QGrpcServerStream::PrivateConstructor::PrivateConstructor(const
      QGrpcServerStream::PrivateConstructor &other)', which is called at the
      first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qgrpcserverstream-privateconstructor.html

      Parameters
      ----------

      other : QGrpcServerStream.PrivateConstructor
        Passed on as a value: Qt reads the C++
        QGrpcServerStream::PrivateConstructor, which stays Python's own.
      """
      #  QGrpcServerStream::PrivateConstructor::PrivateConstructor(const
      #      QGrpcServerStream::PrivateConstructor &other)
      self._noteCreation(
          QGrpcServerStream.PrivateConstructor, lambda: Rituals.callFrom(
              'QtGrpc',
              'ritual_ZN17QGrpcServerStream18PrivateConstructorC1ERKS0_',
              self._valueOf(other),
          ))

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  DOMAIN SPECIFIC  # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  OPTIONAL METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  REQUIRED METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  PARENT METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  PUBLIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(str)
  @overload(NoneType)
  @overload(str, str)
  @overload(str, NoneType)
  @overload(NoneType, str)
  @overload(NoneType, NoneType)
  @overload(str, str, int)
  @overload(str, NoneType, int)
  @overload(NoneType, str, int)
  @overload(NoneType, NoneType, int)
  def tr(s: Optional[str], c: Optional[str] = None, n: int = -1) -> str:
    """
    Calls Qt's 'QString QGrpcServerStream::tr(const char *s, const char *c,
    int n)'.

    Qt's own words: https://doc.qt.io/qt-6/qgrpcserverstream.html#tr

    Parameters
    ----------

    s : Optional[str]
      Passed on as the bytes of the text. None is passed on as no text.

    c : Optional[str]
      Passed on as the bytes of the text. None is passed on as no text. May
      be left out, as in Qt: it is then None.

    n : int
      Passed on as it is. May be left out, as in Qt: it is then -1.

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QGrpcServerStream::tr(const char *s, const char *c, int n)
    return Rituals.callFrom(
        'QtGrpc', 'ritual_ZN17QGrpcServerStream2trEPKcS1_i',
        CuteMixin._bytesOf(s), CuteMixin._bytesOf(c), n,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QGrpcServerStream'
  #  The signals Qt declares in QGrpcServerStream, by name; 'MetaCute' makes
  #  each a 'Signal'.
  __qt_signals__ = ('messageReceived',)

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def metaObject(self) -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject *QGrpcServerStream::metaObject() const'.

    Qt's own words: https://doc.qt.io/qt-6/qgrpcserverstream.html#metaObject

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *QGrpcServerStream::metaObject() const
    address = self.uglySide.call(
        'ritual_ZNK17QGrpcServerStream10metaObjectEv',
    )
    from ..QtCore import QMetaObject
    return QMetaObject._cuteAt(address)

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

  def __init__(
      self,
      service: QLatin1String,
      method: QLatin1String,
      options: QGrpcCallOptions,
      channel: Optional[QAbstractGrpcChannel],
      a4: PrivateConstructor,
  ) -> None:
    """
    Makes a stream for the method 'method' of the service 'service', as
    Qt's 'QGrpcServerStream::QGrpcServerStream(QLatin1StringView service,
    QLatin1StringView method, const QGrpcCallOptions &options,
    std::weak_ptr<QAbstractGrpcChannel> channel, PrivateConstructor a4)':
    'QGrpcServerStream(service, method, options, channel,
    QGrpcServerStream.PrivateConstructor())'. Written by hand, on the hand
    ritual 'ritual_cute_server_stream_make', which makes the weak pointer Qt
    takes of the shared pointer the channel holds.

    Qt makes a stream so in QGrpcClientBase, and then has the channel
    start the call; a stream made here stands for no call until a channel
    is told to start one with its context. The C++ QGrpcServerStream is made
    at once, as every QObject Python makes.

    Qt's own words: https://doc.qt.io/qt-6/qgrpcserverstream.html

    Parameters
    ----------

    service : QLatin1String
      Passed on as a value. Qt keeps the view, not a copy of the text it
      shows, so the stream holds the cute QLatin1String, which holds the
      text, for as long as it lives.

    method : QLatin1String
      As 'service'.

    options : QGrpcCallOptions
      Passed on as a value: Qt reads the C++ QGrpcCallOptions, which stays
      Python's own.

    channel : Optional[QAbstractGrpcChannel]
      The channel stands for the std::weak_ptr<QAbstractGrpcChannel> Qt
      takes, which is made of the std::shared_ptr Qt shares the channel by,
      as 'QGrpcClientBase.attachChannel' passes it on: the one the channel
      holds, or, for a channel Python owned alone, a first one, which
      takes the channel over. The stream does not keep the channel: when
      the last holder lets go of it, the stream has none, as in C++. None
      is passed on as a weak pointer to no channel.

    a4 : PrivateConstructor
      Passed on as a value: Qt's tag, which C++ lets only Qt's own code
      make, and which Python makes as any cute object.

    Raises
    ------

    TypeError
      An argument is of another class than Qt takes (str for the text
      among them), with worktoy's 'TypeException'; or 'channel' holds no
      shared pointer and Python does not own it alone, so a first one
      would remove it a second time; see 'CuteMixin._sharedOf'.
    """
    #  Brought in here: ClassGenerator keeps a function written by hand,
    #  and not a line at the top of the file bringing in for it.
    from worktoy.waitaminute import TypeException
    from ..QtCore import QLatin1String
    from . import QAbstractGrpcChannel, QGrpcCallOptions
    #  Each argument is checked here, and not by '@overload': the next
    #  class run keeps the decorators of a function written by hand only
    #  where each stands on one line, and these do not fit on one.
    for name, text in (('service', service), ('method', method)):
      if not isinstance(text, QLatin1String):
        raise TypeException(name, text, QLatin1String)
    if not isinstance(options, QGrpcCallOptions):
      raise TypeException('options', options, QGrpcCallOptions)
    if channel is not None and not isinstance(
        channel, QAbstractGrpcChannel):
      raise TypeException('channel', channel, QAbstractGrpcChannel)
    if not isinstance(a4, QGrpcServerStream.PrivateConstructor):
      raise TypeException('a4', a4, QGrpcServerStream.PrivateConstructor)
    #  QGrpcServerStream::QGrpcServerStream(QLatin1StringView service,
    #      QLatin1StringView method, const QGrpcCallOptions &options,
    #      std::weak_ptr<QAbstractGrpcChannel> channel, PrivateConstructor
    #      a4)
    self._noteCreation(QGrpcServerStream, lambda: Rituals.callFrom(
        'QtGrpc', 'ritual_cute_server_stream_make',
        self._valueOf(service), self._valueOf(method),
        self._valueOf(options),
        self._sharedOf(channel, 'QtGrpc',
        'QGrpcClientBase__ssp_QAbstractGrpcChannel'),
        self._valueOf(a4),
    ))
    #  Qt keeps the views of the two texts, which the two cute
    #  QLatin1String hold: they are held as long as this object lives.
    self.__kept_bytes__ = (*(self.__kept_bytes__ or ()), service, method)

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

  def messageReceived(self) -> None:
    """
    Calls Qt's 'void QGrpcServerStream::messageReceived()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgrpcserverstream.html#messageReceived
    """
    #  void QGrpcServerStream::messageReceived()
    self.uglySide.call('ritual_ZN17QGrpcServerStream15messageReceivedEv')

  @overload(QEvent)
  @overload(NoneType)
  def event(self, event: Optional[QEvent]) -> bool:
    """
    Calls Qt's 'bool QGrpcServerStream::event(QEvent *event)'.

    Qt's own words: https://doc.qt.io/qt-6/qgrpcserverstream.html#event

    Parameters
    ----------

    event : Optional[QEvent]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  bool QGrpcServerStream::event(QEvent *event)
    return self.uglySide.call(
        'ritual_ZN17QGrpcServerStream5eventEP6QEvent',
        self._addressOf(event),
    )
