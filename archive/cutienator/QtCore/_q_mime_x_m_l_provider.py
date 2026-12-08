"""
QMimeXMLProvider binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCore/6.12.0/QtCore/private/qmimeprovider_p.h, Qt 6.12.0. Changes made
#  here are lost.
#
#  Qt means QMimeXMLProvider to be private: it declares the class in a header
#  it calls private. cutienator does not care. Qt hands objects of the class
#  out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.keenum import Kee
from worktoy.waitaminute import TypeException

from ..cute import CuteNum, WAIT
from . import QList, QMimeProviderBase, QStringList

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never

  from . import QByteArray, QMimeGlobMatchResult, QMimeGlobPattern
  from . import QMimeMagicResult, QMimeMagicRuleMatcher, QMimeType
  from . import QMimeTypeXMLData
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QByteArray = WAIT['QByteArray']
  QMimeGlobMatchResult = WAIT['QMimeGlobMatchResult']
  QMimeGlobPattern = WAIT['QMimeGlobPattern']
  QMimeMagicResult = WAIT['QMimeMagicResult']
  QMimeMagicRuleMatcher = WAIT['QMimeMagicRuleMatcher']
  QMimeType = WAIT['QMimeType']
  QMimeTypeXMLData = WAIT['QMimeTypeXMLData']


class QMimeXMLProvider(QMimeProviderBase):
  """
  The cute side of Qt's QMimeXMLProvider: a plain Python object standing in
  front of one C++ QMimeXMLProvider.

  It is built on the cute 'QMimeProviderBase', as Qt's QMimeXMLProvider is
  built on Qt's QMimeProviderBase, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QMimeXMLProvider that has a ritual and that Python
  can call so far, 18 names in all: 'isValid', 'isInternalDatabase',
  'knowsMimeType', 'addFileNameMatches', 'addParents', 'resolveAlias',
  'addAliases', 'findByMagic', 'addAllMimeTypes', 'hasGlobDeleteAll',
  'globPatterns', 'icon', 'genericIcon', 'addMimeType', 'addGlobPattern',
  'addParent', 'addAlias', 'addMagicMatcher'. None can be made from Python:
  one comes out of a function of another class that gives one back. The data
  members of Qt's QMimeXMLProvider that Python can read are attributes, 3 in
  all: 'm_mimeTypeGlobs', 'm_magicMatchers', 'm_allFiles'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QMimeXMLProvider::~QMimeXMLProvider()': the destructor: Python
    never removes a C++ QMimeXMLProvider.
  - Qt's 'QMimeTypePrivate::LocaleHash QMimeXMLProvider::localeComments(const
    QString &name)': gives a type Python has no way to take yet.
  - Qt's 'reads the data member NameMimeTypeMap
    QMimeXMLProvider::m_nameMimeTypeMap': a map of 'QHash<QString,
    QMimeTypeXMLData>', whose class has no rituals of that map, so its cute
    class makes no kind of map of it.

  What has no ritual
  ------------------

  6 of the 26 functions Qt declares: 5 leans on 'QMimeMagicRule; 1 cannot be
  called and cannot be called through the meta-object and cannot be copied.

  What to expect
  --------------

  - The C++ QMimeXMLProvider is created at the first use, not by
    'QMimeXMLProvider(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QMimeXMLProvider.
  - Each name of Qt's QMimeXMLProvider that has no cute function yet,
    '__init__', 'load', holds a function that raises 'NotImplementedError',
    and its docstring says why.
  """

  #  The enums Qt writes inside QMimeXMLProvider, each a class in here as in
  #  C++, and the names Qt has for the combinations of its flags enums.

  class InternalDatabaseEnum(CuteNum):
    """
    The enum 'QMimeXMLProvider::InternalDatabaseEnum' of Qt, with the 1 names
    Qt gives in it.
    """

    InternalDatabase = Kee[int](0)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QMimeXMLProvider'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QMimeXMLProvider, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  m_mimeTypeGlobs = Field()
  m_magicMatchers = Field()
  m_allFiles = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_mimeTypeGlobs.GET
  def _getM_mimeTypeGlobs(self) -> QMimeAllGlobPatterns:
    """
    Reads Qt's data member 'QMimeAllGlobPatterns
    QMimeXMLProvider::m_mimeTypeGlobs' in place: what it gives stands for the
    member itself, and a change made through it changes this
    QMimeXMLProvider. It keeps this object alive while it is held.
    """
    #  reads the data member QMimeAllGlobPatterns
    #      QMimeXMLProvider::m_mimeTypeGlobs
    address = self.uglySide.call(
        'ritual_get_16QMimeXMLProvider15m_mimeTypeGlobs',
    )
    from . import QMimeAllGlobPatterns
    return QMimeAllGlobPatterns._cuteInside(address, self)

  @m_magicMatchers.GET
  def _getM_magicMatchers(self) -> QList[QMimeMagicRuleMatcher]:
    """
    Reads Qt's data member 'QList<QMimeMagicRuleMatcher>
    QMimeXMLProvider::m_magicMatchers' in place: what it gives stands for the
    member itself, and a change made through it changes this
    QMimeXMLProvider. It keeps this object alive while it is held.
    """
    #  reads the data member QList<QMimeMagicRuleMatcher>
    #      QMimeXMLProvider::m_magicMatchers
    address = self.uglySide.call(
        'ritual_get_16QMimeXMLProvider15m_magicMatchers',
    )
    from . import QMimeMagicRuleMatcher
    return QList[QMimeMagicRuleMatcher]._cuteInside(address, self)

  @m_allFiles.GET
  def _getM_allFiles(self) -> QStringList:
    """
    Reads Qt's data member 'QStringList QMimeXMLProvider::m_allFiles' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QMimeXMLProvider. It keeps this object alive
    while it is held.
    """
    #  reads the data member QStringList QMimeXMLProvider::m_allFiles
    address = self.uglySide.call('ritual_get_16QMimeXMLProvider10m_allFiles')
    return QStringList._cuteInside(address, self)

  def isInternalDatabase(self) -> bool:
    """
    Calls Qt's 'bool QMimeXMLProvider::isInternalDatabase() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qmimexmlprovider.html#isInternalDatabase
    """
    #  bool QMimeXMLProvider::isInternalDatabase() const
    return self.uglySide.call(
        'ritual_ZNK16QMimeXMLProvider18isInternalDatabaseEv',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_mimeTypeGlobs.SET
  def _setM_mimeTypeGlobs(self, value: QMimeAllGlobPatterns) -> None:
    """
    Writes Qt's data member 'QMimeAllGlobPatterns
    QMimeXMLProvider::m_mimeTypeGlobs'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from . import QMimeAllGlobPatterns
    if not isinstance(value, QMimeAllGlobPatterns):
      raise TypeException('m_mimeTypeGlobs', value, QMimeAllGlobPatterns)
    #  writes the data member QMimeAllGlobPatterns
    #      QMimeXMLProvider::m_mimeTypeGlobs
    self.uglySide.call(
        'ritual_set_16QMimeXMLProvider15m_mimeTypeGlobs',
        self._valueOf(value),
    )

  @m_magicMatchers.SET
  def _setM_magicMatchers(self, value: QList[QMimeMagicRuleMatcher]) -> None:
    """
    Writes Qt's data member 'QList<QMimeMagicRuleMatcher>
    QMimeXMLProvider::m_magicMatchers'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from . import QMimeMagicRuleMatcher
    if isinstance(value, (list, tuple)):
      value = QList[QMimeMagicRuleMatcher](value)
    if not isinstance(value, QList[QMimeMagicRuleMatcher]):
      raise TypeException(
          'm_magicMatchers', value, QList[QMimeMagicRuleMatcher])
    #  writes the data member QList<QMimeMagicRuleMatcher>
    #      QMimeXMLProvider::m_magicMatchers
    self.uglySide.call(
        'ritual_set_16QMimeXMLProvider15m_magicMatchers',
        self._valueOf(value),
    )

  @m_allFiles.SET
  def _setM_allFiles(self, value: QStringList) -> None:
    """
    Writes Qt's data member 'QStringList QMimeXMLProvider::m_allFiles'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QStringList(value)
    if not isinstance(value, QStringList):
      raise TypeException('m_allFiles', value, QStringList)
    #  writes the data member QStringList QMimeXMLProvider::m_allFiles
    self.uglySide.call(
        'ritual_set_16QMimeXMLProvider10m_allFiles', self._valueOf(value),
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

  @staticmethod
  def __init__(*__, **_) -> Never:
    """
    - Qt's 'QMimeXMLProvider::QMimeXMLProvider(QMimeDatabasePrivate *db,
      InternalDatabaseEnum a1)': cannot be called and cannot be called
      through the meta-object and cannot be copied: no header file has its
      code, Qt's source does not mark it or its class for use from outside Qt
      or writes it 'inline' or nowhere, and it is no signal, slot or
      invokable function giving back nothing, of a class built on QObject,
      and Qt's source has no code for it that could be told from the rest.
    - Qt's 'QMimeXMLProvider::QMimeXMLProvider(QMimeDatabasePrivate *db,
      const QString &directory)': leans on
      'QMimeMagicRule::QMimeMagicRule(QString const&, QByteArray const&,
      QString const&, QByteArray const&, QString*)', which Qt's source does
      not mark for use from outside Qt and has no code for that could be
      taken.
    """
    raise NotImplementedError(
        "'QMimeXMLProvider.__init__' has no cute function yet. Qt's "
        "'QMimeXMLProvider::QMimeXMLProvider(QMimeDatabasePrivate *db, "
        "InternalDatabaseEnum a1)': cannot be called and cannot be called "
        "through the meta-object and cannot be copied: no header file has "
        "its code, Qt's source does not mark it or its class for use from "
        "outside Qt or writes it 'inline' or nowhere, and it is no signal, "
        "slot or invokable function giving back nothing, of a class built "
        "on QObject, and Qt's source has no code for it that could be told "
        "from the rest. Qt's "
        "'QMimeXMLProvider::QMimeXMLProvider(QMimeDatabasePrivate *db, "
        "const QString &directory)': leans on "
        "'QMimeMagicRule::QMimeMagicRule(QString const&, QByteArray const&, "
        "QString const&, QByteArray const&, QString*)', which Qt's source "
        "does not mark for use from outside Qt and has no code for that "
        "could be taken.")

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

  def isValid(self) -> bool:
    """
    Calls Qt's 'bool QMimeXMLProvider::isValid()'.

    Qt's own words: https://doc.qt.io/qt-6/qmimexmlprovider.html#isValid
    """
    #  bool QMimeXMLProvider::isValid()
    return self.uglySide.call('ritual_ZN16QMimeXMLProvider7isValidEv')

  @overload(str)
  def knowsMimeType(self, name: str) -> bool:
    """
    Calls Qt's 'bool QMimeXMLProvider::knowsMimeType(const QString &name)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qmimexmlprovider.html#knowsMimeType

    Parameters
    ----------

    name : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  bool QMimeXMLProvider::knowsMimeType(const QString &name)
    return self.uglySide.call(
        'ritual_ZN16QMimeXMLProvider13knowsMimeTypeERK7QString', name,
    )

  @overload(str, QMimeGlobMatchResult)
  def addFileNameMatches(
      self,
      fileName: str,
      result: QMimeGlobMatchResult,
  ) -> None:
    """
    Calls Qt's 'void QMimeXMLProvider::addFileNameMatches(const QString
    &fileName, QMimeGlobMatchResult &result)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qmimexmlprovider.html#addFileNameMatches

    Parameters
    ----------

    fileName : str
      Passed on as it is: a QString is made of it for the call.

    result : QMimeGlobMatchResult
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.
    """
    #  void QMimeXMLProvider::addFileNameMatches(const QString &fileName,
    #      QMimeGlobMatchResult &result)
    self.uglySide.call(
        'ritual_ZN16QMimeXMLProvider18addFileNameMatchesERK7QStringR20QMime'
        'GlobMatchResult',
        fileName, self._addressOf(result),
    )

  @overload(str, QStringList)
  def addParents(self, mime: str, result: QStringList) -> QStringList:
    """
    Calls Qt's 'void QMimeXMLProvider::addParents(const QString &mime,
    QStringList &result)'.

    Qt's own words: https://doc.qt.io/qt-6/qmimexmlprovider.html#addParents

    Parameters
    ----------

    mime : str
      Passed on as it is: a QString is made of it for the call.

    result : QStringList
      Passed on as the address of its C++ list, which Qt reads and may
      change: the list as Qt left it is given back after the result.

    Returns
    -------

    QStringList
      What Qt left in 'result', in that order.
    """
    #  void QMimeXMLProvider::addParents(const QString &mime, QStringList
    #      &result)
    self.uglySide.call(
        'ritual_ZN16QMimeXMLProvider10addParentsERK7QStringR5QListIS0_E',
        mime, self._valueOf(result),
    )
    return result

  @overload(str)
  def resolveAlias(self, name: str) -> str:
    """
    Calls Qt's 'QString QMimeXMLProvider::resolveAlias(const QString &name)'.

    Qt's own words: https://doc.qt.io/qt-6/qmimexmlprovider.html#resolveAlias

    Parameters
    ----------

    name : str
      Passed on as it is: a QString is made of it for the call.

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QMimeXMLProvider::resolveAlias(const QString &name)
    return self.uglySide.call(
        'ritual_ZN16QMimeXMLProvider12resolveAliasERK7QString', name,
    )

  @overload(str, QStringList)
  def addAliases(self, name: str, result: QStringList) -> QStringList:
    """
    Calls Qt's 'void QMimeXMLProvider::addAliases(const QString &name,
    QStringList &result)'.

    Qt's own words: https://doc.qt.io/qt-6/qmimexmlprovider.html#addAliases

    Parameters
    ----------

    name : str
      Passed on as it is: a QString is made of it for the call.

    result : QStringList
      Passed on as the address of its C++ list, which Qt reads and may
      change: the list as Qt left it is given back after the result.

    Returns
    -------

    QStringList
      What Qt left in 'result', in that order.
    """
    #  void QMimeXMLProvider::addAliases(const QString &name, QStringList
    #      &result)
    self.uglySide.call(
        'ritual_ZN16QMimeXMLProvider10addAliasesERK7QStringR5QListIS0_E',
        name, self._valueOf(result),
    )
    return result

  @overload(QByteArray, QMimeMagicResult)
  def findByMagic(self, data: QByteArray, result: QMimeMagicResult) -> None:
    """
    Calls Qt's 'void QMimeXMLProvider::findByMagic(const QByteArray &data,
    QMimeMagicResult &result)'.

    Qt's own words: https://doc.qt.io/qt-6/qmimexmlprovider.html#findByMagic

    Parameters
    ----------

    data : QByteArray
      Passed on as a value: Qt reads the C++ QByteArray, which stays Python's
      own.

    result : QMimeMagicResult
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.
    """
    #  void QMimeXMLProvider::findByMagic(const QByteArray &data,
    #      QMimeMagicResult &result)
    self.uglySide.call(
        'ritual_ZN16QMimeXMLProvider11findByMagicERK10QByteArrayR16QMimeMag'
        'icResult',
        self._valueOf(data), self._addressOf(result),
    )

  @overload(QList[QMimeType])
  def addAllMimeTypes(self, result: QList[QMimeType]) -> QList[QMimeType]:
    """
    Calls Qt's 'void QMimeXMLProvider::addAllMimeTypes(QList<QMimeType>
    &result)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qmimexmlprovider.html#addAllMimeTypes

    Parameters
    ----------

    result : QList[QMimeType]
      Passed on as the address of its C++ list, which Qt reads and may
      change: the list as Qt left it is given back after the result.

    Returns
    -------

    QList[QMimeType]
      What Qt left in 'result', in that order.
    """
    #  void QMimeXMLProvider::addAllMimeTypes(QList<QMimeType> &result)
    self.uglySide.call(
        'ritual_ZN16QMimeXMLProvider15addAllMimeTypesER5QListI9QMimeTypeE',
        self._valueOf(result),
    )
    return result

  @overload(str)
  def hasGlobDeleteAll(self, name: str) -> bool:
    """
    Calls Qt's 'bool QMimeXMLProvider::hasGlobDeleteAll(const QString
    &name)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qmimexmlprovider.html#hasGlobDeleteAll

    Parameters
    ----------

    name : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  bool QMimeXMLProvider::hasGlobDeleteAll(const QString &name)
    return self.uglySide.call(
        'ritual_ZN16QMimeXMLProvider16hasGlobDeleteAllERK7QString', name,
    )

  @overload(str)
  def globPatterns(self, name: str) -> QStringList:
    """
    Calls Qt's 'QStringList QMimeXMLProvider::globPatterns(const QString
    &name)'.

    Qt's own words: https://doc.qt.io/qt-6/qmimexmlprovider.html#globPatterns

    Parameters
    ----------

    name : str
      Passed on as it is: a QString is made of it for the call.

    Returns
    -------

    QStringList
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QStringList QMimeXMLProvider::globPatterns(const QString &name)
    address = self.uglySide.call(
        'ritual_ZN16QMimeXMLProvider12globPatternsERK7QString', name,
    )
    return QStringList._cuteOwning(address)

  @overload(str)
  def icon(self, name: str) -> str:
    """
    Calls Qt's 'QString QMimeXMLProvider::icon(const QString &name)'.

    Qt's own words: https://doc.qt.io/qt-6/qmimexmlprovider.html#icon

    Parameters
    ----------

    name : str
      Passed on as it is: a QString is made of it for the call.

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QMimeXMLProvider::icon(const QString &name)
    return self.uglySide.call(
        'ritual_ZN16QMimeXMLProvider4iconERK7QString', name,
    )

  @overload(str)
  def genericIcon(self, name: str) -> str:
    """
    Calls Qt's 'QString QMimeXMLProvider::genericIcon(const QString &name)'.

    Qt's own words: https://doc.qt.io/qt-6/qmimexmlprovider.html#genericIcon

    Parameters
    ----------

    name : str
      Passed on as it is: a QString is made of it for the call.

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QMimeXMLProvider::genericIcon(const QString &name)
    return self.uglySide.call(
        'ritual_ZN16QMimeXMLProvider11genericIconERK7QString', name,
    )

  @overload(QMimeTypeXMLData)
  def addMimeType(self, mt: QMimeTypeXMLData) -> None:
    """
    Calls Qt's 'void QMimeXMLProvider::addMimeType(const QMimeTypeXMLData
    &mt)'.

    Qt's own words: https://doc.qt.io/qt-6/qmimexmlprovider.html#addMimeType

    Parameters
    ----------

    mt : QMimeTypeXMLData
      Passed on as a value: Qt reads the C++ QMimeTypeXMLData, which stays
      Python's own.
    """
    #  void QMimeXMLProvider::addMimeType(const QMimeTypeXMLData &mt)
    self.uglySide.call(
        'ritual_ZN16QMimeXMLProvider11addMimeTypeERK16QMimeTypeXMLData',
        self._valueOf(mt),
    )

  @overload(QMimeGlobPattern)
  def addGlobPattern(self, glob: QMimeGlobPattern) -> None:
    """
    Calls Qt's 'void QMimeXMLProvider::addGlobPattern(const QMimeGlobPattern
    &glob)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qmimexmlprovider.html#addGlobPattern

    Parameters
    ----------

    glob : QMimeGlobPattern
      Passed on as a value: Qt reads the C++ QMimeGlobPattern, which stays
      Python's own.
    """
    #  void QMimeXMLProvider::addGlobPattern(const QMimeGlobPattern &glob)
    self.uglySide.call(
        'ritual_ZN16QMimeXMLProvider14addGlobPatternERK16QMimeGlobPattern',
        self._valueOf(glob),
    )

  @overload(str, str)
  def addParent(self, child: str, parent: str) -> None:
    """
    Calls Qt's 'void QMimeXMLProvider::addParent(const QString &child, const
    QString &parent)'.

    Qt's own words: https://doc.qt.io/qt-6/qmimexmlprovider.html#addParent

    Parameters
    ----------

    child : str
      Passed on as it is: a QString is made of it for the call.

    parent : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void QMimeXMLProvider::addParent(const QString &child, const QString
    #      &parent)
    self.uglySide.call(
        'ritual_ZN16QMimeXMLProvider9addParentERK7QStringS2_', child, parent,
    )

  @overload(str, str)
  def addAlias(self, alias: str, name: str) -> None:
    """
    Calls Qt's 'void QMimeXMLProvider::addAlias(const QString &alias, const
    QString &name)'.

    Qt's own words: https://doc.qt.io/qt-6/qmimexmlprovider.html#addAlias

    Parameters
    ----------

    alias : str
      Passed on as it is: a QString is made of it for the call.

    name : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void QMimeXMLProvider::addAlias(const QString &alias, const QString
    #      &name)
    self.uglySide.call(
        'ritual_ZN16QMimeXMLProvider8addAliasERK7QStringS2_', alias, name,
    )

  @overload(QMimeMagicRuleMatcher)
  def addMagicMatcher(self, matcher: QMimeMagicRuleMatcher) -> None:
    """
    Calls Qt's 'void QMimeXMLProvider::addMagicMatcher(const
    QMimeMagicRuleMatcher &matcher)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qmimexmlprovider.html#addMagicMatcher

    Parameters
    ----------

    matcher : QMimeMagicRuleMatcher
      Passed on as a value: Qt reads the C++ QMimeMagicRuleMatcher, which
      stays Python's own.
    """
    #  void QMimeXMLProvider::addMagicMatcher(const QMimeMagicRuleMatcher
    #      &matcher)
    self.uglySide.call(
        'ritual_ZN16QMimeXMLProvider15addMagicMatcherERK21QMimeMagicRuleMat'
        'cher',
        self._valueOf(matcher),
    )

  @staticmethod
  def load(*__, **_) -> Never:
    """
    - Qt's 'bool QMimeXMLProvider::load(const QString &fileName, QString
      *errorMessage)': leans on 'QMimeMagicRule::QMimeMagicRule(QString
      const&, QByteArray const&, QString const&, QByteArray const&,
      QString*)', which Qt's source does not mark for use from outside Qt and
      has no code for that could be taken.
    - Qt's 'void QMimeXMLProvider::load(const QString &fileName)': leans on
      'QMimeMagicRule::QMimeMagicRule(QString const&, QByteArray const&,
      QString const&, QByteArray const&, QString*)', which Qt's source does
      not mark for use from outside Qt and has no code for that could be
      taken.
    - Qt's 'void QMimeXMLProvider::load(const char *data, qsizetype len)':
      leans on 'QMimeMagicRule::QMimeMagicRule(QString const&, QByteArray
      const&, QString const&, QByteArray const&, QString*)', which Qt's
      source does not mark for use from outside Qt and has no code for that
      could be taken.
    """
    raise NotImplementedError(
        "'QMimeXMLProvider.load' has no cute function yet. Qt's 'bool "
        "QMimeXMLProvider::load(const QString &fileName, QString "
        "*errorMessage)': leans on 'QMimeMagicRule::QMimeMagicRule(QString "
        "const&, QByteArray const&, QString const&, QByteArray const&, "
        "QString*)', which Qt's source does not mark for use from outside "
        "Qt and has no code for that could be taken. Qt's 'void "
        "QMimeXMLProvider::load(const QString &fileName)': leans on "
        "'QMimeMagicRule::QMimeMagicRule(QString const&, QByteArray const&, "
        "QString const&, QByteArray const&, QString*)', which Qt's source "
        "does not mark for use from outside Qt and has no code for that "
        "could be taken. Qt's 'void QMimeXMLProvider::load(const char "
        "*data, qsizetype len)': leans on "
        "'QMimeMagicRule::QMimeMagicRule(QString const&, QByteArray const&, "
        "QString const&, QByteArray const&, QString*)', which Qt's source "
        "does not mark for use from outside Qt and has no code for that "
        "could be taken.")
