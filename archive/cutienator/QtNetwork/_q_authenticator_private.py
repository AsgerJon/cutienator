"""
QAuthenticatorPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtNetwork/6.12.0/QtNetwork/private/qauthenticator_p.h, Qt 6.12.0. Changes
#  made here are lost.
#
#  Qt means QAuthenticatorPrivate to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.keenum import Kee
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, CuteNum, MetaCute, WAIT
from ..occult import Rituals
from ..QtCore import QHash

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QByteArray, QByteArrayView
  from . import QAuthenticator, QHttpHeaders
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QAuthenticator = WAIT['QAuthenticator']
  QByteArrayView = WAIT['QByteArrayView']
  QHttpHeaders = WAIT['QHttpHeaders']


class QAuthenticatorPrivate(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QAuthenticatorPrivate: a plain Python object standing
  in front of one C++ QAuthenticatorPrivate.

  What exists
  -----------

  Every function of Qt's QAuthenticatorPrivate that has a ritual and that
  Python can call so far, 8 names in all: 'swap', 'calculateResponse',
  'getPrivate', 'digestMd5Response', 'parseDigestAuthenticationChallenge',
  'parseHttpResponse', 'updateCredentials', 'isMethodSupported'. It can be
  made from Python, in 1 way; see '__init__'. The data members of Qt's
  QAuthenticatorPrivate that Python can read are attributes, 13 in all:
  'user', 'extractedUser', 'password', 'options', 'method', 'realm',
  'challenge', 'hasFailed', 'phase', 'cnonce', 'nonceCount', 'workstation',
  'userDomain'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QAuthenticatorPrivate
    &QAuthenticatorPrivate::operator=(QAuthenticatorPrivate &&other)':
    assignment: Python binds a name and has no operator for it.
  - Qt's 'QAuthenticatorPrivate::~QAuthenticatorPrivate()': the destructor:
    Python never removes a C++ QAuthenticatorPrivate.
  - Qt's 'const QAuthenticatorPrivate
    *QAuthenticatorPrivate::getPrivate(const QAuthenticator &auth)': takes in
    Python what 'QAuthenticatorPrivate
    *QAuthenticatorPrivate::getPrivate(QAuthenticator &auth)' takes.

  What to expect
  --------------

  - The C++ QAuthenticatorPrivate is created at the first use, not by
    'QAuthenticatorPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QAuthenticatorPrivate.
  """

  #  The enums Qt writes inside QAuthenticatorPrivate, each a class in here
  #  as in C++, and the names Qt has for the combinations of its flags enums.

  class Method(CuteNum):
    """
    The enum 'QAuthenticatorPrivate::Method' of Qt, with the 5 names Qt gives
    in it.
    """

    NULL = Kee[int](0)
    Basic = Kee[int](1)
    Negotiate = Kee[int](2)
    Ntlm = Kee[int](3)
    DigestMd5 = Kee[int](4)

  class Phase(CuteNum):
    """
    The enum 'QAuthenticatorPrivate::Phase' of Qt, with the 5 names Qt gives
    in it.
    """

    Start = Kee[int](0)
    Phase1 = Kee[int](1)
    Phase2 = Kee[int](2)
    Done = Kee[int](3)
    Invalid = Kee[int](4)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(QAuthenticator)
  def getPrivate(auth: QAuthenticator) -> Optional[QAuthenticatorPrivate]:
    """
    Calls Qt's 'QAuthenticatorPrivate
    *QAuthenticatorPrivate::getPrivate(QAuthenticator &auth)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qauthenticatorprivate.html#getPrivate

    Parameters
    ----------

    auth : QAuthenticator
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    Returns
    -------

    Optional[QAuthenticatorPrivate]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QAuthenticatorPrivate
    #      *QAuthenticatorPrivate::getPrivate(QAuthenticator &auth)
    address = Rituals.callFrom(
        'QtNetwork',
        'ritual_ZN21QAuthenticatorPrivate10getPrivateER14QAuthenticator',
        CuteMixin._addressOf(auth),
    )
    return QAuthenticatorPrivate._cuteAt(address)

  @staticmethod
  @overload(QByteArrayView)
  def parseDigestAuthenticationChallenge(
      challenge: QByteArrayView,
  ) -> QHash[QByteArray, QByteArray]:
    """
    Calls Qt's 'QHash<QByteArray, QByteArray>
    QAuthenticatorPrivate::parseDigestAuthenticationChallenge(QByteArrayView
    challenge)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qauthenticatorprivate.html

    Parameters
    ----------

    challenge : QByteArrayView
      Passed on as a value: Qt reads the C++ QByteArrayView, which stays
      Python's own.

    Returns
    -------

    QHash[QByteArray, QByteArray]
      A new cute map around the copy Qt gave back. Python owns it.
    """
    #  QHash<QByteArray, QByteArray>
    #      QAuthenticatorPrivate::parseDigestAuthenticationChallenge(
    #      QByteArrayView challenge)
    address = Rituals.callFrom(
        'QtNetwork',
        'ritual_ZN21QAuthenticatorPrivate34parseDigestAuthenticationChallen'
        'geE14QByteArrayView',
        CuteMixin._valueOf(challenge),
    )
    from ..QtCore import QByteArray
    return QHash[QByteArray, QByteArray]._cuteOwning(address)

  @staticmethod
  @overload(QByteArrayView)
  def isMethodSupported(method: QByteArrayView) -> bool:
    """
    Calls Qt's 'bool QAuthenticatorPrivate::isMethodSupported(QByteArrayView
    method)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qauthenticatorprivate.html#isMethodSupported

    Parameters
    ----------

    method : QByteArrayView
      Passed on as a value: Qt reads the C++ QByteArrayView, which stays
      Python's own.
    """
    #  bool QAuthenticatorPrivate::isMethodSupported(QByteArrayView method)
    return Rituals.callFrom(
        'QtNetwork',
        'ritual_ZN21QAuthenticatorPrivate17isMethodSupportedE14QByteArrayVi'
        'ew',
        CuteMixin._valueOf(method),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QAuthenticatorPrivate'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QAuthenticatorPrivate, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  user = Field()
  extractedUser = Field()
  password = Field()
  options = Field()
  method = Field()
  realm = Field()
  challenge = Field()
  hasFailed = Field()
  phase = Field()
  cnonce = Field()
  nonceCount = Field()
  workstation = Field()
  userDomain = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @user.GET
  def _getUser(self) -> str:
    """
    Reads Qt's data member 'QString QAuthenticatorPrivate::user'.
    """
    #  reads the data member QString QAuthenticatorPrivate::user
    return self.uglySide.call('ritual_get_21QAuthenticatorPrivate4user')

  @extractedUser.GET
  def _getExtractedUser(self) -> str:
    """
    Reads Qt's data member 'QString QAuthenticatorPrivate::extractedUser'.
    """
    #  reads the data member QString QAuthenticatorPrivate::extractedUser
    return self.uglySide.call(
        'ritual_get_21QAuthenticatorPrivate13extractedUser',
    )

  @password.GET
  def _getPassword(self) -> str:
    """
    Reads Qt's data member 'QString QAuthenticatorPrivate::password'.
    """
    #  reads the data member QString QAuthenticatorPrivate::password
    return self.uglySide.call('ritual_get_21QAuthenticatorPrivate8password')

  @options.GET
  def _getOptions(self) -> QHash[str, QVariant]:
    """
    Reads Qt's data member 'QVariantHash QAuthenticatorPrivate::options' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QAuthenticatorPrivate. It keeps this object alive
    while it is held.
    """
    #  reads the data member QVariantHash QAuthenticatorPrivate::options
    address = self.uglySide.call(
        'ritual_get_21QAuthenticatorPrivate7options',
    )
    from ..QtCore import QVariant
    return QHash[str, QVariant]._cuteInside(address, self)

  @method.GET
  def _getMethod(self) -> Method:
    """
    Reads Qt's data member 'QAuthenticatorPrivate::Method
    QAuthenticatorPrivate::method'.
    """
    #  reads the data member Method QAuthenticatorPrivate::method
    return QAuthenticatorPrivate.Method(self.uglySide.call(
        'ritual_get_21QAuthenticatorPrivate6method',
    ))

  @realm.GET
  def _getRealm(self) -> str:
    """
    Reads Qt's data member 'QString QAuthenticatorPrivate::realm'.
    """
    #  reads the data member QString QAuthenticatorPrivate::realm
    return self.uglySide.call('ritual_get_21QAuthenticatorPrivate5realm')

  @challenge.GET
  def _getChallenge(self) -> QByteArray:
    """
    Reads Qt's data member 'QByteArray QAuthenticatorPrivate::challenge' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QAuthenticatorPrivate. It keeps this object alive
    while it is held.
    """
    #  reads the data member QByteArray QAuthenticatorPrivate::challenge
    address = self.uglySide.call(
        'ritual_get_21QAuthenticatorPrivate9challenge',
    )
    from ..QtCore import QByteArray
    return QByteArray._cuteInside(address, self)

  @hasFailed.GET
  def _getHasFailed(self) -> bool:
    """
    Reads Qt's data member 'bool QAuthenticatorPrivate::hasFailed'.
    """
    #  reads the data member bool QAuthenticatorPrivate::hasFailed
    return self.uglySide.call('ritual_get_21QAuthenticatorPrivate9hasFailed')

  @phase.GET
  def _getPhase(self) -> Phase:
    """
    Reads Qt's data member 'QAuthenticatorPrivate::Phase
    QAuthenticatorPrivate::phase'.
    """
    #  reads the data member Phase QAuthenticatorPrivate::phase
    return QAuthenticatorPrivate.Phase(self.uglySide.call(
        'ritual_get_21QAuthenticatorPrivate5phase',
    ))

  @cnonce.GET
  def _getCnonce(self) -> QByteArray:
    """
    Reads Qt's data member 'QByteArray QAuthenticatorPrivate::cnonce' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QAuthenticatorPrivate. It keeps this object alive
    while it is held.
    """
    #  reads the data member QByteArray QAuthenticatorPrivate::cnonce
    address = self.uglySide.call('ritual_get_21QAuthenticatorPrivate6cnonce')
    from ..QtCore import QByteArray
    return QByteArray._cuteInside(address, self)

  @nonceCount.GET
  def _getNonceCount(self) -> int:
    """
    Reads Qt's data member 'int QAuthenticatorPrivate::nonceCount'.
    """
    #  reads the data member int QAuthenticatorPrivate::nonceCount
    return self.uglySide.call(
        'ritual_get_21QAuthenticatorPrivate10nonceCount',
    )

  @workstation.GET
  def _getWorkstation(self) -> str:
    """
    Reads Qt's data member 'QString QAuthenticatorPrivate::workstation'.
    """
    #  reads the data member QString QAuthenticatorPrivate::workstation
    return self.uglySide.call(
        'ritual_get_21QAuthenticatorPrivate11workstation',
    )

  @userDomain.GET
  def _getUserDomain(self) -> str:
    """
    Reads Qt's data member 'QString QAuthenticatorPrivate::userDomain'.
    """
    #  reads the data member QString QAuthenticatorPrivate::userDomain
    return self.uglySide.call(
        'ritual_get_21QAuthenticatorPrivate10userDomain',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @user.SET
  def _setUser(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QAuthenticatorPrivate::user'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('user', value, str)
    #  writes the data member QString QAuthenticatorPrivate::user
    self.uglySide.call('ritual_set_21QAuthenticatorPrivate4user', value)

  @extractedUser.SET
  def _setExtractedUser(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QAuthenticatorPrivate::extractedUser'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('extractedUser', value, str)
    #  writes the data member QString QAuthenticatorPrivate::extractedUser
    self.uglySide.call(
        'ritual_set_21QAuthenticatorPrivate13extractedUser', value,
    )

  @password.SET
  def _setPassword(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QAuthenticatorPrivate::password'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('password', value, str)
    #  writes the data member QString QAuthenticatorPrivate::password
    self.uglySide.call('ritual_set_21QAuthenticatorPrivate8password', value)

  @options.SET
  def _setOptions(self, value: QHash[str, QVariant]) -> None:
    """
    Writes Qt's data member 'QVariantHash QAuthenticatorPrivate::options'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QVariant
    if isinstance(value, (list, tuple)):
      value = QHash[str, QVariant](value)
    if not isinstance(value, QHash[str, QVariant]):
      raise TypeException('options', value, QHash[str, QVariant])
    #  writes the data member QVariantHash QAuthenticatorPrivate::options
    self.uglySide.call(
        'ritual_set_21QAuthenticatorPrivate7options', self._valueOf(value),
    )

  @method.SET
  def _setMethod(self, value: Method) -> None:
    """
    Writes Qt's data member 'QAuthenticatorPrivate::Method
    QAuthenticatorPrivate::method'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, QAuthenticatorPrivate.Method):
      raise TypeException('method', value, QAuthenticatorPrivate.Method)
    #  writes the data member Method QAuthenticatorPrivate::method
    self.uglySide.call(
        'ritual_set_21QAuthenticatorPrivate6method', value.value,
    )

  @realm.SET
  def _setRealm(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QAuthenticatorPrivate::realm'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('realm', value, str)
    #  writes the data member QString QAuthenticatorPrivate::realm
    self.uglySide.call('ritual_set_21QAuthenticatorPrivate5realm', value)

  @challenge.SET
  def _setChallenge(self, value: QByteArray) -> None:
    """
    Writes Qt's data member 'QByteArray QAuthenticatorPrivate::challenge'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QByteArray
    if not isinstance(value, QByteArray):
      raise TypeException('challenge', value, QByteArray)
    #  writes the data member QByteArray QAuthenticatorPrivate::challenge
    self.uglySide.call(
        'ritual_set_21QAuthenticatorPrivate9challenge', self._valueOf(value),
    )

  @hasFailed.SET
  def _setHasFailed(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QAuthenticatorPrivate::hasFailed'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('hasFailed', value, bool)
    #  writes the data member bool QAuthenticatorPrivate::hasFailed
    self.uglySide.call('ritual_set_21QAuthenticatorPrivate9hasFailed', value)

  @phase.SET
  def _setPhase(self, value: Phase) -> None:
    """
    Writes Qt's data member 'QAuthenticatorPrivate::Phase
    QAuthenticatorPrivate::phase'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, QAuthenticatorPrivate.Phase):
      raise TypeException('phase', value, QAuthenticatorPrivate.Phase)
    #  writes the data member Phase QAuthenticatorPrivate::phase
    self.uglySide.call(
        'ritual_set_21QAuthenticatorPrivate5phase', value.value,
    )

  @cnonce.SET
  def _setCnonce(self, value: QByteArray) -> None:
    """
    Writes Qt's data member 'QByteArray QAuthenticatorPrivate::cnonce'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QByteArray
    if not isinstance(value, QByteArray):
      raise TypeException('cnonce', value, QByteArray)
    #  writes the data member QByteArray QAuthenticatorPrivate::cnonce
    self.uglySide.call(
        'ritual_set_21QAuthenticatorPrivate6cnonce', self._valueOf(value),
    )

  @nonceCount.SET
  def _setNonceCount(self, value: int) -> None:
    """
    Writes Qt's data member 'int QAuthenticatorPrivate::nonceCount'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('nonceCount', value, int)
    #  writes the data member int QAuthenticatorPrivate::nonceCount
    self.uglySide.call(
        'ritual_set_21QAuthenticatorPrivate10nonceCount', value,
    )

  @workstation.SET
  def _setWorkstation(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QAuthenticatorPrivate::workstation'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('workstation', value, str)
    #  writes the data member QString QAuthenticatorPrivate::workstation
    self.uglySide.call(
        'ritual_set_21QAuthenticatorPrivate11workstation', value,
    )

  @userDomain.SET
  def _setUserDomain(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QAuthenticatorPrivate::userDomain'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('userDomain', value, str)
    #  writes the data member QString QAuthenticatorPrivate::userDomain
    self.uglySide.call(
        'ritual_set_21QAuthenticatorPrivate10userDomain', value,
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

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QAuthenticatorPrivate::QAuthenticatorPrivate()', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qauthenticatorprivate.html#QAuthenticatorPrivate
    """
    #  QAuthenticatorPrivate::QAuthenticatorPrivate()
    self._noteCreation(QAuthenticatorPrivate, lambda: Rituals.callFrom(
        'QtNetwork', 'ritual_ZN21QAuthenticatorPrivateC1Ev',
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

  @overload(THIS)
  def swap(self, other: QAuthenticatorPrivate) -> None:
    """
    Calls Qt's 'void QAuthenticatorPrivate::swap(QAuthenticatorPrivate
    &other)'.

    Qt's own words: https://doc.qt.io/qt-6/qauthenticatorprivate.html#swap

    Parameters
    ----------

    other : QAuthenticatorPrivate
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.
    """
    #  void QAuthenticatorPrivate::swap(QAuthenticatorPrivate &other)
    self.uglySide.call(
        'ritual_ZN21QAuthenticatorPrivate4swapERS_', self._addressOf(other),
    )

  @overload(QByteArrayView, QByteArrayView, str)
  def calculateResponse(
      self,
      method: QByteArrayView,
      path: QByteArrayView,
      host: str,
  ) -> QByteArray:
    """
    Calls Qt's 'QByteArray
    QAuthenticatorPrivate::calculateResponse(QByteArrayView method,
    QByteArrayView path, QStringView host)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qauthenticatorprivate.html#calculateResponse

    Parameters
    ----------

    method : QByteArrayView
      Passed on as a value: Qt reads the C++ QByteArrayView, which stays
      Python's own.

    path : QByteArrayView
      Passed on as a value: Qt reads the C++ QByteArrayView, which stays
      Python's own.

    host : str
      Passed on as it is: a QString is made of it for the call.

    Returns
    -------

    QByteArray
      A new cute QByteArray around the copy Qt gave back. Python owns it.
    """
    #  QByteArray QAuthenticatorPrivate::calculateResponse(QByteArrayView
    #      method, QByteArrayView path, QStringView host)
    address = self.uglySide.call(
        'ritual_ZN21QAuthenticatorPrivate17calculateResponseE14QByteArrayVi'
        'ewS0_11QStringView',
        self._valueOf(method), self._valueOf(path), host,
    )
    from ..QtCore import QByteArray
    return QByteArray._cuteOwning(address)

  @overload(QByteArrayView, QByteArrayView, QByteArrayView)
  def digestMd5Response(
      self,
      challenge: QByteArrayView,
      method: QByteArrayView,
      path: QByteArrayView,
  ) -> QByteArray:
    """
    Calls Qt's 'QByteArray
    QAuthenticatorPrivate::digestMd5Response(QByteArrayView challenge,
    QByteArrayView method, QByteArrayView path)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qauthenticatorprivate.html#digestMd5Response

    Parameters
    ----------

    challenge : QByteArrayView
      Passed on as a value: Qt reads the C++ QByteArrayView, which stays
      Python's own.

    method : QByteArrayView
      Passed on as a value: Qt reads the C++ QByteArrayView, which stays
      Python's own.

    path : QByteArrayView
      Passed on as a value: Qt reads the C++ QByteArrayView, which stays
      Python's own.

    Returns
    -------

    QByteArray
      A new cute QByteArray around the copy Qt gave back. Python owns it.
    """
    #  QByteArray QAuthenticatorPrivate::digestMd5Response(QByteArrayView
    #      challenge, QByteArrayView method, QByteArrayView path)
    address = self.uglySide.call(
        'ritual_ZN21QAuthenticatorPrivate17digestMd5ResponseE14QByteArrayVi'
        'ewS0_S0_',
        self._valueOf(challenge), self._valueOf(method), self._valueOf(path),
    )
    from ..QtCore import QByteArray
    return QByteArray._cuteOwning(address)

  @overload(QHttpHeaders, bool, str)
  def parseHttpResponse(
      self,
      headers: QHttpHeaders,
      isProxy: bool,
      host: str,
  ) -> None:
    """
    Calls Qt's 'void QAuthenticatorPrivate::parseHttpResponse(const
    QHttpHeaders &headers, bool isProxy, QStringView host)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qauthenticatorprivate.html#parseHttpResponse

    Parameters
    ----------

    headers : QHttpHeaders
      Passed on as a value: Qt reads the C++ QHttpHeaders, which stays
      Python's own.

    isProxy : bool
      Passed on as it is.

    host : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void QAuthenticatorPrivate::parseHttpResponse(const QHttpHeaders
    #      &headers, bool isProxy, QStringView host)
    self.uglySide.call(
        'ritual_ZN21QAuthenticatorPrivate17parseHttpResponseERK12QHttpHeade'
        'rsb11QStringView',
        self._valueOf(headers), isProxy, host,
    )

  def updateCredentials(self) -> None:
    """
    Calls Qt's 'void QAuthenticatorPrivate::updateCredentials()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qauthenticatorprivate.html#updateCredentials
    """
    #  void QAuthenticatorPrivate::updateCredentials()
    self.uglySide.call(
        'ritual_ZN21QAuthenticatorPrivate17updateCredentialsEv',
    )
