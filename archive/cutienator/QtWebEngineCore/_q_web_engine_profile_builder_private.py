"""
QWebEngineProfileBuilderPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtWebEngineCore/6.12.0/QtWebEngineCore/private/qwebengineprofilebuilder_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means QWebEngineProfileBuilderPrivate to be private: it declares the
#  class in a header it calls private. cutienator does not care. Qt hands
#  objects of the class out all the same, and a class we are handed is a
#  class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals
from ..QtCore import QList
from . import QWebEngineProfile


class QWebEngineProfileBuilderPrivate(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QWebEngineProfileBuilderPrivate: a plain Python
  object standing in front of one C++ QWebEngineProfileBuilderPrivate.

  C++ hands a QWebEngineProfileBuilderPrivate around as a copy, so every C++
  QWebEngineProfileBuilderPrivate behind a cute one is Python's own: it is
  removed, by the ritual named in '__delete_ritual__', when the cute object
  goes.

  What exists
  -----------

  No function of Qt's QWebEngineProfileBuilderPrivate yet. It can be made
  from Python, in 2 ways; see '__init__'. The data members of Qt's
  QWebEngineProfileBuilderPrivate that Python can read are attributes, 7 in
  all: 'm_dataPath', 'm_cachePath', 'm_httpCacheType',
  'm_persistentCookiesPolicy', 'm_httpCacheMaxSize',
  'm_persistentPermissionPolicy', 'm_additionalTrustedCertificates'; see the
  section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's
    'QWebEngineProfileBuilderPrivate::~QWebEngineProfileBuilderPrivate()':
    the destructor: Python removes its C++ QWebEngineProfileBuilderPrivate by
    it, and has no other use for it.

  What to expect
  --------------

  - The C++ QWebEngineProfileBuilderPrivate is created at the first use, not
    by 'QWebEngineProfileBuilderPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QWebEngineProfileBuilderPrivate back gives a copy the
    ritual made for Python, in a new cute QWebEngineProfileBuilderPrivate.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QWebEngineProfileBuilderPrivate'

  #  Qt's '~QWebEngineProfileBuilderPrivate()'. Naming it makes this a value
  #  class: Python owns every C++ QWebEngineProfileBuilderPrivate behind a
  #  cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN31QWebEngineProfileBuilderPrivateD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QWebEngineProfileBuilderPrivate, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  m_dataPath = Field()
  m_cachePath = Field()
  m_httpCacheType = Field()
  m_persistentCookiesPolicy = Field()
  m_httpCacheMaxSize = Field()
  m_persistentPermissionPolicy = Field()
  m_additionalTrustedCertificates = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_dataPath.GET
  def _getM_dataPath(self) -> str:
    """
    Reads Qt's data member 'QString
    QWebEngineProfileBuilderPrivate::m_dataPath'.
    """
    #  reads the data member QString
    #      QWebEngineProfileBuilderPrivate::m_dataPath
    return self.uglySide.call(
        'ritual_get_31QWebEngineProfileBuilderPrivate10m_dataPath',
    )

  @m_cachePath.GET
  def _getM_cachePath(self) -> str:
    """
    Reads Qt's data member 'QString
    QWebEngineProfileBuilderPrivate::m_cachePath'.
    """
    #  reads the data member QString
    #      QWebEngineProfileBuilderPrivate::m_cachePath
    return self.uglySide.call(
        'ritual_get_31QWebEngineProfileBuilderPrivate11m_cachePath',
    )

  @m_httpCacheType.GET
  def _getM_httpCacheType(self) -> QWebEngineProfile.HttpCacheType:
    """
    Reads Qt's data member 'QWebEngineProfile::HttpCacheType
    QWebEngineProfileBuilderPrivate::m_httpCacheType'.
    """
    #  reads the data member QWebEngineProfile::HttpCacheType
    #      QWebEngineProfileBuilderPrivate::m_httpCacheType
    return QWebEngineProfile.HttpCacheType(self.uglySide.call(
        'ritual_get_31QWebEngineProfileBuilderPrivate15m_httpCacheType',
    ))

  @m_persistentCookiesPolicy.GET
  def _getM_persistentCookiesPolicy(
      self,
  ) -> QWebEngineProfile.PersistentCookiesPolicy:
    """
    Reads Qt's data member 'QWebEngineProfile::PersistentCookiesPolicy
    QWebEngineProfileBuilderPrivate::m_persistentCookiesPolicy'.
    """
    #  reads the data member QWebEngineProfile::PersistentCookiesPolicy
    #      QWebEngineProfileBuilderPrivate::m_persistentCookiesPolicy
    return QWebEngineProfile.PersistentCookiesPolicy(self.uglySide.call(
        'ritual_get_31QWebEngineProfileBuilderPrivate25m_persistentCookiesP'
        'olicy',
    ))

  @m_httpCacheMaxSize.GET
  def _getM_httpCacheMaxSize(self) -> int:
    """
    Reads Qt's data member 'int
    QWebEngineProfileBuilderPrivate::m_httpCacheMaxSize'.
    """
    #  reads the data member int
    #      QWebEngineProfileBuilderPrivate::m_httpCacheMaxSize
    return self.uglySide.call(
        'ritual_get_31QWebEngineProfileBuilderPrivate18m_httpCacheMaxSize',
    )

  @m_persistentPermissionPolicy.GET
  def _getM_persistentPermissionPolicy(
      self,
  ) -> QWebEngineProfile.PersistentPermissionsPolicy:
    """
    Reads Qt's data member 'QWebEngineProfile::PersistentPermissionsPolicy
    QWebEngineProfileBuilderPrivate::m_persistentPermissionPolicy'.
    """
    #  reads the data member QWebEngineProfile::PersistentPermissionsPolicy
    #      QWebEngineProfileBuilderPrivate::m_persistentPermissionPolicy
    return QWebEngineProfile.PersistentPermissionsPolicy(self.uglySide.call(
        'ritual_get_31QWebEngineProfileBuilderPrivate28m_persistentPermissi'
        'onPolicy',
    ))

  @m_additionalTrustedCertificates.GET
  def _getM_additionalTrustedCertificates(self) -> QList[QSslCertificate]:
    """
    Reads Qt's data member 'QList<QSslCertificate>
    QWebEngineProfileBuilderPrivate::m_additionalTrustedCertificates' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QWebEngineProfileBuilderPrivate. It keeps this
    object alive while it is held.
    """
    #  reads the data member QList<QSslCertificate>
    #      QWebEngineProfileBuilderPrivate::m_additionalTrustedCertificates
    address = self.uglySide.call(
        'ritual_get_31QWebEngineProfileBuilderPrivate31m_additionalTrustedC'
        'ertificates',
    )
    from ..QtNetwork import QSslCertificate
    return QList[QSslCertificate]._cuteInside(address, self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_dataPath.SET
  def _setM_dataPath(self, value: str) -> None:
    """
    Writes Qt's data member 'QString
    QWebEngineProfileBuilderPrivate::m_dataPath'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('m_dataPath', value, str)
    #  writes the data member QString
    #      QWebEngineProfileBuilderPrivate::m_dataPath
    self.uglySide.call(
        'ritual_set_31QWebEngineProfileBuilderPrivate10m_dataPath', value,
    )

  @m_cachePath.SET
  def _setM_cachePath(self, value: str) -> None:
    """
    Writes Qt's data member 'QString
    QWebEngineProfileBuilderPrivate::m_cachePath'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('m_cachePath', value, str)
    #  writes the data member QString
    #      QWebEngineProfileBuilderPrivate::m_cachePath
    self.uglySide.call(
        'ritual_set_31QWebEngineProfileBuilderPrivate11m_cachePath', value,
    )

  @m_httpCacheType.SET
  def _setM_httpCacheType(
      self,
      value: QWebEngineProfile.HttpCacheType,
  ) -> None:
    """
    Writes Qt's data member 'QWebEngineProfile::HttpCacheType
    QWebEngineProfileBuilderPrivate::m_httpCacheType'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, QWebEngineProfile.HttpCacheType):
      raise TypeException(
          'm_httpCacheType', value, QWebEngineProfile.HttpCacheType)
    #  writes the data member QWebEngineProfile::HttpCacheType
    #      QWebEngineProfileBuilderPrivate::m_httpCacheType
    self.uglySide.call(
        'ritual_set_31QWebEngineProfileBuilderPrivate15m_httpCacheType',
        value.value,
    )

  @m_persistentCookiesPolicy.SET
  def _setM_persistentCookiesPolicy(
      self,
      value: QWebEngineProfile.PersistentCookiesPolicy,
  ) -> None:
    """
    Writes Qt's data member 'QWebEngineProfile::PersistentCookiesPolicy
    QWebEngineProfileBuilderPrivate::m_persistentCookiesPolicy'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, QWebEngineProfile.PersistentCookiesPolicy):
      raise TypeException(
          'm_persistentCookiesPolicy', value, QWebEngineProfile.PersistentCookiesPolicy)
    #  writes the data member QWebEngineProfile::PersistentCookiesPolicy
    #      QWebEngineProfileBuilderPrivate::m_persistentCookiesPolicy
    self.uglySide.call(
        'ritual_set_31QWebEngineProfileBuilderPrivate25m_persistentCookiesP'
        'olicy',
        value.value,
    )

  @m_httpCacheMaxSize.SET
  def _setM_httpCacheMaxSize(self, value: int) -> None:
    """
    Writes Qt's data member 'int
    QWebEngineProfileBuilderPrivate::m_httpCacheMaxSize'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_httpCacheMaxSize', value, int)
    #  writes the data member int
    #      QWebEngineProfileBuilderPrivate::m_httpCacheMaxSize
    self.uglySide.call(
        'ritual_set_31QWebEngineProfileBuilderPrivate18m_httpCacheMaxSize',
        value,
    )

  @m_persistentPermissionPolicy.SET
  def _setM_persistentPermissionPolicy(
      self,
      value: QWebEngineProfile.PersistentPermissionsPolicy,
  ) -> None:
    """
    Writes Qt's data member 'QWebEngineProfile::PersistentPermissionsPolicy
    QWebEngineProfileBuilderPrivate::m_persistentPermissionPolicy'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, QWebEngineProfile.PersistentPermissionsPolicy):
      raise TypeException(
          'm_persistentPermissionPolicy', value, QWebEngineProfile.PersistentPermissionsPolicy)
    #  writes the data member QWebEngineProfile::PersistentPermissionsPolicy
    #      QWebEngineProfileBuilderPrivate::m_persistentPermissionPolicy
    self.uglySide.call(
        'ritual_set_31QWebEngineProfileBuilderPrivate28m_persistentPermissi'
        'onPolicy',
        value.value,
    )

  @m_additionalTrustedCertificates.SET
  def _setM_additionalTrustedCertificates(
      self,
      value: QList[QSslCertificate],
  ) -> None:
    """
    Writes Qt's data member 'QList<QSslCertificate>
    QWebEngineProfileBuilderPrivate::m_additionalTrustedCertificates'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtNetwork import QSslCertificate
    if isinstance(value, (list, tuple)):
      value = QList[QSslCertificate](value)
    if not isinstance(value, QList[QSslCertificate]):
      raise TypeException(
          'm_additionalTrustedCertificates', value, QList[QSslCertificate])
    #  writes the data member QList<QSslCertificate>
    #      QWebEngineProfileBuilderPrivate::m_additionalTrustedCertificates
    self.uglySide.call(
        'ritual_set_31QWebEngineProfileBuilderPrivate31m_additionalTrustedC'
        'ertificates',
        self._valueOf(value),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QWebEngineProfileBuilderPrivate:
    """
    Gives a new QWebEngineProfileBuilderPrivate made by Qt's copy
    constructor: a C++ QWebEngineProfileBuilderPrivate of its own, which
    Python owns, holding what this one holds.
    """
    return QWebEngineProfileBuilderPrivate(self)

  def __deepcopy__(self, memo: dict) -> QWebEngineProfileBuilderPrivate:
    """As '__copy__': C++ copies a QWebEngineProfileBuilderPrivate whole."""
    return QWebEngineProfileBuilderPrivate(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QWebEngineProfileBuilderPrivate::QWebEngineProfileBuilderPrivate()',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qwebengineprofilebuilderprivate.html
    """
    #  QWebEngineProfileBuilderPrivate::QWebEngineProfileBuilderPrivate()
    self._noteCreation(
        QWebEngineProfileBuilderPrivate, lambda: Rituals.callFrom(
            'QtWebEngineCore',
            'ritual_ZN31QWebEngineProfileBuilderPrivateC1Ev',
        ))

  @overload(THIS)
  def __init__(self, other: QWebEngineProfileBuilderPrivate) -> None:
    """
    Notes what was given, for Qt's
    'QWebEngineProfileBuilderPrivate::QWebEngineProfileBuilderPrivate(const
    QWebEngineProfileBuilderPrivate &other)', which is called at the first
    use.

    Qt's own words:
    https://doc.qt.io/qt-6/qwebengineprofilebuilderprivate.html

    Parameters
    ----------

    other : QWebEngineProfileBuilderPrivate
      Passed on as a value: Qt reads the C++ QWebEngineProfileBuilderPrivate,
      which stays Python's own.
    """
    #  QWebEngineProfileBuilderPrivate::QWebEngineProfileBuilderPrivate(const
    #      QWebEngineProfileBuilderPrivate &other)
    self._noteCreation(
        QWebEngineProfileBuilderPrivate, lambda: Rituals.callFrom(
            'QtWebEngineCore',
            'ritual_ZN31QWebEngineProfileBuilderPrivateC1ERKS_',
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
