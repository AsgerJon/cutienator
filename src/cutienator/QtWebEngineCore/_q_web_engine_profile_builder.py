"""
QWebEngineProfileBuilder binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtWebEngineCore/qwebengineprofilebuilder.h, Qt 6.12.0. Changes made here
#  are lost.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals
from ..QtCore import QList
from . import QWebEngineProfile

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QObject
  from ..QtNetwork import QSslCertificate
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QObject = WAIT['QObject']
  QSslCertificate = WAIT['QSslCertificate']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QWebEngineProfileBuilder(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QWebEngineProfileBuilder: a plain Python object
  standing in front of one C++ QWebEngineProfileBuilder.

  Nothing of Qt takes a QWebEngineProfileBuilder over once a program made it,
  so the C++ QWebEngineProfileBuilder behind a cute one a program made is
  Python's own: it is removed, by the ritual named in '__delete_ritual__',
  when the cute object goes, and its destructor runs then, as it does in C++
  at the end of a block. One handed to Qt by its address is Python's no more,
  and is never removed by Python.

  What exists
  -----------

  Every function of Qt's QWebEngineProfileBuilder that has a ritual and that
  Python can call so far, 9 names in all: 'createProfile',
  'createOffTheRecordProfile', 'setPersistentStoragePath', 'setCachePath',
  'setHttpCacheType', 'setPersistentCookiesPolicy',
  'setHttpCacheMaximumSize', 'setPersistentPermissionsPolicy',
  'setAdditionalTrustedCertificates'. It can be made from Python, in 1 way;
  see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QWebEngineProfileBuilder::~QWebEngineProfileBuilder()': the
    destructor: Python removes its C++ QWebEngineProfileBuilder by it, and
    has no other use for it.

  What has no ritual
  ------------------

  4 of the 15 functions Qt declares: 4 forbidden.

  What to expect
  --------------

  - The C++ QWebEngineProfileBuilder is created at the first use, not by
    'QWebEngineProfileBuilder(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python removes the C++ QWebEngineProfileBuilder a program made when its
    cute object goes, unless Qt was handed its address. One Qt made and
    handed out is Qt's, and stays.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload()
  @overload(QObject)
  @overload(NoneType)
  def createOffTheRecordProfile(
      parent: Optional[QObject] = None,
  ) -> Optional[QWebEngineProfile]:
    """
    Calls Qt's 'QWebEngineProfile
    *QWebEngineProfileBuilder::createOffTheRecordProfile(QObject *parent)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwebengineprofilebuilder.html

    Parameters
    ----------

    parent : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.

    Returns
    -------

    Optional[QWebEngineProfile]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QWebEngineProfile
    #      *QWebEngineProfileBuilder::createOffTheRecordProfile(QObject
    #      *parent)
    address = Rituals.callFrom(
        'QtWebEngineCore',
        'ritual_ZN24QWebEngineProfileBuilder25createOffTheRecordProfileEP7Q'
        'Object',
        CuteMixin._addressOf(parent),
    )
    return QWebEngineProfile._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QWebEngineProfileBuilder'

  #  Qt's '~QWebEngineProfileBuilder()'. C++ cannot copy the class, and
  #  nothing of Qt takes one over, so Python owns the C++
  #  QWebEngineProfileBuilder behind a cute one a program made, and removes
  #  it by this ritual when the cute object goes.
  __delete_ritual__ = 'ritual_ZN24QWebEngineProfileBuilderD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(str)
  @overload(str, QObject)
  @overload(str, NoneType)
  def createProfile(
      self,
      storageName: str,
      parent: Optional[QObject] = None,
  ) -> Optional[QWebEngineProfile]:
    """
    Calls Qt's 'QWebEngineProfile
    *QWebEngineProfileBuilder::createProfile(const QString &storageName,
    QObject *parent) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwebengineprofilebuilder.html#createProfile

    Parameters
    ----------

    storageName : str
      Passed on as it is: a QString is made of it for the call.

    parent : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.

    Returns
    -------

    Optional[QWebEngineProfile]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QWebEngineProfile *QWebEngineProfileBuilder::createProfile(const
    #      QString &storageName, QObject *parent) const
    address = self.uglySide.call(
        'ritual_ZNK24QWebEngineProfileBuilder13createProfileERK7QStringP7QO'
        'bject',
        storageName, self._addressOf(parent),
    )
    return QWebEngineProfile._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(str)
  def setPersistentStoragePath(
      self,
      path: str,
  ) -> Optional[QWebEngineProfileBuilder]:
    """
    Calls Qt's 'QWebEngineProfileBuilder
    &QWebEngineProfileBuilder::setPersistentStoragePath(const QString
    &path)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwebengineprofilebuilder.html

    Parameters
    ----------

    path : str
      Passed on as it is: a QString is made of it for the call.

    Returns
    -------

    Optional[QWebEngineProfileBuilder]
      The cute object standing for Qt's own object, which Qt keeps owning.
      None when Qt gave back no object.
    """
    #  QWebEngineProfileBuilder
    #      &QWebEngineProfileBuilder::setPersistentStoragePath(const QString
    #      &path)
    address = self.uglySide.call(
        'ritual_ZN24QWebEngineProfileBuilder24setPersistentStoragePathERK7Q'
        'String',
        path,
    )
    return QWebEngineProfileBuilder._cuteAt(address)

  @overload(str)
  def setCachePath(self, path: str) -> Optional[QWebEngineProfileBuilder]:
    """
    Calls Qt's 'QWebEngineProfileBuilder
    &QWebEngineProfileBuilder::setCachePath(const QString &path)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwebengineprofilebuilder.html#setCachePath

    Parameters
    ----------

    path : str
      Passed on as it is: a QString is made of it for the call.

    Returns
    -------

    Optional[QWebEngineProfileBuilder]
      The cute object standing for Qt's own object, which Qt keeps owning.
      None when Qt gave back no object.
    """
    #  QWebEngineProfileBuilder &QWebEngineProfileBuilder::setCachePath(const
    #      QString &path)
    address = self.uglySide.call(
        'ritual_ZN24QWebEngineProfileBuilder12setCachePathERK7QString', path,
    )
    return QWebEngineProfileBuilder._cuteAt(address)

  @overload(QWebEngineProfile.HttpCacheType)
  def setHttpCacheType(
      self,
      httpCacheType: QWebEngineProfile.HttpCacheType,
  ) -> Optional[QWebEngineProfileBuilder]:
    """
    Calls Qt's 'QWebEngineProfileBuilder
    &QWebEngineProfileBuilder::setHttpCacheType(QWebEngineProfile::
    HttpCacheType httpCacheType)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwebengineprofilebuilder.html#setHttpCacheType

    Parameters
    ----------

    httpCacheType : QWebEngineProfile.HttpCacheType
      Passed on as its number.

    Returns
    -------

    Optional[QWebEngineProfileBuilder]
      The cute object standing for Qt's own object, which Qt keeps owning.
      None when Qt gave back no object.
    """
    #  QWebEngineProfileBuilder
    #      &QWebEngineProfileBuilder::setHttpCacheType(QWebEngineProfile::
    #      HttpCacheType httpCacheType)
    address = self.uglySide.call(
        'ritual_ZN24QWebEngineProfileBuilder16setHttpCacheTypeEN17QWebEngin'
        'eProfile13HttpCacheTypeE',
        httpCacheType.value,
    )
    return QWebEngineProfileBuilder._cuteAt(address)

  @overload(QWebEngineProfile.PersistentCookiesPolicy)
  def setPersistentCookiesPolicy(
      self,
      persistentCookiesPolicy: QWebEngineProfile.PersistentCookiesPolicy,
  ) -> Optional[QWebEngineProfileBuilder]:
    """
    Calls Qt's 'QWebEngineProfileBuilder
    &QWebEngineProfileBuilder::setPersistentCookiesPolicy(
    QWebEngineProfile::PersistentCookiesPolicy persistentCookiesPolicy)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwebengineprofilebuilder.html

    Parameters
    ----------

    persistentCookiesPolicy : QWebEngineProfile.PersistentCookiesPolicy
      Passed on as its number.

    Returns
    -------

    Optional[QWebEngineProfileBuilder]
      The cute object standing for Qt's own object, which Qt keeps owning.
      None when Qt gave back no object.
    """
    #  QWebEngineProfileBuilder
    #      &QWebEngineProfileBuilder::setPersistentCookiesPolicy(
    #      QWebEngineProfile::PersistentCookiesPolicy
    #      persistentCookiesPolicy)
    address = self.uglySide.call(
        'ritual_ZN24QWebEngineProfileBuilder26setPersistentCookiesPolicyEN1'
        '7QWebEngineProfile23PersistentCookiesPolicyE',
        persistentCookiesPolicy.value,
    )
    return QWebEngineProfileBuilder._cuteAt(address)

  @overload(int)
  def setHttpCacheMaximumSize(
      self,
      maxSizeInBytes: int,
  ) -> Optional[QWebEngineProfileBuilder]:
    """
    Calls Qt's 'QWebEngineProfileBuilder
    &QWebEngineProfileBuilder::setHttpCacheMaximumSize(int maxSizeInBytes)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwebengineprofilebuilder.html

    Parameters
    ----------

    maxSizeInBytes : int
      Passed on as it is.

    Returns
    -------

    Optional[QWebEngineProfileBuilder]
      The cute object standing for Qt's own object, which Qt keeps owning.
      None when Qt gave back no object.
    """
    #  QWebEngineProfileBuilder
    #      &QWebEngineProfileBuilder::setHttpCacheMaximumSize(int
    #      maxSizeInBytes)
    address = self.uglySide.call(
        'ritual_ZN24QWebEngineProfileBuilder23setHttpCacheMaximumSizeEi',
        maxSizeInBytes,
    )
    return QWebEngineProfileBuilder._cuteAt(address)

  @overload(QWebEngineProfile.PersistentPermissionsPolicy)
  def setPersistentPermissionsPolicy(
      self,
      persistentPermissionPolicy: QWebEngineProfile.PersistentPermissionsPolicy,
  ) -> Optional[QWebEngineProfileBuilder]:
    """
    Calls Qt's 'QWebEngineProfileBuilder
    &QWebEngineProfileBuilder::setPersistentPermissionsPolicy(
    QWebEngineProfile::PersistentPermissionsPolicy
    persistentPermissionPolicy)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwebengineprofilebuilder.html

    Parameters
    ----------

    persistentPermissionPolicy : QWebEngineProfile.PersistentPermissionsPolicy
      Passed on as its number.

    Returns
    -------

    Optional[QWebEngineProfileBuilder]
      The cute object standing for Qt's own object, which Qt keeps owning.
      None when Qt gave back no object.
    """
    #  QWebEngineProfileBuilder
    #      &QWebEngineProfileBuilder::setPersistentPermissionsPolicy(
    #      QWebEngineProfile::PersistentPermissionsPolicy
    #      persistentPermissionPolicy)
    address = self.uglySide.call(
        'ritual_ZN24QWebEngineProfileBuilder30setPersistentPermissionsPolic'
        'yEN17QWebEngineProfile27PersistentPermissionsPolicyE',
        persistentPermissionPolicy.value,
    )
    return QWebEngineProfileBuilder._cuteAt(address)

  @overload(QList[QSslCertificate])
  def setAdditionalTrustedCertificates(
      self,
      additionalTrustedCertificates: QList[QSslCertificate],
  ) -> Optional[QWebEngineProfileBuilder]:
    """
    Calls Qt's 'QWebEngineProfileBuilder
    &QWebEngineProfileBuilder::setAdditionalTrustedCertificates(const
    QList<QSslCertificate> &additionalTrustedCertificates)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwebengineprofilebuilder.html

    Parameters
    ----------

    additionalTrustedCertificates : QList[QSslCertificate]
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.

    Returns
    -------

    Optional[QWebEngineProfileBuilder]
      The cute object standing for Qt's own object, which Qt keeps owning.
      None when Qt gave back no object.
    """
    #  QWebEngineProfileBuilder
    #      &QWebEngineProfileBuilder::setAdditionalTrustedCertificates(const
    #      QList<QSslCertificate> &additionalTrustedCertificates)
    address = self.uglySide.call(
        'ritual_ZN24QWebEngineProfileBuilder32setAdditionalTrustedCertifica'
        'tesERK5QListI15QSslCertificateE',
        self._valueOf(additionalTrustedCertificates),
    )
    return QWebEngineProfileBuilder._cuteAt(address)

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
    'QWebEngineProfileBuilder::QWebEngineProfileBuilder()', which is called
    at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qwebengineprofilebuilder.html
    """
    #  QWebEngineProfileBuilder::QWebEngineProfileBuilder()
    self._noteCreation(QWebEngineProfileBuilder, lambda: Rituals.callFrom(
        'QtWebEngineCore', 'ritual_ZN24QWebEngineProfileBuilderC1Ev',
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
