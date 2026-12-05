"""
QOAuth1Private binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtNetworkAuth/6.12.0/QtNetworkAuth/private/qoauth1_p.h, Qt 6.12.0. Changes
#  made here are lost.
#
#  Qt means QOAuth1Private to be private: it declares the class in a header
#  it calls private. cutienator does not care. Qt hands objects of the class
#  out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals
from ..QtCore import QMultiMap
from ..QtNetwork import QNetworkAccessManager, QNetworkReply
from . import QAbstractOAuthPrivate, QOAuth1

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from ..QtCore import QByteArray, QUrl, QVariant
  from . import QOAuth1Signature
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QByteArray = WAIT['QByteArray']
  QOAuth1Signature = WAIT['QOAuth1Signature']
  QUrl = WAIT['QUrl']
  QVariant = WAIT['QVariant']


class QOAuth1Private(QAbstractOAuthPrivate):
  """
  The cute side of Qt's QOAuth1Private: a plain Python object standing in
  front of one C++ QOAuth1Private.

  It is built on the cute 'QAbstractOAuthPrivate', as Qt's QOAuth1Private is
  built on Qt's QAbstractOAuthPrivate, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QOAuth1Private that has a ritual and that Python can
  call so far, 5 names in all: 'q_func', 'signatureMethodString',
  'generateSignature', 'formatSignature', '_q_onTokenRequestError'. None can
  be made from Python: one comes out of a function of another class that
  gives one back. The data members of Qt's QOAuth1Private that Python can
  read are attributes, 8 in all: 'clientIdentifierSharedKey', 'tokenSecret',
  'verifier', 'temporaryCredentialsUrl', 'tokenCredentialsUrl',
  'signatureMethod', 'oauthVersion', 'tokenRequested'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'const QOAuth1 *QOAuth1Private::q_func() const': takes in Python
    what 'QOAuth1 *QOAuth1Private::q_func()' takes.
  - Qt's 'QOAuth1Private::QOAuth1Private(const std::pair<QString, QString>
    &clientCredentials, QNetworkAccessManager *networkAccessManager)': names
    'std::pair<QString, QString>', which has no cute class yet.

  What has no ritual
  ------------------

  5 of the 13 functions Qt declares: 5 leans on 'QOAuth1Private.

  What to expect
  --------------

  - The C++ QOAuth1Private is created at the first use, not by
    'QOAuth1Private(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QOAuth1Private.
  - Each name of Qt's QOAuth1Private that has no cute function yet,
    '__init__', '_q_tokensReceived', 'appendCommonHeaders',
    'appendSignature', 'createOAuthBaseParams', 'requestToken', holds a
    function that raises 'NotImplementedError', and its docstring says why.
  """

  #  The classes Qt writes inside QOAuth1Private, each a class in here as in
  #  C++.

  class OAuth1KeyString(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QOAuth1Private::OAuth1KeyString: a plain Python
    object standing in front of one C++ QOAuth1Private::OAuth1KeyString.

    C++ hands a QOAuth1Private::OAuth1KeyString around as a copy, so every
    C++ QOAuth1Private::OAuth1KeyString behind a cute one is Python's own: it
    is removed, by the ritual named in '__delete_ritual__', when the cute
    object goes.

    What exists
    -----------

    No function of Qt's QOAuth1Private::OAuth1KeyString yet. It can be made
    from Python, in 2 ways; see '__init__'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QOAuth1Private::OAuth1KeyString::~OAuth1KeyString()': the
      destructor: Python removes its C++ QOAuth1Private::OAuth1KeyString by
      it, and has no other use for it.

    What to expect
    --------------

    - The C++ QOAuth1Private::OAuth1KeyString is created at the first use,
      not by 'QOAuth1Private::OAuth1KeyString(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QOAuth1Private::OAuth1KeyString back gives a copy
      the ritual made for Python, in a new cute
      QOAuth1Private::OAuth1KeyString.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QOAuth1Private::OAuth1KeyString'

    #  Qt's '~QOAuth1Private::OAuth1KeyString()'. Naming it makes this a
    #  value class: Python owns every C++ QOAuth1Private::OAuth1KeyString
    #  behind a cute one, and removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN14QOAuth1Private15OAuth1KeyStringD1Ev'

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

    def __copy__(self) -> OAuth1KeyString:
      """
      Gives a new QOAuth1Private::OAuth1KeyString made by Qt's copy
      constructor: a C++ QOAuth1Private::OAuth1KeyString of its own, which
      Python owns, holding what this one holds.
      """
      return QOAuth1Private.OAuth1KeyString(self)

    def __deepcopy__(self, memo: dict) -> OAuth1KeyString:
      """As '__copy__': C++ copies a QOAuth1Private::OAuth1KeyString whole."""
      return QOAuth1Private.OAuth1KeyString(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QOAuth1Private::OAuth1KeyString::OAuth1KeyString()', which is called
      at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qoauth1private-oauth1keystring.html
      """
      #  QOAuth1Private::OAuth1KeyString::OAuth1KeyString()
      self._noteCreation(
          QOAuth1Private.OAuth1KeyString, lambda: Rituals.callFrom(
              'QtNetworkAuth',
              'ritual_ZN14QOAuth1Private15OAuth1KeyStringC1Ev',
          ))

    @overload(THIS)
    def __init__(self, other: QOAuth1Private.OAuth1KeyString) -> None:
      """
      Notes what was given, for Qt's
      'QOAuth1Private::OAuth1KeyString::OAuth1KeyString(const
      QOAuth1Private::OAuth1KeyString &other)', which is called at the first
      use.

      Qt's own words:
      https://doc.qt.io/qt-6/qoauth1private-oauth1keystring.html

      Parameters
      ----------

      other : QOAuth1Private.OAuth1KeyString
        Passed on as a value: Qt reads the C++
        QOAuth1Private::OAuth1KeyString, which stays Python's own.
      """
      #  QOAuth1Private::OAuth1KeyString::OAuth1KeyString(const
      #      QOAuth1Private::OAuth1KeyString &other)
      self._noteCreation(
          QOAuth1Private.OAuth1KeyString, lambda: Rituals.callFrom(
              'QtNetworkAuth',
              'ritual_ZN14QOAuth1Private15OAuth1KeyStringC1ERKS0_',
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

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QOAuth1Private'

  #  A C++ QOAuth1Private Python makes is of a Cute++ class, in which Python
  #  can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QOAuth1Private'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QOAuth1Private, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  clientIdentifierSharedKey = Field()
  tokenSecret = Field()
  verifier = Field()
  temporaryCredentialsUrl = Field()
  tokenCredentialsUrl = Field()
  signatureMethod = Field()
  oauthVersion = Field()
  tokenRequested = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @clientIdentifierSharedKey.GET
  def _getClientIdentifierSharedKey(self) -> str:
    """
    Reads Qt's data member 'QString
    QOAuth1Private::clientIdentifierSharedKey'.
    """
    #  reads the data member QString
    #      QOAuth1Private::clientIdentifierSharedKey
    return self.uglySide.call(
        'ritual_get_14QOAuth1Private25clientIdentifierSharedKey',
    )

  @tokenSecret.GET
  def _getTokenSecret(self) -> str:
    """
    Reads Qt's data member 'QString QOAuth1Private::tokenSecret'.
    """
    #  reads the data member QString QOAuth1Private::tokenSecret
    return self.uglySide.call('ritual_get_14QOAuth1Private11tokenSecret')

  @verifier.GET
  def _getVerifier(self) -> str:
    """
    Reads Qt's data member 'QString QOAuth1Private::verifier'.
    """
    #  reads the data member QString QOAuth1Private::verifier
    return self.uglySide.call('ritual_get_14QOAuth1Private8verifier')

  @temporaryCredentialsUrl.GET
  def _getTemporaryCredentialsUrl(self) -> QUrl:
    """
    Reads Qt's data member 'QUrl QOAuth1Private::temporaryCredentialsUrl' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QOAuth1Private. It keeps this object alive while
    it is held.
    """
    #  reads the data member QUrl QOAuth1Private::temporaryCredentialsUrl
    address = self.uglySide.call(
        'ritual_get_14QOAuth1Private23temporaryCredentialsUrl',
    )
    from ..QtCore import QUrl
    return QUrl._cuteInside(address, self)

  @tokenCredentialsUrl.GET
  def _getTokenCredentialsUrl(self) -> QUrl:
    """
    Reads Qt's data member 'QUrl QOAuth1Private::tokenCredentialsUrl' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QOAuth1Private. It keeps this object alive while
    it is held.
    """
    #  reads the data member QUrl QOAuth1Private::tokenCredentialsUrl
    address = self.uglySide.call(
        'ritual_get_14QOAuth1Private19tokenCredentialsUrl',
    )
    from ..QtCore import QUrl
    return QUrl._cuteInside(address, self)

  @signatureMethod.GET
  def _getSignatureMethod(self) -> QOAuth1.SignatureMethod:
    """
    Reads Qt's data member 'QOAuth1::SignatureMethod
    QOAuth1Private::signatureMethod'.
    """
    #  reads the data member QOAuth1::SignatureMethod
    #      QOAuth1Private::signatureMethod
    return QOAuth1.SignatureMethod(self.uglySide.call(
        'ritual_get_14QOAuth1Private15signatureMethod',
    ))

  @oauthVersion.GET
  def _getOauthVersion(self) -> str:
    """
    Reads Qt's data member 'QString QOAuth1Private::oauthVersion'.
    """
    #  reads the data member const QString QOAuth1Private::oauthVersion
    return self.uglySide.call('ritual_get_14QOAuth1Private12oauthVersion')

  @tokenRequested.GET
  def _getTokenRequested(self) -> bool:
    """
    Reads Qt's data member 'bool QOAuth1Private::tokenRequested'.
    """
    #  reads the data member bool QOAuth1Private::tokenRequested
    return self.uglySide.call('ritual_get_14QOAuth1Private14tokenRequested')

  def signatureMethodString(self) -> str:
    """
    Calls Qt's 'QString QOAuth1Private::signatureMethodString() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qoauth1private.html#signatureMethodString

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QOAuth1Private::signatureMethodString() const
    return self.uglySide.call(
        'ritual_ZNK14QOAuth1Private21signatureMethodStringEv',
    )

  @overload(QMultiMap[str, QVariant], QUrl, QNetworkAccessManager.Operation)
  def generateSignature(
      self,
      parameters: QMultiMap[str, QVariant],
      url: QUrl,
      operation: QNetworkAccessManager.Operation,
  ) -> QByteArray:
    """
    Calls Qt's 'QByteArray QOAuth1Private::generateSignature(const
    QMultiMap<QString, QVariant> &parameters, const QUrl &url,
    QNetworkAccessManager::Operation operation) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qoauth1private.html#generateSignature

    Parameters
    ----------

    parameters : QMultiMap[str, QVariant]
      Passed on as a map of Qt: Qt reads the C++ map, which stays Python's
      own. A dict of Python is made into one first, and refused when a key or
      a value does not fit.

    url : QUrl
      Passed on as a value: Qt reads the C++ QUrl, which stays Python's own.

    operation : QNetworkAccessManager.Operation
      Passed on as its number.

    Returns
    -------

    QByteArray
      A new cute QByteArray around the copy Qt gave back. Python owns it.
    """
    #  QByteArray QOAuth1Private::generateSignature(const QMultiMap<QString,
    #      QVariant> &parameters, const QUrl &url,
    #      QNetworkAccessManager::Operation operation) const
    address = self.uglySide.call(
        'ritual_ZNK14QOAuth1Private17generateSignatureERK9QMultiMapI7QStrin'
        'g8QVariantERK4QUrlN21QNetworkAccessManager9OperationE',
        self._valueOf(parameters), self._valueOf(url), operation.value,
    )
    from ..QtCore import QByteArray
    return QByteArray._cuteOwning(address)

  @overload(QMultiMap[str, QVariant], QUrl, QByteArray)
  def generateSignature(
      self,
      parameters: QMultiMap[str, QVariant],
      url: QUrl,
      verb: QByteArray,
  ) -> QByteArray:
    """
    Calls Qt's 'QByteArray QOAuth1Private::generateSignature(const
    QMultiMap<QString, QVariant> &parameters, const QUrl &url, const
    QByteArray &verb) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qoauth1private.html#generateSignature

    Parameters
    ----------

    parameters : QMultiMap[str, QVariant]
      Passed on as a map of Qt: Qt reads the C++ map, which stays Python's
      own. A dict of Python is made into one first, and refused when a key or
      a value does not fit.

    url : QUrl
      Passed on as a value: Qt reads the C++ QUrl, which stays Python's own.

    verb : QByteArray
      Passed on as a value: Qt reads the C++ QByteArray, which stays Python's
      own.

    Returns
    -------

    QByteArray
      A new cute QByteArray around the copy Qt gave back. Python owns it.
    """
    #  QByteArray QOAuth1Private::generateSignature(const QMultiMap<QString,
    #      QVariant> &parameters, const QUrl &url, const QByteArray &verb)
    #      const
    address = self.uglySide.call(
        'ritual_ZNK14QOAuth1Private17generateSignatureERK9QMultiMapI7QStrin'
        'g8QVariantERK4QUrlRK10QByteArray',
        self._valueOf(parameters), self._valueOf(url), self._valueOf(verb),
    )
    from ..QtCore import QByteArray
    return QByteArray._cuteOwning(address)

  @overload(QOAuth1Signature)
  def formatSignature(self, signature: QOAuth1Signature) -> QByteArray:
    """
    Calls Qt's 'QByteArray QOAuth1Private::formatSignature(const
    QOAuth1Signature &signature) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qoauth1private.html#formatSignature

    Parameters
    ----------

    signature : QOAuth1Signature
      Passed on as a value: Qt reads the C++ QOAuth1Signature, which stays
      Python's own.

    Returns
    -------

    QByteArray
      A new cute QByteArray around the copy Qt gave back. Python owns it.
    """
    #  QByteArray QOAuth1Private::formatSignature(const QOAuth1Signature
    #      &signature) const
    address = self.uglySide.call(
        'ritual_ZNK14QOAuth1Private15formatSignatureERK16QOAuth1Signature',
        self._valueOf(signature),
    )
    from ..QtCore import QByteArray
    return QByteArray._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @clientIdentifierSharedKey.SET
  def _setClientIdentifierSharedKey(self, value: str) -> None:
    """
    Writes Qt's data member 'QString
    QOAuth1Private::clientIdentifierSharedKey'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('clientIdentifierSharedKey', value, str)
    #  writes the data member QString
    #      QOAuth1Private::clientIdentifierSharedKey
    self.uglySide.call(
        'ritual_set_14QOAuth1Private25clientIdentifierSharedKey', value,
    )

  @tokenSecret.SET
  def _setTokenSecret(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QOAuth1Private::tokenSecret'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('tokenSecret', value, str)
    #  writes the data member QString QOAuth1Private::tokenSecret
    self.uglySide.call('ritual_set_14QOAuth1Private11tokenSecret', value)

  @verifier.SET
  def _setVerifier(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QOAuth1Private::verifier'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('verifier', value, str)
    #  writes the data member QString QOAuth1Private::verifier
    self.uglySide.call('ritual_set_14QOAuth1Private8verifier', value)

  @temporaryCredentialsUrl.SET
  def _setTemporaryCredentialsUrl(self, value: QUrl) -> None:
    """
    Writes Qt's data member 'QUrl QOAuth1Private::temporaryCredentialsUrl'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QUrl
    if not isinstance(value, QUrl):
      raise TypeException('temporaryCredentialsUrl', value, QUrl)
    #  writes the data member QUrl QOAuth1Private::temporaryCredentialsUrl
    self.uglySide.call(
        'ritual_set_14QOAuth1Private23temporaryCredentialsUrl',
        self._valueOf(value),
    )

  @tokenCredentialsUrl.SET
  def _setTokenCredentialsUrl(self, value: QUrl) -> None:
    """
    Writes Qt's data member 'QUrl QOAuth1Private::tokenCredentialsUrl'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QUrl
    if not isinstance(value, QUrl):
      raise TypeException('tokenCredentialsUrl', value, QUrl)
    #  writes the data member QUrl QOAuth1Private::tokenCredentialsUrl
    self.uglySide.call(
        'ritual_set_14QOAuth1Private19tokenCredentialsUrl',
        self._valueOf(value),
    )

  @signatureMethod.SET
  def _setSignatureMethod(self, value: QOAuth1.SignatureMethod) -> None:
    """
    Writes Qt's data member 'QOAuth1::SignatureMethod
    QOAuth1Private::signatureMethod'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, QOAuth1.SignatureMethod):
      raise TypeException('signatureMethod', value, QOAuth1.SignatureMethod)
    #  writes the data member QOAuth1::SignatureMethod
    #      QOAuth1Private::signatureMethod
    self.uglySide.call(
        'ritual_set_14QOAuth1Private15signatureMethod', value.value,
    )

  @tokenRequested.SET
  def _setTokenRequested(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QOAuth1Private::tokenRequested'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('tokenRequested', value, bool)
    #  writes the data member bool QOAuth1Private::tokenRequested
    self.uglySide.call('ritual_set_14QOAuth1Private14tokenRequested', value)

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
    Qt's 'QOAuth1Private::QOAuth1Private(const std::pair<QString, QString>
    &clientCredentials, QNetworkAccessManager *networkAccessManager)': names
    'std::pair<QString, QString>', which has no cute class yet.
    """
    raise NotImplementedError(
        "'QOAuth1Private.__init__' has no cute function yet. Qt's "
        "'QOAuth1Private::QOAuth1Private(const std::pair<QString, QString> "
        "&clientCredentials, QNetworkAccessManager *networkAccessManager)': "
        "names 'std::pair<QString, QString>', which has no cute class yet.")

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

  def q_func(self) -> Optional[QOAuth1]:
    """
    Calls Qt's 'QOAuth1 *QOAuth1Private::q_func()'.

    Qt's own words: https://doc.qt.io/qt-6/qoauth1private.html#q_func

    Returns
    -------

    Optional[QOAuth1]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QOAuth1 *QOAuth1Private::q_func()
    address = self.uglySide.call('ritual_ZN14QOAuth1Private6q_funcEv')
    return QOAuth1._cuteAt(address)

  @overload(QNetworkReply.NetworkError)
  def _q_onTokenRequestError(
      self,
      error: QNetworkReply.NetworkError,
  ) -> None:
    """
    Calls Qt's 'void
    QOAuth1Private::_q_onTokenRequestError(QNetworkReply::NetworkError
    error)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qoauth1private.html#_q_onTokenRequestError

    Parameters
    ----------

    error : QNetworkReply.NetworkError
      Passed on as its number.
    """
    #  void
    #      QOAuth1Private::_q_onTokenRequestError(QNetworkReply::NetworkError
    #      error)
    self.uglySide.call(
        'ritual_ZN14QOAuth1Private22_q_onTokenRequestErrorEN13QNetworkReply'
        '12NetworkErrorE',
        error.value,
    )

  @staticmethod
  def _q_tokensReceived(*__, **_) -> Never:
    """
    Qt's 'void QOAuth1Private::_q_tokensReceived(const QVariantMap &tokens)':
    leans on 'QOAuth1Private::OAuth1KeyString::oauthToken', which Qt's source
    does not mark for use from outside Qt and has no code for that could be
    taken.
    """
    raise NotImplementedError(
        "'QOAuth1Private._q_tokensReceived' has no cute function yet. Qt's "
        "'void QOAuth1Private::_q_tokensReceived(const QVariantMap "
        "&tokens)': leans on 'QOAuth1Private::OAuth1KeyString::oauthToken', "
        "which Qt's source does not mark for use from outside Qt and has no "
        "code for that could be taken.")

  @staticmethod
  def appendCommonHeaders(*__, **_) -> Never:
    """
    Qt's 'void QOAuth1Private::appendCommonHeaders(QVariantMap *headers)':
    leans on 'QOAuth1Private::OAuth1KeyString::oauthNonce', which Qt's source
    does not mark for use from outside Qt and has no code for that could be
    taken.
    """
    raise NotImplementedError(
        "'QOAuth1Private.appendCommonHeaders' has no cute function yet. "
        "Qt's 'void QOAuth1Private::appendCommonHeaders(QVariantMap "
        "*headers)': leans on "
        "'QOAuth1Private::OAuth1KeyString::oauthNonce', which Qt's source "
        "does not mark for use from outside Qt and has no code for that "
        "could be taken.")

  @staticmethod
  def appendSignature(*__, **_) -> Never:
    """
    Qt's 'void QOAuth1Private::appendSignature(QAbstractOAuth::Stage stage,
    QVariantMap *headers, const QUrl &url, QNetworkAccessManager::Operation
    operation, const QMultiMap<QString, QVariant> parameters)': leans on
    'QOAuth1Private::OAuth1KeyString::oauthSignature', which Qt's source does
    not mark for use from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QOAuth1Private.appendSignature' has no cute function yet. Qt's "
        "'void QOAuth1Private::appendSignature(QAbstractOAuth::Stage stage, "
        "QVariantMap *headers, const QUrl &url, "
        "QNetworkAccessManager::Operation operation, const "
        "QMultiMap<QString, QVariant> parameters)': leans on "
        "'QOAuth1Private::OAuth1KeyString::oauthSignature', which Qt's "
        "source does not mark for use from outside Qt and has no code for "
        "that could be taken.")

  @staticmethod
  def createOAuthBaseParams(*__, **_) -> Never:
    """
    Qt's 'QVariantMap QOAuth1Private::createOAuthBaseParams() const': leans
    on 'QOAuth1Private::OAuth1KeyString::oauthNonce', which Qt's source does
    not mark for use from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QOAuth1Private.createOAuthBaseParams' has no cute function yet. "
        "Qt's 'QVariantMap QOAuth1Private::createOAuthBaseParams() const': "
        "leans on 'QOAuth1Private::OAuth1KeyString::oauthNonce', which Qt's "
        "source does not mark for use from outside Qt and has no code for "
        "that could be taken.")

  @staticmethod
  def requestToken(*__, **_) -> Never:
    """
    Qt's 'QNetworkReply
    *QOAuth1Private::requestToken(QNetworkAccessManager::Operation operation,
    const QUrl &url, const std::pair<QString, QString> &token, const
    QVariantMap &additionalParameters)': leans on
    'QOAuth1Private::OAuth1KeyString::oauthNonce', which Qt's source does not
    mark for use from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QOAuth1Private.requestToken' has no cute function yet. Qt's "
        "'QNetworkReply "
        "*QOAuth1Private::requestToken(QNetworkAccessManager::Operation "
        "operation, const QUrl &url, const std::pair<QString, QString> "
        "&token, const QVariantMap &additionalParameters)': leans on "
        "'QOAuth1Private::OAuth1KeyString::oauthNonce', which Qt's source "
        "does not mark for use from outside Qt and has no code for that "
        "could be taken.")
