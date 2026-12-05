"""
QQmlGrpcClientStreamSender binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtGrpcQuick/qtqmlgrpcstreamsender.h, Qt 6.12.0. Changes made here are
#  lost.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload

from ..cute import CuteMixin, WAIT
from ..occult import Rituals
from ..QtCore import QObject

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QMetaObject
  from ..QtProtobuf import QProtobufMessage
  from ..QtGrpc import QGrpcClientStream
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QGrpcClientStream = WAIT['QGrpcClientStream']
  QProtobufMessage = WAIT['QProtobufMessage']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QQmlGrpcClientStreamSender(QObject):
  """
  The cute side of Qt's QQmlGrpcClientStreamSender: a plain Python object
  standing in front of one C++ QQmlGrpcClientStreamSender.

  It is built on the cute 'QObject', as Qt's QQmlGrpcClientStreamSender is
  built on Qt's QObject, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QQmlGrpcClientStreamSender that has a ritual and
  that Python can call so far, 4 names in all: 'metaObject', 'tr',
  'writeMessageImpl', 'd_func'. It can be made from Python, in 1 way; see
  '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *QQmlGrpcClientStreamSender::qt_metacast(const char *a0)': one
    of Qt's own inner workings.
  - Qt's 'int QQmlGrpcClientStreamSender::qt_metacall(QMetaObject::Call a0,
    int a1, void **a2)': one of Qt's own inner workings.
  - Qt's 'QQmlGrpcClientStreamSender::~QQmlGrpcClientStreamSender()': the
    destructor: Python never removes a C++ QQmlGrpcClientStreamSender.
  - Qt's 'const QQmlGrpcClientStreamSenderPrivate
    *QQmlGrpcClientStreamSender::d_func() const': takes in Python what
    'QQmlGrpcClientStreamSenderPrivate *QQmlGrpcClientStreamSender::d_func()'
    takes.

  What has no ritual
  ------------------

  6 of the 15 functions Qt declares: 4 forbidden; 2 not a gap.

  What to expect
  --------------

  - The C++ QQmlGrpcClientStreamSender is created at the first use, not by
    'QQmlGrpcClientStreamSender(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QQmlGrpcClientStreamSender.
  - Qt tells when it has removed the C++ QQmlGrpcClientStreamSender. Every
    call on the cute object, and every use of it as an argument, then raises
    'RuntimeError', and nothing reaches C++.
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
    Calls Qt's 'QString QQmlGrpcClientStreamSender::tr(const char *s, const
    char *c, int n)'.

    Qt's own words: https://doc.qt.io/qt-6/qqmlgrpcclientstreamsender.html#tr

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
    #  QString QQmlGrpcClientStreamSender::tr(const char *s, const char *c,
    #      int n)
    return Rituals.callFrom(
        'QtGrpcQuick', 'ritual_ZN26QQmlGrpcClientStreamSender2trEPKcS1_i',
        CuteMixin._bytesOf(s), CuteMixin._bytesOf(c), n,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQmlGrpcClientStreamSender'

  #  A C++ QQmlGrpcClientStreamSender Python makes is of a Cute++ class, in
  #  which Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QQmlGrpcClientStreamSender'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def metaObject(self) -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject *QQmlGrpcClientStreamSender::metaObject()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlgrpcclientstreamsender.html#metaObject

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *QQmlGrpcClientStreamSender::metaObject() const
    address = self.uglySide.call(
        'ritual_ZNK26QQmlGrpcClientStreamSender10metaObjectEv',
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

  @overload(QGrpcClientStream)
  @overload(NoneType)
  @overload(QGrpcClientStream, QObject)
  @overload(QGrpcClientStream, NoneType)
  @overload(NoneType, QObject)
  @overload(NoneType, NoneType)
  def __init__(
      self,
      stream: Optional[QGrpcClientStream],
      parent: Optional[QObject] = None,
  ) -> None:
    """
    Notes what was given, for Qt's
    'QQmlGrpcClientStreamSender::QQmlGrpcClientStreamSender(QGrpcClientStream
    *stream, QObject *parent)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlgrpcclientstreamsender.html

    Parameters
    ----------

    stream : Optional[QGrpcClientStream]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    parent : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.
    """
    #  QQmlGrpcClientStreamSender::QQmlGrpcClientStreamSender(
    #      QGrpcClientStream *stream, QObject *parent)
    self._noteCreation(QQmlGrpcClientStreamSender, lambda: Rituals.callFrom(
        'QtGrpcQuick',
        'ritual_ZN26QQmlGrpcClientStreamSenderC1EP17QGrpcClientStreamP7QObj'
        'ect',
        self._addressOf(stream), self._addressOf(parent, 'QObject'),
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

  @overload(QProtobufMessage)
  def writeMessageImpl(self, message: QProtobufMessage) -> None:
    """
    Calls Qt's 'void QQmlGrpcClientStreamSender::writeMessageImpl(const
    QProtobufMessage &message) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlgrpcclientstreamsender.html#writeMessageImpl

    Parameters
    ----------

    message : QProtobufMessage
      Passed on as a value: Qt reads the C++ QProtobufMessage, which stays
      Python's own.
    """
    #  void QQmlGrpcClientStreamSender::writeMessageImpl(const
    #      QProtobufMessage &message) const
    self.uglySide.call(
        'ritual_ZNK26QQmlGrpcClientStreamSender16writeMessageImplERK16QProt'
        'obufMessage',
        self._valueOf(message),
    )

  def d_func(self) -> Optional[int]:
    """
    Calls Qt's 'QQmlGrpcClientStreamSenderPrivate
    *QQmlGrpcClientStreamSender::d_func()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlgrpcclientstreamsender.html#d_func

    Returns
    -------

    Optional[int]
      The address Qt gave back, a 'QQmlGrpcClientStreamSenderPrivate *', as a
      number; None when Qt gave back no address.
    """
    #  QQmlGrpcClientStreamSenderPrivate
    #      *QQmlGrpcClientStreamSender::d_func()
    return self.uglySide.call(
        'ritual_ZN26QQmlGrpcClientStreamSender6d_funcEv',
    )
