"""
QMimeProviderBase binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCore/6.12.0/QtCore/private/qmimeprovider_p.h, Qt 6.12.0. Changes made
#  here are lost.
#
#  Qt means QMimeProviderBase to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import abstract, overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute, WAIT
from . import QList, QStringList

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from . import QByteArray, QMimeGlobMatchResult, QMimeMagicResult, QMimeType
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QByteArray = WAIT['QByteArray']
  QMimeGlobMatchResult = WAIT['QMimeGlobMatchResult']
  QMimeMagicResult = WAIT['QMimeMagicResult']
  QMimeType = WAIT['QMimeType']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QMimeProviderBase(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QMimeProviderBase: a plain Python object standing in
  front of one C++ QMimeProviderBase.

  What exists
  -----------

  Every function of Qt's QMimeProviderBase that has a ritual and that Python
  can call so far, 18 names in all: 'isValid', 'isInternalDatabase',
  'knowsMimeType', 'addFileNameMatches', 'addParents', 'resolveAlias',
  'addAliases', 'findByMagic', 'addAllMimeTypes', 'hasGlobDeleteAll',
  'globPatterns', 'icon', 'genericIcon', 'ensureLoaded', 'directory',
  'overrideProvider', 'setOverrideProvider', 'isMimeTypeGlobsExcluded'. None
  can be made from Python: one comes out of a function of another class that
  gives one back. The data members of Qt's QMimeProviderBase that Python can
  read are attributes, 3 in all: 'm_db', 'm_directory', 'm_overrideProvider';
  see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QMimeProviderBase::~QMimeProviderBase()': the destructor: Python
    never removes a C++ QMimeProviderBase.
  - Qt's 'QMimeTypePrivate::LocaleHash
    QMimeProviderBase::localeComments(const QString &name)': gives a type
    Python has no way to take yet.

  What has no ritual
  ------------------

  3 of the 23 functions Qt declares: 2 forbidden; 1 the class is abstract, so
  C++ cannot make one, and the Cute++ class does not fill in every function
  it leaves open.

  What to expect
  --------------

  - The C++ QMimeProviderBase is created at the first use, not by
    'QMimeProviderBase(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QMimeProviderBase.
  - Each name of Qt's QMimeProviderBase that has no cute function yet,
    '__init__', 'localeComments', holds a function that raises
    'NotImplementedError', and its docstring says why.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QMimeProviderBase'

  #  A C++ QMimeProviderBase Python makes is of a Cute++ class, in which
  #  Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QMimeProviderBase'

  #  The functions Qt calls itself that QMimeProviderBase is the first to
  #  declare and that cannot be handed to Python yet, each as Qt declares it.
  #  A class of a program that writes one of them anew is refused, since Qt
  #  would never call what it wrote; see 'CuteMixin._refuseLeftOut'.
  __virtual_left_out__ = {
      'addParents': (
          'void QMimeProviderBase::addParents(const QString &, QStringList '
          '&)',
      ),
      'addAliases': (
          'void QMimeProviderBase::addAliases(const QString &, QStringList '
          '&)',
      ),
      'addAllMimeTypes': (
          'void QMimeProviderBase::addAllMimeTypes(QList<QMimeType> &)',
      ),
      'localeComments': (
          'QMimeTypePrivate::LocaleHash '
          'QMimeProviderBase::localeComments(const QString &)',
      ),
  }

  #  The functions Qt calls itself that QMimeProviderBase is the first to
  #  declare. A class of a program built on it can write one anew, and Qt
  #  then calls that. For each name: the key C++ knows the function by, what
  #  it gives, and what it takes.
  __virtual_functions__ = {
      'isValid': (
          ('_ZN17QMimeProviderBase7isValidEv',
           ('bool', 'number', ''),
           ()),
      ),
      'isInternalDatabase': (
          ('_ZNK17QMimeProviderBase18isInternalDatabaseEv',
           ('bool', 'number', ''),
           ()),
      ),
      'knowsMimeType': (
          ('_ZN17QMimeProviderBase13knowsMimeTypeERK7QString',
           ('bool', 'number', ''),
           (
               ('address', 'text', ''),
           )),
      ),
      'addFileNameMatches': (
          ('_ZN17QMimeProviderBase18addFileNameMatchesERK7QStringR20QMimeGl'
           'obMatchResult',
           ('nothing', 'nothing', ''),
           (
               ('address', 'text', ''),
               ('address', 'address', 'QtCore:QMimeGlobMatchResult'),
           )),
      ),
      'resolveAlias': (
          ('_ZN17QMimeProviderBase12resolveAliasERK7QString',
           ('address', 'text', ''),
           (
               ('address', 'text', ''),
           )),
      ),
      'findByMagic': (
          ('_ZN17QMimeProviderBase11findByMagicERK10QByteArrayR16QMimeMagic'
           'Result',
           ('nothing', 'nothing', ''),
           (
               ('address', 'value', 'QtCore:QByteArray'),
               ('address', 'address', 'QtCore:QMimeMagicResult'),
           )),
      ),
      'hasGlobDeleteAll': (
          ('_ZN17QMimeProviderBase16hasGlobDeleteAllERK7QString',
           ('bool', 'number', ''),
           (
               ('address', 'text', ''),
           )),
      ),
      'globPatterns': (
          ('_ZN17QMimeProviderBase12globPatternsERK7QString',
           ('address', 'list', 'QList|text'),
           (
               ('address', 'text', ''),
           )),
      ),
      'icon': (
          ('_ZN17QMimeProviderBase4iconERK7QString',
           ('address', 'text', ''),
           (
               ('address', 'text', ''),
           )),
      ),
      'genericIcon': (
          ('_ZN17QMimeProviderBase11genericIconERK7QString',
           ('address', 'text', ''),
           (
               ('address', 'text', ''),
           )),
      ),
      'ensureLoaded': (
          ('_ZN17QMimeProviderBase12ensureLoadedEv',
           ('nothing', 'nothing', ''),
           ()),
      ),
  }

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QMimeProviderBase, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  m_db = Field()
  m_directory = Field()
  m_overrideProvider = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_db.GET
  def _getM_db(self) -> Optional[QMimeDatabasePrivate]:
    """
    Reads Qt's data member 'QMimeDatabasePrivate * QMimeProviderBase::m_db'.
    """
    #  reads the data member QMimeDatabasePrivate * QMimeProviderBase::m_db
    address = self.uglySide.call('ritual_get_17QMimeProviderBase4m_db')
    from . import QMimeDatabasePrivate
    return QMimeDatabasePrivate._cuteAt(address)

  @m_directory.GET
  def _getM_directory(self) -> str:
    """
    Reads Qt's data member 'QString QMimeProviderBase::m_directory'.
    """
    #  reads the data member QString QMimeProviderBase::m_directory
    return self.uglySide.call('ritual_get_17QMimeProviderBase11m_directory')

  @m_overrideProvider.GET
  def _getM_overrideProvider(self) -> Optional[QMimeProviderBase]:
    """
    Reads Qt's data member 'QMimeProviderBase *
    QMimeProviderBase::m_overrideProvider'.
    """
    #  reads the data member QMimeProviderBase *
    #      QMimeProviderBase::m_overrideProvider
    address = self.uglySide.call(
        'ritual_get_17QMimeProviderBase18m_overrideProvider',
    )
    return QMimeProviderBase._cuteAt(address)

  @abstract
  def isInternalDatabase(self) -> bool:
    """
    Qt's 'bool QMimeProviderBase::isInternalDatabase() const', an abstract
    method: a class built on QMimeProviderBase writes it, and Qt calls what
    it wrote. worktoy's '@abstract' makes no object of a class that leaves it
    unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qmimeproviderbase.html#isInternalDatabase
    """

  def directory(self) -> str:
    """
    Calls Qt's 'QString QMimeProviderBase::directory() const'.

    Qt's own words: https://doc.qt.io/qt-6/qmimeproviderbase.html#directory

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QMimeProviderBase::directory() const
    return self.uglySide.call('ritual_ZNK17QMimeProviderBase9directoryEv')

  def overrideProvider(self) -> Optional[QMimeProviderBase]:
    """
    Calls Qt's 'QMimeProviderBase *QMimeProviderBase::overrideProvider()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qmimeproviderbase.html#overrideProvider

    Returns
    -------

    Optional[QMimeProviderBase]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QMimeProviderBase *QMimeProviderBase::overrideProvider() const
    address = self.uglySide.call(
        'ritual_ZNK17QMimeProviderBase16overrideProviderEv',
    )
    return QMimeProviderBase._cuteAt(address)

  @overload(str)
  def isMimeTypeGlobsExcluded(self, name: str) -> bool:
    """
    Calls Qt's 'bool QMimeProviderBase::isMimeTypeGlobsExcluded(const QString
    &name) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qmimeproviderbase.html#isMimeTypeGlobsExcluded

    Parameters
    ----------

    name : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  bool QMimeProviderBase::isMimeTypeGlobsExcluded(const QString &name)
    #      const
    return self.uglySide.call(
        'ritual_ZNK17QMimeProviderBase23isMimeTypeGlobsExcludedERK7QString',
        name,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_db.SET
  def _setM_db(self, value: QMimeDatabasePrivate) -> None:
    """
    Writes Qt's data member 'QMimeDatabasePrivate * QMimeProviderBase::m_db'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from . import QMimeDatabasePrivate
    if not isinstance(value, (QMimeDatabasePrivate, NoneType)):
      raise TypeException('m_db', value, QMimeDatabasePrivate, NoneType)
    #  writes the data member QMimeDatabasePrivate * QMimeProviderBase::m_db
    self.uglySide.call(
        'ritual_set_17QMimeProviderBase4m_db', self._addressOf(value),
    )

  @m_directory.SET
  def _setM_directory(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QMimeProviderBase::m_directory'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('m_directory', value, str)
    #  writes the data member QString QMimeProviderBase::m_directory
    self.uglySide.call('ritual_set_17QMimeProviderBase11m_directory', value)

  @m_overrideProvider.SET
  def _setM_overrideProvider(self, value: QMimeProviderBase) -> None:
    """
    Writes Qt's data member 'QMimeProviderBase *
    QMimeProviderBase::m_overrideProvider'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, (QMimeProviderBase, NoneType)):
      raise TypeException(
          'm_overrideProvider', value, QMimeProviderBase, NoneType)
    #  writes the data member QMimeProviderBase *
    #      QMimeProviderBase::m_overrideProvider
    self.uglySide.call(
        'ritual_set_17QMimeProviderBase18m_overrideProvider',
        self._addressOf(value),
    )

  @overload(THIS)
  @overload(NoneType)
  def setOverrideProvider(
      self,
      provider: Optional[QMimeProviderBase],
  ) -> None:
    """
    Calls Qt's 'void QMimeProviderBase::setOverrideProvider(QMimeProviderBase
    *provider)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qmimeproviderbase.html#setOverrideProvider

    Parameters
    ----------

    provider : Optional[QMimeProviderBase]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QMimeProviderBase::setOverrideProvider(QMimeProviderBase
    #      *provider)
    self.uglySide.call(
        'ritual_ZN17QMimeProviderBase19setOverrideProviderEPS_',
        self._addressOf(provider),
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
    Qt's 'QMimeProviderBase::QMimeProviderBase(QMimeDatabasePrivate *db,
    const QString &directory)': the class is abstract, so C++ cannot make
    one, and the Cute++ class does not fill in every function it leaves open.
    """
    raise NotImplementedError(
        "'QMimeProviderBase.__init__' has no cute function yet. Qt's "
        "'QMimeProviderBase::QMimeProviderBase(QMimeDatabasePrivate *db, "
        "const QString &directory)': the class is abstract, so C++ cannot "
        "make one, and the Cute++ class does not fill in every function it "
        "leaves open.")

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

  @abstract
  def isValid(self) -> bool:
    """
    Qt's 'bool QMimeProviderBase::isValid()', an abstract method: a class
    built on QMimeProviderBase writes it, and Qt calls what it wrote.
    worktoy's '@abstract' makes no object of a class that leaves it
    unwritten.

    Qt's own words: https://doc.qt.io/qt-6/qmimeproviderbase.html#isValid
    """

  @overload(str)
  @abstract
  def knowsMimeType(self, name: str) -> bool:
    """
    Qt's 'bool QMimeProviderBase::knowsMimeType(const QString &name)', an
    abstract method: a class built on QMimeProviderBase writes it, and Qt
    calls what it wrote. worktoy's '@abstract' makes no object of a class
    that leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qmimeproviderbase.html#knowsMimeType

    Parameters
    ----------

    name : str
      Passed on as it is: a QString is made of it for the call.
    """

  @overload(str, QMimeGlobMatchResult)
  @abstract
  def addFileNameMatches(
      self,
      fileName: str,
      result: QMimeGlobMatchResult,
  ) -> None:
    """
    Qt's 'void QMimeProviderBase::addFileNameMatches(const QString &fileName,
    QMimeGlobMatchResult &result)', an abstract method: a class built on
    QMimeProviderBase writes it, and Qt calls what it wrote. worktoy's
    '@abstract' makes no object of a class that leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qmimeproviderbase.html#addFileNameMatches

    Parameters
    ----------

    fileName : str
      Passed on as it is: a QString is made of it for the call.

    result : QMimeGlobMatchResult
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.
    """

  @overload(str, QStringList)
  @abstract
  def addParents(self, mime: str, result: QStringList) -> QStringList:
    """
    Qt's 'void QMimeProviderBase::addParents(const QString &mime, QStringList
    &result)', an abstract method: a class built on QMimeProviderBase writes
    it, and Qt calls what it wrote. worktoy's '@abstract' makes no object of
    a class that leaves it unwritten.

    Qt's own words: https://doc.qt.io/qt-6/qmimeproviderbase.html#addParents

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
      What 'result' are to hold, in that order.
    """

  @overload(str)
  @abstract
  def resolveAlias(self, name: str) -> str:
    """
    Qt's 'QString QMimeProviderBase::resolveAlias(const QString &name)', an
    abstract method: a class built on QMimeProviderBase writes it, and Qt
    calls what it wrote. worktoy's '@abstract' makes no object of a class
    that leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qmimeproviderbase.html#resolveAlias

    Parameters
    ----------

    name : str
      Passed on as it is: a QString is made of it for the call.

    Returns
    -------

    str
      The text Qt gave back.
    """

  @overload(str, QStringList)
  @abstract
  def addAliases(self, name: str, result: QStringList) -> QStringList:
    """
    Qt's 'void QMimeProviderBase::addAliases(const QString &name, QStringList
    &result)', an abstract method: a class built on QMimeProviderBase writes
    it, and Qt calls what it wrote. worktoy's '@abstract' makes no object of
    a class that leaves it unwritten.

    Qt's own words: https://doc.qt.io/qt-6/qmimeproviderbase.html#addAliases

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
      What 'result' are to hold, in that order.
    """

  @overload(QByteArray, QMimeMagicResult)
  @abstract
  def findByMagic(self, data: QByteArray, result: QMimeMagicResult) -> None:
    """
    Qt's 'void QMimeProviderBase::findByMagic(const QByteArray &data,
    QMimeMagicResult &result)', an abstract method: a class built on
    QMimeProviderBase writes it, and Qt calls what it wrote. worktoy's
    '@abstract' makes no object of a class that leaves it unwritten.

    Qt's own words: https://doc.qt.io/qt-6/qmimeproviderbase.html#findByMagic

    Parameters
    ----------

    data : QByteArray
      Passed on as a value: Qt reads the C++ QByteArray, which stays Python's
      own.

    result : QMimeMagicResult
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.
    """

  @overload(QList[QMimeType])
  @abstract
  def addAllMimeTypes(self, result: QList[QMimeType]) -> QList[QMimeType]:
    """
    Qt's 'void QMimeProviderBase::addAllMimeTypes(QList<QMimeType> &result)',
    an abstract method: a class built on QMimeProviderBase writes it, and Qt
    calls what it wrote. worktoy's '@abstract' makes no object of a class
    that leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qmimeproviderbase.html#addAllMimeTypes

    Parameters
    ----------

    result : QList[QMimeType]
      Passed on as the address of its C++ list, which Qt reads and may
      change: the list as Qt left it is given back after the result.

    Returns
    -------

    QList[QMimeType]
      What 'result' are to hold, in that order.
    """

  @overload(str)
  @abstract
  def hasGlobDeleteAll(self, name: str) -> bool:
    """
    Qt's 'bool QMimeProviderBase::hasGlobDeleteAll(const QString &name)', an
    abstract method: a class built on QMimeProviderBase writes it, and Qt
    calls what it wrote. worktoy's '@abstract' makes no object of a class
    that leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qmimeproviderbase.html#hasGlobDeleteAll

    Parameters
    ----------

    name : str
      Passed on as it is: a QString is made of it for the call.
    """

  @overload(str)
  @abstract
  def globPatterns(self, name: str) -> QStringList:
    """
    Qt's 'QStringList QMimeProviderBase::globPatterns(const QString &name)',
    an abstract method: a class built on QMimeProviderBase writes it, and Qt
    calls what it wrote. worktoy's '@abstract' makes no object of a class
    that leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qmimeproviderbase.html#globPatterns

    Parameters
    ----------

    name : str
      Passed on as it is: a QString is made of it for the call.

    Returns
    -------

    QStringList
      A new cute list around the copy Qt gave back. Python owns it.
    """

  @overload(str)
  @abstract
  def icon(self, name: str) -> str:
    """
    Qt's 'QString QMimeProviderBase::icon(const QString &name)', an abstract
    method: a class built on QMimeProviderBase writes it, and Qt calls what
    it wrote. worktoy's '@abstract' makes no object of a class that leaves it
    unwritten.

    Qt's own words: https://doc.qt.io/qt-6/qmimeproviderbase.html#icon

    Parameters
    ----------

    name : str
      Passed on as it is: a QString is made of it for the call.

    Returns
    -------

    str
      The text Qt gave back.
    """

  @overload(str)
  @abstract
  def genericIcon(self, name: str) -> str:
    """
    Qt's 'QString QMimeProviderBase::genericIcon(const QString &name)', an
    abstract method: a class built on QMimeProviderBase writes it, and Qt
    calls what it wrote. worktoy's '@abstract' makes no object of a class
    that leaves it unwritten.

    Qt's own words: https://doc.qt.io/qt-6/qmimeproviderbase.html#genericIcon

    Parameters
    ----------

    name : str
      Passed on as it is: a QString is made of it for the call.

    Returns
    -------

    str
      The text Qt gave back.
    """

  def ensureLoaded(self) -> None:
    """
    Calls Qt's 'void QMimeProviderBase::ensureLoaded()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qmimeproviderbase.html#ensureLoaded
    """
    #  void QMimeProviderBase::ensureLoaded()
    ritual = 'ritual_ZN17QMimeProviderBase12ensureLoadedEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN17QMimeProviderBase12ensureLoadedEv'
    self.uglySide.call(ritual)

  @staticmethod
  def localeComments(*__, **_) -> Never:
    """
    Qt's 'QMimeTypePrivate::LocaleHash
    QMimeProviderBase::localeComments(const QString &name)': gives a type
    Python has no way to take yet.
    """
    raise NotImplementedError(
        "'QMimeProviderBase.localeComments' has no cute function yet. Qt's "
        "'QMimeTypePrivate::LocaleHash "
        "QMimeProviderBase::localeComments(const QString &name)': gives a "
        "type Python has no way to take yet.")
