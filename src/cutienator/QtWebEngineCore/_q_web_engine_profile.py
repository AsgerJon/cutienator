"""
QWebEngineProfile binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtWebEngineCore/qwebengineprofile.h, Qt 6.12.0. Changes made here are
#  lost, save '_checkCallback', '_keepForQt', 'requestIconForIconURL',
#  'requestIconForPageURL', 'setCryptoModulePasswordFunction',
#  'setNotificationPresenter', written by hand on 2026-12-06, and
#  '_keepForResult' and '_checkWorld', written by hand on 2026-12-16, and
#  '__icon_side_ceiling__', '_refuseIconSize', written by hand on 2026-12-20,
#  and '_keepForQt', '_keepForResult', written by hand on 2026-12-24, and
#  'settings', 'scripts', 'setHttpAcceptLanguage', '_checkHeader', written by
#  hand on 2026-12-24, and 'clientCertificateStore', written by hand on
#  2026-12-24, and kept by hand; see bin/dev_tooling/by_hand.txt.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.keenum import Kee

from ..cute import CuteMixin, CuteNum, WAIT
from ..occult import Rituals
from ..QtCore import QList, QObject, QStringList
from . import QWebEnginePermission

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, Callable, Never, Optional, Tuple

  from ..QtCore import QByteArray, QMetaObject, QUrl
  from ..QtNetwork import QSslCertificate
  from . import QWebEngineClientCertificateStore, QWebEngineClientHints
  from . import QWebEngineCookieStore, QWebEngineDownloadRequest
  from . import QWebEngineExtensionManager, QWebEngineScriptCollection
  from . import QWebEngineSettings, QWebEngineUrlRequestInterceptor
  from . import QWebEngineUrlSchemeHandler
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QByteArray = WAIT['QByteArray']
  QUrl = WAIT['QUrl']
  QWebEngineDownloadRequest = WAIT['QWebEngineDownloadRequest']
  QWebEngineUrlRequestInterceptor = WAIT['QWebEngineUrlRequestInterceptor']
  QWebEngineUrlSchemeHandler = WAIT['QWebEngineUrlSchemeHandler']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QWebEngineProfile(QObject):
  """
  The cute side of Qt's QWebEngineProfile: a plain Python object standing in
  front of one C++ QWebEngineProfile.

  It is built on the cute 'QObject', as Qt's QWebEngineProfile is built on
  Qt's QObject, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QWebEngineProfile that has a ritual and that Python
  can call so far, 56 names in all: 'metaObject', 'tr', 'storageName',
  'isOffTheRecord', 'persistentStoragePath', 'setPersistentStoragePath',
  'cachePath', 'setCachePath', 'httpUserAgent', 'setHttpUserAgent',
  'httpCacheType', 'setHttpCacheType', 'setHttpAcceptLanguage',
  'httpAcceptLanguage', 'persistentCookiesPolicy',
  'setPersistentCookiesPolicy', 'persistentPermissionsPolicy',
  'setPersistentPermissionsPolicy', 'httpCacheMaximumSize',
  'setHttpCacheMaximumSize', 'cookieStore', 'setUrlRequestInterceptor',
  'clearAllVisitedLinks', 'clearVisitedLinks', 'visitedLinksContainsUrl',
  'settings', 'scripts', 'clientHints', 'urlSchemeHandler',
  'installUrlSchemeHandler', 'removeUrlScheme', 'removeUrlSchemeHandler',
  'removeAllUrlSchemeHandlers', 'clearHttpCache', 'setSpellCheckLanguages',
  'spellCheckLanguages', 'setSpellCheckEnabled', 'isSpellCheckEnabled',
  'downloadPath', 'setDownloadPath', 'isPushServiceEnabled',
  'setPushServiceEnabled', 'clientCertificateStore',
  'additionalTrustedCertificates', 'queryPermission', 'listAllPermissions',
  'listPermissionsForOrigin', 'listPermissionsForPermissionType',
  'extensionManager', 'defaultProfile', 'downloadRequested',
  'clearHttpCacheCompleted', 'requestIconForIconURL',
  'requestIconForPageURL', 'setCryptoModulePasswordFunction',
  'setNotificationPresenter'. It can be made from Python, in 3 ways; see
  '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *QWebEngineProfile::qt_metacast(const char *a0)': one of Qt's
    own inner workings.
  - Qt's 'int QWebEngineProfile::qt_metacall(QMetaObject::Call a0, int a1,
    void **a2)': one of Qt's own inner workings.
  - Qt's 'QWebEngineProfile::~QWebEngineProfile()': the destructor: Python
    never removes a C++ QWebEngineProfile.
  - Qt's 'std::function<void (std::unique_ptr<QWebEngineNotification>)>
    QWebEngineProfile::notificationPresenter()': gives a type Python has no
    way to take yet.

  What has no ritual
  ------------------

  4 of the 69 functions Qt declares: 2 not a gap; 2 forbidden.

  What to expect
  --------------

  - The C++ QWebEngineProfile is created at the first use, not by
    'QWebEngineProfile(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QWebEngineProfile.
  - Qt tells when it has removed the C++ QWebEngineProfile. Every call on the
    cute object, and every use of it as an argument, then raises
    'RuntimeError', and nothing reaches C++.
  - Each name of Qt's QWebEngineProfile that has no cute function yet,
    'notificationPresenter', holds a function that raises
    'NotImplementedError', and its docstring says why.
  - Qt's functions taking a function of C++ (std::function),
    'requestIconForIconURL', 'requestIconForPageURL',
    'setCryptoModulePasswordFunction', 'setNotificationPresenter', are
    written by hand, each on a ritual written by hand: any function of
    Python is taken, as 'profile.requestIconForIconURL(url, 32, lambda
    icon, iconUrl: ...)', and one Qt could not call with what it hands
    over is refused with 'TypeError' before C++. Python holds it exactly
    as long as Qt keeps it, and what it raises is raised where Python was,
    by 'Rituals.keepException'. Where Qt keeps the function, None is the
    empty function, which C++ writes as nullptr.
  """

  #  The enums Qt writes inside QWebEngineProfile, each a class in here as in
  #  C++, and the names Qt has for the combinations of its flags enums.

  class HttpCacheType(CuteNum):
    """
    The enum 'QWebEngineProfile::HttpCacheType' of Qt, with the 3 names Qt
    gives in it.
    """

    MemoryHttpCache = Kee[int](0)
    DiskHttpCache = Kee[int](1)
    NoCache = Kee[int](2)

  class PersistentCookiesPolicy(CuteNum):
    """
    The enum 'QWebEngineProfile::PersistentCookiesPolicy' of Qt, with the 4
    names Qt gives in it.
    """

    NoPersistentCookies = Kee[int](0)
    AllowPersistentCookies = Kee[int](1)
    ForcePersistentCookies = Kee[int](2)
    OnlyPersistentCookies = Kee[int](3)

  class PersistentPermissionsPolicy(CuteNum, scoped=True):
    """
    The enum 'QWebEngineProfile::PersistentPermissionsPolicy' of Qt, with the
    3 names Qt gives in it. C++ keeps these names inside the enum, so the
    class that holds the enum does not have them.
    """

    AskEveryTime = Kee[int](0)
    StoreInMemory = Kee[int](1)
    StoreOnDisk = Kee[int](2)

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
    Calls Qt's 'QString QWebEngineProfile::tr(const char *s, const char *c,
    int n)'.

    Qt's own words: https://doc.qt.io/qt-6/qwebengineprofile.html#tr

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
    #  QString QWebEngineProfile::tr(const char *s, const char *c, int n)
    return Rituals.callFrom(
        'QtWebEngineCore', 'ritual_ZN17QWebEngineProfile2trEPKcS1_i',
        CuteMixin._bytesOf(s), CuteMixin._bytesOf(c), n,
    )

  @staticmethod
  def defaultProfile() -> Optional[QWebEngineProfile]:
    """
    Calls Qt's 'QWebEngineProfile *QWebEngineProfile::defaultProfile()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwebengineprofile.html#defaultProfile

    Returns
    -------

    Optional[QWebEngineProfile]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QWebEngineProfile *QWebEngineProfile::defaultProfile()
    address = Rituals.callFrom(
        'QtWebEngineCore', 'ritual_ZN17QWebEngineProfile14defaultProfileEv',
    )
    return QWebEngineProfile._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QWebEngineProfile'
  #  The signals Qt declares in QWebEngineProfile, by name; 'MetaCute' makes
  #  each a 'Signal'.
  __qt_signals__ = ('downloadRequested', 'clearHttpCacheCompleted')

  #  A C++ QWebEngineProfile Python makes is of a Cute++ class, in which
  #  Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QWebEngineProfile'
  #  The most dots on a side of an icon asked for: Chromium makes the icon
  #  it has into a picture of exactly the size asked for, 4 bytes for each
  #  dot, whatever the size, before Qt reads it. 1024 (4 MB) is far more
  #  than the icons pages give (16 to 512). Written by hand on 2026-12-20.
  __icon_side_ceiling__ = 1024

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def metaObject(self) -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject *QWebEngineProfile::metaObject() const'.

    Qt's own words: https://doc.qt.io/qt-6/qwebengineprofile.html#metaObject

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *QWebEngineProfile::metaObject() const
    address = self.uglySide.call(
        'ritual_ZNK17QWebEngineProfile10metaObjectEv',
    )
    from ..QtCore import QMetaObject
    return QMetaObject._cuteAt(address)

  def storageName(self) -> str:
    """
    Calls Qt's 'QString QWebEngineProfile::storageName() const'.

    Qt's own words: https://doc.qt.io/qt-6/qwebengineprofile.html#storageName

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QWebEngineProfile::storageName() const
    return self.uglySide.call('ritual_ZNK17QWebEngineProfile11storageNameEv')

  def isOffTheRecord(self) -> bool:
    """
    Calls Qt's 'bool QWebEngineProfile::isOffTheRecord() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwebengineprofile.html#isOffTheRecord
    """
    #  bool QWebEngineProfile::isOffTheRecord() const
    return self.uglySide.call(
        'ritual_ZNK17QWebEngineProfile14isOffTheRecordEv',
    )

  def persistentStoragePath(self) -> str:
    """
    Calls Qt's 'QString QWebEngineProfile::persistentStoragePath() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwebengineprofile.html#persistentStoragePath

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QWebEngineProfile::persistentStoragePath() const
    return self.uglySide.call(
        'ritual_ZNK17QWebEngineProfile21persistentStoragePathEv',
    )

  def cachePath(self) -> str:
    """
    Calls Qt's 'QString QWebEngineProfile::cachePath() const'.

    Qt's own words: https://doc.qt.io/qt-6/qwebengineprofile.html#cachePath

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QWebEngineProfile::cachePath() const
    return self.uglySide.call('ritual_ZNK17QWebEngineProfile9cachePathEv')

  def httpUserAgent(self) -> str:
    """
    Calls Qt's 'QString QWebEngineProfile::httpUserAgent() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwebengineprofile.html#httpUserAgent

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QWebEngineProfile::httpUserAgent() const
    return self.uglySide.call(
        'ritual_ZNK17QWebEngineProfile13httpUserAgentEv',
    )

  def httpCacheType(self) -> HttpCacheType:
    """
    Calls Qt's 'HttpCacheType QWebEngineProfile::httpCacheType() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwebengineprofile.html#httpCacheType

    Returns
    -------

    HttpCacheType
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that 'HttpCacheType(number)'
      gives.
    """
    #  HttpCacheType QWebEngineProfile::httpCacheType() const
    return QWebEngineProfile.HttpCacheType(self.uglySide.call(
        'ritual_ZNK17QWebEngineProfile13httpCacheTypeEv',
    ))

  def httpAcceptLanguage(self) -> str:
    """
    Calls Qt's 'QString QWebEngineProfile::httpAcceptLanguage() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwebengineprofile.html#httpAcceptLanguage

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QWebEngineProfile::httpAcceptLanguage() const
    return self.uglySide.call(
        'ritual_ZNK17QWebEngineProfile18httpAcceptLanguageEv',
    )

  def persistentCookiesPolicy(self) -> PersistentCookiesPolicy:
    """
    Calls Qt's 'PersistentCookiesPolicy
    QWebEngineProfile::persistentCookiesPolicy() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwebengineprofile.html#persistentCookiesPolicy

    Returns
    -------

    PersistentCookiesPolicy
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that
      'PersistentCookiesPolicy(number)' gives.
    """
    #  PersistentCookiesPolicy QWebEngineProfile::persistentCookiesPolicy()
    #      const
    return QWebEngineProfile.PersistentCookiesPolicy(self.uglySide.call(
        'ritual_ZNK17QWebEngineProfile23persistentCookiesPolicyEv',
    ))

  def persistentPermissionsPolicy(self) -> PersistentPermissionsPolicy:
    """
    Calls Qt's 'PersistentPermissionsPolicy
    QWebEngineProfile::persistentPermissionsPolicy() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwebengineprofile.html#persistentPermissionsPolicy

    Returns
    -------

    PersistentPermissionsPolicy
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that
      'PersistentPermissionsPolicy(number)' gives.
    """
    #  PersistentPermissionsPolicy
    #      QWebEngineProfile::persistentPermissionsPolicy() const
    return QWebEngineProfile.PersistentPermissionsPolicy(self.uglySide.call(
        'ritual_ZNK17QWebEngineProfile27persistentPermissionsPolicyEv',
    ))

  def httpCacheMaximumSize(self) -> int:
    """
    Calls Qt's 'int QWebEngineProfile::httpCacheMaximumSize() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwebengineprofile.html#httpCacheMaximumSize
    """
    #  int QWebEngineProfile::httpCacheMaximumSize() const
    return self.uglySide.call(
        'ritual_ZNK17QWebEngineProfile20httpCacheMaximumSizeEv',
    )

  @overload(QUrl)
  def visitedLinksContainsUrl(self, url: QUrl) -> bool:
    """
    Calls Qt's 'bool QWebEngineProfile::visitedLinksContainsUrl(const QUrl
    &url) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwebengineprofile.html#visitedLinksContainsUrl

    Parameters
    ----------

    url : QUrl
      Passed on as a value: Qt reads the C++ QUrl, which stays Python's own.
    """
    #  bool QWebEngineProfile::visitedLinksContainsUrl(const QUrl &url) const
    return self.uglySide.call(
        'ritual_ZNK17QWebEngineProfile23visitedLinksContainsUrlERK4QUrl',
        self._valueOf(url),
    )

  def settings(self) -> Optional[QWebEngineSettings]:
    """
    Calls Qt's 'QWebEngineSettings *QWebEngineProfile::settings() const'.

    Qt's own words: https://doc.qt.io/qt-6/qwebengineprofile.html#settings

    Returns
    -------

    Optional[QWebEngineSettings]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QWebEngineSettings *QWebEngineProfile::settings() const
    from . import QWebEngineSettings
    return self._cuteOfOwn(
        QWebEngineSettings, 'ritual_ZNK17QWebEngineProfile8settingsEv')

  def scripts(self) -> Optional[QWebEngineScriptCollection]:
    """
    Calls Qt's 'QWebEngineScriptCollection *QWebEngineProfile::scripts()
    const'.

    Qt's own words: https://doc.qt.io/qt-6/qwebengineprofile.html#scripts

    Returns
    -------

    Optional[QWebEngineScriptCollection]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QWebEngineScriptCollection *QWebEngineProfile::scripts() const
    from . import QWebEngineScriptCollection
    return self._cuteOfOwn(
        QWebEngineScriptCollection,
        'ritual_ZNK17QWebEngineProfile7scriptsEv')

  def clientHints(self) -> Optional[QWebEngineClientHints]:
    """
    Calls Qt's 'QWebEngineClientHints *QWebEngineProfile::clientHints()
    const'.

    Qt's own words: https://doc.qt.io/qt-6/qwebengineprofile.html#clientHints

    Returns
    -------

    Optional[QWebEngineClientHints]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QWebEngineClientHints *QWebEngineProfile::clientHints() const
    address = self.uglySide.call(
        'ritual_ZNK17QWebEngineProfile11clientHintsEv',
    )
    from . import QWebEngineClientHints
    return QWebEngineClientHints._cuteAt(address)

  @overload(QByteArray)
  def urlSchemeHandler(
      self,
      scheme: QByteArray,
  ) -> Optional[QWebEngineUrlSchemeHandler]:
    """
    Calls Qt's 'const QWebEngineUrlSchemeHandler
    *QWebEngineProfile::urlSchemeHandler(const QByteArray &a0) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwebengineprofile.html#urlSchemeHandler

    Parameters
    ----------

    scheme : QByteArray
      Passed on as a value: Qt reads the C++ QByteArray, which stays Python's
      own.

    Returns
    -------

    Optional[QWebEngineUrlSchemeHandler]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QWebEngineUrlSchemeHandler
    #      *QWebEngineProfile::urlSchemeHandler(const QByteArray &a0) const
    address = self.uglySide.call(
        'ritual_ZNK17QWebEngineProfile16urlSchemeHandlerERK10QByteArray',
        self._valueOf(scheme),
    )
    from . import QWebEngineUrlSchemeHandler
    return QWebEngineUrlSchemeHandler._cuteAt(address)

  def spellCheckLanguages(self) -> QStringList:
    """
    Calls Qt's 'QStringList QWebEngineProfile::spellCheckLanguages() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwebengineprofile.html#spellCheckLanguages

    Returns
    -------

    QStringList
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QStringList QWebEngineProfile::spellCheckLanguages() const
    address = self.uglySide.call(
        'ritual_ZNK17QWebEngineProfile19spellCheckLanguagesEv',
    )
    return QStringList._cuteOwning(address)

  def isSpellCheckEnabled(self) -> bool:
    """
    Calls Qt's 'bool QWebEngineProfile::isSpellCheckEnabled() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwebengineprofile.html#isSpellCheckEnabled
    """
    #  bool QWebEngineProfile::isSpellCheckEnabled() const
    return self.uglySide.call(
        'ritual_ZNK17QWebEngineProfile19isSpellCheckEnabledEv',
    )

  def downloadPath(self) -> str:
    """
    Calls Qt's 'QString QWebEngineProfile::downloadPath() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwebengineprofile.html#downloadPath

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QWebEngineProfile::downloadPath() const
    return self.uglySide.call(
        'ritual_ZNK17QWebEngineProfile12downloadPathEv',
    )

  def isPushServiceEnabled(self) -> bool:
    """
    Calls Qt's 'bool QWebEngineProfile::isPushServiceEnabled() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwebengineprofile.html#isPushServiceEnabled
    """
    #  bool QWebEngineProfile::isPushServiceEnabled() const
    return self.uglySide.call(
        'ritual_ZNK17QWebEngineProfile20isPushServiceEnabledEv',
    )

  def additionalTrustedCertificates(self) -> QList[QSslCertificate]:
    """
    Calls Qt's 'QList<QSslCertificate>
    QWebEngineProfile::additionalTrustedCertificates() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwebengineprofile.html

    Returns
    -------

    QList[QSslCertificate]
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QList<QSslCertificate>
    #      QWebEngineProfile::additionalTrustedCertificates() const
    address = self.uglySide.call(
        'ritual_ZNK17QWebEngineProfile29additionalTrustedCertificatesEv',
    )
    from ..QtNetwork import QSslCertificate
    return QList[QSslCertificate]._cuteOwning(address)

  @overload(QUrl, QWebEnginePermission.PermissionType)
  def queryPermission(
      self,
      securityOrigin: QUrl,
      permissionType: QWebEnginePermission.PermissionType,
  ) -> QWebEnginePermission:
    """
    Calls Qt's 'QWebEnginePermission QWebEngineProfile::queryPermission(const
    QUrl &securityOrigin, QWebEnginePermission::PermissionType
    permissionType) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwebengineprofile.html#queryPermission

    Parameters
    ----------

    securityOrigin : QUrl
      Passed on as a value: Qt reads the C++ QUrl, which stays Python's own.

    permissionType : QWebEnginePermission.PermissionType
      Passed on as its number.

    Returns
    -------

    QWebEnginePermission
      A new cute QWebEnginePermission around the copy Qt gave back. Python
      owns it.
    """
    #  QWebEnginePermission QWebEngineProfile::queryPermission(const QUrl
    #      &securityOrigin, QWebEnginePermission::PermissionType
    #      permissionType) const
    address = self.uglySide.call(
        'ritual_ZNK17QWebEngineProfile15queryPermissionERK4QUrlN20QWebEngin'
        'ePermission14PermissionTypeE',
        self._valueOf(securityOrigin), permissionType.value,
    )
    return QWebEnginePermission._cuteOwning(address)

  def listAllPermissions(self) -> QList[QWebEnginePermission]:
    """
    Calls Qt's 'QList<QWebEnginePermission>
    QWebEngineProfile::listAllPermissions() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwebengineprofile.html#listAllPermissions

    Returns
    -------

    QList[QWebEnginePermission]
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QList<QWebEnginePermission> QWebEngineProfile::listAllPermissions()
    #      const
    address = self.uglySide.call(
        'ritual_ZNK17QWebEngineProfile18listAllPermissionsEv',
    )
    return QList[QWebEnginePermission]._cuteOwning(address)

  @overload(QUrl)
  def listPermissionsForOrigin(
      self,
      securityOrigin: QUrl,
  ) -> QList[QWebEnginePermission]:
    """
    Calls Qt's 'QList<QWebEnginePermission>
    QWebEngineProfile::listPermissionsForOrigin(const QUrl &securityOrigin)
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwebengineprofile.html#listPermissionsForOrigin

    Parameters
    ----------

    securityOrigin : QUrl
      Passed on as a value: Qt reads the C++ QUrl, which stays Python's own.

    Returns
    -------

    QList[QWebEnginePermission]
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QList<QWebEnginePermission>
    #      QWebEngineProfile::listPermissionsForOrigin(const QUrl
    #      &securityOrigin) const
    address = self.uglySide.call(
        'ritual_ZNK17QWebEngineProfile24listPermissionsForOriginERK4QUrl',
        self._valueOf(securityOrigin),
    )
    return QList[QWebEnginePermission]._cuteOwning(address)

  @overload(QWebEnginePermission.PermissionType)
  def listPermissionsForPermissionType(
      self,
      permissionType: QWebEnginePermission.PermissionType,
  ) -> QList[QWebEnginePermission]:
    """
    Calls Qt's 'QList<QWebEnginePermission>
    QWebEngineProfile::listPermissionsForPermissionType(
    QWebEnginePermission::PermissionType permissionType) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwebengineprofile.html

    Parameters
    ----------

    permissionType : QWebEnginePermission.PermissionType
      Passed on as its number.

    Returns
    -------

    QList[QWebEnginePermission]
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QList<QWebEnginePermission>
    #      QWebEngineProfile::listPermissionsForPermissionType(
    #      QWebEnginePermission::PermissionType permissionType) const
    address = self.uglySide.call(
        'ritual_ZNK17QWebEngineProfile32listPermissionsForPermissionTypeEN2'
        '0QWebEnginePermission14PermissionTypeE',
        permissionType.value,
    )
    return QList[QWebEnginePermission]._cuteOwning(address)

  def extensionManager(self) -> Optional[QWebEngineExtensionManager]:
    """
    Calls Qt's 'QWebEngineExtensionManager
    *QWebEngineProfile::extensionManager() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwebengineprofile.html#extensionManager

    Returns
    -------

    Optional[QWebEngineExtensionManager]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QWebEngineExtensionManager *QWebEngineProfile::extensionManager()
    #      const
    address = self.uglySide.call(
        'ritual_ZNK17QWebEngineProfile16extensionManagerEv',
    )
    from . import QWebEngineExtensionManager
    return QWebEngineExtensionManager._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(str)
  def setPersistentStoragePath(self, path: str) -> None:
    """
    Calls Qt's 'void QWebEngineProfile::setPersistentStoragePath(const
    QString &path)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwebengineprofile.html#setPersistentStoragePath

    Parameters
    ----------

    path : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void QWebEngineProfile::setPersistentStoragePath(const QString &path)
    self.uglySide.call(
        'ritual_ZN17QWebEngineProfile24setPersistentStoragePathERK7QString',
        path,
    )

  @overload(str)
  def setCachePath(self, path: str) -> None:
    """
    Calls Qt's 'void QWebEngineProfile::setCachePath(const QString &path)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwebengineprofile.html#setCachePath

    Parameters
    ----------

    path : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void QWebEngineProfile::setCachePath(const QString &path)
    self.uglySide.call(
        'ritual_ZN17QWebEngineProfile12setCachePathERK7QString', path,
    )

  @overload(str)
  def setHttpUserAgent(self, userAgent: str) -> None:
    """
    Calls Qt's 'void QWebEngineProfile::setHttpUserAgent(const QString
    &userAgent)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwebengineprofile.html#setHttpUserAgent

    Parameters
    ----------

    userAgent : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void QWebEngineProfile::setHttpUserAgent(const QString &userAgent)
    self.uglySide.call(
        'ritual_ZN17QWebEngineProfile16setHttpUserAgentERK7QString',
        userAgent,
    )

  @overload(HttpCacheType)
  def setHttpCacheType(self, httpCacheType: HttpCacheType) -> None:
    """
    Calls Qt's 'void
    QWebEngineProfile::setHttpCacheType(QWebEngineProfile::HttpCacheType
    a0)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwebengineprofile.html#setHttpCacheType

    Parameters
    ----------

    httpCacheType : HttpCacheType
      Passed on as its number.
    """
    #  void QWebEngineProfile::setHttpCacheType(QWebEngineProfile::
    #      HttpCacheType a0)
    self.uglySide.call(
        'ritual_ZN17QWebEngineProfile16setHttpCacheTypeENS_13HttpCacheTypeE',
        httpCacheType.value,
    )

  @overload(str)
  def setHttpAcceptLanguage(self, httpAcceptLanguage: str) -> None:
    """
    Calls Qt's 'void QWebEngineProfile::setHttpAcceptLanguage(const QString
    &httpAcceptLanguage)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwebengineprofile.html#setHttpAcceptLanguage

    Parameters
    ----------

    httpAcceptLanguage : str
      Passed on as it is: a QString is made of it for the call.

    Raises
    ------

    ValueError
      It holds the end of a line or a zero, which no header may: Chromium
      ends the program with the next request.
    """
    QWebEngineProfile._checkHeader(httpAcceptLanguage)
    #  void QWebEngineProfile::setHttpAcceptLanguage(const QString
    #      &httpAcceptLanguage)
    self.uglySide.call(
        'ritual_ZN17QWebEngineProfile21setHttpAcceptLanguageERK7QString',
        httpAcceptLanguage,
    )

  @overload(PersistentCookiesPolicy)
  def setPersistentCookiesPolicy(
      self,
      newPersistentCookiesPolicy: PersistentCookiesPolicy,
  ) -> None:
    """
    Calls Qt's 'void
    QWebEngineProfile::setPersistentCookiesPolicy(QWebEngineProfile::
    PersistentCookiesPolicy a0)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwebengineprofile.html#setPersistentCookiesPolicy

    Parameters
    ----------

    newPersistentCookiesPolicy : PersistentCookiesPolicy
      Passed on as its number.
    """
    #  void QWebEngineProfile::setPersistentCookiesPolicy(QWebEngineProfile::
    #      PersistentCookiesPolicy a0)
    self.uglySide.call(
        'ritual_ZN17QWebEngineProfile26setPersistentCookiesPolicyENS_23Pers'
        'istentCookiesPolicyE',
        newPersistentCookiesPolicy.value,
    )

  @overload(PersistentPermissionsPolicy)
  def setPersistentPermissionsPolicy(
      self,
      newPersistentPermissionsPolicy: PersistentPermissionsPolicy,
  ) -> None:
    """
    Calls Qt's 'void
    QWebEngineProfile::setPersistentPermissionsPolicy(QWebEngineProfile::
    PersistentPermissionsPolicy a0)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwebengineprofile.html

    Parameters
    ----------

    newPersistentPermissionsPolicy : PersistentPermissionsPolicy
      Passed on as its number.
    """
    #  void QWebEngineProfile::setPersistentPermissionsPolicy(
    #      QWebEngineProfile::PersistentPermissionsPolicy a0)
    self.uglySide.call(
        'ritual_ZN17QWebEngineProfile30setPersistentPermissionsPolicyENS_27'
        'PersistentPermissionsPolicyE',
        newPersistentPermissionsPolicy.value,
    )

  @overload(int)
  def setHttpCacheMaximumSize(self, maxSize: int) -> None:
    """
    Calls Qt's 'void QWebEngineProfile::setHttpCacheMaximumSize(int
    maxSize)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwebengineprofile.html#setHttpCacheMaximumSize

    Parameters
    ----------

    maxSize : int
      Passed on as it is.
    """
    #  void QWebEngineProfile::setHttpCacheMaximumSize(int maxSize)
    self.uglySide.call(
        'ritual_ZN17QWebEngineProfile23setHttpCacheMaximumSizeEi', maxSize,
    )

  @overload(QWebEngineUrlRequestInterceptor)
  @overload(NoneType)
  def setUrlRequestInterceptor(
      self,
      interceptor: Optional[QWebEngineUrlRequestInterceptor],
  ) -> None:
    """
    Calls Qt's 'void QWebEngineProfile::setUrlRequestInterceptor(
    QWebEngineUrlRequestInterceptor *interceptor)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwebengineprofile.html#setUrlRequestInterceptor

    Parameters
    ----------

    interceptor : Optional[QWebEngineUrlRequestInterceptor]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QWebEngineProfile::setUrlRequestInterceptor(
    #      QWebEngineUrlRequestInterceptor *interceptor)
    self.uglySide.call(
        'ritual_ZN17QWebEngineProfile24setUrlRequestInterceptorEP31QWebEngi'
        'neUrlRequestInterceptor',
        self._addressOf(interceptor),
    )

  @overload(QStringList)
  def setSpellCheckLanguages(self, languages: QStringList) -> None:
    """
    Calls Qt's 'void QWebEngineProfile::setSpellCheckLanguages(const
    QStringList &languages)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwebengineprofile.html#setSpellCheckLanguages

    Parameters
    ----------

    languages : QStringList
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.
    """
    #  void QWebEngineProfile::setSpellCheckLanguages(const QStringList
    #      &languages)
    self.uglySide.call(
        'ritual_ZN17QWebEngineProfile22setSpellCheckLanguagesERK5QListI7QSt'
        'ringE',
        self._valueOf(languages),
    )

  @overload(bool)
  def setSpellCheckEnabled(self, enabled: bool) -> None:
    """
    Calls Qt's 'void QWebEngineProfile::setSpellCheckEnabled(bool enabled)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwebengineprofile.html#setSpellCheckEnabled

    Parameters
    ----------

    enabled : bool
      Passed on as it is.
    """
    #  void QWebEngineProfile::setSpellCheckEnabled(bool enabled)
    self.uglySide.call(
        'ritual_ZN17QWebEngineProfile20setSpellCheckEnabledEb', enabled,
    )

  @overload(str)
  def setDownloadPath(self, path: str) -> None:
    """
    Calls Qt's 'void QWebEngineProfile::setDownloadPath(const QString
    &path)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwebengineprofile.html#setDownloadPath

    Parameters
    ----------

    path : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void QWebEngineProfile::setDownloadPath(const QString &path)
    self.uglySide.call(
        'ritual_ZN17QWebEngineProfile15setDownloadPathERK7QString', path,
    )

  @overload(bool)
  def setPushServiceEnabled(self, enabled: bool) -> None:
    """
    Calls Qt's 'void QWebEngineProfile::setPushServiceEnabled(bool enabled)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwebengineprofile.html#setPushServiceEnabled

    Parameters
    ----------

    enabled : bool
      Passed on as it is.
    """
    #  void QWebEngineProfile::setPushServiceEnabled(bool enabled)
    self.uglySide.call(
        'ritual_ZN17QWebEngineProfile21setPushServiceEnabledEb', enabled,
    )

  @staticmethod
  def _checkCallback(
      function: Any,
      name: str,
      count: int,
      qtName: str,
  ) -> None:
    """
    Refuses, before C++, a function Qt could not call with the arguments
    it hands over. Written by hand, for the functions of QtWebEngineCore
    that take a function of C++ (std::function): 'requestIconForPageURL',
    'requestIconForIconURL', 'setCryptoModulePasswordFunction' and
    'setNotificationPresenter' here, 'findText', 'toHtml' and
    'toPlainText' of QWebEnginePage, and 'setCookieFilter' of
    QWebEngineCookieStore.

    Any callable of Python is taken that can be called with 'count'
    arguments. One whose parameters Python cannot read is taken as it is.

    Parameters
    ----------

    function : Any
      What the program gave.

    name : str
      The name of the argument, for the message.

    count : int
      How many arguments Qt hands the function.

    qtName : str
      Qt's function, for the message, as 'QWebEnginePage::toHtml'.

    Raises
    ------

    TypeException
      'function' cannot be called.

    TypeError
      'function' cannot be called with 'count' arguments, which the C++
      compiler refuses for a functor of C++.
    """
    #  Brought in here: ClassGenerator keeps a function written by hand,
    #  and not a line at the top of the file bringing in for it.
    import inspect
    from collections.abc import Callable
    from worktoy.waitaminute import TypeException
    if not callable(function):
      raise TypeException(name, function, Callable)
    try:
      signature = inspect.signature(function)
    except (TypeError, ValueError):
      #  A callable Python cannot read the parameters of is taken as it is.
      return
    try:
      signature.bind(*range(count))
    except TypeError as typeError:
      infoSpec = """Qt's '%s' calls the function with %d arguments, and
      %r cannot be called so: %s."""
      info = infoSpec % (qtName, count, function, typeError)
      raise TypeError(' '.join(info.split())) from typeError

  @staticmethod
  def _checkHeader(value: str, name: Optional[bytes] = None) -> None:
    """
    Refuses a header Chromium ends the program for ('CHECK' of its
    'HttpRequestHeaders'). Written by hand on 2026-12-24 (the ledger's P267).

    Parameters
    ----------

    value : str
      What the header says.

    name : Optional[bytes]
      Its name. None for one Qt names.

    Raises
    ------

    ValueError
      The value holds the end of a line or a zero. Or the name is empty, or
      holds anything but the letters, numbers and signs HTTP has for one.
    """
    import re
    if name is not None and not re.match(
        rb"[-!#$%&'*+.^_`|~0-9A-Za-z]+\Z", name):
      infoSpec = """No header of HTTP has the name %r: it is made of letters,
      numbers and a few signs, as 'X-My-Name'."""
      raise ValueError(' '.join((infoSpec % (name,)).split()))
    if any(one in value for one in '\0\r\n'):
      infoSpec = """A header of HTTP is one line, and %r holds the end of
      one, or a zero."""
      raise ValueError(' '.join((infoSpec % (value,)).split()))

  @staticmethod
  def _keepForQt(
      function: Callable,
      failing: Any,
      shape: Tuple[Any, ...],
      run: Callable,
      dropped: Optional[Callable] = None,
  ) -> Any:
    """
    Hands Qt a function of Python to keep, through a ritual written by
    hand that 'run' calls, and gives what 'run' gives. Written by hand,
    for the functions of QtWebEngineCore that take a function of C++
    (std::function); see '_checkCallback'.

    'run' is called with three numbers, which it hands its ritual: the
    address of a function of C that calls 'function', the address of one
    that lets go of it, and a key. The ritual puts them into a functor of
    C++, which Qt keeps and copies as it sees fit. Qt calling a copy calls
    'function' with what the functor hands over after the key. When the
    last copy goes, 'function' is let go: Python holds it exactly as long
    as Qt may call it. What it raises is kept by 'Rituals.keepException',
    which raises it where Python was, and Qt is told 'failing'. While an
    exception is kept that is still to be raised, 'function' is not
    called, and Qt is told 'failing' at once.

    Parameters
    ----------

    function : Callable
      What Qt is to call, with the numbers and addresses the functor
      hands over, which it turns into what the function of the program
      takes.

    failing : Any
      What Qt is told where the function raised: False, or None for a
      functor giving nothing.

    shape : Tuple[Any, ...]
      The types of C of the function, as ctypes names them: what it gives,
      None for nothing, then what the functor hands it after the key.

    run : Callable
      Calls the ritual with the three numbers.

    dropped : Optional[Callable]
      Called as 'function' is let go.

    Raises
    ------

    NotImplementedError
      This machine has no such ritual. Nothing is kept then.
    """
    #  Brought in here: ClassGenerator keeps a function written by hand,
    #  and not a line at the top of the file bringing in for it.
    import ctypes
    import itertools
    import sys
    state = globals().get('__kept_for_qt__', None)
    if state is None:
      #  Made once and kept by the module, as C++ holds only addresses:
      #  each function by its key, with what Qt is told where it raises;
      #  the function of Python every functor calls; the function of C
      #  every functor lets go by; a function of C around the first for
      #  each shape; and the next key.
      waiting = dict()

      def call(key: int, *handed: Any) -> Any:
        """Calls the function kept under a key, for Qt."""
        kept, told = waiting[key][:2]
        if Rituals.hasKeptException():
          return told
        try:
          return kept(*handed)
        except BaseException as exception:
          Rituals.keepException(exception)
          return told

      def drop(key: int) -> None:
        """Lets go of the function kept under a key, for Qt."""
        held = waiting.pop(key, None)
        if held is not None and held[2] is not None and (
            not sys.is_finalizing()):
          held[2]()

      state = (
          waiting, call, ctypes.CFUNCTYPE(None, ctypes.c_void_p)(drop),
          dict(), itertools.count(1),
      )
      #  Of two threads asking at once, the second takes what the first
      #  made.
      state = globals().setdefault('__kept_for_qt__', state)
    waiting, call, drop, shapes, keys = state
    if shape not in shapes:
      shapes.setdefault(shape, ctypes.CFUNCTYPE(
          shape[0], ctypes.c_void_p, *shape[1:])(call))
    key = next(keys)
    waiting[key] = (function, failing, dropped)
    try:
      return run(
          ctypes.cast(shapes[shape], ctypes.c_void_p).value,
          ctypes.cast(drop, ctypes.c_void_p).value, key)
    except NotImplementedError:
      #  No ritual here: Qt took nothing, and never lets go of it. Such a
      #  ritual calls no function of Python while it runs, so nothing else
      #  raises this. Anything else raised once the ritual ran leaves the
      #  function kept: Qt holds the functor.
      waiting.pop(key, None)
      raise

  @staticmethod
  def _keepForResult(
      function: Callable,
      qtName: str,
      cls: type,
      run: Callable,
      page: Any = None,
  ) -> None:
    """
    Hands Qt a function of Python it calls once, with a QVariant or a
    QByteArray: the callback of 'runJavaScript' and of 'printToPdf' in
    QWebEnginePage, QWebEngineFrame and QWebEngineView. Written by hand on
    2026-12-16; see '_checkCallback' and '_keepForQt', which do the work.

    Parameters
    ----------

    function : Callable
      What the program gave: called with a copy of the result, Python's own.

    qtName : str
      Qt's function, for the message, as 'QWebEnginePage::printToPdf'.

    cls : type
      QVariant or QByteArray, the class of the result.

    run : Callable
      Calls the ritual with the three numbers '_keepForQt' gives it.

    page : Any
      The page, or the view that shows it, where Qt may let go of the
      function and never call it, as with a page it cannot print: the
      function is handed an empty result then, as long as that is there. By
      hand on 2026-12-24 (the ledger's P261).

    Raises
    ------

    TypeException
      'function' cannot be called.

    TypeError
      'function' cannot be called with one argument. Nothing reaches C++
      then.
    """
    import ctypes
    import weakref
    from ..QtCore import QTimer, QVariant
    QWebEngineProfile._checkCallback(function, 'resultCallback', 1, qtName)
    answered, seen = [], None if page is None else weakref.ref(page)
    if cls is QVariant:
      copying = 'ritual_ZN8QVariantC1ERKS_'
    else:
      copying = 'ritual_ZN10QByteArrayC1ERKS_'

    def handed(result: int) -> None:
      """Hands the callback a copy of the result Qt hands the functor."""
      answered.append(True)
      function(cls._cuteOwning(Rituals.callFrom('QtCore', copying, result)))

    def dropped() -> None:
      """Has the callback handed an empty result where Qt never called it,
      by the next round of the loop, unless the page goes before."""
      held = None if seen is None else seen()
      if not answered and held is not None and not held.uglySide.isGone():
        QTimer.singleShot(0, held, lambda: function(cls()))

    QWebEngineProfile._keepForQt(
        handed, None, (None, ctypes.c_void_p), run, dropped)

  @staticmethod
  def _checkWorld(worldId: int) -> None:
    """
    Refuses a number of a world of scripts Qt does not take, before Qt is
    called or a function of Python is kept for a script that never runs.
    Written by hand on 2026-12-16, for 'runJavaScript' of QWebEnginePage
    and QWebEngineFrame; on 2026-12-20 held to 0 to 255, and called by
    every function taking a world. Qt's words say "Must be between 0 and
    256" (QWebEngineScript::worldId), but QWebEngineScript keeps the
    world in 8 bits: 256 became 0, the page's own world, and 300 became
    44. Qt hands the number of 'runJavaScript' to Chromium unchecked,
    whose process of the page refuses one from 2 ** 29 up.

    Parameters
    ----------

    worldId : int
      What the program gave.

    Raises
    ------

    OverflowError
      'worldId' is below 0 or above 2 ** 32 - 1.

    ValueError
      'worldId' is above 255.
    """
    if not 0 <= worldId < 2 ** 32:
      infoSpec = """The number of a world of scripts is from 0 to %d, and
      %d is not."""
      info = infoSpec % (2 ** 32 - 1, worldId)
      raise OverflowError(' '.join(info.split()))
    if worldId > 255:
      infoSpec = """Qt takes a world of scripts from 0 to 255 (its
      'QWebEngineScript.ScriptWorldId' or one of the program's own; a
      script keeps it in 8 bits), not %d."""
      raise ValueError(' '.join((infoSpec % worldId).split()))

  @classmethod
  def _refuseIconSize(cls, desiredSizeInPixel: int, function: str) -> None:
    """
    Refuses a size of icon over '__icon_side_ceiling__', or below 0,
    before 'function' hands it to Qt. Written by hand on 2026-12-20:
    Chromium makes the icon it has into a picture of exactly that many
    dots a side before Qt reads it, and stops the program where it cannot
    make the picture (a size below 0). 0 asks for the largest icon the
    profile has, as it is.

    Raises
    ------

    ValueError
      'desiredSizeInPixel' is below 0 or above '__icon_side_ceiling__'.
    """
    ceiling = cls.__icon_side_ceiling__
    if not 0 <= desiredSizeInPixel <= ceiling:
      infoSpec = """Qt's 'QWebEngineProfile::%s' takes a size of icon
      from 0 (the largest the profile has) to %d dots a side, not %d:
      Chromium makes the icon into a picture of that size first."""
      info = infoSpec % (function, ceiling, desiredSizeInPixel)
      raise ValueError(' '.join(info.split()))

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
    Calls Qt's 'QWebEngineProfile::QWebEngineProfile(QObject *parent)' at
    once: Qt watches the object from then on.

    Qt's own words:
    https://doc.qt.io/qt-6/qwebengineprofile.html#QWebEngineProfile

    Parameters
    ----------

    parent : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.
    """
    #  QWebEngineProfile::QWebEngineProfile(QObject *parent)
    self._noteCreation(QWebEngineProfile, lambda: Rituals.callFrom(
        'QtWebEngineCore', 'ritual_ZN17QWebEngineProfileC1EP7QObject',
        self._addressOf(parent),
    ))

  @overload(str)
  @overload(str, QObject)
  @overload(str, NoneType)
  def __init__(self, name: str, parent: Optional[QObject] = None) -> None:
    """
    Calls Qt's 'QWebEngineProfile::QWebEngineProfile(const QString &name,
    QObject *parent)' at once: Qt watches the object from then on.

    Qt's own words:
    https://doc.qt.io/qt-6/qwebengineprofile.html#QWebEngineProfile

    Parameters
    ----------

    name : str
      Passed on as it is: a QString is made of it for the call.

    parent : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.
    """
    #  QWebEngineProfile::QWebEngineProfile(const QString &name, QObject
    #      *parent)
    self._noteCreation(QWebEngineProfile, lambda: Rituals.callFrom(
        'QtWebEngineCore',
        'ritual_ZN17QWebEngineProfileC1ERK7QStringP7QObject',
        name, self._addressOf(parent),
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

  def cookieStore(self) -> Optional[QWebEngineCookieStore]:
    """
    Calls Qt's 'QWebEngineCookieStore *QWebEngineProfile::cookieStore()'.

    Qt's own words: https://doc.qt.io/qt-6/qwebengineprofile.html#cookieStore

    Returns
    -------

    Optional[QWebEngineCookieStore]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QWebEngineCookieStore *QWebEngineProfile::cookieStore()
    address = self.uglySide.call(
        'ritual_ZN17QWebEngineProfile11cookieStoreEv',
    )
    from . import QWebEngineCookieStore
    return QWebEngineCookieStore._cuteAt(address)

  def clearAllVisitedLinks(self) -> None:
    """
    Calls Qt's 'void QWebEngineProfile::clearAllVisitedLinks()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwebengineprofile.html#clearAllVisitedLinks
    """
    #  void QWebEngineProfile::clearAllVisitedLinks()
    self.uglySide.call(
        'ritual_ZN17QWebEngineProfile20clearAllVisitedLinksEv',
    )

  @overload(QList[QUrl])
  def clearVisitedLinks(self, urls: QList[QUrl]) -> None:
    """
    Calls Qt's 'void QWebEngineProfile::clearVisitedLinks(const QList<QUrl>
    &urls)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwebengineprofile.html#clearVisitedLinks

    Parameters
    ----------

    urls : QList[QUrl]
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.
    """
    #  void QWebEngineProfile::clearVisitedLinks(const QList<QUrl> &urls)
    self.uglySide.call(
        'ritual_ZN17QWebEngineProfile17clearVisitedLinksERK5QListI4QUrlE',
        self._valueOf(urls),
    )

  @overload(QByteArray, QWebEngineUrlSchemeHandler)
  @overload(QByteArray, NoneType)
  def installUrlSchemeHandler(
      self,
      scheme: QByteArray,
      handler: Optional[QWebEngineUrlSchemeHandler],
  ) -> None:
    """
    Calls Qt's 'void QWebEngineProfile::installUrlSchemeHandler(const
    QByteArray &scheme, QWebEngineUrlSchemeHandler *a1)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwebengineprofile.html#installUrlSchemeHandler

    Parameters
    ----------

    scheme : QByteArray
      Passed on as a value: Qt reads the C++ QByteArray, which stays Python's
      own.

    handler : Optional[QWebEngineUrlSchemeHandler]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QWebEngineProfile::installUrlSchemeHandler(const QByteArray
    #      &scheme, QWebEngineUrlSchemeHandler *a1)
    self.uglySide.call(
        'ritual_ZN17QWebEngineProfile23installUrlSchemeHandlerERK10QByteArr'
        'ayP26QWebEngineUrlSchemeHandler',
        self._valueOf(scheme), self._addressOf(handler),
    )

  @overload(QByteArray)
  def removeUrlScheme(self, scheme: QByteArray) -> None:
    """
    Calls Qt's 'void QWebEngineProfile::removeUrlScheme(const QByteArray
    &scheme)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwebengineprofile.html#removeUrlScheme

    Parameters
    ----------

    scheme : QByteArray
      Passed on as a value: Qt reads the C++ QByteArray, which stays Python's
      own.
    """
    #  void QWebEngineProfile::removeUrlScheme(const QByteArray &scheme)
    self.uglySide.call(
        'ritual_ZN17QWebEngineProfile15removeUrlSchemeERK10QByteArray',
        self._valueOf(scheme),
    )

  @overload(QWebEngineUrlSchemeHandler)
  @overload(NoneType)
  def removeUrlSchemeHandler(
      self,
      handler: Optional[QWebEngineUrlSchemeHandler],
  ) -> None:
    """
    Calls Qt's 'void
    QWebEngineProfile::removeUrlSchemeHandler(QWebEngineUrlSchemeHandler
    *a0)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwebengineprofile.html#removeUrlSchemeHandler

    Parameters
    ----------

    handler : Optional[QWebEngineUrlSchemeHandler]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QWebEngineProfile::removeUrlSchemeHandler(
    #      QWebEngineUrlSchemeHandler *a0)
    self.uglySide.call(
        'ritual_ZN17QWebEngineProfile22removeUrlSchemeHandlerEP26QWebEngine'
        'UrlSchemeHandler',
        self._addressOf(handler),
    )

  def removeAllUrlSchemeHandlers(self) -> None:
    """
    Calls Qt's 'void QWebEngineProfile::removeAllUrlSchemeHandlers()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwebengineprofile.html#removeAllUrlSchemeHandlers
    """
    #  void QWebEngineProfile::removeAllUrlSchemeHandlers()
    self.uglySide.call(
        'ritual_ZN17QWebEngineProfile26removeAllUrlSchemeHandlersEv',
    )

  def clearHttpCache(self) -> None:
    """
    Calls Qt's 'void QWebEngineProfile::clearHttpCache()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwebengineprofile.html#clearHttpCache
    """
    #  void QWebEngineProfile::clearHttpCache()
    self.uglySide.call('ritual_ZN17QWebEngineProfile14clearHttpCacheEv')

  def clientCertificateStore(
      self,
  ) -> Optional[QWebEngineClientCertificateStore]:
    """
    Calls Qt's 'QWebEngineClientCertificateStore
    *QWebEngineProfile::clientCertificateStore()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwebengineprofile.html#clientCertificateStore

    Returns
    -------

    Optional[QWebEngineClientCertificateStore]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QWebEngineClientCertificateStore
    #      *QWebEngineProfile::clientCertificateStore()
    from . import QWebEngineClientCertificateStore
    return self._cuteOfOwn(
        QWebEngineClientCertificateStore,
        'ritual_ZN17QWebEngineProfile22clientCertificateStoreEv')

  @overload(QWebEngineDownloadRequest)
  @overload(NoneType)
  def downloadRequested(
      self,
      download: Optional[QWebEngineDownloadRequest],
  ) -> None:
    """
    Calls Qt's 'void
    QWebEngineProfile::downloadRequested(QWebEngineDownloadRequest
    *download)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwebengineprofile.html#downloadRequested

    Parameters
    ----------

    download : Optional[QWebEngineDownloadRequest]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QWebEngineProfile::downloadRequested(QWebEngineDownloadRequest
    #      *download)
    self.uglySide.call(
        'ritual_ZN17QWebEngineProfile17downloadRequestedEP25QWebEngineDownl'
        'oadRequest',
        self._addressOf(download),
    )

  def clearHttpCacheCompleted(self) -> None:
    """
    Calls Qt's 'void QWebEngineProfile::clearHttpCacheCompleted()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwebengineprofile.html#clearHttpCacheCompleted
    """
    #  void QWebEngineProfile::clearHttpCacheCompleted()
    self.uglySide.call(
        'ritual_ZN17QWebEngineProfile23clearHttpCacheCompletedEv',
    )

  @overload(QUrl, int, object)
  def requestIconForIconURL(
      self,
      url: QUrl,
      desiredSizeInPixel: int,
      iconAvailableCallback: Callable,
  ) -> None:
    """
    Calls Qt's 'void QWebEngineProfile::requestIconForIconURL(const QUrl
    &url, int desiredSizeInPixel, std::function<void (const QIcon &, const
    QUrl &)> iconAvailableCallback) const' with a function of Python for
    the callback: 'profile.requestIconForIconURL(url, 32, lambda icon,
    iconUrl: ...)'. Written by hand, on the hand ritual
    'ritual_cute_profile_request_icon_for_icon_url'.

    Qt calls the callback once it has looked the icon up, with the icon
    (an empty one where it has none) and the URL Qt hands with it, each a
    copy Python owns. Python holds the callback until Qt lets go of it,
    after that call. What it raises is kept by 'Rituals.keepException' and
    raised where Python was.

    Qt's own words:
    https://doc.qt.io/qt-6/qwebengineprofile.html#requestIconForIconURL

    Parameters
    ----------

    url : QUrl
      Passed on as a value: Qt reads the C++ QUrl, which stays Python's
      own.

    desiredSizeInPixel : int
      Passed on as C++'s 'int', from 0 (the largest icon the profile has)
      to 1024 dots a side; see '_refuseIconSize'.

    iconAvailableCallback : Callable
      Called with a QIcon and a QUrl.

    Raises
    ------

    OverflowError
      'desiredSizeInPixel' does not fit C++'s 'int'.

    ValueError
      'desiredSizeInPixel' is below 0 or over 1024.

    TypeException
      'iconAvailableCallback' cannot be called.

    TypeError
      'iconAvailableCallback' cannot be called with two arguments, which
      the C++ compiler refuses. Nothing reaches C++ then.
    """
    #  Brought in here: ClassGenerator keeps a function written by hand,
    #  and not a line at the top of the file bringing in for it.
    import ctypes
    from ..QtCore import QUrl
    from ..QtGui import QIcon
    QWebEngineProfile._checkCallback(
        iconAvailableCallback, 'iconAvailableCallback', 2,
        'QWebEngineProfile::requestIconForIconURL')
    if not -2 ** 31 <= desiredSizeInPixel < 2 ** 31:
      infoSpec = """'desiredSizeInPixel' is C++'s 'int', from -2**31 to
      2**31 - 1, and %d does not fit."""
      raise OverflowError(' '.join((infoSpec % desiredSizeInPixel).split()))
    QWebEngineProfile._refuseIconSize(
        desiredSizeInPixel, 'requestIconForIconURL')
    address = self._valueOf(self)

    def handed(icon: int, iconUrl: int) -> None:
      """Hands the callback copies of what Qt hands the functor."""
      from ..QtCore import QUrl
      from ..QtGui import QIcon
      iconAvailableCallback(
          QIcon._cuteOwning(Rituals.callFrom(
              'QtGui', 'ritual_ZN5QIconC1ERKS_', icon)),
          QUrl._cuteOwning(Rituals.callFrom(
              'QtCore', 'ritual_ZN4QUrlC1ERKS_', iconUrl)))

    QWebEngineProfile._keepForQt(
        handed, None, (None, ctypes.c_void_p, ctypes.c_void_p),
        lambda call, drop, key: Rituals.callFrom(
            'QtWebEngineCore',
            'ritual_cute_profile_request_icon_for_icon_url', address,
            self._valueOf(url), desiredSizeInPixel, call, drop, key))

  @overload(QUrl, int, object)
  def requestIconForPageURL(
      self,
      url: QUrl,
      desiredSizeInPixel: int,
      iconAvailableCallback: Callable,
  ) -> None:
    """
    Calls Qt's 'void QWebEngineProfile::requestIconForPageURL(const QUrl
    &url, int desiredSizeInPixel, std::function<void (const QIcon &, const
    QUrl &, const QUrl &)> iconAvailableCallback) const' with a function
    of Python for the callback: 'profile.requestIconForPageURL(url, 32,
    lambda icon, iconUrl, pageUrl: ...)'. Written by hand, on the hand
    ritual 'ritual_cute_profile_request_icon_for_page_url'.

    Qt calls the callback once it has looked the icon up, with the icon
    (an empty one where it has none) and the two URLs Qt hands with it, in
    Qt's order, each a copy Python owns. Python holds the callback until
    Qt lets go of it, after that call. What it raises is kept by
    'Rituals.keepException' and raised where Python was.

    Qt's own words:
    https://doc.qt.io/qt-6/qwebengineprofile.html#requestIconForPageURL

    Parameters
    ----------

    url : QUrl
      Passed on as a value: Qt reads the C++ QUrl, which stays Python's
      own.

    desiredSizeInPixel : int
      Passed on as C++'s 'int', from 0 (the largest icon the profile has)
      to 1024 dots a side; see '_refuseIconSize'.

    iconAvailableCallback : Callable
      Called with a QIcon and two QUrl.

    Raises
    ------

    OverflowError
      'desiredSizeInPixel' does not fit C++'s 'int'.

    ValueError
      'desiredSizeInPixel' is below 0 or over 1024.

    TypeException
      'iconAvailableCallback' cannot be called.

    TypeError
      'iconAvailableCallback' cannot be called with three arguments,
      which the C++ compiler refuses. Nothing reaches C++ then.
    """
    #  Brought in here: ClassGenerator keeps a function written by hand,
    #  and not a line at the top of the file bringing in for it.
    import ctypes
    from ..QtCore import QUrl
    from ..QtGui import QIcon
    QWebEngineProfile._checkCallback(
        iconAvailableCallback, 'iconAvailableCallback', 3,
        'QWebEngineProfile::requestIconForPageURL')
    if not -2 ** 31 <= desiredSizeInPixel < 2 ** 31:
      infoSpec = """'desiredSizeInPixel' is C++'s 'int', from -2**31 to
      2**31 - 1, and %d does not fit."""
      raise OverflowError(' '.join((infoSpec % desiredSizeInPixel).split()))
    QWebEngineProfile._refuseIconSize(
        desiredSizeInPixel, 'requestIconForPageURL')
    address = self._valueOf(self)

    def handed(icon: int, firstUrl: int, secondUrl: int) -> None:
      """Hands the callback copies of what Qt hands the functor."""
      from ..QtCore import QUrl
      from ..QtGui import QIcon
      iconAvailableCallback(
          QIcon._cuteOwning(Rituals.callFrom(
              'QtGui', 'ritual_ZN5QIconC1ERKS_', icon)),
          QUrl._cuteOwning(Rituals.callFrom(
              'QtCore', 'ritual_ZN4QUrlC1ERKS_', firstUrl)),
          QUrl._cuteOwning(Rituals.callFrom(
              'QtCore', 'ritual_ZN4QUrlC1ERKS_', secondUrl)))

    QWebEngineProfile._keepForQt(
        handed, None,
        (None, ctypes.c_void_p, ctypes.c_void_p, ctypes.c_void_p),
        lambda call, drop, key: Rituals.callFrom(
            'QtWebEngineCore',
            'ritual_cute_profile_request_icon_for_page_url', address,
            self._valueOf(url), desiredSizeInPixel, call, drop, key))

  @overload(NoneType)
  @overload(object)
  def setCryptoModulePasswordFunction(
      self,
      passwordFunction: Optional[Callable],
  ) -> None:
    """
    Calls Qt's 'void
    QWebEngineProfile::setCryptoModulePasswordFunction(std::function<std::
    string (std::string, std::string, bool)> passwordFunction)' with a
    function of Python: 'profile.setCryptoModulePasswordFunction(lambda
    first, second, flag: b"secret")'. Written by hand, on the hand rituals
    'ritual_cute_profile_set_crypto_module_password_function' and
    'ritual_cute_profile_crypto_module_password_answer'.

    Qt calls the function when a crypto module (a PKCS#11 token, as a
    smart card) wants its password, with the two texts and the bool Qt
    hands over, each text as bytes, which C++'s std::string is, and takes
    the bytes the function gives as the password. Anything but bytes
    given is kept as 'TypeError' by 'Rituals.keepException', as is what
    the function raises, and raised where Python was; Qt is then given an
    empty text. Python holds the function as long as Qt keeps it: until
    another is set, or None, or the profile goes. None is C++'s nullptr,
    the empty function.

    Qt's own words:
    https://doc.qt.io/qt-6/qwebengineprofile.html

    Parameters
    ----------

    passwordFunction : Optional[Callable]
      Called with bytes, bytes and a bool; gives bytes. None for none.

    Raises
    ------

    TypeException
      'passwordFunction' cannot be called.

    TypeError
      'passwordFunction' cannot be called with three arguments, which the
      C++ compiler refuses. Nothing reaches C++ then.
    """
    #  Brought in here: ClassGenerator keeps a function written by hand,
    #  and not a line at the top of the file bringing in for it.
    import ctypes
    ritual = 'ritual_cute_profile_set_crypto_module_password_function'
    address = self._valueOf(self)
    if passwordFunction is None:
      Rituals.callFrom('QtWebEngineCore', ritual, address, None, None, None)
      return
    QWebEngineProfile._checkCallback(
        passwordFunction, 'passwordFunction', 3,
        'QWebEngineProfile::setCryptoModulePasswordFunction')

    def handed(
        first: Optional[int],
        firstSize: int,
        second: Optional[int],
        secondSize: int,
        flag: bool,
        answer: int,
    ) -> None:
      """Reads the two texts Qt hands the functor, calls the function and
      writes the bytes it gives where Qt takes the password."""
      given = passwordFunction(
          ctypes.string_at(first, firstSize) if firstSize else b'',
          ctypes.string_at(second, secondSize) if secondSize else b'',
          flag)
      if not isinstance(given, bytes):
        infoSpec = """The function of 'setCryptoModulePasswordFunction'
        gives the password as bytes, C++'s std::string, not %r."""
        raise TypeError(' '.join((infoSpec % (given,)).split()))
      Rituals.callFrom(
          'QtWebEngineCore',
          'ritual_cute_profile_crypto_module_password_answer', answer,
          given, len(given))

    QWebEngineProfile._keepForQt(
        handed, None, (
            None, ctypes.c_void_p, ctypes.c_size_t, ctypes.c_void_p,
            ctypes.c_size_t, ctypes.c_bool, ctypes.c_void_p),
        lambda call, drop, key: Rituals.callFrom(
            'QtWebEngineCore', ritual, address, call, drop, key))

  @overload(NoneType)
  @overload(object)
  def setNotificationPresenter(
      self,
      notificationPresenter: Optional[Callable],
  ) -> None:
    """
    Calls Qt's 'void QWebEngineProfile::setNotificationPresenter(
    std::function<void (std::unique_ptr<QWebEngineNotification>)>
    notificationPresenter)' with a function of Python:
    'profile.setNotificationPresenter(lambda notification: ...)'. Written
    by hand, on the hand rituals
    'ritual_cute_profile_set_notification_presenter' and
    'ritual_cute_profile_notification_take'.

    Qt calls the presenter with each notification a page shows, a
    QWebEngineNotification that Python owns from then on, as C++ hands it
    over in a std::unique_ptr: it is removed by Qt's 'deleteLater' when
    the program lets go of it, so a presenter keeps the notification for
    as long as it shows it. What the presenter raises is kept by
    'Rituals.keepException' and raised where Python was. Python holds the
    presenter as long as Qt keeps it: until another is set, or None, or
    the profile goes. None is C++'s nullptr, the empty function.

    Qt's own words:
    https://doc.qt.io/qt-6/qwebengineprofile.html#setNotificationPresenter

    Parameters
    ----------

    notificationPresenter : Optional[Callable]
      Called with a QWebEngineNotification. None for none.

    Raises
    ------

    TypeException
      'notificationPresenter' cannot be called.

    TypeError
      'notificationPresenter' cannot be called with one argument, which
      the C++ compiler refuses. Nothing reaches C++ then.
    """
    #  Brought in here: ClassGenerator keeps a function written by hand,
    #  and not a line at the top of the file bringing in for it.
    import ctypes
    from . import QWebEngineNotification
    ritual = 'ritual_cute_profile_set_notification_presenter'
    address = self._valueOf(self)
    if notificationPresenter is None:
      Rituals.callFrom('QtWebEngineCore', ritual, address, None, None, None)
      return
    QWebEngineProfile._checkCallback(
        notificationPresenter, 'notificationPresenter', 1,
        'QWebEngineProfile::setNotificationPresenter')

    def handed(held: int) -> None:
      """Takes the notification out of the std::unique_ptr Qt hands the
      functor, for Python to own, and hands it to the presenter."""
      taken = Rituals.callFrom(
          'QtWebEngineCore', 'ritual_cute_profile_notification_take', held)
      notificationPresenter(QWebEngineNotification._cuteTaken(taken))

    QWebEngineProfile._keepForQt(
        handed, None, (None, ctypes.c_void_p),
        lambda call, drop, key: Rituals.callFrom(
            'QtWebEngineCore', ritual, address, call, drop, key))
