"""
QOpcUaX509CertificateSigningRequest binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtOpcUa/qopcuax509certificatesigningrequest.h, Qt 6.12.0. Changes made
#  here are lost.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.keenum import Kee

from ..cute import CuteMixin, CuteNum, MetaCute, WAIT
from ..occult import Rituals

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QByteArray
  from . import QOpcUaKeyPair, QOpcUaX509DistinguishedName
  from . import QOpcUaX509Extension
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QOpcUaKeyPair = WAIT['QOpcUaKeyPair']
  QOpcUaX509DistinguishedName = WAIT['QOpcUaX509DistinguishedName']
  QOpcUaX509Extension = WAIT['QOpcUaX509Extension']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QOpcUaX509CertificateSigningRequest(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QOpcUaX509CertificateSigningRequest: a plain Python
  object standing in front of one C++ QOpcUaX509CertificateSigningRequest.

  C++ hands a QOpcUaX509CertificateSigningRequest around as a copy, so every
  C++ QOpcUaX509CertificateSigningRequest behind a cute one is Python's own:
  it is removed, by the ritual named in '__delete_ritual__', when the cute
  object goes.

  What exists
  -----------

  Every function of Qt's QOpcUaX509CertificateSigningRequest that has a
  ritual and that Python can call so far, 10 names in all: 'd_func',
  'setMessageDigest', 'messageDigest', 'setEncoding', 'encoding',
  'setSubject', 'subject', 'addExtension', 'createRequest',
  'createSelfSignedCertificate'. It can be made from Python, in 2 ways; see
  '__init__'. The data members of Qt's QOpcUaX509CertificateSigningRequest
  that Python can read are attributes, 1 in all: 'd_ptr'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'const QOpcUaX509CertificateSigningRequestPrivate
    *QOpcUaX509CertificateSigningRequest::d_func() const': takes in Python
    what 'QOpcUaX509CertificateSigningRequestPrivate
    *QOpcUaX509CertificateSigningRequest::d_func()' takes.
  - Qt's 'QOpcUaX509CertificateSigningRequest::
    ~QOpcUaX509CertificateSigningRequest()': the destructor: Python removes
    its C++ QOpcUaX509CertificateSigningRequest by it, and has no other use
    for it.
  - Qt's 'writes the data member QOpcUaX509CertificateSigningRequestPrivate *
    QOpcUaX509CertificateSigningRequest::d_ptr': a data member of a type
    Python has no way to hand over yet.

  What to expect
  --------------

  - The C++ QOpcUaX509CertificateSigningRequest is created at the first use,
    not by 'QOpcUaX509CertificateSigningRequest(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QOpcUaX509CertificateSigningRequest back gives a copy
    the ritual made for Python, in a new cute
    QOpcUaX509CertificateSigningRequest.
  """

  #  The enums Qt writes inside QOpcUaX509CertificateSigningRequest, each a
  #  class in here as in C++, and the names Qt has for the combinations of
  #  its flags enums.

  class Encoding(CuteNum, scoped=True):
    """
    The enum 'QOpcUaX509CertificateSigningRequest::Encoding' of Qt, with the
    2 names Qt gives in it. C++ keeps these names inside the enum, so the
    class that holds the enum does not have them.
    """

    PEM = Kee[int](0)
    DER = Kee[int](1)

  class MessageDigest(CuteNum, scoped=True):
    """
    The enum 'QOpcUaX509CertificateSigningRequest::MessageDigest' of Qt, with
    the 1 names Qt gives in it. C++ keeps these names inside the enum, so the
    class that holds the enum does not have them.
    """

    SHA256 = Kee[int](0)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QOpcUaX509CertificateSigningRequest'

  #  Qt's '~QOpcUaX509CertificateSigningRequest()'. Naming it makes this a
  #  value class: Python owns every C++ QOpcUaX509CertificateSigningRequest
  #  behind a cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN35QOpcUaX509CertificateSigningRequestD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QOpcUaX509CertificateSigningRequest, each read
  #  and written by rituals of its own. A member that is a value of a class
  #  is read in place: what reading it gives stands for the member itself, so
  #  a change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  d_ptr = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @d_ptr.GET
  def _getD_ptr(self) -> Optional[int]:
    """
    Reads Qt's data member 'QOpcUaX509CertificateSigningRequestPrivate *
    QOpcUaX509CertificateSigningRequest::d_ptr'.
    """
    #  reads the data member QOpcUaX509CertificateSigningRequestPrivate *
    #      QOpcUaX509CertificateSigningRequest::d_ptr
    return self.uglySide.call(
        'ritual_get_35QOpcUaX509CertificateSigningRequest5d_ptr',
    )

  def messageDigest(self) -> MessageDigest:
    """
    Calls Qt's 'MessageDigest
    QOpcUaX509CertificateSigningRequest::messageDigest() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopcuax509certificatesigningrequest.html

    Returns
    -------

    MessageDigest
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that 'MessageDigest(number)'
      gives.
    """
    #  MessageDigest QOpcUaX509CertificateSigningRequest::messageDigest()
    #      const
    return QOpcUaX509CertificateSigningRequest.MessageDigest(
        self.uglySide.call(
            'ritual_ZNK35QOpcUaX509CertificateSigningRequest13messageDigest'
            'Ev',
        ))

  def encoding(self) -> Encoding:
    """
    Calls Qt's 'Encoding QOpcUaX509CertificateSigningRequest::encoding()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopcuax509certificatesigningrequest.html#encoding

    Returns
    -------

    Encoding
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that 'Encoding(number)' gives.
    """
    #  Encoding QOpcUaX509CertificateSigningRequest::encoding() const
    return QOpcUaX509CertificateSigningRequest.Encoding(self.uglySide.call(
        'ritual_ZNK35QOpcUaX509CertificateSigningRequest8encodingEv',
    ))

  def subject(self) -> QOpcUaX509DistinguishedName:
    """
    Calls Qt's 'const QOpcUaX509DistinguishedName
    &QOpcUaX509CertificateSigningRequest::subject() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopcuax509certificatesigningrequest.html#subject

    Returns
    -------

    QOpcUaX509DistinguishedName
      A new cute QOpcUaX509DistinguishedName around the copy Qt gave back.
      Python owns it.
    """
    #  const QOpcUaX509DistinguishedName
    #      &QOpcUaX509CertificateSigningRequest::subject() const
    address = self.uglySide.call(
        'ritual_ZNK35QOpcUaX509CertificateSigningRequest7subjectEv',
    )
    from . import QOpcUaX509DistinguishedName
    return QOpcUaX509DistinguishedName._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(MessageDigest)
  def setMessageDigest(self, digest: MessageDigest) -> None:
    """
    Calls Qt's 'void
    QOpcUaX509CertificateSigningRequest::setMessageDigest(MessageDigest
    digest)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopcuax509certificatesigningrequest.html

    Parameters
    ----------

    digest : MessageDigest
      Passed on as its number.
    """
    #  void QOpcUaX509CertificateSigningRequest::setMessageDigest(
    #      MessageDigest digest)
    self.uglySide.call(
        'ritual_ZN35QOpcUaX509CertificateSigningRequest16setMessageDigestEN'
        'S_13MessageDigestE',
        digest.value,
    )

  @overload(Encoding)
  def setEncoding(self, encoding: Encoding) -> None:
    """
    Calls Qt's 'void
    QOpcUaX509CertificateSigningRequest::setEncoding(Encoding encoding)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopcuax509certificatesigningrequest.html

    Parameters
    ----------

    encoding : Encoding
      Passed on as its number.
    """
    #  void QOpcUaX509CertificateSigningRequest::setEncoding(Encoding
    #      encoding)
    self.uglySide.call(
        'ritual_ZN35QOpcUaX509CertificateSigningRequest11setEncodingENS_8En'
        'codingE',
        encoding.value,
    )

  @overload(QOpcUaX509DistinguishedName)
  def setSubject(self, subject: QOpcUaX509DistinguishedName) -> None:
    """
    Calls Qt's 'void QOpcUaX509CertificateSigningRequest::setSubject(const
    QOpcUaX509DistinguishedName &subject)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopcuax509certificatesigningrequest.html

    Parameters
    ----------

    subject : QOpcUaX509DistinguishedName
      Passed on as a value: Qt reads the C++ QOpcUaX509DistinguishedName,
      which stays Python's own.
    """
    #  void QOpcUaX509CertificateSigningRequest::setSubject(const
    #      QOpcUaX509DistinguishedName &subject)
    self.uglySide.call(
        'ritual_ZN35QOpcUaX509CertificateSigningRequest10setSubjectERK27QOp'
        'cUaX509DistinguishedName',
        self._valueOf(subject),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QOpcUaX509CertificateSigningRequest:
    """
    Gives a new QOpcUaX509CertificateSigningRequest made by Qt's copy
    constructor: a C++ QOpcUaX509CertificateSigningRequest of its own, which
    Python owns, holding what this one holds.
    """
    return QOpcUaX509CertificateSigningRequest(self)

  def __deepcopy__(self, memo: dict) -> QOpcUaX509CertificateSigningRequest:
    """As '__copy__': C++ copies a QOpcUaX509CertificateSigningRequest whole."""
    return QOpcUaX509CertificateSigningRequest(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'QOpcUaX509CertificateSigningRequest::
    QOpcUaX509CertificateSigningRequest()', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qopcuax509certificatesigningrequest.html
    """
    #  QOpcUaX509CertificateSigningRequest::
    #      QOpcUaX509CertificateSigningRequest()
    self._noteCreation(
        QOpcUaX509CertificateSigningRequest, lambda: Rituals.callFrom(
            'QtOpcUa', 'ritual_ZN35QOpcUaX509CertificateSigningRequestC1Ev',
        ))

  @overload(THIS)
  def __init__(self, other: QOpcUaX509CertificateSigningRequest) -> None:
    """
    Notes what was given, for Qt's 'QOpcUaX509CertificateSigningRequest::
    QOpcUaX509CertificateSigningRequest(const
    QOpcUaX509CertificateSigningRequest &other)', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qopcuax509certificatesigningrequest.html

    Parameters
    ----------

    other : QOpcUaX509CertificateSigningRequest
      Passed on as a value: Qt reads the C++
      QOpcUaX509CertificateSigningRequest, which stays Python's own.
    """
    #  QOpcUaX509CertificateSigningRequest::
    #      QOpcUaX509CertificateSigningRequest(const
    #      QOpcUaX509CertificateSigningRequest &other)
    self._noteCreation(
        QOpcUaX509CertificateSigningRequest, lambda: Rituals.callFrom(
            'QtOpcUa',
            'ritual_ZN35QOpcUaX509CertificateSigningRequestC1ERKS_',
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

  def d_func(self) -> Optional[int]:
    """
    Calls Qt's 'QOpcUaX509CertificateSigningRequestPrivate
    *QOpcUaX509CertificateSigningRequest::d_func()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopcuax509certificatesigningrequest.html#d_func

    Returns
    -------

    Optional[int]
      The address Qt gave back, a 'QOpcUaX509CertificateSigningRequestPrivate
      *', as a number; None when Qt gave back no address.
    """
    #  QOpcUaX509CertificateSigningRequestPrivate
    #      *QOpcUaX509CertificateSigningRequest::d_func()
    return self.uglySide.call(
        'ritual_ZN35QOpcUaX509CertificateSigningRequest6d_funcEv',
    )

  @overload(QOpcUaX509Extension)
  @overload(NoneType)
  def addExtension(self, extension: Optional[QOpcUaX509Extension]) -> None:
    """
    Calls Qt's 'void
    QOpcUaX509CertificateSigningRequest::addExtension(QOpcUaX509Extension
    *extension)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopcuax509certificatesigningrequest.html

    Parameters
    ----------

    extension : Optional[QOpcUaX509Extension]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QOpcUaX509CertificateSigningRequest::addExtension(
    #      QOpcUaX509Extension *extension)
    self.uglySide.call(
        'ritual_ZN35QOpcUaX509CertificateSigningRequest12addExtensionEP19QO'
        'pcUaX509Extension',
        self._addressOf(extension),
    )

  @overload(QOpcUaKeyPair)
  def createRequest(self, privateKey: QOpcUaKeyPair) -> QByteArray:
    """
    Calls Qt's 'QByteArray
    QOpcUaX509CertificateSigningRequest::createRequest(const QOpcUaKeyPair
    &privateKey)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopcuax509certificatesigningrequest.html

    Parameters
    ----------

    privateKey : QOpcUaKeyPair
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    Returns
    -------

    QByteArray
      A new cute QByteArray around the copy Qt gave back. Python owns it.
    """
    #  QByteArray QOpcUaX509CertificateSigningRequest::createRequest(const
    #      QOpcUaKeyPair &privateKey)
    address = self.uglySide.call(
        'ritual_ZN35QOpcUaX509CertificateSigningRequest13createRequestERK13'
        'QOpcUaKeyPair',
        self._addressOf(privateKey),
    )
    from ..QtCore import QByteArray
    return QByteArray._cuteOwning(address)

  @overload(QOpcUaKeyPair)
  @overload(QOpcUaKeyPair, int)
  def createSelfSignedCertificate(
      self,
      privateKey: QOpcUaKeyPair,
      validityInDays: int = 365,
  ) -> QByteArray:
    """
    Calls Qt's 'QByteArray
    QOpcUaX509CertificateSigningRequest::createSelfSignedCertificate(const
    QOpcUaKeyPair &privateKey, int validityInDays)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopcuax509certificatesigningrequest.html

    Parameters
    ----------

    privateKey : QOpcUaKeyPair
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    validityInDays : int
      Passed on as it is. May be left out, as in Qt: it is then 365.

    Returns
    -------

    QByteArray
      A new cute QByteArray around the copy Qt gave back. Python owns it.
    """
    #  QByteArray
    #      QOpcUaX509CertificateSigningRequest::createSelfSignedCertificate(
    #      const QOpcUaKeyPair &privateKey, int validityInDays)
    address = self.uglySide.call(
        'ritual_ZN35QOpcUaX509CertificateSigningRequest27createSelfSignedCe'
        'rtificateERK13QOpcUaKeyPairi',
        self._addressOf(privateKey), validityInDays,
    )
    from ..QtCore import QByteArray
    return QByteArray._cuteOwning(address)
