"""
QNetworkAccessManagerPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtNetwork/6.12.0/QtNetwork/private/qnetworkaccessmanager_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means QNetworkAccessManagerPrivate to be private: it declares the class
#  in a header it calls private. cutienator does not care. Qt hands objects
#  of the class out all the same, and a class we are handed is a class we
#  have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, WAIT
from ..occult import Rituals
from ..QtCore import QList, QObjectPrivate
from . import QNetworkRequest

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from ..QtCore import QThread
  from . import QHttpMultiPart, QNetworkAccessManager, QNetworkProxy
  from . import QNetworkProxyQuery, QNetworkReply, QSslError
  from . import QSslPreSharedKeyAuthenticator
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QHttpMultiPart = WAIT['QHttpMultiPart']
  QNetworkAccessManager = WAIT['QNetworkAccessManager']
  QNetworkProxyQuery = WAIT['QNetworkProxyQuery']
  QNetworkReply = WAIT['QNetworkReply']
  QSslError = WAIT['QSslError']
  QSslPreSharedKeyAuthenticator = WAIT['QSslPreSharedKeyAuthenticator']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QNetworkAccessManagerPrivate(QObjectPrivate):
  """
  The cute side of Qt's QNetworkAccessManagerPrivate: a plain Python object
  standing in front of one C++ QNetworkAccessManagerPrivate.

  It is built on the cute 'QObjectPrivate', as Qt's
  QNetworkAccessManagerPrivate is built on Qt's QObjectPrivate, and has
  everything that class has.

  What exists
  -----------

  Every function of Qt's QNetworkAccessManagerPrivate that has a ritual and
  that Python can call so far, 12 names in all: 'createThread',
  'destroyThread', '_q_replyFinished', '_q_replyEncrypted',
  '_q_replySslErrors', '_q_replyPreSharedKeyAuthenticationRequired',
  'postProcess', 'createCookieJar', 'queryProxy', 'prepareMultipart',
  'clearConnectionCache', 'q_func'. None can be made from Python: one comes
  out of a function of another class that gives one back. The data members of
  Qt's QNetworkAccessManagerPrivate that Python can read are attributes, 13
  in all: 'networkCache', 'cookieJar', 'thread', 'proxy', 'proxyFactory',
  'cookieJarCreated', 'defaultAccessControl', 'redirectPolicy',
  'authenticationManager', 'stsCache', 'stsEnabled', 'autoDeleteReplies',
  'transferTimeout'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QNetworkAccessManagerPrivate::~QNetworkAccessManagerPrivate()': the
    destructor: Python never removes a C++ QNetworkAccessManagerPrivate.
  - Qt's 'const QNetworkAccessManager *QNetworkAccessManagerPrivate::q_func()
    const': takes in Python what 'QNetworkAccessManager
    *QNetworkAccessManagerPrivate::q_func()' takes.
  - Qt's 'writes the data member
    std::shared_ptr<QNetworkAccessAuthenticationManager>
    QNetworkAccessManagerPrivate::authenticationManager': a data member of a
    type Python has no way to hand over yet.
  - Qt's 'writes the data member std::chrono::milliseconds
    QNetworkAccessManagerPrivate::transferTimeout': a data member of a type
    Python has no way to hand over yet.

  What has no ritual
  ------------------

  11 of the 25 functions Qt declares: 4 cannot be called and cannot be called
  through the meta-object and cannot be copied; 3 Qt's library has no name
  for it, and its code in Qt's source does not compile apart from its file; 3
  leans on 'QNetworkAccessCache; 1 leans on 'vtable for QNetworkAccessCache',
  which Qt's source does not mark for use from outside Qt and has no code for
  that could be taken.

  What to expect
  --------------

  - The C++ QNetworkAccessManagerPrivate is created at the first use, not by
    'QNetworkAccessManagerPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QNetworkAccessManagerPrivate.
  - Each name of Qt's QNetworkAccessManagerPrivate that has no cute function
    yet, '__init__', 'authenticationRequired', 'backendSupportedSchemes',
    'cacheCredentials', 'cacheProxyCredentials', 'clearAuthenticationCache',
    'ensureBackendPluginsLoaded', 'fetchCachedCredentials',
    'fetchCachedProxyCredentials', 'findBackend',
    'proxyAuthenticationRequired', holds a function that raises
    'NotImplementedError', and its docstring says why.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(QNetworkAccessManager)
  @overload(NoneType)
  def clearConnectionCache(manager: Optional[QNetworkAccessManager]) -> None:
    """
    Calls Qt's 'void
    QNetworkAccessManagerPrivate::clearConnectionCache(QNetworkAccessManager
    *manager)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qnetworkaccessmanagerprivate.html

    Parameters
    ----------

    manager : Optional[QNetworkAccessManager]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QNetworkAccessManagerPrivate::clearConnectionCache(
    #      QNetworkAccessManager *manager)
    Rituals.callFrom(
        'QtNetwork',
        'ritual_ZN28QNetworkAccessManagerPrivate20clearConnectionCacheEP21Q'
        'NetworkAccessManager',
        CuteMixin._addressOf(manager),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QNetworkAccessManagerPrivate'

  #  A C++ QNetworkAccessManagerPrivate Python makes is of a Cute++ class, in
  #  which Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QNetworkAccessManagerPrivate'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QNetworkAccessManagerPrivate, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  networkCache = Field()
  cookieJar = Field()
  thread = Field()
  proxy = Field()
  proxyFactory = Field()
  cookieJarCreated = Field()
  defaultAccessControl = Field()
  redirectPolicy = Field()
  authenticationManager = Field()
  stsCache = Field()
  stsEnabled = Field()
  autoDeleteReplies = Field()
  transferTimeout = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @networkCache.GET
  def _getNetworkCache(self) -> Optional[QAbstractNetworkCache]:
    """
    Reads Qt's data member 'QAbstractNetworkCache *
    QNetworkAccessManagerPrivate::networkCache'.
    """
    #  reads the data member QAbstractNetworkCache *
    #      QNetworkAccessManagerPrivate::networkCache
    address = self.uglySide.call(
        'ritual_get_28QNetworkAccessManagerPrivate12networkCache',
    )
    from . import QAbstractNetworkCache
    return QAbstractNetworkCache._cuteAt(address)

  @cookieJar.GET
  def _getCookieJar(self) -> Optional[QNetworkCookieJar]:
    """
    Reads Qt's data member 'QNetworkCookieJar *
    QNetworkAccessManagerPrivate::cookieJar'.
    """
    #  reads the data member QNetworkCookieJar *
    #      QNetworkAccessManagerPrivate::cookieJar
    address = self.uglySide.call(
        'ritual_get_28QNetworkAccessManagerPrivate9cookieJar',
    )
    from . import QNetworkCookieJar
    return QNetworkCookieJar._cuteAt(address)

  @thread.GET
  def _getThread(self) -> Optional[QThread]:
    """
    Reads Qt's data member 'QThread * QNetworkAccessManagerPrivate::thread'.
    """
    #  reads the data member QThread * QNetworkAccessManagerPrivate::thread
    address = self.uglySide.call(
        'ritual_get_28QNetworkAccessManagerPrivate6thread',
    )
    from ..QtCore import QThread
    return QThread._cuteAt(address)

  @proxy.GET
  def _getProxy(self) -> QNetworkProxy:
    """
    Reads Qt's data member 'QNetworkProxy
    QNetworkAccessManagerPrivate::proxy' in place: what it gives stands for
    the member itself, and a change made through it changes this
    QNetworkAccessManagerPrivate. It keeps this object alive while it is
    held.
    """
    #  reads the data member QNetworkProxy
    #      QNetworkAccessManagerPrivate::proxy
    address = self.uglySide.call(
        'ritual_get_28QNetworkAccessManagerPrivate5proxy',
    )
    from . import QNetworkProxy
    return QNetworkProxy._cuteInside(address, self)

  @proxyFactory.GET
  def _getProxyFactory(self) -> Optional[QNetworkProxyFactory]:
    """
    Reads Qt's data member 'QNetworkProxyFactory *
    QNetworkAccessManagerPrivate::proxyFactory'.
    """
    #  reads the data member QNetworkProxyFactory *
    #      QNetworkAccessManagerPrivate::proxyFactory
    address = self.uglySide.call(
        'ritual_get_28QNetworkAccessManagerPrivate12proxyFactory',
    )
    from . import QNetworkProxyFactory
    return QNetworkProxyFactory._cuteAt(address)

  @cookieJarCreated.GET
  def _getCookieJarCreated(self) -> bool:
    """
    Reads Qt's data member 'bool
    QNetworkAccessManagerPrivate::cookieJarCreated'.
    """
    #  reads the data member bool
    #      QNetworkAccessManagerPrivate::cookieJarCreated
    return self.uglySide.call(
        'ritual_get_28QNetworkAccessManagerPrivate16cookieJarCreated',
    )

  @defaultAccessControl.GET
  def _getDefaultAccessControl(self) -> bool:
    """
    Reads Qt's data member 'bool
    QNetworkAccessManagerPrivate::defaultAccessControl'.
    """
    #  reads the data member bool
    #      QNetworkAccessManagerPrivate::defaultAccessControl
    return self.uglySide.call(
        'ritual_get_28QNetworkAccessManagerPrivate20defaultAccessControl',
    )

  @redirectPolicy.GET
  def _getRedirectPolicy(self) -> QNetworkRequest.RedirectPolicy:
    """
    Reads Qt's data member 'QNetworkRequest::RedirectPolicy
    QNetworkAccessManagerPrivate::redirectPolicy'.
    """
    #  reads the data member QNetworkRequest::RedirectPolicy
    #      QNetworkAccessManagerPrivate::redirectPolicy
    return QNetworkRequest.RedirectPolicy(self.uglySide.call(
        'ritual_get_28QNetworkAccessManagerPrivate14redirectPolicy',
    ))

  @authenticationManager.GET
  def _getAuthenticationManager(
      self,
  ) -> Optional[QNetworkAccessAuthenticationManager]:
    """
    Reads Qt's data member
    'std::shared_ptr<QNetworkAccessAuthenticationManager>
    QNetworkAccessManagerPrivate::authenticationManager'.
    """
    #  reads the data member
    #      std::shared_ptr<QNetworkAccessAuthenticationManager>
    #      QNetworkAccessManagerPrivate::authenticationManager
    address = self.uglySide.call(
        'ritual_get_28QNetworkAccessManagerPrivate21authenticationManager',
    )
    from . import QNetworkAccessAuthenticationManager
    return QNetworkAccessAuthenticationManager._cuteShared(
        address,
        'QtNetwork',
        (
            'QNetworkAccessManagerPrivate__ssp_QNetworkAccessAuthenticatio'
            'nManager'))

  @stsCache.GET
  def _getStsCache(self) -> QHstsCache:
    """
    Reads Qt's data member 'QHstsCache
    QNetworkAccessManagerPrivate::stsCache' in place: what it gives stands
    for the member itself, and a change made through it changes this
    QNetworkAccessManagerPrivate. It keeps this object alive while it is
    held.
    """
    #  reads the data member QHstsCache
    #      QNetworkAccessManagerPrivate::stsCache
    address = self.uglySide.call(
        'ritual_get_28QNetworkAccessManagerPrivate8stsCache',
    )
    from . import QHstsCache
    return QHstsCache._cuteInside(address, self)

  @stsEnabled.GET
  def _getStsEnabled(self) -> bool:
    """
    Reads Qt's data member 'bool QNetworkAccessManagerPrivate::stsEnabled'.
    """
    #  reads the data member bool QNetworkAccessManagerPrivate::stsEnabled
    return self.uglySide.call(
        'ritual_get_28QNetworkAccessManagerPrivate10stsEnabled',
    )

  @autoDeleteReplies.GET
  def _getAutoDeleteReplies(self) -> bool:
    """
    Reads Qt's data member 'bool
    QNetworkAccessManagerPrivate::autoDeleteReplies'.
    """
    #  reads the data member bool
    #      QNetworkAccessManagerPrivate::autoDeleteReplies
    return self.uglySide.call(
        'ritual_get_28QNetworkAccessManagerPrivate17autoDeleteReplies',
    )

  @transferTimeout.GET
  def _getTransferTimeout(self) -> int:
    """
    Reads Qt's data member 'std::chrono::milliseconds
    QNetworkAccessManagerPrivate::transferTimeout'.
    """
    #  reads the data member std::chrono::milliseconds
    #      QNetworkAccessManagerPrivate::transferTimeout
    return self.uglySide.call(
        'ritual_get_28QNetworkAccessManagerPrivate15transferTimeout',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @networkCache.SET
  def _setNetworkCache(self, value: QAbstractNetworkCache) -> None:
    """
    Writes Qt's data member 'QAbstractNetworkCache *
    QNetworkAccessManagerPrivate::networkCache'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from . import QAbstractNetworkCache
    if not isinstance(value, (QAbstractNetworkCache, NoneType)):
      raise TypeException(
          'networkCache', value, QAbstractNetworkCache, NoneType)
    #  writes the data member QAbstractNetworkCache *
    #      QNetworkAccessManagerPrivate::networkCache
    self.uglySide.call(
        'ritual_set_28QNetworkAccessManagerPrivate12networkCache',
        self._addressOf(value),
    )

  @cookieJar.SET
  def _setCookieJar(self, value: QNetworkCookieJar) -> None:
    """
    Writes Qt's data member 'QNetworkCookieJar *
    QNetworkAccessManagerPrivate::cookieJar'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from . import QNetworkCookieJar
    if not isinstance(value, (QNetworkCookieJar, NoneType)):
      raise TypeException('cookieJar', value, QNetworkCookieJar, NoneType)
    #  writes the data member QNetworkCookieJar *
    #      QNetworkAccessManagerPrivate::cookieJar
    self.uglySide.call(
        'ritual_set_28QNetworkAccessManagerPrivate9cookieJar',
        self._addressOf(value),
    )

  @thread.SET
  def _setThread(self, value: QThread) -> None:
    """
    Writes Qt's data member 'QThread * QNetworkAccessManagerPrivate::thread'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QThread
    if not isinstance(value, (QThread, NoneType)):
      raise TypeException('thread', value, QThread, NoneType)
    #  writes the data member QThread * QNetworkAccessManagerPrivate::thread
    self.uglySide.call(
        'ritual_set_28QNetworkAccessManagerPrivate6thread',
        self._addressOf(value),
    )

  @proxy.SET
  def _setProxy(self, value: QNetworkProxy) -> None:
    """
    Writes Qt's data member 'QNetworkProxy
    QNetworkAccessManagerPrivate::proxy'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    from . import QNetworkProxy
    if not isinstance(value, QNetworkProxy):
      raise TypeException('proxy', value, QNetworkProxy)
    #  writes the data member QNetworkProxy
    #      QNetworkAccessManagerPrivate::proxy
    self.uglySide.call(
        'ritual_set_28QNetworkAccessManagerPrivate5proxy',
        self._valueOf(value),
    )

  @proxyFactory.SET
  def _setProxyFactory(self, value: QNetworkProxyFactory) -> None:
    """
    Writes Qt's data member 'QNetworkProxyFactory *
    QNetworkAccessManagerPrivate::proxyFactory'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from . import QNetworkProxyFactory
    if not isinstance(value, (QNetworkProxyFactory, NoneType)):
      raise TypeException(
          'proxyFactory', value, QNetworkProxyFactory, NoneType)
    #  writes the data member QNetworkProxyFactory *
    #      QNetworkAccessManagerPrivate::proxyFactory
    self.uglySide.call(
        'ritual_set_28QNetworkAccessManagerPrivate12proxyFactory',
        self._addressOf(value),
    )

  @cookieJarCreated.SET
  def _setCookieJarCreated(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QNetworkAccessManagerPrivate::cookieJarCreated'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('cookieJarCreated', value, bool)
    #  writes the data member bool
    #      QNetworkAccessManagerPrivate::cookieJarCreated
    self.uglySide.call(
        'ritual_set_28QNetworkAccessManagerPrivate16cookieJarCreated', value,
    )

  @defaultAccessControl.SET
  def _setDefaultAccessControl(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QNetworkAccessManagerPrivate::defaultAccessControl'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('defaultAccessControl', value, bool)
    #  writes the data member bool
    #      QNetworkAccessManagerPrivate::defaultAccessControl
    self.uglySide.call(
        'ritual_set_28QNetworkAccessManagerPrivate20defaultAccessControl',
        value,
    )

  @redirectPolicy.SET
  def _setRedirectPolicy(
      self,
      value: QNetworkRequest.RedirectPolicy,
  ) -> None:
    """
    Writes Qt's data member 'QNetworkRequest::RedirectPolicy
    QNetworkAccessManagerPrivate::redirectPolicy'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, QNetworkRequest.RedirectPolicy):
      raise TypeException(
          'redirectPolicy', value, QNetworkRequest.RedirectPolicy)
    #  writes the data member QNetworkRequest::RedirectPolicy
    #      QNetworkAccessManagerPrivate::redirectPolicy
    self.uglySide.call(
        'ritual_set_28QNetworkAccessManagerPrivate14redirectPolicy',
        value.value,
    )

  @stsCache.SET
  def _setStsCache(self, value: QHstsCache) -> None:
    """
    Writes Qt's data member 'QHstsCache
    QNetworkAccessManagerPrivate::stsCache'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from . import QHstsCache
    if not isinstance(value, QHstsCache):
      raise TypeException('stsCache', value, QHstsCache)
    #  writes the data member QHstsCache
    #      QNetworkAccessManagerPrivate::stsCache
    self.uglySide.call(
        'ritual_set_28QNetworkAccessManagerPrivate8stsCache',
        self._valueOf(value),
    )

  @stsEnabled.SET
  def _setStsEnabled(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QNetworkAccessManagerPrivate::stsEnabled'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('stsEnabled', value, bool)
    #  writes the data member bool QNetworkAccessManagerPrivate::stsEnabled
    self.uglySide.call(
        'ritual_set_28QNetworkAccessManagerPrivate10stsEnabled', value,
    )

  @autoDeleteReplies.SET
  def _setAutoDeleteReplies(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QNetworkAccessManagerPrivate::autoDeleteReplies'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('autoDeleteReplies', value, bool)
    #  writes the data member bool
    #      QNetworkAccessManagerPrivate::autoDeleteReplies
    self.uglySide.call(
        'ritual_set_28QNetworkAccessManagerPrivate17autoDeleteReplies',
        value,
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
    Qt's 'QNetworkAccessManagerPrivate::QNetworkAccessManagerPrivate()':
    leans on 'vtable for QNetworkAccessCache', which Qt's source does not
    mark for use from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QNetworkAccessManagerPrivate.__init__' has no cute function yet. "
        "Qt's "
        "'QNetworkAccessManagerPrivate::QNetworkAccessManagerPrivate()': "
        "leans on 'vtable for QNetworkAccessCache', which Qt's source does "
        "not mark for use from outside Qt and has no code for that could be "
        "taken.")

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

  def createThread(self) -> Optional[QThread]:
    """
    Calls Qt's 'QThread *QNetworkAccessManagerPrivate::createThread()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qnetworkaccessmanagerprivate.html#createThread

    Returns
    -------

    Optional[QThread]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QThread *QNetworkAccessManagerPrivate::createThread()
    address = self.uglySide.call(
        'ritual_ZN28QNetworkAccessManagerPrivate12createThreadEv',
    )
    from ..QtCore import QThread
    return QThread._cuteAt(address)

  def destroyThread(self) -> None:
    """
    Calls Qt's 'void QNetworkAccessManagerPrivate::destroyThread()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qnetworkaccessmanagerprivate.html#destroyThread
    """
    #  void QNetworkAccessManagerPrivate::destroyThread()
    self.uglySide.call(
        'ritual_ZN28QNetworkAccessManagerPrivate13destroyThreadEv',
    )

  @overload(QNetworkReply)
  @overload(NoneType)
  def _q_replyFinished(self, reply: Optional[QNetworkReply]) -> None:
    """
    Calls Qt's 'void
    QNetworkAccessManagerPrivate::_q_replyFinished(QNetworkReply *reply)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qnetworkaccessmanagerprivate.html#_q_replyFinished

    Parameters
    ----------

    reply : Optional[QNetworkReply]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QNetworkAccessManagerPrivate::_q_replyFinished(QNetworkReply
    #      *reply)
    self.uglySide.call(
        'ritual_ZN28QNetworkAccessManagerPrivate16_q_replyFinishedEP13QNetw'
        'orkReply',
        self._addressOf(reply),
    )

  @overload(QNetworkReply)
  @overload(NoneType)
  def _q_replyEncrypted(self, reply: Optional[QNetworkReply]) -> None:
    """
    Calls Qt's 'void
    QNetworkAccessManagerPrivate::_q_replyEncrypted(QNetworkReply *reply)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qnetworkaccessmanagerprivate.html

    Parameters
    ----------

    reply : Optional[QNetworkReply]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QNetworkAccessManagerPrivate::_q_replyEncrypted(QNetworkReply
    #      *reply)
    self.uglySide.call(
        'ritual_ZN28QNetworkAccessManagerPrivate17_q_replyEncryptedEP13QNet'
        'workReply',
        self._addressOf(reply),
    )

  @overload(QList[QSslError])
  def _q_replySslErrors(self, errors: QList[QSslError]) -> None:
    """
    Calls Qt's 'void QNetworkAccessManagerPrivate::_q_replySslErrors(const
    QList<QSslError> &errors)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qnetworkaccessmanagerprivate.html

    Parameters
    ----------

    errors : QList[QSslError]
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.
    """
    #  void QNetworkAccessManagerPrivate::_q_replySslErrors(const
    #      QList<QSslError> &errors)
    self.uglySide.call(
        'ritual_ZN28QNetworkAccessManagerPrivate17_q_replySslErrorsERK5QLis'
        'tI9QSslErrorE',
        self._valueOf(errors),
    )

  @overload(QSslPreSharedKeyAuthenticator)
  @overload(NoneType)
  def _q_replyPreSharedKeyAuthenticationRequired(
      self,
      authenticator: Optional[QSslPreSharedKeyAuthenticator],
  ) -> None:
    """
    Calls Qt's 'void
    QNetworkAccessManagerPrivate::_q_replyPreSharedKeyAuthenticationRequired(
    QSslPreSharedKeyAuthenticator *authenticator)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qnetworkaccessmanagerprivate.html

    Parameters
    ----------

    authenticator : Optional[QSslPreSharedKeyAuthenticator]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QNetworkAccessManagerPrivate::
    #      _q_replyPreSharedKeyAuthenticationRequired(
    #      QSslPreSharedKeyAuthenticator *authenticator)
    self.uglySide.call(
        'ritual_ZN28QNetworkAccessManagerPrivate42_q_replyPreSharedKeyAuthe'
        'nticationRequiredEP29QSslPreSharedKeyAuthenticator',
        self._addressOf(authenticator),
    )

  @overload(QNetworkReply)
  @overload(NoneType)
  def postProcess(
      self,
      reply: Optional[QNetworkReply],
  ) -> Optional[QNetworkReply]:
    """
    Calls Qt's 'QNetworkReply
    *QNetworkAccessManagerPrivate::postProcess(QNetworkReply *reply)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qnetworkaccessmanagerprivate.html#postProcess

    Parameters
    ----------

    reply : Optional[QNetworkReply]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    Optional[QNetworkReply]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QNetworkReply *QNetworkAccessManagerPrivate::postProcess(QNetworkReply
    #      *reply)
    address = self.uglySide.call(
        'ritual_ZN28QNetworkAccessManagerPrivate11postProcessEP13QNetworkRe'
        'ply',
        self._addressOf(reply),
    )
    from . import QNetworkReply
    return QNetworkReply._cuteAt(address)

  def createCookieJar(self) -> None:
    """
    Calls Qt's 'void QNetworkAccessManagerPrivate::createCookieJar() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qnetworkaccessmanagerprivate.html#createCookieJar
    """
    #  void QNetworkAccessManagerPrivate::createCookieJar() const
    self.uglySide.call(
        'ritual_ZNK28QNetworkAccessManagerPrivate15createCookieJarEv',
    )

  @overload(QNetworkProxyQuery)
  def queryProxy(self, query: QNetworkProxyQuery) -> QList[QNetworkProxy]:
    """
    Calls Qt's 'QList<QNetworkProxy>
    QNetworkAccessManagerPrivate::queryProxy(const QNetworkProxyQuery
    &query)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qnetworkaccessmanagerprivate.html#queryProxy

    Parameters
    ----------

    query : QNetworkProxyQuery
      Passed on as a value: Qt reads the C++ QNetworkProxyQuery, which stays
      Python's own.

    Returns
    -------

    QList[QNetworkProxy]
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QList<QNetworkProxy> QNetworkAccessManagerPrivate::queryProxy(const
    #      QNetworkProxyQuery &query)
    address = self.uglySide.call(
        'ritual_ZN28QNetworkAccessManagerPrivate10queryProxyERK18QNetworkPr'
        'oxyQuery',
        self._valueOf(query),
    )
    from . import QNetworkProxy
    return QList[QNetworkProxy]._cuteOwning(address)

  @overload(QNetworkRequest, QHttpMultiPart)
  @overload(QNetworkRequest, NoneType)
  def prepareMultipart(
      self,
      request: QNetworkRequest,
      multiPart: Optional[QHttpMultiPart],
  ) -> QNetworkRequest:
    """
    Calls Qt's 'QNetworkRequest
    QNetworkAccessManagerPrivate::prepareMultipart(const QNetworkRequest
    &request, QHttpMultiPart *multiPart)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qnetworkaccessmanagerprivate.html#prepareMultipart

    Parameters
    ----------

    request : QNetworkRequest
      Passed on as a value: Qt reads the C++ QNetworkRequest, which stays
      Python's own.

    multiPart : Optional[QHttpMultiPart]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    QNetworkRequest
      A new cute QNetworkRequest around the copy Qt gave back. Python owns
      it.
    """
    #  QNetworkRequest QNetworkAccessManagerPrivate::prepareMultipart(const
    #      QNetworkRequest &request, QHttpMultiPart *multiPart)
    address = self.uglySide.call(
        'ritual_ZN28QNetworkAccessManagerPrivate16prepareMultipartERK15QNet'
        'workRequestP14QHttpMultiPart',
        self._valueOf(request), self._addressOf(multiPart),
    )
    return QNetworkRequest._cuteOwning(address)

  def q_func(self) -> Optional[QNetworkAccessManager]:
    """
    Calls Qt's 'QNetworkAccessManager
    *QNetworkAccessManagerPrivate::q_func()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qnetworkaccessmanagerprivate.html#q_func

    Returns
    -------

    Optional[QNetworkAccessManager]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QNetworkAccessManager *QNetworkAccessManagerPrivate::q_func()
    address = self.uglySide.call(
        'ritual_ZN28QNetworkAccessManagerPrivate6q_funcEv',
    )
    from . import QNetworkAccessManager
    return QNetworkAccessManager._cuteAt(address)

  @staticmethod
  def authenticationRequired(*__, **_) -> Never:
    """
    Qt's 'void
    QNetworkAccessManagerPrivate::authenticationRequired(QAuthenticator
    *authenticator, QNetworkReply *reply, bool synchronous, QUrl &url, QUrl
    *urlForLastAuthentication, bool allowAuthenticationReuse)': leans on
    'QNetworkAccessCache::releaseEntry(QByteArray const&)', which Qt's source
    does not mark for use from outside Qt and has no code for that could be
    taken.
    """
    raise NotImplementedError(
        "'QNetworkAccessManagerPrivate.authenticationRequired' has no cute "
        "function yet. Qt's 'void "
        "QNetworkAccessManagerPrivate::authenticationRequired(QAuthenticator"
        " *authenticator, QNetworkReply *reply, bool synchronous, QUrl "
        "&url, QUrl *urlForLastAuthentication, bool "
        "allowAuthenticationReuse)': leans on "
        "'QNetworkAccessCache::releaseEntry(QByteArray const&)', which Qt's "
        "source does not mark for use from outside Qt and has no code for "
        "that could be taken.")

  @staticmethod
  def backendSupportedSchemes(*__, **_) -> Never:
    """
    Qt's 'QStringList QNetworkAccessManagerPrivate::backendSupportedSchemes()
    const': Qt's library has no name for it, and its code in Qt's source does
    not compile apart from its file: use of undeclared identifier
    'factoryData'.
    """
    raise NotImplementedError(
        "'QNetworkAccessManagerPrivate.backendSupportedSchemes' has no cute "
        "function yet. Qt's 'QStringList "
        "QNetworkAccessManagerPrivate::backendSupportedSchemes() const': "
        "Qt's library has no name for it, and its code in Qt's source does "
        "not compile apart from its file: use of undeclared identifier "
        "'factoryData'.")

  @staticmethod
  def cacheCredentials(*__, **_) -> Never:
    """
    Qt's 'void QNetworkAccessManagerPrivate::cacheCredentials(const QUrl
    &url, const QAuthenticator *auth)': cannot be called and cannot be called
    through the meta-object and cannot be copied: no header file has its
    code, Qt's source does not mark it or its class for use from outside Qt
    or writes it 'inline' or nowhere, and it is no signal, slot or invokable
    function giving back nothing, of a class built on QObject, and Qt's
    source has no code for it that could be told from the rest.
    """
    raise NotImplementedError(
        "'QNetworkAccessManagerPrivate.cacheCredentials' has no cute "
        "function yet. Qt's 'void "
        "QNetworkAccessManagerPrivate::cacheCredentials(const QUrl &url, "
        "const QAuthenticator *auth)': cannot be called and cannot be "
        "called through the meta-object and cannot be copied: no header "
        "file has its code, Qt's source does not mark it or its class for "
        "use from outside Qt or writes it 'inline' or nowhere, and it is no "
        "signal, slot or invokable function giving back nothing, of a class "
        "built on QObject, and Qt's source has no code for it that could be "
        "told from the rest.")

  @staticmethod
  def cacheProxyCredentials(*__, **_) -> Never:
    """
    Qt's 'void QNetworkAccessManagerPrivate::cacheProxyCredentials(const
    QNetworkProxy &proxy, const QAuthenticator *auth)': cannot be called and
    cannot be called through the meta-object and cannot be copied: no header
    file has its code, Qt's source does not mark it or its class for use from
    outside Qt or writes it 'inline' or nowhere, and it is no signal, slot or
    invokable function giving back nothing, of a class built on QObject, and
    Qt's source has no code for it that could be told from the rest.
    """
    raise NotImplementedError(
        "'QNetworkAccessManagerPrivate.cacheProxyCredentials' has no cute "
        "function yet. Qt's 'void "
        "QNetworkAccessManagerPrivate::cacheProxyCredentials(const "
        "QNetworkProxy &proxy, const QAuthenticator *auth)': cannot be "
        "called and cannot be called through the meta-object and cannot be "
        "copied: no header file has its code, Qt's source does not mark it "
        "or its class for use from outside Qt or writes it 'inline' or "
        "nowhere, and it is no signal, slot or invokable function giving "
        "back nothing, of a class built on QObject, and Qt's source has no "
        "code for it that could be told from the rest.")

  @staticmethod
  def clearAuthenticationCache(*__, **_) -> Never:
    """
    Qt's 'void QNetworkAccessManagerPrivate::clearAuthenticationCache(
    QNetworkAccessManager *manager)': leans on
    'QNetworkAccessCache::clear()', which Qt's source does not mark for use
    from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QNetworkAccessManagerPrivate.clearAuthenticationCache' has no "
        "cute function yet. Qt's 'void "
        "QNetworkAccessManagerPrivate::clearAuthenticationCache(QNetworkAcce"
        "ssManager *manager)': leans on 'QNetworkAccessCache::clear()', "
        "which Qt's source does not mark for use from outside Qt and has no "
        "code for that could be taken.")

  @staticmethod
  def ensureBackendPluginsLoaded(*__, **_) -> Never:
    """
    Qt's 'void QNetworkAccessManagerPrivate::ensureBackendPluginsLoaded()':
    Qt's library has no name for it, and its code in Qt's source does not
    compile apart from its file: use of undeclared identifier 'qnabfLoader'.
    """
    raise NotImplementedError(
        "'QNetworkAccessManagerPrivate.ensureBackendPluginsLoaded' has no "
        "cute function yet. Qt's 'void "
        "QNetworkAccessManagerPrivate::ensureBackendPluginsLoaded()': Qt's "
        "library has no name for it, and its code in Qt's source does not "
        "compile apart from its file: use of undeclared identifier "
        "'qnabfLoader'.")

  @staticmethod
  def fetchCachedCredentials(*__, **_) -> Never:
    """
    Qt's 'QNetworkAuthenticationCredential
    *QNetworkAccessManagerPrivate::fetchCachedCredentials(const QUrl &url,
    const QAuthenticator *auth)': cannot be called and cannot be called
    through the meta-object and cannot be copied: no header file has its
    code, Qt's source does not mark it or its class for use from outside Qt
    or writes it 'inline' or nowhere, and it is no signal, slot or invokable
    function giving back nothing, of a class built on QObject, and Qt's
    source has no code for it that could be told from the rest.
    """
    raise NotImplementedError(
        "'QNetworkAccessManagerPrivate.fetchCachedCredentials' has no cute "
        "function yet. Qt's 'QNetworkAuthenticationCredential "
        "*QNetworkAccessManagerPrivate::fetchCachedCredentials(const QUrl "
        "&url, const QAuthenticator *auth)': cannot be called and cannot be "
        "called through the meta-object and cannot be copied: no header "
        "file has its code, Qt's source does not mark it or its class for "
        "use from outside Qt or writes it 'inline' or nowhere, and it is no "
        "signal, slot or invokable function giving back nothing, of a class "
        "built on QObject, and Qt's source has no code for it that could be "
        "told from the rest.")

  @staticmethod
  def fetchCachedProxyCredentials(*__, **_) -> Never:
    """
    Qt's 'QNetworkAuthenticationCredential
    *QNetworkAccessManagerPrivate::fetchCachedProxyCredentials(const
    QNetworkProxy &proxy, const QAuthenticator *auth)': cannot be called and
    cannot be called through the meta-object and cannot be copied: no header
    file has its code, Qt's source does not mark it or its class for use from
    outside Qt or writes it 'inline' or nowhere, and it is no signal, slot or
    invokable function giving back nothing, of a class built on QObject, and
    Qt's source has no code for it that could be told from the rest.
    """
    raise NotImplementedError(
        "'QNetworkAccessManagerPrivate.fetchCachedProxyCredentials' has no "
        "cute function yet. Qt's 'QNetworkAuthenticationCredential "
        "*QNetworkAccessManagerPrivate::fetchCachedProxyCredentials(const "
        "QNetworkProxy &proxy, const QAuthenticator *auth)': cannot be "
        "called and cannot be called through the meta-object and cannot be "
        "copied: no header file has its code, Qt's source does not mark it "
        "or its class for use from outside Qt or writes it 'inline' or "
        "nowhere, and it is no signal, slot or invokable function giving "
        "back nothing, of a class built on QObject, and Qt's source has no "
        "code for it that could be told from the rest.")

  @staticmethod
  def findBackend(*__, **_) -> Never:
    """
    Qt's 'QNetworkAccessBackend
    *QNetworkAccessManagerPrivate::findBackend(QNetworkAccessManager::
    Operation op, const QNetworkRequest &request)': Qt's library has no name
    for it, and its code in Qt's source does not compile apart from its file:
    use of undeclared identifier 'factoryData'.
    """
    raise NotImplementedError(
        "'QNetworkAccessManagerPrivate.findBackend' has no cute function "
        "yet. Qt's 'QNetworkAccessBackend "
        "*QNetworkAccessManagerPrivate::findBackend(QNetworkAccessManager::O"
        "peration op, const QNetworkRequest &request)': Qt's library has no "
        "name for it, and its code in Qt's source does not compile apart "
        "from its file: use of undeclared identifier 'factoryData'.")

  @staticmethod
  def proxyAuthenticationRequired(*__, **_) -> Never:
    """
    Qt's 'void
    QNetworkAccessManagerPrivate::proxyAuthenticationRequired(const QUrl
    &url, const QNetworkProxy &proxy, bool synchronous, QAuthenticator
    *authenticator, QNetworkProxy *lastProxyAuthentication)': leans on
    'QNetworkAccessCache::releaseEntry(QByteArray const&)', which Qt's source
    does not mark for use from outside Qt and has no code for that could be
    taken.
    """
    raise NotImplementedError(
        "'QNetworkAccessManagerPrivate.proxyAuthenticationRequired' has no "
        "cute function yet. Qt's 'void "
        "QNetworkAccessManagerPrivate::proxyAuthenticationRequired(const "
        "QUrl &url, const QNetworkProxy &proxy, bool synchronous, "
        "QAuthenticator *authenticator, QNetworkProxy "
        "*lastProxyAuthentication)': leans on "
        "'QNetworkAccessCache::releaseEntry(QByteArray const&)', which Qt's "
        "source does not mark for use from outside Qt and has no code for "
        "that could be taken.")
