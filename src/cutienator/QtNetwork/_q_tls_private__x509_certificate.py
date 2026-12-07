"""
QTlsPrivate::X509Certificate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtNetwork/6.12.0/QtNetwork/private/qtlsbackend_p.h, Qt 6.12.0. Changes
#  made here are lost.
#
#  Qt means QTlsPrivate::X509Certificate to be private: it declares the class
#  in a header it calls private. cutienator does not care. Qt hands objects
#  of the class out all the same, and a class we are handed is a class we
#  have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import abstract, overload

from ..cute import CuteMixin, MetaCute, WAIT
from ..QtCore import QList, QStringList
from . import QSslCertificate, QTlsPrivate

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from ..QtCore import QByteArray, QDateTime, QVariant
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QByteArray = WAIT['QByteArray']


class X509Certificate(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QTlsPrivate::X509Certificate: a plain Python object
  standing in front of one C++ QTlsPrivate::X509Certificate.

  What exists
  -----------

  Every function of Qt's QTlsPrivate::X509Certificate that has a ritual and
  that Python can call so far, 23 names in all: 'isEqual', 'isNull',
  'isSelfSigned', 'version', 'serialNumber', 'issuerInfo', 'subjectInfo',
  'subjectInfoAttributes', 'issuerInfoAttributes', 'effectiveDate',
  'expiryDate', 'publicKey', 'numberOfExtensions', 'oidForExtension',
  'nameForExtension', 'valueForExtension', 'isExtensionCritical',
  'isExtensionSupported', 'toPem', 'toDer', 'toText', 'handle', 'hash'. None
  can be made from Python: one comes out of a function of another class that
  gives one back.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QTlsPrivate::X509Certificate::~X509Certificate()': the destructor:
    Python never removes a C++ QTlsPrivate::X509Certificate.
  - Qt's 'QMultiMap<QSsl::AlternativeNameEntryType, QString>
    QTlsPrivate::X509Certificate::subjectAlternativeNames() const': gives a
    type Python has no way to take yet.

  What has no ritual
  ------------------

  1 of the 28 functions Qt declares: 1 the class is abstract, so C++ cannot
  make one, and the Cute++ class does not fill in every function it leaves
  open.

  What to expect
  --------------

  - The C++ QTlsPrivate::X509Certificate is created at the first use, not by
    'QTlsPrivate::X509Certificate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QTlsPrivate::X509Certificate.
  - Each name of Qt's QTlsPrivate::X509Certificate that has no cute function
    yet, '__init__', 'subjectAlternativeNames', holds a function that raises
    'NotImplementedError', and its docstring says why.
  - A class of a program built on QTlsPrivate::X509Certificate writes a
    function of '__virtual_functions__' in the shape of the cute function of
    its name. Where Qt hands text as C has it, it is handed a 'str'; where Qt
    hands memory, an address as a whole number, bytes as 'bytes', or memory
    to fill as a memoryview for the call alone; a number Qt takes back
    through its address it gives back after its result. See
    'CuteMixin._turnHanded'.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QTlsPrivate::X509Certificate'

  #  A C++ QTlsPrivate::X509Certificate Python makes is of a Cute++ class, in
  #  which Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QTlsPrivate_X509Certificate'

  #  The functions Qt calls itself that QTlsPrivate::X509Certificate is the
  #  first to declare and that cannot be handed to Python yet, each as Qt
  #  declares it. A class of a program that writes one of them anew is
  #  refused, since Qt would never call what it wrote; see
  #  'CuteMixin._refuseLeftOut'.
  __virtual_left_out__ = {
      'isEqual': (
          'bool QTlsPrivate::X509Certificate::isEqual(const '
          'X509Certificate &) const',
      ),
      'subjectInfoAttributes': (
          'QList<QByteArray> '
          'QTlsPrivate::X509Certificate::subjectInfoAttributes() const',
      ),
      'issuerInfoAttributes': (
          'QList<QByteArray> '
          'QTlsPrivate::X509Certificate::issuerInfoAttributes() const',
      ),
      'subjectAlternativeNames': (
          'QMultiMap<QSsl::AlternativeNameEntryType, QString> '
          'QTlsPrivate::X509Certificate::subjectAlternativeNames() const',
      ),
  }

  #  The functions Qt calls itself that QTlsPrivate::X509Certificate is the
  #  first to declare. A class of a program built on it can write one anew,
  #  and Qt then calls that. For each name: the key C++ knows the function
  #  by, what it gives, and what it takes.
  __virtual_functions__ = {
      'isNull': (
          ('_ZNK11QTlsPrivate15X509Certificate6isNullEv',
           ('bool', 'number', ''),
           ()),
      ),
      'isSelfSigned': (
          ('_ZNK11QTlsPrivate15X509Certificate12isSelfSignedEv',
           ('bool', 'number', ''),
           ()),
      ),
      'version': (
          ('_ZNK11QTlsPrivate15X509Certificate7versionEv',
           ('address', 'value', 'QtCore:QByteArray'),
           ()),
      ),
      'serialNumber': (
          ('_ZNK11QTlsPrivate15X509Certificate12serialNumberEv',
           ('address', 'value', 'QtCore:QByteArray'),
           ()),
      ),
      'issuerInfo': (
          ('_ZNK11QTlsPrivate15X509Certificate10issuerInfoEN15QSslCertifica'
           'te11SubjectInfoE',
           ('address', 'list', 'QList|text'),
           (
               ('int', 'enum', 'QtNetwork:QSslCertificate.SubjectInfo'),
           )),
          ('_ZNK11QTlsPrivate15X509Certificate10issuerInfoERK10QByteArray',
           ('address', 'list', 'QList|text'),
           (
               ('address', 'value', 'QtCore:QByteArray'),
           )),
      ),
      'subjectInfo': (
          ('_ZNK11QTlsPrivate15X509Certificate11subjectInfoEN15QSslCertific'
           'ate11SubjectInfoE',
           ('address', 'list', 'QList|text'),
           (
               ('int', 'enum', 'QtNetwork:QSslCertificate.SubjectInfo'),
           )),
          ('_ZNK11QTlsPrivate15X509Certificate11subjectInfoERK10QByteArray',
           ('address', 'list', 'QList|text'),
           (
               ('address', 'value', 'QtCore:QByteArray'),
           )),
      ),
      'effectiveDate': (
          ('_ZNK11QTlsPrivate15X509Certificate13effectiveDateEv',
           ('address', 'value', 'QtCore:QDateTime'),
           ()),
      ),
      'expiryDate': (
          ('_ZNK11QTlsPrivate15X509Certificate10expiryDateEv',
           ('address', 'value', 'QtCore:QDateTime'),
           ()),
      ),
      'publicKey': (
          ('_ZNK11QTlsPrivate15X509Certificate9publicKeyEv',
           ('address', 'address', 'QtNetwork:QTlsPrivate.TlsKey'),
           ()),
      ),
      'numberOfExtensions': (
          ('_ZNK11QTlsPrivate15X509Certificate18numberOfExtensionsEv',
           ('long long', 'number', ''),
           ()),
      ),
      'oidForExtension': (
          ('_ZNK11QTlsPrivate15X509Certificate15oidForExtensionEx',
           ('address', 'text', ''),
           (
               ('long long', 'number', ''),
           )),
      ),
      'nameForExtension': (
          ('_ZNK11QTlsPrivate15X509Certificate16nameForExtensionEx',
           ('address', 'text', ''),
           (
               ('long long', 'number', ''),
           )),
      ),
      'valueForExtension': (
          ('_ZNK11QTlsPrivate15X509Certificate17valueForExtensionEx',
           ('address', 'value', 'QtCore:QVariant'),
           (
               ('long long', 'number', ''),
           )),
      ),
      'isExtensionCritical': (
          ('_ZNK11QTlsPrivate15X509Certificate19isExtensionCriticalEx',
           ('bool', 'number', ''),
           (
               ('long long', 'number', ''),
           )),
      ),
      'isExtensionSupported': (
          ('_ZNK11QTlsPrivate15X509Certificate20isExtensionSupportedEx',
           ('bool', 'number', ''),
           (
               ('long long', 'number', ''),
           )),
      ),
      'toPem': (
          ('_ZNK11QTlsPrivate15X509Certificate5toPemEv',
           ('address', 'value', 'QtCore:QByteArray'),
           ()),
      ),
      'toDer': (
          ('_ZNK11QTlsPrivate15X509Certificate5toDerEv',
           ('address', 'value', 'QtCore:QByteArray'),
           ()),
      ),
      'toText': (
          ('_ZNK11QTlsPrivate15X509Certificate6toTextEv',
           ('address', 'text', ''),
           ()),
      ),
      'handle': (
          ('_ZNK11QTlsPrivate15X509Certificate6handleEv',
           ('address', 'memory', ''),
           ()),
      ),
      'hash': (
          ('_ZNK11QTlsPrivate15X509Certificate4hashEm',
           ('size_t', 'number', ''),
           (
               ('size_t', 'number', ''),
           )),
      ),
  }

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(THIS)
  @abstract
  def isEqual(self, other: X509Certificate) -> bool:
    """
    Qt's 'bool QTlsPrivate::X509Certificate::isEqual(const X509Certificate
    &other) const', an abstract method: a class built on X509Certificate
    writes it, and Qt calls what it wrote. worktoy's '@abstract' makes no
    object of a class that leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qtlsprivate-x509certificate.html#isEqual

    Parameters
    ----------

    other : X509Certificate
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.
    """

  @abstract
  def isNull(self) -> bool:
    """
    Qt's 'bool QTlsPrivate::X509Certificate::isNull() const', an abstract
    method: a class built on X509Certificate writes it, and Qt calls what it
    wrote. worktoy's '@abstract' makes no object of a class that leaves it
    unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qtlsprivate-x509certificate.html#isNull
    """

  @abstract
  def isSelfSigned(self) -> bool:
    """
    Qt's 'bool QTlsPrivate::X509Certificate::isSelfSigned() const', an
    abstract method: a class built on X509Certificate writes it, and Qt calls
    what it wrote. worktoy's '@abstract' makes no object of a class that
    leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qtlsprivate-x509certificate.html#isSelfSigned
    """

  @abstract
  def version(self) -> QByteArray:
    """
    Qt's 'QByteArray QTlsPrivate::X509Certificate::version() const', an
    abstract method: a class built on X509Certificate writes it, and Qt calls
    what it wrote. worktoy's '@abstract' makes no object of a class that
    leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qtlsprivate-x509certificate.html#version

    Returns
    -------

    QByteArray
      A new cute QByteArray around the copy Qt gave back. Python owns it.
    """

  @abstract
  def serialNumber(self) -> QByteArray:
    """
    Qt's 'QByteArray QTlsPrivate::X509Certificate::serialNumber() const', an
    abstract method: a class built on X509Certificate writes it, and Qt calls
    what it wrote. worktoy's '@abstract' makes no object of a class that
    leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qtlsprivate-x509certificate.html#serialNumber

    Returns
    -------

    QByteArray
      A new cute QByteArray around the copy Qt gave back. Python owns it.
    """

  @overload(QSslCertificate.SubjectInfo)
  @abstract
  def issuerInfo(self, subject: QSslCertificate.SubjectInfo) -> QStringList:
    """
    Qt's 'QStringList
    QTlsPrivate::X509Certificate::issuerInfo(QSslCertificate::SubjectInfo
    subject) const', an abstract method: a class built on X509Certificate
    writes it, and Qt calls what it wrote. worktoy's '@abstract' makes no
    object of a class that leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qtlsprivate-x509certificate.html#issuerInfo

    Parameters
    ----------

    subject : QSslCertificate.SubjectInfo
      Passed on as its number.

    Returns
    -------

    QStringList
      A new cute list around the copy Qt gave back. Python owns it.
    """

  @overload(QByteArray)
  @abstract
  def issuerInfo(self, attribute: QByteArray) -> QStringList:
    """
    Qt's 'QStringList QTlsPrivate::X509Certificate::issuerInfo(const
    QByteArray &attribute) const', an abstract method: a class built on
    X509Certificate writes it, and Qt calls what it wrote. worktoy's
    '@abstract' makes no object of a class that leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qtlsprivate-x509certificate.html#issuerInfo

    Parameters
    ----------

    attribute : QByteArray
      Passed on as a value: Qt reads the C++ QByteArray, which stays Python's
      own.

    Returns
    -------

    QStringList
      A new cute list around the copy Qt gave back. Python owns it.
    """

  @overload(QSslCertificate.SubjectInfo)
  @abstract
  def subjectInfo(self, subject: QSslCertificate.SubjectInfo) -> QStringList:
    """
    Qt's 'QStringList
    QTlsPrivate::X509Certificate::subjectInfo(QSslCertificate::SubjectInfo
    subject) const', an abstract method: a class built on X509Certificate
    writes it, and Qt calls what it wrote. worktoy's '@abstract' makes no
    object of a class that leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qtlsprivate-x509certificate.html#subjectInfo

    Parameters
    ----------

    subject : QSslCertificate.SubjectInfo
      Passed on as its number.

    Returns
    -------

    QStringList
      A new cute list around the copy Qt gave back. Python owns it.
    """

  @overload(QByteArray)
  @abstract
  def subjectInfo(self, attribute: QByteArray) -> QStringList:
    """
    Qt's 'QStringList QTlsPrivate::X509Certificate::subjectInfo(const
    QByteArray &attribute) const', an abstract method: a class built on
    X509Certificate writes it, and Qt calls what it wrote. worktoy's
    '@abstract' makes no object of a class that leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qtlsprivate-x509certificate.html#subjectInfo

    Parameters
    ----------

    attribute : QByteArray
      Passed on as a value: Qt reads the C++ QByteArray, which stays Python's
      own.

    Returns
    -------

    QStringList
      A new cute list around the copy Qt gave back. Python owns it.
    """

  def subjectInfoAttributes(self) -> QList[QByteArray]:
    """
    Calls Qt's 'QList<QByteArray>
    QTlsPrivate::X509Certificate::subjectInfoAttributes() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtlsprivate-x509certificate.html

    Returns
    -------

    QList[QByteArray]
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QList<QByteArray>
    #      QTlsPrivate::X509Certificate::subjectInfoAttributes() const
    address = self.uglySide.call(
        'ritual_ZNK11QTlsPrivate15X509Certificate21subjectInfoAttributesEv',
    )
    from ..QtCore import QByteArray
    return QList[QByteArray]._cuteOwning(address)

  def issuerInfoAttributes(self) -> QList[QByteArray]:
    """
    Calls Qt's 'QList<QByteArray>
    QTlsPrivate::X509Certificate::issuerInfoAttributes() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtlsprivate-x509certificate.html

    Returns
    -------

    QList[QByteArray]
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QList<QByteArray> QTlsPrivate::X509Certificate::issuerInfoAttributes()
    #      const
    address = self.uglySide.call(
        'ritual_ZNK11QTlsPrivate15X509Certificate20issuerInfoAttributesEv',
    )
    from ..QtCore import QByteArray
    return QList[QByteArray]._cuteOwning(address)

  @abstract
  def effectiveDate(self) -> QDateTime:
    """
    Qt's 'QDateTime QTlsPrivate::X509Certificate::effectiveDate() const', an
    abstract method: a class built on X509Certificate writes it, and Qt calls
    what it wrote. worktoy's '@abstract' makes no object of a class that
    leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qtlsprivate-x509certificate.html#effectiveDate

    Returns
    -------

    QDateTime
      A new cute QDateTime around the copy Qt gave back. Python owns it.
    """

  @abstract
  def expiryDate(self) -> QDateTime:
    """
    Qt's 'QDateTime QTlsPrivate::X509Certificate::expiryDate() const', an
    abstract method: a class built on X509Certificate writes it, and Qt calls
    what it wrote. worktoy's '@abstract' makes no object of a class that
    leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qtlsprivate-x509certificate.html#expiryDate

    Returns
    -------

    QDateTime
      A new cute QDateTime around the copy Qt gave back. Python owns it.
    """

  def publicKey(self) -> Optional[QTlsPrivate.TlsKey]:
    """
    Calls Qt's 'TlsKey *QTlsPrivate::X509Certificate::publicKey() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtlsprivate-x509certificate.html#publicKey

    Returns
    -------

    Optional[QTlsPrivate.TlsKey]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  TlsKey *QTlsPrivate::X509Certificate::publicKey() const
    ritual = 'ritual_ZNK11QTlsPrivate15X509Certificate9publicKeyEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK11QTlsPrivate15X509Certificate9publicKeyEv'
    address = self.uglySide.call(ritual)
    return QTlsPrivate.TlsKey._cuteAt(address)

  @abstract
  def numberOfExtensions(self) -> int:
    """
    Qt's 'qsizetype QTlsPrivate::X509Certificate::numberOfExtensions()
    const', an abstract method: a class built on X509Certificate writes it,
    and Qt calls what it wrote. worktoy's '@abstract' makes no object of a
    class that leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qtlsprivate-x509certificate.html
    """

  @overload(int)
  @abstract
  def oidForExtension(self, i: int) -> str:
    """
    Qt's 'QString QTlsPrivate::X509Certificate::oidForExtension(qsizetype i)
    const', an abstract method: a class built on X509Certificate writes it,
    and Qt calls what it wrote. worktoy's '@abstract' makes no object of a
    class that leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qtlsprivate-x509certificate.html#oidForExtension

    Parameters
    ----------

    i : int
      Passed on as it is.

    Returns
    -------

    str
      The text Qt gave back.
    """

  @overload(int)
  @abstract
  def nameForExtension(self, i: int) -> str:
    """
    Qt's 'QString QTlsPrivate::X509Certificate::nameForExtension(qsizetype i)
    const', an abstract method: a class built on X509Certificate writes it,
    and Qt calls what it wrote. worktoy's '@abstract' makes no object of a
    class that leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qtlsprivate-x509certificate.html#nameForExtension

    Parameters
    ----------

    i : int
      Passed on as it is.

    Returns
    -------

    str
      The text Qt gave back.
    """

  @overload(int)
  @abstract
  def valueForExtension(self, i: int) -> QVariant:
    """
    Qt's 'QVariant QTlsPrivate::X509Certificate::valueForExtension(qsizetype
    i) const', an abstract method: a class built on X509Certificate writes
    it, and Qt calls what it wrote. worktoy's '@abstract' makes no object of
    a class that leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qtlsprivate-x509certificate.html#valueForExtension

    Parameters
    ----------

    i : int
      Passed on as it is.

    Returns
    -------

    QVariant
      A new cute QVariant around the copy Qt gave back. Python owns it.
    """

  @overload(int)
  @abstract
  def isExtensionCritical(self, i: int) -> bool:
    """
    Qt's 'bool QTlsPrivate::X509Certificate::isExtensionCritical(qsizetype i)
    const', an abstract method: a class built on X509Certificate writes it,
    and Qt calls what it wrote. worktoy's '@abstract' makes no object of a
    class that leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qtlsprivate-x509certificate.html

    Parameters
    ----------

    i : int
      Passed on as it is.
    """

  @overload(int)
  @abstract
  def isExtensionSupported(self, i: int) -> bool:
    """
    Qt's 'bool QTlsPrivate::X509Certificate::isExtensionSupported(qsizetype
    i) const', an abstract method: a class built on X509Certificate writes
    it, and Qt calls what it wrote. worktoy's '@abstract' makes no object of
    a class that leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qtlsprivate-x509certificate.html

    Parameters
    ----------

    i : int
      Passed on as it is.
    """

  @abstract
  def toPem(self) -> QByteArray:
    """
    Qt's 'QByteArray QTlsPrivate::X509Certificate::toPem() const', an
    abstract method: a class built on X509Certificate writes it, and Qt calls
    what it wrote. worktoy's '@abstract' makes no object of a class that
    leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qtlsprivate-x509certificate.html#toPem

    Returns
    -------

    QByteArray
      A new cute QByteArray around the copy Qt gave back. Python owns it.
    """

  @abstract
  def toDer(self) -> QByteArray:
    """
    Qt's 'QByteArray QTlsPrivate::X509Certificate::toDer() const', an
    abstract method: a class built on X509Certificate writes it, and Qt calls
    what it wrote. worktoy's '@abstract' makes no object of a class that
    leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qtlsprivate-x509certificate.html#toDer

    Returns
    -------

    QByteArray
      A new cute QByteArray around the copy Qt gave back. Python owns it.
    """

  @abstract
  def toText(self) -> str:
    """
    Qt's 'QString QTlsPrivate::X509Certificate::toText() const', an abstract
    method: a class built on X509Certificate writes it, and Qt calls what it
    wrote. worktoy's '@abstract' makes no object of a class that leaves it
    unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qtlsprivate-x509certificate.html#toText

    Returns
    -------

    str
      The text Qt gave back.
    """

  @abstract
  def handle(self) -> Optional[int]:
    """
    Qt's 'Qt::HANDLE QTlsPrivate::X509Certificate::handle() const', an
    abstract method: a class built on X509Certificate writes it, and Qt calls
    what it wrote. worktoy's '@abstract' makes no object of a class that
    leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qtlsprivate-x509certificate.html#handle

    Returns
    -------

    Optional[int]
      The address to give Qt, a whole number, or None for no address.
    """

  @overload(int)
  @abstract
  def hash(self, seed: int) -> int:
    """
    Qt's 'size_t QTlsPrivate::X509Certificate::hash(size_t seed) const', an
    abstract method: a class built on X509Certificate writes it, and Qt calls
    what it wrote. worktoy's '@abstract' makes no object of a class that
    leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qtlsprivate-x509certificate.html#hash

    Parameters
    ----------

    seed : int
      Passed on as it is.
    """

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

  @staticmethod
  def __init__(*__, **_) -> Never:
    """
    Qt's 'QTlsPrivate::X509Certificate::X509Certificate()': the class is
    abstract, so C++ cannot make one, and the Cute++ class does not fill in
    every function it leaves open.
    """
    raise NotImplementedError(
        "'QTlsPrivate.X509Certificate.__init__' has no cute function yet. "
        "Qt's 'QTlsPrivate::X509Certificate::X509Certificate()': the class "
        "is abstract, so C++ cannot make one, and the Cute++ class does not "
        "fill in every function it leaves open.")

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
  def subjectAlternativeNames(*__, **_) -> Never:
    """
    Qt's 'QMultiMap<QSsl::AlternativeNameEntryType, QString>
    QTlsPrivate::X509Certificate::subjectAlternativeNames() const': gives a
    type Python has no way to take yet.
    """
    raise NotImplementedError(
        "'QTlsPrivate.X509Certificate.subjectAlternativeNames' has no cute "
        "function yet. Qt's 'QMultiMap<QSsl::AlternativeNameEntryType, "
        "QString> QTlsPrivate::X509Certificate::subjectAlternativeNames() "
        "const': gives a type Python has no way to take yet.")
