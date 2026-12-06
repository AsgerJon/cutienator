"""
QOAuth2AuthorizationCodeFlowPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtNetworkAuth/6.12.0/QtNetworkAuth/private/qoauth2authorizationcodeflow_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means QOAuth2AuthorizationCodeFlowPrivate to be private: it declares
#  the class in a header it calls private. cutienator does not care. Qt hands
#  objects of the class out all the same, and a class we are handed is a
#  class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import WAIT
from ..occult import Rituals
from ..QtCore import QMap
from . import QAbstractOAuth2Private, QOAuth2AuthorizationCodeFlow

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QByteArray, QUrl, QVariant
  from ..QtNetwork import QAuthenticator, QNetworkAccessManager
  from ..QtNetwork import QNetworkReply
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QAuthenticator = WAIT['QAuthenticator']
  QNetworkAccessManager = WAIT['QNetworkAccessManager']
  QNetworkReply = WAIT['QNetworkReply']
  QUrl = WAIT['QUrl']
  QVariant = WAIT['QVariant']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QOAuth2AuthorizationCodeFlowPrivate(QAbstractOAuth2Private):
  """
  The cute side of Qt's QOAuth2AuthorizationCodeFlowPrivate: a plain Python
  object standing in front of one C++ QOAuth2AuthorizationCodeFlowPrivate.

  It is built on the cute 'QAbstractOAuth2Private', as Qt's
  QOAuth2AuthorizationCodeFlowPrivate is built on Qt's
  QAbstractOAuth2Private, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QOAuth2AuthorizationCodeFlowPrivate that has a
  ritual and that Python can call so far, 4 names in all: 'q_func',
  '_q_handleCallback', '_q_authenticate', 'createPKCEChallenge'. It can be
  made from Python, in 1 way; see '__init__'. The data members of Qt's
  QOAuth2AuthorizationCodeFlowPrivate that Python can read are attributes, 4
  in all: 'pkceMethod', 'pkceVerifierLength', 'pkceCodeVerifier',
  'currentReply'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'const QOAuth2AuthorizationCodeFlow
    *QOAuth2AuthorizationCodeFlowPrivate::q_func() const': takes in Python
    what 'QOAuth2AuthorizationCodeFlow
    *QOAuth2AuthorizationCodeFlowPrivate::q_func()' takes.
  - Qt's 'writes the data member QPointer<QNetworkReply>
    QOAuth2AuthorizationCodeFlowPrivate::currentReply': a data member of a
    type Python has no way to hand over yet.

  What to expect
  --------------

  - The C++ QOAuth2AuthorizationCodeFlowPrivate is created at the first use,
    not by 'QOAuth2AuthorizationCodeFlowPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QOAuth2AuthorizationCodeFlowPrivate.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QOAuth2AuthorizationCodeFlowPrivate'

  #  A C++ QOAuth2AuthorizationCodeFlowPrivate Python makes is of a Cute++
  #  class, in which Python can take functions over. This ritual hands one
  #  over; see 'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QOAuth2AuthorizationCodeFlowPrivate'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QOAuth2AuthorizationCodeFlowPrivate, each read
  #  and written by rituals of its own. A member that is a value of a class
  #  is read in place: what reading it gives stands for the member itself, so
  #  a change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  pkceMethod = Field()
  pkceVerifierLength = Field()
  pkceCodeVerifier = Field()
  currentReply = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @pkceMethod.GET
  def _getPkceMethod(self) -> QOAuth2AuthorizationCodeFlow.PkceMethod:
    """
    Reads Qt's data member 'QOAuth2AuthorizationCodeFlow::PkceMethod
    QOAuth2AuthorizationCodeFlowPrivate::pkceMethod'.
    """
    #  reads the data member QOAuth2AuthorizationCodeFlow::PkceMethod
    #      QOAuth2AuthorizationCodeFlowPrivate::pkceMethod
    return QOAuth2AuthorizationCodeFlow.PkceMethod(self.uglySide.call(
        'ritual_get_35QOAuth2AuthorizationCodeFlowPrivate10pkceMethod',
    ))

  @pkceVerifierLength.GET
  def _getPkceVerifierLength(self) -> int:
    """
    Reads Qt's data member 'quint8
    QOAuth2AuthorizationCodeFlowPrivate::pkceVerifierLength'.
    """
    #  reads the data member quint8
    #      QOAuth2AuthorizationCodeFlowPrivate::pkceVerifierLength
    return self.uglySide.call(
        'ritual_get_35QOAuth2AuthorizationCodeFlowPrivate18pkceVerifierLeng'
        'th',
    )

  @pkceCodeVerifier.GET
  def _getPkceCodeVerifier(self) -> QByteArray:
    """
    Reads Qt's data member 'QByteArray
    QOAuth2AuthorizationCodeFlowPrivate::pkceCodeVerifier' in place: what it
    gives stands for the member itself, and a change made through it changes
    this QOAuth2AuthorizationCodeFlowPrivate. It keeps this object alive
    while it is held.
    """
    #  reads the data member QByteArray
    #      QOAuth2AuthorizationCodeFlowPrivate::pkceCodeVerifier
    address = self.uglySide.call(
        'ritual_get_35QOAuth2AuthorizationCodeFlowPrivate16pkceCodeVerifier',
    )
    from ..QtCore import QByteArray
    return QByteArray._cuteInside(address, self)

  @currentReply.GET
  def _getCurrentReply(self) -> Optional[QNetworkReply]:
    """
    Reads Qt's data member 'QPointer<QNetworkReply>
    QOAuth2AuthorizationCodeFlowPrivate::currentReply'.
    """
    #  reads the data member QPointer<QNetworkReply>
    #      QOAuth2AuthorizationCodeFlowPrivate::currentReply
    address = self.uglySide.call(
        'ritual_get_35QOAuth2AuthorizationCodeFlowPrivate12currentReply',
    )
    from ..QtNetwork import QNetworkReply
    return QNetworkReply._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @pkceMethod.SET
  def _setPkceMethod(
      self,
      value: QOAuth2AuthorizationCodeFlow.PkceMethod,
  ) -> None:
    """
    Writes Qt's data member 'QOAuth2AuthorizationCodeFlow::PkceMethod
    QOAuth2AuthorizationCodeFlowPrivate::pkceMethod'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, QOAuth2AuthorizationCodeFlow.PkceMethod):
      raise TypeException(
          'pkceMethod', value, QOAuth2AuthorizationCodeFlow.PkceMethod)
    #  writes the data member QOAuth2AuthorizationCodeFlow::PkceMethod
    #      QOAuth2AuthorizationCodeFlowPrivate::pkceMethod
    self.uglySide.call(
        'ritual_set_35QOAuth2AuthorizationCodeFlowPrivate10pkceMethod',
        value.value,
    )

  @pkceVerifierLength.SET
  def _setPkceVerifierLength(self, value: int) -> None:
    """
    Writes Qt's data member 'quint8
    QOAuth2AuthorizationCodeFlowPrivate::pkceVerifierLength'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('pkceVerifierLength', value, int)
    #  writes the data member quint8
    #      QOAuth2AuthorizationCodeFlowPrivate::pkceVerifierLength
    self.uglySide.call(
        'ritual_set_35QOAuth2AuthorizationCodeFlowPrivate18pkceVerifierLeng'
        'th',
        value,
    )

  @pkceCodeVerifier.SET
  def _setPkceCodeVerifier(self, value: QByteArray) -> None:
    """
    Writes Qt's data member 'QByteArray
    QOAuth2AuthorizationCodeFlowPrivate::pkceCodeVerifier'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QByteArray
    if not isinstance(value, QByteArray):
      raise TypeException('pkceCodeVerifier', value, QByteArray)
    #  writes the data member QByteArray
    #      QOAuth2AuthorizationCodeFlowPrivate::pkceCodeVerifier
    self.uglySide.call(
        'ritual_set_35QOAuth2AuthorizationCodeFlowPrivate16pkceCodeVerifier',
        self._valueOf(value),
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

  @overload(QUrl, QUrl, str)
  @overload(QUrl, QUrl, str, QNetworkAccessManager)
  @overload(QUrl, QUrl, str, NoneType)
  def __init__(
      self,
      authorizationUrl: QUrl,
      accessTokenUrl: QUrl,
      clientIdentifier: str,
      manager: Optional[QNetworkAccessManager] = None,
  ) -> None:
    """
    Notes what was given, for Qt's 'QOAuth2AuthorizationCodeFlowPrivate::
    QOAuth2AuthorizationCodeFlowPrivate(const QUrl &authorizationUrl, const
    QUrl &accessTokenUrl, const QString &clientIdentifier,
    QNetworkAccessManager *manager)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qoauth2authorizationcodeflowprivate.html

    Parameters
    ----------

    authorizationUrl : QUrl
      Passed on as a value: Qt reads the C++ QUrl, which stays Python's own.

    accessTokenUrl : QUrl
      Passed on as a value: Qt reads the C++ QUrl, which stays Python's own.

    clientIdentifier : str
      Passed on as it is: a QString is made of it for the call.

    manager : Optional[QNetworkAccessManager]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.
    """
    #  QOAuth2AuthorizationCodeFlowPrivate::
    #      QOAuth2AuthorizationCodeFlowPrivate(const QUrl &authorizationUrl,
    #      const QUrl &accessTokenUrl, const QString &clientIdentifier,
    #      QNetworkAccessManager *manager)
    self._noteCreation(
        QOAuth2AuthorizationCodeFlowPrivate, lambda: Rituals.callFrom(
            'QtNetworkAuth',
            'ritual_ZN35QOAuth2AuthorizationCodeFlowPrivateC1ERK4QUrlS2_RK7'
            'QStringP21QNetworkAccessManager',
            self._valueOf(authorizationUrl), self._valueOf(accessTokenUrl),
            clientIdentifier, self._addressOf(manager),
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

  def q_func(self) -> Optional[QOAuth2AuthorizationCodeFlow]:
    """
    Calls Qt's 'QOAuth2AuthorizationCodeFlow
    *QOAuth2AuthorizationCodeFlowPrivate::q_func()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qoauth2authorizationcodeflowprivate.html#q_func

    Returns
    -------

    Optional[QOAuth2AuthorizationCodeFlow]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QOAuth2AuthorizationCodeFlow
    #      *QOAuth2AuthorizationCodeFlowPrivate::q_func()
    address = self.uglySide.call(
        'ritual_ZN35QOAuth2AuthorizationCodeFlowPrivate6q_funcEv',
    )
    return QOAuth2AuthorizationCodeFlow._cuteAt(address)

  @overload(QMap[str, QVariant])
  def _q_handleCallback(self, data: QMap[str, QVariant]) -> None:
    """
    Calls Qt's 'void
    QOAuth2AuthorizationCodeFlowPrivate::_q_handleCallback(const QVariantMap
    &data)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qoauth2authorizationcodeflowprivate.html

    Parameters
    ----------

    data : QMap[str, QVariant]
      Passed on as a map of Qt: Qt reads the C++ map, which stays Python's
      own. A dict of Python is made into one first, and refused when a key or
      a value does not fit.
    """
    #  void QOAuth2AuthorizationCodeFlowPrivate::_q_handleCallback(const
    #      QVariantMap &data)
    self.uglySide.call(
        'ritual_ZN35QOAuth2AuthorizationCodeFlowPrivate17_q_handleCallbackE'
        'RK4QMapI7QString8QVariantE',
        self._valueOf(data),
    )

  @overload(QNetworkReply, QAuthenticator)
  @overload(QNetworkReply, NoneType)
  @overload(NoneType, QAuthenticator)
  @overload(NoneType, NoneType)
  def _q_authenticate(
      self,
      reply: Optional[QNetworkReply],
      authenticator: Optional[QAuthenticator],
  ) -> None:
    """
    Calls Qt's 'void
    QOAuth2AuthorizationCodeFlowPrivate::_q_authenticate(QNetworkReply
    *reply, QAuthenticator *authenticator)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qoauth2authorizationcodeflowprivate.html

    Parameters
    ----------

    reply : Optional[QNetworkReply]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    authenticator : Optional[QAuthenticator]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void
    #      QOAuth2AuthorizationCodeFlowPrivate::_q_authenticate(QNetworkReply
    #      *reply, QAuthenticator *authenticator)
    self.uglySide.call(
        'ritual_ZN35QOAuth2AuthorizationCodeFlowPrivate15_q_authenticateEP1'
        '3QNetworkReplyP14QAuthenticator',
        self._addressOf(reply), self._addressOf(authenticator),
    )

  def createPKCEChallenge(self) -> QByteArray:
    """
    Calls Qt's 'QByteArray
    QOAuth2AuthorizationCodeFlowPrivate::createPKCEChallenge()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qoauth2authorizationcodeflowprivate.html

    Returns
    -------

    QByteArray
      A new cute QByteArray around the copy Qt gave back. Python owns it.
    """
    #  QByteArray QOAuth2AuthorizationCodeFlowPrivate::createPKCEChallenge()
    address = self.uglySide.call(
        'ritual_ZN35QOAuth2AuthorizationCodeFlowPrivate19createPKCEChalleng'
        'eEv',
    )
    from ..QtCore import QByteArray
    return QByteArray._cuteOwning(address)
