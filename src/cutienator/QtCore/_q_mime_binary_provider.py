"""
QMimeBinaryProvider binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCore/6.12.0/QtCore/private/qmimeprovider_p.h, Qt 6.12.0. Changes made
#  here are lost.
#
#  Qt means QMimeBinaryProvider to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals
from . import QList, QMimeProviderBase, QSet, QStringList

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never

  from . import QMimeType
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QMimeType = WAIT['QMimeType']


class QMimeBinaryProvider(QMimeProviderBase):
  """
  The cute side of Qt's QMimeBinaryProvider: a plain Python object standing
  in front of one C++ QMimeBinaryProvider.

  It is built on the cute 'QMimeProviderBase', as Qt's QMimeBinaryProvider is
  built on Qt's QMimeProviderBase, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QMimeBinaryProvider that has a ritual and that
  Python can call so far, 7 names in all: 'isValid', 'isInternalDatabase',
  'knowsMimeType', 'addAllMimeTypes', 'hasGlobDeleteAll', 'globPatterns',
  'loadMimeTypeList'. None can be made from Python: one comes out of a
  function of another class that gives one back. The data members of Qt's
  QMimeBinaryProvider that Python can read are attributes, 3 in all:
  'm_cacheFileNames', 'm_mimetypeNames', 'm_mimetypeListLoaded'; see the
  section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QMimeTypePrivate::LocaleHash
    QMimeBinaryProvider::localeComments(const QString &name)': gives a type
    Python has no way to take yet.

  What has no ritual
  ------------------

  16 of the 24 functions Qt declares: 10 Qt's library has no name for it, and
  its code in Qt's source does not compile apart from its file; 5 the
  compiler refuses its ritual as it would be written here; 1 leans on
  'QMimeBinaryProvider.

  What to expect
  --------------

  - The C++ QMimeBinaryProvider is created at the first use, not by
    'QMimeBinaryProvider(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QMimeBinaryProvider.
  - Each name of Qt's QMimeBinaryProvider that has no cute function yet,
    '__init__', 'checkCacheChanged', 'iconForMime', 'loadMimeTypeExtra',
    'matchGlobList', 'matchMagicRule', 'matchSuffixTree', holds a function
    that raises 'NotImplementedError', and its docstring says why.
  """

  #  The classes Qt writes inside QMimeBinaryProvider, each a class in here
  #  as in C++.

  class MimeTypeExtra(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QMimeBinaryProvider::MimeTypeExtra: a plain Python
    object standing in front of one C++ QMimeBinaryProvider::MimeTypeExtra.

    C++ hands a QMimeBinaryProvider::MimeTypeExtra around as a copy, so every
    C++ QMimeBinaryProvider::MimeTypeExtra behind a cute one is Python's own:
    it is removed, by the ritual named in '__delete_ritual__', when the cute
    object goes.

    What exists
    -----------

    No function of Qt's QMimeBinaryProvider::MimeTypeExtra yet. It can be
    made from Python, in 2 ways; see '__init__'. The data members of Qt's
    QMimeBinaryProvider::MimeTypeExtra that Python can read are attributes, 2
    in all: 'globPatterns', 'hasGlobDeleteAll'; see the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QMimeBinaryProvider::MimeTypeExtra::~MimeTypeExtra()': the
      destructor: Python removes its C++ QMimeBinaryProvider::MimeTypeExtra
      by it, and has no other use for it.

    What to expect
    --------------

    - The C++ QMimeBinaryProvider::MimeTypeExtra is created at the first use,
      not by 'QMimeBinaryProvider::MimeTypeExtra(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QMimeBinaryProvider::MimeTypeExtra back gives a
      copy the ritual made for Python, in a new cute
      QMimeBinaryProvider::MimeTypeExtra.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QMimeBinaryProvider::MimeTypeExtra'

    #  Qt's '~QMimeBinaryProvider::MimeTypeExtra()'. Naming it makes this a
    #  value class: Python owns every C++ QMimeBinaryProvider::MimeTypeExtra
    #  behind a cute one, and removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN19QMimeBinaryProvider13MimeTypeExtraD1Ev'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QMimeBinaryProvider::MimeTypeExtra, each read
    #  and written by rituals of its own. A member that is a value of a class
    #  is read in place: what reading it gives stands for the member itself,
    #  so a change made through it changes this object, as in C++. One that
    #  cannot be changed has no function writing it, and writing it is
    #  refused.
    globPatterns = Field()
    hasGlobDeleteAll = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @globPatterns.GET
    def _getGlobPatterns(self) -> QStringList:
      """
      Reads Qt's data member 'QStringList
      QMimeBinaryProvider::MimeTypeExtra::globPatterns' in place: what it
      gives stands for the member itself, and a change made through it
      changes this QMimeBinaryProvider::MimeTypeExtra. It keeps this object
      alive while it is held.
      """
      #  reads the data member QStringList
      #      QMimeBinaryProvider::MimeTypeExtra::globPatterns
      address = self.uglySide.call(
          'ritual_get_19QMimeBinaryProvider13MimeTypeExtra12globPatterns',
      )
      return QStringList._cuteInside(address, self)

    @hasGlobDeleteAll.GET
    def _getHasGlobDeleteAll(self) -> bool:
      """
      Reads Qt's data member 'bool
      QMimeBinaryProvider::MimeTypeExtra::hasGlobDeleteAll'.
      """
      #  reads the data member bool
      #      QMimeBinaryProvider::MimeTypeExtra::hasGlobDeleteAll
      return self.uglySide.call(
          'ritual_get_19QMimeBinaryProvider13MimeTypeExtra16hasGlobDeleteAl'
          'l',
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @globPatterns.SET
    def _setGlobPatterns(self, value: QStringList) -> None:
      """
      Writes Qt's data member 'QStringList
      QMimeBinaryProvider::MimeTypeExtra::globPatterns'. Anything but what
      the member holds is refused with 'TypeException'.
      """
      if isinstance(value, (list, tuple)):
        value = QStringList(value)
      if not isinstance(value, QStringList):
        raise TypeException('globPatterns', value, QStringList)
      #  writes the data member QStringList
      #      QMimeBinaryProvider::MimeTypeExtra::globPatterns
      self.uglySide.call(
          'ritual_set_19QMimeBinaryProvider13MimeTypeExtra12globPatterns',
          self._valueOf(value),
      )

    @hasGlobDeleteAll.SET
    def _setHasGlobDeleteAll(self, value: bool) -> None:
      """
      Writes Qt's data member 'bool
      QMimeBinaryProvider::MimeTypeExtra::hasGlobDeleteAll'. Anything but
      what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, bool):
        raise TypeException('hasGlobDeleteAll', value, bool)
      #  writes the data member bool
      #      QMimeBinaryProvider::MimeTypeExtra::hasGlobDeleteAll
      self.uglySide.call(
          'ritual_set_19QMimeBinaryProvider13MimeTypeExtra16hasGlobDeleteAl'
          'l',
          value,
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> MimeTypeExtra:
      """
      Gives a new QMimeBinaryProvider::MimeTypeExtra made by Qt's copy
      constructor: a C++ QMimeBinaryProvider::MimeTypeExtra of its own, which
      Python owns, holding what this one holds.
      """
      return QMimeBinaryProvider.MimeTypeExtra(self)

    def __deepcopy__(self, memo: dict) -> MimeTypeExtra:
      """As '__copy__': C++ copies a QMimeBinaryProvider::MimeTypeExtra whole."""
      return QMimeBinaryProvider.MimeTypeExtra(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QMimeBinaryProvider::MimeTypeExtra::MimeTypeExtra()', which is called
      at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qmimebinaryprovider-mimetypeextra.html
      """
      #  QMimeBinaryProvider::MimeTypeExtra::MimeTypeExtra()
      self._noteCreation(
          QMimeBinaryProvider.MimeTypeExtra, lambda: Rituals.callFrom(
              'QtCore', 'ritual_ZN19QMimeBinaryProvider13MimeTypeExtraC1Ev',
          ))

    @overload(THIS)
    def __init__(self, other: QMimeBinaryProvider.MimeTypeExtra) -> None:
      """
      Notes what was given, for Qt's
      'QMimeBinaryProvider::MimeTypeExtra::MimeTypeExtra(const
      QMimeBinaryProvider::MimeTypeExtra &other)', which is called at the
      first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qmimebinaryprovider-mimetypeextra.html

      Parameters
      ----------

      other : QMimeBinaryProvider.MimeTypeExtra
        Passed on as a value: Qt reads the C++
        QMimeBinaryProvider::MimeTypeExtra, which stays Python's own.
      """
      #  QMimeBinaryProvider::MimeTypeExtra::MimeTypeExtra(const
      #      QMimeBinaryProvider::MimeTypeExtra &other)
      self._noteCreation(
          QMimeBinaryProvider.MimeTypeExtra, lambda: Rituals.callFrom(
              'QtCore',
              'ritual_ZN19QMimeBinaryProvider13MimeTypeExtraC1ERKS0_',
              self._valueOf(other),
          ))

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  DOMAIN SPECIFIC  # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  OPTIONAL METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  REQUIRED METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  PARENT METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  PUBLIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QMimeBinaryProvider'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QMimeBinaryProvider, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  m_cacheFileNames = Field()
  m_mimetypeNames = Field()
  m_mimetypeListLoaded = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_cacheFileNames.GET
  def _getM_cacheFileNames(self) -> QStringList:
    """
    Reads Qt's data member 'QStringList
    QMimeBinaryProvider::m_cacheFileNames' in place: what it gives stands for
    the member itself, and a change made through it changes this
    QMimeBinaryProvider. It keeps this object alive while it is held.
    """
    #  reads the data member QStringList
    #      QMimeBinaryProvider::m_cacheFileNames
    address = self.uglySide.call(
        'ritual_get_19QMimeBinaryProvider16m_cacheFileNames',
    )
    return QStringList._cuteInside(address, self)

  @m_mimetypeNames.GET
  def _getM_mimetypeNames(self) -> QSet[str]:
    """
    Reads Qt's data member 'QSet<QString>
    QMimeBinaryProvider::m_mimetypeNames' in place: what it gives stands for
    the member itself, and a change made through it changes this
    QMimeBinaryProvider. It keeps this object alive while it is held.
    """
    #  reads the data member QSet<QString>
    #      QMimeBinaryProvider::m_mimetypeNames
    address = self.uglySide.call(
        'ritual_get_19QMimeBinaryProvider15m_mimetypeNames',
    )
    return QSet[str]._cuteInside(address, self)

  @m_mimetypeListLoaded.GET
  def _getM_mimetypeListLoaded(self) -> bool:
    """
    Reads Qt's data member 'bool QMimeBinaryProvider::m_mimetypeListLoaded'.
    """
    #  reads the data member bool QMimeBinaryProvider::m_mimetypeListLoaded
    return self.uglySide.call(
        'ritual_get_19QMimeBinaryProvider20m_mimetypeListLoaded',
    )

  def isInternalDatabase(self) -> bool:
    """
    Calls Qt's 'bool QMimeBinaryProvider::isInternalDatabase() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qmimebinaryprovider.html#isInternalDatabase
    """
    #  bool QMimeBinaryProvider::isInternalDatabase() const
    return self.uglySide.call(
        'ritual_ZNK19QMimeBinaryProvider18isInternalDatabaseEv',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_cacheFileNames.SET
  def _setM_cacheFileNames(self, value: QStringList) -> None:
    """
    Writes Qt's data member 'QStringList
    QMimeBinaryProvider::m_cacheFileNames'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QStringList(value)
    if not isinstance(value, QStringList):
      raise TypeException('m_cacheFileNames', value, QStringList)
    #  writes the data member QStringList
    #      QMimeBinaryProvider::m_cacheFileNames
    self.uglySide.call(
        'ritual_set_19QMimeBinaryProvider16m_cacheFileNames',
        self._valueOf(value),
    )

  @m_mimetypeNames.SET
  def _setM_mimetypeNames(self, value: QSet[str]) -> None:
    """
    Writes Qt's data member 'QSet<QString>
    QMimeBinaryProvider::m_mimetypeNames'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QSet[str](value)
    if not isinstance(value, QSet[str]):
      raise TypeException('m_mimetypeNames', value, QSet[str])
    #  writes the data member QSet<QString>
    #      QMimeBinaryProvider::m_mimetypeNames
    self.uglySide.call(
        'ritual_set_19QMimeBinaryProvider15m_mimetypeNames',
        self._valueOf(value),
    )

  @m_mimetypeListLoaded.SET
  def _setM_mimetypeListLoaded(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QMimeBinaryProvider::m_mimetypeListLoaded'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_mimetypeListLoaded', value, bool)
    #  writes the data member bool QMimeBinaryProvider::m_mimetypeListLoaded
    self.uglySide.call(
        'ritual_set_19QMimeBinaryProvider20m_mimetypeListLoaded', value,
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
    Qt's 'QMimeBinaryProvider::QMimeBinaryProvider(QMimeDatabasePrivate *db,
    const QString &directory)': Qt's library has no name for it, and its code
    in Qt's source does not compile apart from its file: invalid application
    of 'sizeof' to an incomplete type 'QMimeBinaryProvider::CacheFile'.
    """
    raise NotImplementedError(
        "'QMimeBinaryProvider.__init__' has no cute function yet. Qt's "
        "'QMimeBinaryProvider::QMimeBinaryProvider(QMimeDatabasePrivate "
        "*db, const QString &directory)': Qt's library has no name for it, "
        "and its code in Qt's source does not compile apart from its file: "
        "invalid application of 'sizeof' to an incomplete type "
        "'QMimeBinaryProvider::CacheFile'.")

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
    Calls Qt's 'bool QMimeBinaryProvider::isValid()'.

    Qt's own words: https://doc.qt.io/qt-6/qmimebinaryprovider.html#isValid
    """
    #  bool QMimeBinaryProvider::isValid()
    return self.uglySide.call('ritual_ZN19QMimeBinaryProvider7isValidEv')

  @overload(str)
  def knowsMimeType(self, name: str) -> bool:
    """
    Calls Qt's 'bool QMimeBinaryProvider::knowsMimeType(const QString
    &name)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qmimebinaryprovider.html#knowsMimeType

    Parameters
    ----------

    name : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  bool QMimeBinaryProvider::knowsMimeType(const QString &name)
    return self.uglySide.call(
        'ritual_ZN19QMimeBinaryProvider13knowsMimeTypeERK7QString', name,
    )

  @overload(QList[QMimeType])
  def addAllMimeTypes(self, result: QList[QMimeType]) -> QList[QMimeType]:
    """
    Calls Qt's 'void QMimeBinaryProvider::addAllMimeTypes(QList<QMimeType>
    &result)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qmimebinaryprovider.html#addAllMimeTypes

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
    #  void QMimeBinaryProvider::addAllMimeTypes(QList<QMimeType> &result)
    self.uglySide.call(
        'ritual_ZN19QMimeBinaryProvider15addAllMimeTypesER5QListI9QMimeType'
        'E',
        self._valueOf(result),
    )
    return result

  @overload(str)
  def hasGlobDeleteAll(self, name: str) -> bool:
    """
    Calls Qt's 'bool QMimeBinaryProvider::hasGlobDeleteAll(const QString
    &name)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qmimebinaryprovider.html#hasGlobDeleteAll

    Parameters
    ----------

    name : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  bool QMimeBinaryProvider::hasGlobDeleteAll(const QString &name)
    return self.uglySide.call(
        'ritual_ZN19QMimeBinaryProvider16hasGlobDeleteAllERK7QString', name,
    )

  @overload(str)
  def globPatterns(self, name: str) -> QStringList:
    """
    Calls Qt's 'QStringList QMimeBinaryProvider::globPatterns(const QString
    &name)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qmimebinaryprovider.html#globPatterns

    Parameters
    ----------

    name : str
      Passed on as it is: a QString is made of it for the call.

    Returns
    -------

    QStringList
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QStringList QMimeBinaryProvider::globPatterns(const QString &name)
    address = self.uglySide.call(
        'ritual_ZN19QMimeBinaryProvider12globPatternsERK7QString', name,
    )
    return QStringList._cuteOwning(address)

  def loadMimeTypeList(self) -> None:
    """
    Calls Qt's 'void QMimeBinaryProvider::loadMimeTypeList()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qmimebinaryprovider.html#loadMimeTypeList
    """
    #  void QMimeBinaryProvider::loadMimeTypeList()
    self.uglySide.call('ritual_ZN19QMimeBinaryProvider16loadMimeTypeListEv')

  @staticmethod
  def checkCacheChanged(*__, **_) -> Never:
    """
    Qt's 'bool QMimeBinaryProvider::checkCacheChanged()': Qt's library has no
    name for it, and its code in Qt's source does not compile apart from its
    file: member access into incomplete type
    'QMimeBinaryProvider::CacheFile'.
    """
    raise NotImplementedError(
        "'QMimeBinaryProvider.checkCacheChanged' has no cute function yet. "
        "Qt's 'bool QMimeBinaryProvider::checkCacheChanged()': Qt's library "
        "has no name for it, and its code in Qt's source does not compile "
        "apart from its file: member access into incomplete type "
        "'QMimeBinaryProvider::CacheFile'.")

  @staticmethod
  def iconForMime(*__, **_) -> Never:
    """
    Qt's 'QLatin1StringView QMimeBinaryProvider::iconForMime(CacheFile
    *cacheFile, const RecordList &icons, QStringView inputMime)': the
    compiler refuses its ritual as it would be written here: unknown type
    name 'CacheFile'.
    """
    raise NotImplementedError(
        "'QMimeBinaryProvider.iconForMime' has no cute function yet. Qt's "
        "'QLatin1StringView QMimeBinaryProvider::iconForMime(CacheFile "
        "*cacheFile, const RecordList &icons, QStringView inputMime)': the "
        "compiler refuses its ritual as it would be written here: unknown "
        "type name 'CacheFile'.")

  @staticmethod
  def loadMimeTypeExtra(*__, **_) -> Never:
    """
    Qt's 'MimeTypeExtraMap::const_iterator
    QMimeBinaryProvider::loadMimeTypeExtra(const QString &mimeName)': the
    compiler refuses its ritual as it would be written here: use of
    undeclared identifier 'MimeTypeExtraMap'.
    """
    raise NotImplementedError(
        "'QMimeBinaryProvider.loadMimeTypeExtra' has no cute function yet. "
        "Qt's 'MimeTypeExtraMap::const_iterator "
        "QMimeBinaryProvider::loadMimeTypeExtra(const QString &mimeName)': "
        "the compiler refuses its ritual as it would be written here: use "
        "of undeclared identifier 'MimeTypeExtraMap'.")

  @staticmethod
  def matchGlobList(*__, **_) -> Never:
    """
    Qt's 'quint32 QMimeBinaryProvider::matchGlobList(QMimeGlobMatchResult
    &result, CacheFile *cacheFile, const RecordList &globs, const QString
    &fileName)': the compiler refuses its ritual as it would be written here:
    unknown type name 'CacheFile'.
    """
    raise NotImplementedError(
        "'QMimeBinaryProvider.matchGlobList' has no cute function yet. Qt's "
        "'quint32 QMimeBinaryProvider::matchGlobList(QMimeGlobMatchResult "
        "&result, CacheFile *cacheFile, const RecordList &globs, const "
        "QString &fileName)': the compiler refuses its ritual as it would "
        "be written here: unknown type name 'CacheFile'.")

  @staticmethod
  def matchMagicRule(*__, **_) -> Never:
    """
    Qt's 'bool QMimeBinaryProvider::matchMagicRule(CacheFile *cacheFile,
    quint32 numMatchlets, quint64 firstOffset, const QByteArray &data)': the
    compiler refuses its ritual as it would be written here: unknown type
    name 'CacheFile'.
    """
    raise NotImplementedError(
        "'QMimeBinaryProvider.matchMagicRule' has no cute function yet. "
        "Qt's 'bool QMimeBinaryProvider::matchMagicRule(CacheFile "
        "*cacheFile, quint32 numMatchlets, quint64 firstOffset, const "
        "QByteArray &data)': the compiler refuses its ritual as it would be "
        "written here: unknown type name 'CacheFile'.")

  @staticmethod
  def matchSuffixTree(*__, **_) -> Never:
    """
    Qt's 'bool QMimeBinaryProvider::matchSuffixTree(QMimeGlobMatchResult
    &result, CacheFile *cacheFile, quint32 numEntries, quint64 firstOffset,
    const QString &fileName, qsizetype charPos, bool caseSensitiveCheck)':
    the compiler refuses its ritual as it would be written here: unknown type
    name 'CacheFile'.
    """
    raise NotImplementedError(
        "'QMimeBinaryProvider.matchSuffixTree' has no cute function yet. "
        "Qt's 'bool "
        "QMimeBinaryProvider::matchSuffixTree(QMimeGlobMatchResult &result, "
        "CacheFile *cacheFile, quint32 numEntries, quint64 firstOffset, "
        "const QString &fileName, qsizetype charPos, bool "
        "caseSensitiveCheck)': the compiler refuses its ritual as it would "
        "be written here: unknown type name 'CacheFile'.")
