"""
QHttpNetworkRequestPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtNetwork/6.12.0/QtNetwork/private/qhttpnetworkrequest_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means QHttpNetworkRequestPrivate to be private: it declares the class
#  in a header it calls private. cutienator does not care. Qt hands objects
#  of the class out all the same, and a class we are handed is a class we
#  have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, WAIT
from ..occult import Rituals
from . import QHttpNetworkHeaderPrivate, QHttpNetworkRequest, QNetworkRequest

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QByteArray, QUrl
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QUrl = WAIT['QUrl']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QHttpNetworkRequestPrivate(QHttpNetworkHeaderPrivate):
  """
  The cute side of Qt's QHttpNetworkRequestPrivate: a plain Python object
  standing in front of one C++ QHttpNetworkRequestPrivate.

  It is built on the cute 'QHttpNetworkHeaderPrivate', as Qt's
  QHttpNetworkRequestPrivate is built on Qt's QHttpNetworkHeaderPrivate, and
  has everything that class has.

  C++ hands a QHttpNetworkRequestPrivate around as a copy, so every C++
  QHttpNetworkRequestPrivate behind a cute one is Python's own: it is
  removed, by the ritual named in '__delete_ritual__', when the cute object
  goes.

  What exists
  -----------

  Every function of Qt's QHttpNetworkRequestPrivate that has a ritual and
  that Python can call so far, 2 names in all: '__eq__', 'header'. It can be
  made from Python, in 2 ways; see '__init__'. The data members of Qt's
  QHttpNetworkRequestPrivate that Python can read are attributes, 17 in all:
  'operation', 'customVerb', 'fullLocalServerName', 'priority',
  'uploadByteDevice', 'autoDecompress', 'pipeliningAllowed', 'http2Allowed',
  'http2Direct', 'h2cAllowed', 'withCredentials', 'ssl', 'preConnect',
  'needResendWithCredentials', 'redirectCount', 'redirectPolicy',
  'peerVerifyName'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QHttpNetworkRequestPrivate::~QHttpNetworkRequestPrivate()': the
    destructor: Python removes its C++ QHttpNetworkRequestPrivate by it, and
    has no other use for it.

  What to expect
  --------------

  - The C++ QHttpNetworkRequestPrivate is created at the first use, not by
    'QHttpNetworkRequestPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QHttpNetworkRequestPrivate back gives a copy the
    ritual made for Python, in a new cute QHttpNetworkRequestPrivate.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(QHttpNetworkRequest, bool)
  def header(request: QHttpNetworkRequest, throughProxy: bool) -> QByteArray:
    """
    Calls Qt's 'QByteArray QHttpNetworkRequestPrivate::header(const
    QHttpNetworkRequest &request, bool throughProxy)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qhttpnetworkrequestprivate.html#header

    Parameters
    ----------

    request : QHttpNetworkRequest
      Passed on as a value: Qt reads the C++ QHttpNetworkRequest, which stays
      Python's own.

    throughProxy : bool
      Passed on as it is.

    Returns
    -------

    QByteArray
      A new cute QByteArray around the copy Qt gave back. Python owns it.
    """
    #  QByteArray QHttpNetworkRequestPrivate::header(const
    #      QHttpNetworkRequest &request, bool throughProxy)
    address = Rituals.callFrom(
        'QtNetwork',
        'ritual_ZN26QHttpNetworkRequestPrivate6headerERK19QHttpNetworkReque'
        'stb',
        CuteMixin._valueOf(request), throughProxy,
    )
    from ..QtCore import QByteArray
    return QByteArray._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QHttpNetworkRequestPrivate'

  #  Qt's '~QHttpNetworkRequestPrivate()'. Naming it makes this a value
  #  class: Python owns every C++ QHttpNetworkRequestPrivate behind a cute
  #  one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN26QHttpNetworkRequestPrivateD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QHttpNetworkRequestPrivate, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  operation = Field()
  customVerb = Field()
  fullLocalServerName = Field()
  priority = Field()
  uploadByteDevice = Field()
  autoDecompress = Field()
  pipeliningAllowed = Field()
  http2Allowed = Field()
  http2Direct = Field()
  h2cAllowed = Field()
  withCredentials = Field()
  ssl = Field()
  preConnect = Field()
  needResendWithCredentials = Field()
  redirectCount = Field()
  redirectPolicy = Field()
  peerVerifyName = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @operation.GET
  def _getOperation(self) -> QHttpNetworkRequest.Operation:
    """
    Reads Qt's data member 'QHttpNetworkRequest::Operation
    QHttpNetworkRequestPrivate::operation'.
    """
    #  reads the data member QHttpNetworkRequest::Operation
    #      QHttpNetworkRequestPrivate::operation
    return QHttpNetworkRequest.Operation(self.uglySide.call(
        'ritual_get_26QHttpNetworkRequestPrivate9operation',
    ))

  @customVerb.GET
  def _getCustomVerb(self) -> QByteArray:
    """
    Reads Qt's data member 'QByteArray
    QHttpNetworkRequestPrivate::customVerb' in place: what it gives stands
    for the member itself, and a change made through it changes this
    QHttpNetworkRequestPrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QByteArray
    #      QHttpNetworkRequestPrivate::customVerb
    address = self.uglySide.call(
        'ritual_get_26QHttpNetworkRequestPrivate10customVerb',
    )
    from ..QtCore import QByteArray
    return QByteArray._cuteInside(address, self)

  @fullLocalServerName.GET
  def _getFullLocalServerName(self) -> str:
    """
    Reads Qt's data member 'QString
    QHttpNetworkRequestPrivate::fullLocalServerName'.
    """
    #  reads the data member QString
    #      QHttpNetworkRequestPrivate::fullLocalServerName
    return self.uglySide.call(
        'ritual_get_26QHttpNetworkRequestPrivate19fullLocalServerName',
    )

  @priority.GET
  def _getPriority(self) -> QHttpNetworkRequest.Priority:
    """
    Reads Qt's data member 'QHttpNetworkRequest::Priority
    QHttpNetworkRequestPrivate::priority'.
    """
    #  reads the data member QHttpNetworkRequest::Priority
    #      QHttpNetworkRequestPrivate::priority
    return QHttpNetworkRequest.Priority(self.uglySide.call(
        'ritual_get_26QHttpNetworkRequestPrivate8priority',
    ))

  @uploadByteDevice.GET
  def _getUploadByteDevice(self) -> Optional[QNonContiguousByteDevice]:
    """
    Reads Qt's data member 'QNonContiguousByteDevice *
    QHttpNetworkRequestPrivate::uploadByteDevice'.
    """
    #  reads the data member QNonContiguousByteDevice *
    #      QHttpNetworkRequestPrivate::uploadByteDevice
    address = self.uglySide.call(
        'ritual_get_26QHttpNetworkRequestPrivate16uploadByteDevice',
    )
    from ..QtCore import QNonContiguousByteDevice
    return QNonContiguousByteDevice._cuteAt(address)

  @autoDecompress.GET
  def _getAutoDecompress(self) -> bool:
    """
    Reads Qt's data member 'bool QHttpNetworkRequestPrivate::autoDecompress'.
    """
    #  reads the data member bool QHttpNetworkRequestPrivate::autoDecompress
    return self.uglySide.call(
        'ritual_get_26QHttpNetworkRequestPrivate14autoDecompress',
    )

  @pipeliningAllowed.GET
  def _getPipeliningAllowed(self) -> bool:
    """
    Reads Qt's data member 'bool
    QHttpNetworkRequestPrivate::pipeliningAllowed'.
    """
    #  reads the data member bool
    #      QHttpNetworkRequestPrivate::pipeliningAllowed
    return self.uglySide.call(
        'ritual_get_26QHttpNetworkRequestPrivate17pipeliningAllowed',
    )

  @http2Allowed.GET
  def _getHttp2Allowed(self) -> bool:
    """
    Reads Qt's data member 'bool QHttpNetworkRequestPrivate::http2Allowed'.
    """
    #  reads the data member bool QHttpNetworkRequestPrivate::http2Allowed
    return self.uglySide.call(
        'ritual_get_26QHttpNetworkRequestPrivate12http2Allowed',
    )

  @http2Direct.GET
  def _getHttp2Direct(self) -> bool:
    """
    Reads Qt's data member 'bool QHttpNetworkRequestPrivate::http2Direct'.
    """
    #  reads the data member bool QHttpNetworkRequestPrivate::http2Direct
    return self.uglySide.call(
        'ritual_get_26QHttpNetworkRequestPrivate11http2Direct',
    )

  @h2cAllowed.GET
  def _getH2cAllowed(self) -> bool:
    """
    Reads Qt's data member 'bool QHttpNetworkRequestPrivate::h2cAllowed'.
    """
    #  reads the data member bool QHttpNetworkRequestPrivate::h2cAllowed
    return self.uglySide.call(
        'ritual_get_26QHttpNetworkRequestPrivate10h2cAllowed',
    )

  @withCredentials.GET
  def _getWithCredentials(self) -> bool:
    """
    Reads Qt's data member 'bool
    QHttpNetworkRequestPrivate::withCredentials'.
    """
    #  reads the data member bool QHttpNetworkRequestPrivate::withCredentials
    return self.uglySide.call(
        'ritual_get_26QHttpNetworkRequestPrivate15withCredentials',
    )

  @ssl.GET
  def _getSsl(self) -> bool:
    """
    Reads Qt's data member 'bool QHttpNetworkRequestPrivate::ssl'.
    """
    #  reads the data member bool QHttpNetworkRequestPrivate::ssl
    return self.uglySide.call('ritual_get_26QHttpNetworkRequestPrivate3ssl')

  @preConnect.GET
  def _getPreConnect(self) -> bool:
    """
    Reads Qt's data member 'bool QHttpNetworkRequestPrivate::preConnect'.
    """
    #  reads the data member bool QHttpNetworkRequestPrivate::preConnect
    return self.uglySide.call(
        'ritual_get_26QHttpNetworkRequestPrivate10preConnect',
    )

  @needResendWithCredentials.GET
  def _getNeedResendWithCredentials(self) -> bool:
    """
    Reads Qt's data member 'bool
    QHttpNetworkRequestPrivate::needResendWithCredentials'.
    """
    #  reads the data member bool
    #      QHttpNetworkRequestPrivate::needResendWithCredentials
    return self.uglySide.call(
        'ritual_get_26QHttpNetworkRequestPrivate25needResendWithCredentials',
    )

  @redirectCount.GET
  def _getRedirectCount(self) -> int:
    """
    Reads Qt's data member 'int QHttpNetworkRequestPrivate::redirectCount'.
    """
    #  reads the data member int QHttpNetworkRequestPrivate::redirectCount
    return self.uglySide.call(
        'ritual_get_26QHttpNetworkRequestPrivate13redirectCount',
    )

  @redirectPolicy.GET
  def _getRedirectPolicy(self) -> QNetworkRequest.RedirectPolicy:
    """
    Reads Qt's data member 'QNetworkRequest::RedirectPolicy
    QHttpNetworkRequestPrivate::redirectPolicy'.
    """
    #  reads the data member QNetworkRequest::RedirectPolicy
    #      QHttpNetworkRequestPrivate::redirectPolicy
    return QNetworkRequest.RedirectPolicy(self.uglySide.call(
        'ritual_get_26QHttpNetworkRequestPrivate14redirectPolicy',
    ))

  @peerVerifyName.GET
  def _getPeerVerifyName(self) -> str:
    """
    Reads Qt's data member 'QString
    QHttpNetworkRequestPrivate::peerVerifyName'.
    """
    #  reads the data member QString
    #      QHttpNetworkRequestPrivate::peerVerifyName
    return self.uglySide.call(
        'ritual_get_26QHttpNetworkRequestPrivate14peerVerifyName',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @operation.SET
  def _setOperation(self, value: QHttpNetworkRequest.Operation) -> None:
    """
    Writes Qt's data member 'QHttpNetworkRequest::Operation
    QHttpNetworkRequestPrivate::operation'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, QHttpNetworkRequest.Operation):
      raise TypeException('operation', value, QHttpNetworkRequest.Operation)
    #  writes the data member QHttpNetworkRequest::Operation
    #      QHttpNetworkRequestPrivate::operation
    self.uglySide.call(
        'ritual_set_26QHttpNetworkRequestPrivate9operation', value.value,
    )

  @customVerb.SET
  def _setCustomVerb(self, value: QByteArray) -> None:
    """
    Writes Qt's data member 'QByteArray
    QHttpNetworkRequestPrivate::customVerb'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from ..QtCore import QByteArray
    if not isinstance(value, QByteArray):
      raise TypeException('customVerb', value, QByteArray)
    #  writes the data member QByteArray
    #      QHttpNetworkRequestPrivate::customVerb
    self.uglySide.call(
        'ritual_set_26QHttpNetworkRequestPrivate10customVerb',
        self._valueOf(value),
    )

  @fullLocalServerName.SET
  def _setFullLocalServerName(self, value: str) -> None:
    """
    Writes Qt's data member 'QString
    QHttpNetworkRequestPrivate::fullLocalServerName'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('fullLocalServerName', value, str)
    #  writes the data member QString
    #      QHttpNetworkRequestPrivate::fullLocalServerName
    self.uglySide.call(
        'ritual_set_26QHttpNetworkRequestPrivate19fullLocalServerName',
        value,
    )

  @priority.SET
  def _setPriority(self, value: QHttpNetworkRequest.Priority) -> None:
    """
    Writes Qt's data member 'QHttpNetworkRequest::Priority
    QHttpNetworkRequestPrivate::priority'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    if not isinstance(value, QHttpNetworkRequest.Priority):
      raise TypeException('priority', value, QHttpNetworkRequest.Priority)
    #  writes the data member QHttpNetworkRequest::Priority
    #      QHttpNetworkRequestPrivate::priority
    self.uglySide.call(
        'ritual_set_26QHttpNetworkRequestPrivate8priority', value.value,
    )

  @uploadByteDevice.SET
  def _setUploadByteDevice(self, value: QNonContiguousByteDevice) -> None:
    """
    Writes Qt's data member 'QNonContiguousByteDevice *
    QHttpNetworkRequestPrivate::uploadByteDevice'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from ..QtCore import QNonContiguousByteDevice
    if not isinstance(value, (QNonContiguousByteDevice, NoneType)):
      raise TypeException(
          'uploadByteDevice', value, QNonContiguousByteDevice, NoneType)
    #  writes the data member QNonContiguousByteDevice *
    #      QHttpNetworkRequestPrivate::uploadByteDevice
    self.uglySide.call(
        'ritual_set_26QHttpNetworkRequestPrivate16uploadByteDevice',
        self._addressOf(value),
    )

  @autoDecompress.SET
  def _setAutoDecompress(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QHttpNetworkRequestPrivate::autoDecompress'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('autoDecompress', value, bool)
    #  writes the data member bool QHttpNetworkRequestPrivate::autoDecompress
    self.uglySide.call(
        'ritual_set_26QHttpNetworkRequestPrivate14autoDecompress', value,
    )

  @pipeliningAllowed.SET
  def _setPipeliningAllowed(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QHttpNetworkRequestPrivate::pipeliningAllowed'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('pipeliningAllowed', value, bool)
    #  writes the data member bool
    #      QHttpNetworkRequestPrivate::pipeliningAllowed
    self.uglySide.call(
        'ritual_set_26QHttpNetworkRequestPrivate17pipeliningAllowed', value,
    )

  @http2Allowed.SET
  def _setHttp2Allowed(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QHttpNetworkRequestPrivate::http2Allowed'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('http2Allowed', value, bool)
    #  writes the data member bool QHttpNetworkRequestPrivate::http2Allowed
    self.uglySide.call(
        'ritual_set_26QHttpNetworkRequestPrivate12http2Allowed', value,
    )

  @http2Direct.SET
  def _setHttp2Direct(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QHttpNetworkRequestPrivate::http2Direct'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('http2Direct', value, bool)
    #  writes the data member bool QHttpNetworkRequestPrivate::http2Direct
    self.uglySide.call(
        'ritual_set_26QHttpNetworkRequestPrivate11http2Direct', value,
    )

  @h2cAllowed.SET
  def _setH2cAllowed(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QHttpNetworkRequestPrivate::h2cAllowed'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('h2cAllowed', value, bool)
    #  writes the data member bool QHttpNetworkRequestPrivate::h2cAllowed
    self.uglySide.call(
        'ritual_set_26QHttpNetworkRequestPrivate10h2cAllowed', value,
    )

  @withCredentials.SET
  def _setWithCredentials(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QHttpNetworkRequestPrivate::withCredentials'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('withCredentials', value, bool)
    #  writes the data member bool
    #      QHttpNetworkRequestPrivate::withCredentials
    self.uglySide.call(
        'ritual_set_26QHttpNetworkRequestPrivate15withCredentials', value,
    )

  @ssl.SET
  def _setSsl(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QHttpNetworkRequestPrivate::ssl'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('ssl', value, bool)
    #  writes the data member bool QHttpNetworkRequestPrivate::ssl
    self.uglySide.call('ritual_set_26QHttpNetworkRequestPrivate3ssl', value)

  @preConnect.SET
  def _setPreConnect(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QHttpNetworkRequestPrivate::preConnect'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('preConnect', value, bool)
    #  writes the data member bool QHttpNetworkRequestPrivate::preConnect
    self.uglySide.call(
        'ritual_set_26QHttpNetworkRequestPrivate10preConnect', value,
    )

  @needResendWithCredentials.SET
  def _setNeedResendWithCredentials(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QHttpNetworkRequestPrivate::needResendWithCredentials'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('needResendWithCredentials', value, bool)
    #  writes the data member bool
    #      QHttpNetworkRequestPrivate::needResendWithCredentials
    self.uglySide.call(
        'ritual_set_26QHttpNetworkRequestPrivate25needResendWithCredentials',
        value,
    )

  @redirectCount.SET
  def _setRedirectCount(self, value: int) -> None:
    """
    Writes Qt's data member 'int QHttpNetworkRequestPrivate::redirectCount'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('redirectCount', value, int)
    #  writes the data member int QHttpNetworkRequestPrivate::redirectCount
    self.uglySide.call(
        'ritual_set_26QHttpNetworkRequestPrivate13redirectCount', value,
    )

  @redirectPolicy.SET
  def _setRedirectPolicy(
      self,
      value: QNetworkRequest.RedirectPolicy,
  ) -> None:
    """
    Writes Qt's data member 'QNetworkRequest::RedirectPolicy
    QHttpNetworkRequestPrivate::redirectPolicy'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, QNetworkRequest.RedirectPolicy):
      raise TypeException(
          'redirectPolicy', value, QNetworkRequest.RedirectPolicy)
    #  writes the data member QNetworkRequest::RedirectPolicy
    #      QHttpNetworkRequestPrivate::redirectPolicy
    self.uglySide.call(
        'ritual_set_26QHttpNetworkRequestPrivate14redirectPolicy',
        value.value,
    )

  @peerVerifyName.SET
  def _setPeerVerifyName(self, value: str) -> None:
    """
    Writes Qt's data member 'QString
    QHttpNetworkRequestPrivate::peerVerifyName'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('peerVerifyName', value, str)
    #  writes the data member QString
    #      QHttpNetworkRequestPrivate::peerVerifyName
    self.uglySide.call(
        'ritual_set_26QHttpNetworkRequestPrivate14peerVerifyName', value,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QHttpNetworkRequestPrivate:
    """
    Gives a new QHttpNetworkRequestPrivate made by Qt's copy constructor: a
    C++ QHttpNetworkRequestPrivate of its own, which Python owns, holding
    what this one holds.
    """
    return QHttpNetworkRequestPrivate(self)

  def __deepcopy__(self, memo: dict) -> QHttpNetworkRequestPrivate:
    """As '__copy__': C++ copies a QHttpNetworkRequestPrivate whole."""
    return QHttpNetworkRequestPrivate(self)

  @overload(THIS)
  def __eq__(self, other: QHttpNetworkRequestPrivate) -> bool:
    """
    Calls Qt's 'bool QHttpNetworkRequestPrivate::operator==(const
    QHttpNetworkRequestPrivate &other) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qhttpnetworkrequestprivate.html#operator==

    Parameters
    ----------

    other : QHttpNetworkRequestPrivate
      Passed on as a value: Qt reads the C++ QHttpNetworkRequestPrivate,
      which stays Python's own.
    """
    #  bool QHttpNetworkRequestPrivate::operator==(const
    #      QHttpNetworkRequestPrivate &other) const
    return self.uglySide.call(
        'ritual_ZNK26QHttpNetworkRequestPrivateeqERKS_',
        self._valueOf(other),
    )

  @overload.fallback
  def __eq__(self, *args: object) -> object:
    """
    Tells Python that no function of this name takes what it was
    handed, with Python's own word for it. Python then asks the
    other side of the operator.
    """
    return NotImplemented

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(QHttpNetworkRequest.Operation, QHttpNetworkRequest.Priority)
  @overload(
      QHttpNetworkRequest.Operation, QHttpNetworkRequest.Priority, QUrl,
  )
  def __init__(
      self,
      op: QHttpNetworkRequest.Operation,
      pri: QHttpNetworkRequest.Priority,
      newUrl: Optional[QUrl] = None,
  ) -> None:
    """
    Notes what was given, for Qt's
    'QHttpNetworkRequestPrivate::QHttpNetworkRequestPrivate(
    QHttpNetworkRequest::Operation op, QHttpNetworkRequest::Priority pri,
    const QUrl &newUrl)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qhttpnetworkrequestprivate.html

    Parameters
    ----------

    op : QHttpNetworkRequest.Operation
      Passed on as its number.

    pri : QHttpNetworkRequest.Priority
      Passed on as its number.

    newUrl : Optional[QUrl]
      Passed on as a value: Qt reads the C++ QUrl, which stays Python's own.
      May be left out, as in Qt: a new 'QUrl()' is then passed on.
    """
    #  QHttpNetworkRequestPrivate::QHttpNetworkRequestPrivate(
    #      QHttpNetworkRequest::Operation op, QHttpNetworkRequest::Priority
    #      pri, const QUrl &newUrl)
    if newUrl is None:
      from ..QtCore import QUrl
      newUrl = QUrl()
    self._noteCreation(QHttpNetworkRequestPrivate, lambda: Rituals.callFrom(
        'QtNetwork',
        'ritual_ZN26QHttpNetworkRequestPrivateC1EN19QHttpNetworkRequest9Ope'
        'rationENS0_8PriorityERK4QUrl',
        op.value, pri.value, self._valueOf(newUrl),
    ))

  @overload(THIS)
  def __init__(self, other: QHttpNetworkRequestPrivate) -> None:
    """
    Notes what was given, for Qt's
    'QHttpNetworkRequestPrivate::QHttpNetworkRequestPrivate(const
    QHttpNetworkRequestPrivate &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qhttpnetworkrequestprivate.html

    Parameters
    ----------

    other : QHttpNetworkRequestPrivate
      Passed on as a value: Qt reads the C++ QHttpNetworkRequestPrivate,
      which stays Python's own.
    """
    #  QHttpNetworkRequestPrivate::QHttpNetworkRequestPrivate(const
    #      QHttpNetworkRequestPrivate &other)
    self._noteCreation(QHttpNetworkRequestPrivate, lambda: Rituals.callFrom(
        'QtNetwork', 'ritual_ZN26QHttpNetworkRequestPrivateC1ERKS_',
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
