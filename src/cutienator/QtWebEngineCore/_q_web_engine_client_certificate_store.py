"""
QWebEngineClientCertificateStore binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtWebEngineCore/qwebengineclientcertificatestore.h, Qt 6.12.0. Changes
#  made here are lost.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals
from ..QtCore import QList

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtNetwork import QSslCertificate, QSslKey
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QSslCertificate = WAIT['QSslCertificate']
  QSslKey = WAIT['QSslKey']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QWebEngineClientCertificateStore(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QWebEngineClientCertificateStore: a plain Python
  object standing in front of one C++ QWebEngineClientCertificateStore.

  What exists
  -----------

  Every function of Qt's QWebEngineClientCertificateStore that has a ritual
  and that Python can call so far, 4 names in all: 'add', 'certificates',
  'remove', 'clear'. It can be made from Python, in 1 way; see '__init__'.
  The data members of Qt's QWebEngineClientCertificateStore that Python can
  read are attributes, 1 in all: 'm_storeData'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's
    'QWebEngineClientCertificateStore::~QWebEngineClientCertificateStore()':
    the destructor: Python never removes a C++
    QWebEngineClientCertificateStore.
  - Qt's 'writes the data member QtWebEngineCore::ClientCertificateStoreData
    * QWebEngineClientCertificateStore::m_storeData': a data member of a type
    Python has no way to hand over yet.

  What has no ritual
  ------------------

  2 of the 8 functions Qt declares: 2 forbidden.

  What to expect
  --------------

  - The C++ QWebEngineClientCertificateStore is created at the first use, not
    by 'QWebEngineClientCertificateStore(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QWebEngineClientCertificateStore.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QWebEngineClientCertificateStore'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QWebEngineClientCertificateStore, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  m_storeData = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_storeData.GET
  def _getM_storeData(self) -> Optional[int]:
    """
    Reads Qt's data member 'QtWebEngineCore::ClientCertificateStoreData *
    QWebEngineClientCertificateStore::m_storeData'.
    """
    #  reads the data member QtWebEngineCore::ClientCertificateStoreData *
    #      QWebEngineClientCertificateStore::m_storeData
    return self.uglySide.call(
        'ritual_get_32QWebEngineClientCertificateStore11m_storeData',
    )

  def certificates(self) -> QList[QSslCertificate]:
    """
    Calls Qt's 'QList<QSslCertificate>
    QWebEngineClientCertificateStore::certificates() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwebengineclientcertificatestore.html#certificates

    Returns
    -------

    QList[QSslCertificate]
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QList<QSslCertificate>
    #      QWebEngineClientCertificateStore::certificates() const
    address = self.uglySide.call(
        'ritual_ZNK32QWebEngineClientCertificateStore12certificatesEv',
    )
    from ..QtNetwork import QSslCertificate
    return QList[QSslCertificate]._cuteOwning(address)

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

  @overload(int)
  @overload(NoneType)
  def __init__(self, storeData: Optional[int]) -> None:
    """
    Notes what was given, for Qt's
    'QWebEngineClientCertificateStore::QWebEngineClientCertificateStore(
    QtWebEngineCore::ClientCertificateStoreData *storeData)', which is called
    at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qwebengineclientcertificatestore.html

    Parameters
    ----------

    storeData : Optional[int]
      The address of a 'QtWebEngineCore::ClientCertificateStoreData', which
      no cute class stands for, as a number: an int, passed on as it is. None
      is passed on as no address.
    """
    #  QWebEngineClientCertificateStore::
    #      QWebEngineClientCertificateStore(QtWebEngineCore::
    #      ClientCertificateStoreData *storeData)
    self._noteCreation(
        QWebEngineClientCertificateStore, lambda: Rituals.callFrom(
            'QtWebEngineCore',
            'ritual_ZN32QWebEngineClientCertificateStoreC1EPN15QtWebEngineC'
            'ore26ClientCertificateStoreDataE',
            storeData,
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

  @overload(QSslCertificate, QSslKey)
  def add(self, certificate: QSslCertificate, privateKey: QSslKey) -> None:
    """
    Calls Qt's 'void QWebEngineClientCertificateStore::add(const
    QSslCertificate &certificate, const QSslKey &privateKey)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwebengineclientcertificatestore.html#add

    Parameters
    ----------

    certificate : QSslCertificate
      Passed on as a value: Qt reads the C++ QSslCertificate, which stays
      Python's own.

    privateKey : QSslKey
      Passed on as a value: Qt reads the C++ QSslKey, which stays Python's
      own.
    """
    #  void QWebEngineClientCertificateStore::add(const QSslCertificate
    #      &certificate, const QSslKey &privateKey)
    self.uglySide.call(
        'ritual_ZN32QWebEngineClientCertificateStore3addERK15QSslCertificat'
        'eRK7QSslKey',
        self._valueOf(certificate), self._valueOf(privateKey),
    )

  @overload(QSslCertificate)
  def remove(self, certificate: QSslCertificate) -> None:
    """
    Calls Qt's 'void QWebEngineClientCertificateStore::remove(const
    QSslCertificate &certificate)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwebengineclientcertificatestore.html#remove

    Parameters
    ----------

    certificate : QSslCertificate
      Passed on as a value: Qt reads the C++ QSslCertificate, which stays
      Python's own.
    """
    #  void QWebEngineClientCertificateStore::remove(const QSslCertificate
    #      &certificate)
    self.uglySide.call(
        'ritual_ZN32QWebEngineClientCertificateStore6removeERK15QSslCertifi'
        'cate',
        self._valueOf(certificate),
    )

  def clear(self) -> None:
    """
    Calls Qt's 'void QWebEngineClientCertificateStore::clear()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwebengineclientcertificatestore.html#clear
    """
    #  void QWebEngineClientCertificateStore::clear()
    self.uglySide.call('ritual_ZN32QWebEngineClientCertificateStore5clearEv')
