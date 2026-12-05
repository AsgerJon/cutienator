"""
QOAuth1SignaturePrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtNetworkAuth/6.12.0/QtNetworkAuth/private/qoauth1signature_p.h, Qt
#  6.12.0. Changes made here are lost.
#
#  Qt means QOAuth1SignaturePrivate to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import WAIT
from ..occult import Rituals
from ..QtCore import QMultiMap, QSharedData
from . import QOAuth1Signature

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never

  from ..QtCore import QByteArray, QUrl, QVariant
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QUrl = WAIT['QUrl']
  QVariant = WAIT['QVariant']


class QOAuth1SignaturePrivate(QSharedData):
  """
  The cute side of Qt's QOAuth1SignaturePrivate: a plain Python object
  standing in front of one C++ QOAuth1SignaturePrivate.

  It is built on the cute 'QSharedData', as Qt's QOAuth1SignaturePrivate is
  built on Qt's QSharedData, and has everything that class has.

  C++ hands a QOAuth1SignaturePrivate around as a copy, so every C++
  QOAuth1SignaturePrivate behind a cute one is Python's own: it is removed,
  by the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QOAuth1SignaturePrivate that has a ritual and that
  Python can call so far, 1 name in all: 'secret'. It can be made from
  Python, in 3 ways; see '__init__'. The data members of Qt's
  QOAuth1SignaturePrivate that Python can read are attributes, 6 in all:
  'method', 'customVerb', 'url', 'clientSharedKey', 'tokenSecret',
  'parameters'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QOAuth1SignaturePrivate::~QOAuth1SignaturePrivate()': the
    destructor: Python removes its C++ QOAuth1SignaturePrivate by it, and has
    no other use for it.

  What has no ritual
  ------------------

  3 of the 8 functions Qt declares: 2 Qt's library has no name for it, and
  its code in Qt's source does not compile apart from its file; 1 leans on
  'QOAuth1SignaturePrivate.

  What to expect
  --------------

  - The C++ QOAuth1SignaturePrivate is created at the first use, not by
    'QOAuth1SignaturePrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QOAuth1SignaturePrivate back gives a copy the ritual
    made for Python, in a new cute QOAuth1SignaturePrivate.
  - Each name of Qt's QOAuth1SignaturePrivate that has no cute function yet,
    'encodeHeaders', 'parameterString', 'signatureBaseString', holds a
    function that raises 'NotImplementedError', and its docstring says why.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QOAuth1SignaturePrivate'

  #  Qt's '~QOAuth1SignaturePrivate()'. Naming it makes this a value class:
  #  Python owns every C++ QOAuth1SignaturePrivate behind a cute one, and
  #  removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN23QOAuth1SignaturePrivateD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QOAuth1SignaturePrivate, each read and written
  #  by rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  method = Field()
  customVerb = Field()
  url = Field()
  clientSharedKey = Field()
  tokenSecret = Field()
  parameters = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @method.GET
  def _getMethod(self) -> QOAuth1Signature.HttpRequestMethod:
    """
    Reads Qt's data member 'QOAuth1Signature::HttpRequestMethod
    QOAuth1SignaturePrivate::method'.
    """
    #  reads the data member QOAuth1Signature::HttpRequestMethod
    #      QOAuth1SignaturePrivate::method
    return QOAuth1Signature.HttpRequestMethod(self.uglySide.call(
        'ritual_get_23QOAuth1SignaturePrivate6method',
    ))

  @customVerb.GET
  def _getCustomVerb(self) -> QByteArray:
    """
    Reads Qt's data member 'QByteArray QOAuth1SignaturePrivate::customVerb'
    in place: what it gives stands for the member itself, and a change made
    through it changes this QOAuth1SignaturePrivate. It keeps this object
    alive while it is held.
    """
    #  reads the data member QByteArray QOAuth1SignaturePrivate::customVerb
    address = self.uglySide.call(
        'ritual_get_23QOAuth1SignaturePrivate10customVerb',
    )
    from ..QtCore import QByteArray
    return QByteArray._cuteInside(address, self)

  @url.GET
  def _getUrl(self) -> QUrl:
    """
    Reads Qt's data member 'QUrl QOAuth1SignaturePrivate::url' in place: what
    it gives stands for the member itself, and a change made through it
    changes this QOAuth1SignaturePrivate. It keeps this object alive while it
    is held.
    """
    #  reads the data member QUrl QOAuth1SignaturePrivate::url
    address = self.uglySide.call('ritual_get_23QOAuth1SignaturePrivate3url')
    from ..QtCore import QUrl
    return QUrl._cuteInside(address, self)

  @clientSharedKey.GET
  def _getClientSharedKey(self) -> str:
    """
    Reads Qt's data member 'QString
    QOAuth1SignaturePrivate::clientSharedKey'.
    """
    #  reads the data member QString QOAuth1SignaturePrivate::clientSharedKey
    return self.uglySide.call(
        'ritual_get_23QOAuth1SignaturePrivate15clientSharedKey',
    )

  @tokenSecret.GET
  def _getTokenSecret(self) -> str:
    """
    Reads Qt's data member 'QString QOAuth1SignaturePrivate::tokenSecret'.
    """
    #  reads the data member QString QOAuth1SignaturePrivate::tokenSecret
    return self.uglySide.call(
        'ritual_get_23QOAuth1SignaturePrivate11tokenSecret',
    )

  @parameters.GET
  def _getParameters(self) -> QMultiMap[str, QVariant]:
    """
    Reads Qt's data member 'QMultiMap<QString, QVariant>
    QOAuth1SignaturePrivate::parameters' in place: what it gives stands for
    the member itself, and a change made through it changes this
    QOAuth1SignaturePrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QMultiMap<QString, QVariant>
    #      QOAuth1SignaturePrivate::parameters
    address = self.uglySide.call(
        'ritual_get_23QOAuth1SignaturePrivate10parameters',
    )
    from ..QtCore import QVariant
    return QMultiMap[str, QVariant]._cuteInside(address, self)

  def secret(self) -> QByteArray:
    """
    Calls Qt's 'QByteArray QOAuth1SignaturePrivate::secret() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qoauth1signatureprivate.html#secret

    Returns
    -------

    QByteArray
      A new cute QByteArray around the copy Qt gave back. Python owns it.
    """
    #  QByteArray QOAuth1SignaturePrivate::secret() const
    address = self.uglySide.call(
        'ritual_ZNK23QOAuth1SignaturePrivate6secretEv',
    )
    from ..QtCore import QByteArray
    return QByteArray._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @method.SET
  def _setMethod(self, value: QOAuth1Signature.HttpRequestMethod) -> None:
    """
    Writes Qt's data member 'QOAuth1Signature::HttpRequestMethod
    QOAuth1SignaturePrivate::method'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, QOAuth1Signature.HttpRequestMethod):
      raise TypeException(
          'method', value, QOAuth1Signature.HttpRequestMethod)
    #  writes the data member QOAuth1Signature::HttpRequestMethod
    #      QOAuth1SignaturePrivate::method
    self.uglySide.call(
        'ritual_set_23QOAuth1SignaturePrivate6method', value.value,
    )

  @customVerb.SET
  def _setCustomVerb(self, value: QByteArray) -> None:
    """
    Writes Qt's data member 'QByteArray QOAuth1SignaturePrivate::customVerb'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QByteArray
    if not isinstance(value, QByteArray):
      raise TypeException('customVerb', value, QByteArray)
    #  writes the data member QByteArray QOAuth1SignaturePrivate::customVerb
    self.uglySide.call(
        'ritual_set_23QOAuth1SignaturePrivate10customVerb',
        self._valueOf(value),
    )

  @url.SET
  def _setUrl(self, value: QUrl) -> None:
    """
    Writes Qt's data member 'QUrl QOAuth1SignaturePrivate::url'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QUrl
    if not isinstance(value, QUrl):
      raise TypeException('url', value, QUrl)
    #  writes the data member QUrl QOAuth1SignaturePrivate::url
    self.uglySide.call(
        'ritual_set_23QOAuth1SignaturePrivate3url', self._valueOf(value),
    )

  @clientSharedKey.SET
  def _setClientSharedKey(self, value: str) -> None:
    """
    Writes Qt's data member 'QString
    QOAuth1SignaturePrivate::clientSharedKey'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('clientSharedKey', value, str)
    #  writes the data member QString
    #      QOAuth1SignaturePrivate::clientSharedKey
    self.uglySide.call(
        'ritual_set_23QOAuth1SignaturePrivate15clientSharedKey', value,
    )

  @tokenSecret.SET
  def _setTokenSecret(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QOAuth1SignaturePrivate::tokenSecret'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('tokenSecret', value, str)
    #  writes the data member QString QOAuth1SignaturePrivate::tokenSecret
    self.uglySide.call(
        'ritual_set_23QOAuth1SignaturePrivate11tokenSecret', value,
    )

  @parameters.SET
  def _setParameters(self, value: QMultiMap[str, QVariant]) -> None:
    """
    Writes Qt's data member 'QMultiMap<QString, QVariant>
    QOAuth1SignaturePrivate::parameters'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    from ..QtCore import QVariant
    if isinstance(value, (list, tuple)):
      value = QMultiMap[str, QVariant](value)
    if not isinstance(value, QMultiMap[str, QVariant]):
      raise TypeException('parameters', value, QMultiMap[str, QVariant])
    #  writes the data member QMultiMap<QString, QVariant>
    #      QOAuth1SignaturePrivate::parameters
    self.uglySide.call(
        'ritual_set_23QOAuth1SignaturePrivate10parameters',
        self._valueOf(value),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QOAuth1SignaturePrivate:
    """
    Gives a new QOAuth1SignaturePrivate made by Qt's copy constructor: a C++
    QOAuth1SignaturePrivate of its own, which Python owns, holding what this
    one holds.
    """
    return QOAuth1SignaturePrivate(self)

  def __deepcopy__(self, memo: dict) -> QOAuth1SignaturePrivate:
    """As '__copy__': C++ copies a QOAuth1SignaturePrivate whole."""
    return QOAuth1SignaturePrivate(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QOAuth1SignaturePrivate::QOAuth1SignaturePrivate()', which is called at
    the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qoauth1signatureprivate.html
    """
    #  QOAuth1SignaturePrivate::QOAuth1SignaturePrivate()
    self._noteCreation(QOAuth1SignaturePrivate, lambda: Rituals.callFrom(
        'QtNetworkAuth', 'ritual_ZN23QOAuth1SignaturePrivateC1Ev',
    ))

  @overload(
      QUrl, QOAuth1Signature.HttpRequestMethod, QMultiMap[str, QVariant],
  )
  @overload(
      QUrl, QOAuth1Signature.HttpRequestMethod, QMultiMap[str, QVariant],
      str,
  )
  @overload(
      QUrl, QOAuth1Signature.HttpRequestMethod, QMultiMap[str, QVariant],
      str, str,
  )
  def __init__(
      self,
      url: QUrl,
      method: QOAuth1Signature.HttpRequestMethod,
      parameters: QMultiMap[str, QVariant],
      clientSharedKey: str = '',
      tokenSecret: str = '',
  ) -> None:
    """
    Notes what was given, for Qt's
    'QOAuth1SignaturePrivate::QOAuth1SignaturePrivate(const QUrl &url,
    QOAuth1Signature::HttpRequestMethod method, const QMultiMap<QString,
    QVariant> &parameters, const QString &clientSharedKey, const QString
    &tokenSecret)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qoauth1signatureprivate.html

    Parameters
    ----------

    url : QUrl
      Passed on as a value: Qt reads the C++ QUrl, which stays Python's own.

    method : QOAuth1Signature.HttpRequestMethod
      Passed on as its number.

    parameters : QMultiMap[str, QVariant]
      Passed on as a map of Qt: Qt reads the C++ map, which stays Python's
      own. A dict of Python is made into one first, and refused when a key or
      a value does not fit.

    clientSharedKey : str
      Passed on as it is: a QString is made of it for the call. May be left
      out, as in Qt: it is then ''.

    tokenSecret : str
      Passed on as it is: a QString is made of it for the call. May be left
      out, as in Qt: it is then ''.
    """
    #  QOAuth1SignaturePrivate::QOAuth1SignaturePrivate(const QUrl &url,
    #      QOAuth1Signature::HttpRequestMethod method, const
    #      QMultiMap<QString, QVariant> &parameters, const QString
    #      &clientSharedKey, const QString &tokenSecret)
    self._noteCreation(QOAuth1SignaturePrivate, lambda: Rituals.callFrom(
        'QtNetworkAuth',
        'ritual_ZN23QOAuth1SignaturePrivateC1ERK4QUrlN16QOAuth1Signature17H'
        'ttpRequestMethodERK9QMultiMapI7QString8QVariantERKS6_SC_',
        self._valueOf(url), method.value, self._valueOf(parameters),
        clientSharedKey, tokenSecret,
    ))

  @overload(THIS)
  def __init__(self, other: QOAuth1SignaturePrivate) -> None:
    """
    Notes what was given, for Qt's
    'QOAuth1SignaturePrivate::QOAuth1SignaturePrivate(const
    QOAuth1SignaturePrivate &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qoauth1signatureprivate.html

    Parameters
    ----------

    other : QOAuth1SignaturePrivate
      Passed on as a value: Qt reads the C++ QOAuth1SignaturePrivate, which
      stays Python's own.
    """
    #  QOAuth1SignaturePrivate::QOAuth1SignaturePrivate(const
    #      QOAuth1SignaturePrivate &other)
    self._noteCreation(QOAuth1SignaturePrivate, lambda: Rituals.callFrom(
        'QtNetworkAuth', 'ritual_ZN23QOAuth1SignaturePrivateC1ERKS_',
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

  @staticmethod
  def encodeHeaders(*__, **_) -> Never:
    """
    Qt's 'QByteArray QOAuth1SignaturePrivate::encodeHeaders(const
    QMultiMap<QString, QVariant> &headers)': leans on
    'QOAuth1SignaturePrivate::parameterString(QMultiMap<QString, QVariant>
    const&)', which Qt's source does not mark for use from outside Qt and has
    no code for that could be taken.
    """
    raise NotImplementedError(
        "'QOAuth1SignaturePrivate.encodeHeaders' has no cute function yet. "
        "Qt's 'QByteArray QOAuth1SignaturePrivate::encodeHeaders(const "
        "QMultiMap<QString, QVariant> &headers)': leans on "
        "'QOAuth1SignaturePrivate::parameterString(QMultiMap<QString, "
        "QVariant> const&)', which Qt's source does not mark for use from "
        "outside Qt and has no code for that could be taken.")

  @staticmethod
  def parameterString(*__, **_) -> Never:
    """
    Qt's 'QByteArray QOAuth1SignaturePrivate::parameterString(const
    QMultiMap<QString, QVariant> &parameters)': Qt's library has no name for
    it, and its code in Qt's source does not compile apart from its file:
    unknown type name 'loggingCategory'; did you mean 'QLoggingCategory'?.
    """
    raise NotImplementedError(
        "'QOAuth1SignaturePrivate.parameterString' has no cute function "
        "yet. Qt's 'QByteArray "
        "QOAuth1SignaturePrivate::parameterString(const QMultiMap<QString, "
        "QVariant> &parameters)': Qt's library has no name for it, and its "
        "code in Qt's source does not compile apart from its file: unknown "
        "type name 'loggingCategory'; did you mean 'QLoggingCategory'?.")

  @staticmethod
  def signatureBaseString(*__, **_) -> Never:
    """
    Qt's 'QByteArray QOAuth1SignaturePrivate::signatureBaseString() const':
    Qt's library has no name for it, and its code in Qt's source does not
    compile apart from its file: unknown type name 'loggingCategory'; did you
    mean 'QLoggingCategory'?.
    """
    raise NotImplementedError(
        "'QOAuth1SignaturePrivate.signatureBaseString' has no cute function "
        "yet. Qt's 'QByteArray "
        "QOAuth1SignaturePrivate::signatureBaseString() const': Qt's "
        "library has no name for it, and its code in Qt's source does not "
        "compile apart from its file: unknown type name 'loggingCategory'; "
        "did you mean 'QLoggingCategory'?.")
