"""
QQmlAbstractGrpcChannel binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtGrpcQuick/qqmlabstractgrpcchannel.h, Qt 6.12.0. Changes made here are
#  lost, save '__init__', 'channel', '__virtual_functions__', '__doc__',
#  written by hand on 2026-12-14, and kept by hand; see
#  bin/dev_tooling/by_hand.txt.
#  Taken out by hand on 2026-12-14: '__virtual_left_out__', which held the
#  function channel alone, now among the virtual functions.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload

from ..cute import AbstractCute, CuteMixin
from ..occult import Rituals
from ..QtCore import QObject

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QMetaObject
  from ..QtGrpc import QAbstractGrpcChannel

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QQmlAbstractGrpcChannel(QObject):
  """
  The cute side of Qt's QQmlAbstractGrpcChannel: a plain Python object
  standing in front of one C++ QQmlAbstractGrpcChannel.

  It is built on the cute 'QObject', as Qt's QQmlAbstractGrpcChannel is built
  on Qt's QObject, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QQmlAbstractGrpcChannel that has a ritual and that
  Python can call so far, 3 names in all: 'metaObject', 'tr', 'channel'. It
  can be made from Python, in 1 way; see '__init__'.

  'channel' is an abstract method, the one function Qt leaves open: a
  class of a program built on QQmlAbstractGrpcChannel writes it, giving
  the channel, or None for none, and Qt calls what it wrote. No object is
  made of a class that leaves it unwritten, so 'QQmlAbstractGrpcChannel()'
  itself is refused. By hand since 2026-12-14 (the ledger's P48): until
  then the class could not be made at all.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *QQmlAbstractGrpcChannel::qt_metacast(const char *a0)': one of
    Qt's own inner workings.
  - Qt's 'int QQmlAbstractGrpcChannel::qt_metacall(QMetaObject::Call a0, int
    a1, void **a2)': one of Qt's own inner workings.
  - Qt's 'QQmlAbstractGrpcChannel::~QQmlAbstractGrpcChannel()': the
    destructor: Python never removes a C++ QQmlAbstractGrpcChannel.

  What has no ritual
  ------------------

  5 of the 12 functions Qt declares: 5 not a gap.

  What to expect
  --------------

  - The C++ QQmlAbstractGrpcChannel is created by
    'QQmlAbstractGrpcChannel(...)' at once, as Qt watches it from then on.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QQmlAbstractGrpcChannel.
  - Qt tells when it has removed the C++ QQmlAbstractGrpcChannel. Every call
    on the cute object, and every use of it as an argument, then raises
    'RuntimeError', and nothing reaches C++.
  - The channel a class of a program gives from 'channel' is handed to Qt
    as a shared pointer: one Python made and owns alone, which the pointer
    then takes over, or one Qt gave as a shared pointer. Any other is
    refused with 'TypeError'; see 'CuteMixin._sharedOf'.
  """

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
    Calls Qt's 'QString QQmlAbstractGrpcChannel::tr(const char *s, const char
    *c, int n)'.

    Qt's own words: https://doc.qt.io/qt-6/qqmlabstractgrpcchannel.html#tr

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
    #  QString QQmlAbstractGrpcChannel::tr(const char *s, const char *c, int
    #      n)
    return Rituals.callFrom(
        'QtGrpcQuick', 'ritual_ZN23QQmlAbstractGrpcChannel2trEPKcS1_i',
        CuteMixin._bytesOf(s), CuteMixin._bytesOf(c), n,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQmlAbstractGrpcChannel'

  #  A C++ QQmlAbstractGrpcChannel Python makes is of a Cute++ class, in
  #  which Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QQmlAbstractGrpcChannel'

  #  The functions Qt calls itself that QQmlAbstractGrpcChannel is the first
  #  to declare. A class of a program built on it can write one anew, and Qt
  #  then calls that. For each name: the key C++ knows the function by, what
  #  it gives, and what it takes. 'channel' written by hand on 2026-12-14:
  #  it gives a shared pointer, 'shared', by the cute class of the channel
  #  and, after the '|', the part and the tag of the rituals of the pointer.
  __virtual_functions__ = {
      'channel': (
          ('_ZNK23QQmlAbstractGrpcChannel7channelEv',
           ('address', 'shared',
            'QtGrpc:QAbstractGrpcChannel|QtGrpcQuick:'
            'QQmlAbstractGrpcChannel__ssp_QAbstractGrpcChannel'),
           ()),
      ),
  }

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def metaObject(self) -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject *QQmlAbstractGrpcChannel::metaObject()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlabstractgrpcchannel.html#metaObject

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *QQmlAbstractGrpcChannel::metaObject() const
    address = self.uglySide.call(
        'ritual_ZNK23QQmlAbstractGrpcChannel10metaObjectEv',
    )
    from ..QtCore import QMetaObject
    return QMetaObject._cuteAt(address)

  @AbstractCute
  def channel(self) -> Optional[QAbstractGrpcChannel]:
    """
    Qt's 'std::shared_ptr<QAbstractGrpcChannel>
    QQmlAbstractGrpcChannel::channel() const', an abstract method: a class
    built on QQmlAbstractGrpcChannel writes it, and Qt calls what it wrote.
    No object is made of a class that leaves it unwritten; see
    'AbstractCute'. Called on an eldritch object, one Qt made of a class of
    its own that writes the method in C++, as QQmlGrpcHttp2Channel, it calls
    Qt. Written by hand on 2026-12-14 (the ledger's P48).

    What a class of a program gives is handed to Qt as a shared pointer:
    a channel Python made and owns alone, which the pointer takes over,
    or one Qt gave as a shared pointer; None for a pointer to none.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlabstractgrpcchannel.html#channel

    Returns
    -------

    Optional[QAbstractGrpcChannel]
      The cute object the std::shared_ptr<QAbstractGrpcChannel> Qt gave back
      points at, which holds a copy of it, so the object lives as long as
      Python holds it; None when it points at none.

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program built on
      QQmlAbstractGrpcChannel, as 'super().channel()': Qt has no 'channel'
      of its own to run.
    """
    #  std::shared_ptr<QAbstractGrpcChannel>
    #      QQmlAbstractGrpcChannel::channel() const
    if self.uglySide.isOurs():
      infoSpec = """Qt's QQmlAbstractGrpcChannel has no 'channel' of its
      own: it is an abstract method, which '%s' writes itself."""
      info = infoSpec % type(self).__name__
      raise NotImplementedError(' '.join(info.split()))
    address = self.uglySide.call(
        'ritual_ZNK23QQmlAbstractGrpcChannel7channelEv',
    )
    from ..QtGrpc import QAbstractGrpcChannel
    return QAbstractGrpcChannel._cuteShared(
        address,
        'QtGrpcQuick',
        'QQmlAbstractGrpcChannel__ssp_QAbstractGrpcChannel')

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
  @overload(QObject)
  @overload(NoneType)
  def __init__(self, parent: Optional[QObject] = None) -> None:
    """
    Calls Qt's 'QQmlAbstractGrpcChannel::QQmlAbstractGrpcChannel(QObject
    *parent)' at once: Qt watches the object from then on. Written by hand
    on 2026-12-14 (the ledger's P48), on a ritual written by hand; until
    then a stub.

    Qt's own words: https://doc.qt.io/qt-6/qqmlabstractgrpcchannel.html

    QQmlAbstractGrpcChannel has one abstract method, 'channel', so worktoy
    refuses 'QQmlAbstractGrpcChannel()' itself with 'MissingImplementation':
    only an object of a class built on it that writes 'channel' is made,
    and the C++ object, of a Cute++ class, calls what it wrote.

    Parameters
    ----------

    parent : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.
    """
    #  QQmlAbstractGrpcChannel::QQmlAbstractGrpcChannel(QObject *parent)
    self._noteCreation(QQmlAbstractGrpcChannel, lambda: Rituals.callFrom(
        'QtGrpcQuick', 'ritual_ZN23QQmlAbstractGrpcChannelC1EP7QObject',
        self._addressOf(parent),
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
