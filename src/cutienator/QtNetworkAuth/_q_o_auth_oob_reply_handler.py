"""
QOAuthOobReplyHandler binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtNetworkAuth/qoauthoobreplyhandler.h, Qt 6.12.0. Changes made here are
#  lost.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload

from ..cute import CuteMixin, WAIT
from ..occult import Rituals
from ..QtCore import QMap, QObject
from . import QAbstractOAuthReplyHandler

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QByteArray, QMetaObject, QVariant
  from ..QtNetwork import QNetworkReply
  from . import QOAuthOobReplyHandlerPrivate
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QByteArray = WAIT['QByteArray']
  QNetworkReply = WAIT['QNetworkReply']
  QOAuthOobReplyHandlerPrivate = WAIT['QOAuthOobReplyHandlerPrivate']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QOAuthOobReplyHandler(QAbstractOAuthReplyHandler):
  """
  The cute side of Qt's QOAuthOobReplyHandler: a plain Python object standing
  in front of one C++ QOAuthOobReplyHandler.

  It is built on the cute 'QAbstractOAuthReplyHandler', as Qt's
  QOAuthOobReplyHandler is built on Qt's QAbstractOAuthReplyHandler, and has
  everything that class has.

  What exists
  -----------

  Every function of Qt's QOAuthOobReplyHandler that has a ritual and that
  Python can call so far, 5 names in all: 'metaObject', 'tr', 'callback',
  'networkReplyFinished', 'parseResponse'. It can be made from Python, in 2
  ways; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *QOAuthOobReplyHandler::qt_metacast(const char *a0)': one of
    Qt's own inner workings.
  - Qt's 'int QOAuthOobReplyHandler::qt_metacall(QMetaObject::Call a0, int
    a1, void **a2)': one of Qt's own inner workings.
  - Qt's 'QOAuthOobReplyHandler::~QOAuthOobReplyHandler()': the destructor:
    Python never removes a C++ QOAuthOobReplyHandler.

  What has no ritual
  ------------------

  2 of the 12 functions Qt declares: 2 not a gap.

  What to expect
  --------------

  - The C++ QOAuthOobReplyHandler is created at the first use, not by
    'QOAuthOobReplyHandler(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QOAuthOobReplyHandler.
  - Qt tells when it has removed the C++ QOAuthOobReplyHandler. Every call on
    the cute object, and every use of it as an argument, then raises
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
    Calls Qt's 'QString QOAuthOobReplyHandler::tr(const char *s, const char
    *c, int n)'.

    Qt's own words: https://doc.qt.io/qt-6/qoauthoobreplyhandler.html#tr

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
    #  QString QOAuthOobReplyHandler::tr(const char *s, const char *c, int n)
    return Rituals.callFrom(
        'QtNetworkAuth', 'ritual_ZN21QOAuthOobReplyHandler2trEPKcS1_i',
        CuteMixin._bytesOf(s), CuteMixin._bytesOf(c), n,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QOAuthOobReplyHandler'

  #  A C++ QOAuthOobReplyHandler Python makes is of a Cute++ class, in which
  #  Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QOAuthOobReplyHandler'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def metaObject(self) -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject *QOAuthOobReplyHandler::metaObject()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qoauthoobreplyhandler.html#metaObject

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *QOAuthOobReplyHandler::metaObject() const
    address = self.uglySide.call(
        'ritual_ZNK21QOAuthOobReplyHandler10metaObjectEv',
    )
    from ..QtCore import QMetaObject
    return QMetaObject._cuteAt(address)

  def callback(self) -> str:
    """
    Calls Qt's 'QString QOAuthOobReplyHandler::callback() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qoauthoobreplyhandler.html#callback

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QOAuthOobReplyHandler::callback() const
    ritual = 'ritual_ZNK21QOAuthOobReplyHandler8callbackEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK21QOAuthOobReplyHandler8callbackEv'
    return self.uglySide.call(ritual)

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
    Notes what was given, for Qt's
    'QOAuthOobReplyHandler::QOAuthOobReplyHandler(QObject *parent)', which is
    called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qoauthoobreplyhandler.html#QOAuthOobReplyHandler

    Parameters
    ----------

    parent : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.
    """
    #  QOAuthOobReplyHandler::QOAuthOobReplyHandler(QObject *parent)
    self._noteCreation(QOAuthOobReplyHandler, lambda: Rituals.callFrom(
        'QtNetworkAuth', 'ritual_ZN21QOAuthOobReplyHandlerC1EP7QObject',
        self._addressOf(parent, 'QObject'),
    ))

  @overload(QOAuthOobReplyHandlerPrivate)
  @overload(QOAuthOobReplyHandlerPrivate, QObject)
  @overload(QOAuthOobReplyHandlerPrivate, NoneType)
  def __init__(
      self,
      d: QOAuthOobReplyHandlerPrivate,
      parent: Optional[QObject] = None,
  ) -> None:
    """
    Notes what was given, for Qt's
    'QOAuthOobReplyHandler::QOAuthOobReplyHandler(
    QOAuthOobReplyHandlerPrivate &a0, QObject *parent)', which is called at
    the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qoauthoobreplyhandler.html#QOAuthOobReplyHandler

    Parameters
    ----------

    d : QOAuthOobReplyHandlerPrivate
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    parent : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.
    """
    #  QOAuthOobReplyHandler::QOAuthOobReplyHandler(
    #      QOAuthOobReplyHandlerPrivate &a0, QObject *parent)
    self._noteCreation(QOAuthOobReplyHandler, lambda: Rituals.callFrom(
        'QtNetworkAuth',
        'ritual_ZN21QOAuthOobReplyHandlerC1ER28QOAuthOobReplyHandlerPrivate'
        'P7QObject',
        self._addressOf(d), self._addressOf(parent, 'QObject'),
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

  @overload(QNetworkReply)
  @overload(NoneType)
  def networkReplyFinished(self, reply: Optional[QNetworkReply]) -> None:
    """
    Calls Qt's 'void
    QOAuthOobReplyHandler::networkReplyFinished(QNetworkReply *reply)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qoauthoobreplyhandler.html#networkReplyFinished

    Parameters
    ----------

    reply : Optional[QNetworkReply]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QOAuthOobReplyHandler::networkReplyFinished(QNetworkReply *reply)
    ritual = (
        'ritual_ZN21QOAuthOobReplyHandler20networkReplyFinishedEP13QNetwork'
        'Reply')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN21QOAuthOobReplyHandler20networkReplyFinishedEP13QN'
          'etworkReply')
    self.uglySide.call(ritual, self._addressOf(reply))

  @overload(QByteArray)
  def parseResponse(self, response: QByteArray) -> QMap[str, QVariant]:
    """
    Calls Qt's 'QVariantMap QOAuthOobReplyHandler::parseResponse(const
    QByteArray &response)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qoauthoobreplyhandler.html#parseResponse

    Parameters
    ----------

    response : QByteArray
      Passed on as a value: Qt reads the C++ QByteArray, which stays Python's
      own.

    Returns
    -------

    QMap[str, QVariant]
      A new cute map around the copy Qt gave back. Python owns it.
    """
    #  QVariantMap QOAuthOobReplyHandler::parseResponse(const QByteArray
    #      &response)
    address = self.uglySide.call(
        'ritual_ZN21QOAuthOobReplyHandler13parseResponseERK10QByteArray',
        self._valueOf(response),
    )
    from ..QtCore import QVariant
    return QMap[str, QVariant]._cuteOwning(address)
