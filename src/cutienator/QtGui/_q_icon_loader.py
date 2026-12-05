"""
QIconLoader binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtGui/6.12.0/QtGui/private/qiconloader_p.h, Qt 6.12.0. Changes made here
#  are lost.
#
#  Qt means QIconLoader to be private: it declares the class in a header it
#  calls private. cutienator does not care. Qt hands objects of the class out
#  all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.keenum import Kee
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, CuteNum, MetaCute
from ..occult import Rituals
from ..QtCore import QStringList

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional, Tuple

  from . import QIconEngine, QIconTheme, QThemeIconInfo


class QIconLoader(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QIconLoader: a plain Python object standing in front
  of one C++ QIconLoader.

  C++ hands a QIconLoader around as a copy, so every C++ QIconLoader behind a
  cute one is Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QIconLoader that has a ritual and that Python can
  call so far, 19 names in all: 'loadIcon', 'themeKey', 'themeName',
  'setThemeName', 'fallbackThemeName', 'setFallbackThemeName', 'theme',
  'setThemeSearchPath', 'themeSearchPaths', 'setFallbackSearchPaths',
  'fallbackSearchPaths', 'instance', 'updateSystemTheme', 'invalidateKey',
  'ensureInitialized', 'hasUserTheme', 'iconEngine', 'findIconHelper',
  'lookupFallbackIcon'. It can be made from Python, in 2 ways; see
  '__init__'. The data members of Qt's QIconLoader that Python can read are
  attributes, 9 in all: 'm_themeKey', 'm_supportsSvg', 'm_initialized',
  'm_userTheme', 'm_userFallbackTheme', 'm_systemTheme', 'm_iconDirs',
  'm_fallbackDirs', 'm_iconName'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QIconLoader::~QIconLoader()': the destructor: Python removes its
    C++ QIconLoader by it, and has no other use for it.

  What has no ritual
  ------------------

  1 of the 23 functions Qt declares: 1 cannot be called and cannot be called
  through the meta-object and cannot be copied.

  What to expect
  --------------

  - The C++ QIconLoader is created at the first use, not by
    'QIconLoader(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QIconLoader back gives a copy the ritual made for
    Python, in a new cute QIconLoader.
  - Each name of Qt's QIconLoader that has no cute function yet, 'dirInfo',
    holds a function that raises 'NotImplementedError', and its docstring
    says why.
  """

  #  The enums Qt writes inside QIconLoader, each a class in here as in C++,
  #  and the names Qt has for the combinations of its flags enums.

  class DashRule(CuteNum):
    """
    The enum 'QIconLoader::DashRule' of Qt, with the 2 names Qt gives in it.
    """

    FallBack = Kee[int](0)
    NoFallBack = Kee[int](1)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  def instance() -> Optional[QIconLoader]:
    """
    Calls Qt's 'QIconLoader *QIconLoader::instance()'.

    Qt's own words: https://doc.qt.io/qt-6/qiconloader.html#instance

    Returns
    -------

    Optional[QIconLoader]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QIconLoader *QIconLoader::instance()
    address = Rituals.callFrom('QtGui', 'ritual_ZN11QIconLoader8instanceEv')
    return QIconLoader._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QIconLoader'

  #  Qt's '~QIconLoader()'. Naming it makes this a value class: Python owns
  #  every C++ QIconLoader behind a cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN11QIconLoaderD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QIconLoader, each read and written by rituals
  #  of its own. A member that is a value of a class is read in place: what
  #  reading it gives stands for the member itself, so a change made through
  #  it changes this object, as in C++. One that cannot be changed has no
  #  function writing it, and writing it is refused.
  m_themeKey = Field()
  m_supportsSvg = Field()
  m_initialized = Field()
  m_userTheme = Field()
  m_userFallbackTheme = Field()
  m_systemTheme = Field()
  m_iconDirs = Field()
  m_fallbackDirs = Field()
  m_iconName = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_themeKey.GET
  def _getM_themeKey(self) -> int:
    """
    Reads Qt's data member 'uint QIconLoader::m_themeKey'.
    """
    #  reads the data member uint QIconLoader::m_themeKey
    return self.uglySide.call('ritual_get_11QIconLoader10m_themeKey')

  @m_supportsSvg.GET
  def _getM_supportsSvg(self) -> bool:
    """
    Reads Qt's data member 'bool QIconLoader::m_supportsSvg'.
    """
    #  reads the data member bool QIconLoader::m_supportsSvg
    return self.uglySide.call('ritual_get_11QIconLoader13m_supportsSvg')

  @m_initialized.GET
  def _getM_initialized(self) -> bool:
    """
    Reads Qt's data member 'bool QIconLoader::m_initialized'.
    """
    #  reads the data member bool QIconLoader::m_initialized
    return self.uglySide.call('ritual_get_11QIconLoader13m_initialized')

  @m_userTheme.GET
  def _getM_userTheme(self) -> str:
    """
    Reads Qt's data member 'QString QIconLoader::m_userTheme'.
    """
    #  reads the data member QString QIconLoader::m_userTheme
    return self.uglySide.call('ritual_get_11QIconLoader11m_userTheme')

  @m_userFallbackTheme.GET
  def _getM_userFallbackTheme(self) -> str:
    """
    Reads Qt's data member 'QString QIconLoader::m_userFallbackTheme'.
    """
    #  reads the data member QString QIconLoader::m_userFallbackTheme
    return self.uglySide.call(
        'ritual_get_11QIconLoader19m_userFallbackTheme',
    )

  @m_systemTheme.GET
  def _getM_systemTheme(self) -> str:
    """
    Reads Qt's data member 'QString QIconLoader::m_systemTheme'.
    """
    #  reads the data member QString QIconLoader::m_systemTheme
    return self.uglySide.call('ritual_get_11QIconLoader13m_systemTheme')

  @m_iconDirs.GET
  def _getM_iconDirs(self) -> QStringList:
    """
    Reads Qt's data member 'QStringList QIconLoader::m_iconDirs' in place:
    what it gives stands for the member itself, and a change made through it
    changes this QIconLoader. It keeps this object alive while it is held.
    """
    #  reads the data member QStringList QIconLoader::m_iconDirs
    address = self.uglySide.call('ritual_get_11QIconLoader10m_iconDirs')
    return QStringList._cuteInside(address, self)

  @m_fallbackDirs.GET
  def _getM_fallbackDirs(self) -> QStringList:
    """
    Reads Qt's data member 'QStringList QIconLoader::m_fallbackDirs' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QIconLoader. It keeps this object alive while it
    is held.
    """
    #  reads the data member QStringList QIconLoader::m_fallbackDirs
    address = self.uglySide.call('ritual_get_11QIconLoader14m_fallbackDirs')
    return QStringList._cuteInside(address, self)

  @m_iconName.GET
  def _getM_iconName(self) -> str:
    """
    Reads Qt's data member 'QString QIconLoader::m_iconName'.
    """
    #  reads the data member QString QIconLoader::m_iconName
    return self.uglySide.call('ritual_get_11QIconLoader10m_iconName')

  @overload(str)
  def loadIcon(self, iconName: str) -> QThemeIconInfo:
    """
    Calls Qt's 'QThemeIconInfo QIconLoader::loadIcon(const QString &iconName)
    const'.

    Qt's own words: https://doc.qt.io/qt-6/qiconloader.html#loadIcon

    Parameters
    ----------

    iconName : str
      Passed on as it is: a QString is made of it for the call.

    Returns
    -------

    QThemeIconInfo
      A new cute QThemeIconInfo around the copy Qt gave back. Python owns it.
    """
    #  QThemeIconInfo QIconLoader::loadIcon(const QString &iconName) const
    address = self.uglySide.call(
        'ritual_ZNK11QIconLoader8loadIconERK7QString', iconName,
    )
    from . import QThemeIconInfo
    return QThemeIconInfo._cuteOwning(address)

  def themeKey(self) -> int:
    """
    Calls Qt's 'uint QIconLoader::themeKey() const'.

    Qt's own words: https://doc.qt.io/qt-6/qiconloader.html#themeKey
    """
    #  uint QIconLoader::themeKey() const
    return self.uglySide.call('ritual_ZNK11QIconLoader8themeKeyEv')

  def themeName(self) -> str:
    """
    Calls Qt's 'QString QIconLoader::themeName() const'.

    Qt's own words: https://doc.qt.io/qt-6/qiconloader.html#themeName

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QIconLoader::themeName() const
    return self.uglySide.call('ritual_ZNK11QIconLoader9themeNameEv')

  def fallbackThemeName(self) -> str:
    """
    Calls Qt's 'QString QIconLoader::fallbackThemeName() const'.

    Qt's own words: https://doc.qt.io/qt-6/qiconloader.html#fallbackThemeName

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QIconLoader::fallbackThemeName() const
    return self.uglySide.call('ritual_ZNK11QIconLoader17fallbackThemeNameEv')

  def themeSearchPaths(self) -> QStringList:
    """
    Calls Qt's 'QStringList QIconLoader::themeSearchPaths() const'.

    Qt's own words: https://doc.qt.io/qt-6/qiconloader.html#themeSearchPaths

    Returns
    -------

    QStringList
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QStringList QIconLoader::themeSearchPaths() const
    address = self.uglySide.call(
        'ritual_ZNK11QIconLoader16themeSearchPathsEv',
    )
    return QStringList._cuteOwning(address)

  def fallbackSearchPaths(self) -> QStringList:
    """
    Calls Qt's 'QStringList QIconLoader::fallbackSearchPaths() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qiconloader.html#fallbackSearchPaths

    Returns
    -------

    QStringList
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QStringList QIconLoader::fallbackSearchPaths() const
    address = self.uglySide.call(
        'ritual_ZNK11QIconLoader19fallbackSearchPathsEv',
    )
    return QStringList._cuteOwning(address)

  def hasUserTheme(self) -> bool:
    """
    Calls Qt's 'bool QIconLoader::hasUserTheme() const'.

    Qt's own words: https://doc.qt.io/qt-6/qiconloader.html#hasUserTheme
    """
    #  bool QIconLoader::hasUserTheme() const
    return self.uglySide.call('ritual_ZNK11QIconLoader12hasUserThemeEv')

  @overload(str)
  def iconEngine(self, iconName: str) -> Optional[QIconEngine]:
    """
    Calls Qt's 'QIconEngine *QIconLoader::iconEngine(const QString &iconName)
    const'.

    Qt's own words: https://doc.qt.io/qt-6/qiconloader.html#iconEngine

    Parameters
    ----------

    iconName : str
      Passed on as it is: a QString is made of it for the call.

    Returns
    -------

    Optional[QIconEngine]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QIconEngine *QIconLoader::iconEngine(const QString &iconName) const
    address = self.uglySide.call(
        'ritual_ZNK11QIconLoader10iconEngineERK7QString', iconName,
    )
    from . import QIconEngine
    return QIconEngine._cuteAt(address)

  @overload(str, str, QStringList, DashRule)
  def findIconHelper(
      self,
      themeName: str,
      iconName: str,
      visited: QStringList,
      rule: DashRule,
  ) -> Tuple[QThemeIconInfo, QStringList]:
    """
    Calls Qt's 'QThemeIconInfo QIconLoader::findIconHelper(const QString
    &themeName, const QString &iconName, QStringList &visited, DashRule rule)
    const'.

    Qt's own words: https://doc.qt.io/qt-6/qiconloader.html#findIconHelper

    Parameters
    ----------

    themeName : str
      Passed on as it is: a QString is made of it for the call.

    iconName : str
      Passed on as it is: a QString is made of it for the call.

    visited : QStringList
      Passed on as the address of its C++ list, which Qt reads and may
      change: the list as Qt left it is given back after the result.

    rule : DashRule
      Passed on as its number.

    Returns
    -------

    Tuple[QThemeIconInfo, QStringList]
      A new cute QThemeIconInfo around the copy Qt gave back. Python owns it.
      Then what Qt left in 'visited'.
    """
    #  QThemeIconInfo QIconLoader::findIconHelper(const QString &themeName,
    #      const QString &iconName, QStringList &visited, DashRule rule)
    #      const
    address = self.uglySide.call(
        'ritual_ZNK11QIconLoader14findIconHelperERK7QStringS2_R5QListIS0_EN'
        'S_8DashRuleE',
        themeName, iconName, self._valueOf(visited), rule.value,
    )
    from . import QThemeIconInfo
    given = QThemeIconInfo._cuteOwning(address)
    return given, visited

  @overload(str)
  def lookupFallbackIcon(self, iconName: str) -> QThemeIconInfo:
    """
    Calls Qt's 'QThemeIconInfo QIconLoader::lookupFallbackIcon(const QString
    &iconName) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qiconloader.html#lookupFallbackIcon

    Parameters
    ----------

    iconName : str
      Passed on as it is: a QString is made of it for the call.

    Returns
    -------

    QThemeIconInfo
      A new cute QThemeIconInfo around the copy Qt gave back. Python owns it.
    """
    #  QThemeIconInfo QIconLoader::lookupFallbackIcon(const QString
    #      &iconName) const
    address = self.uglySide.call(
        'ritual_ZNK11QIconLoader18lookupFallbackIconERK7QString', iconName,
    )
    from . import QThemeIconInfo
    return QThemeIconInfo._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_themeKey.SET
  def _setM_themeKey(self, value: int) -> None:
    """
    Writes Qt's data member 'uint QIconLoader::m_themeKey'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_themeKey', value, int)
    #  writes the data member uint QIconLoader::m_themeKey
    self.uglySide.call('ritual_set_11QIconLoader10m_themeKey', value)

  @m_supportsSvg.SET
  def _setM_supportsSvg(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QIconLoader::m_supportsSvg'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_supportsSvg', value, bool)
    #  writes the data member bool QIconLoader::m_supportsSvg
    self.uglySide.call('ritual_set_11QIconLoader13m_supportsSvg', value)

  @m_initialized.SET
  def _setM_initialized(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QIconLoader::m_initialized'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_initialized', value, bool)
    #  writes the data member bool QIconLoader::m_initialized
    self.uglySide.call('ritual_set_11QIconLoader13m_initialized', value)

  @m_userTheme.SET
  def _setM_userTheme(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QIconLoader::m_userTheme'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('m_userTheme', value, str)
    #  writes the data member QString QIconLoader::m_userTheme
    self.uglySide.call('ritual_set_11QIconLoader11m_userTheme', value)

  @m_userFallbackTheme.SET
  def _setM_userFallbackTheme(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QIconLoader::m_userFallbackTheme'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('m_userFallbackTheme', value, str)
    #  writes the data member QString QIconLoader::m_userFallbackTheme
    self.uglySide.call(
        'ritual_set_11QIconLoader19m_userFallbackTheme', value,
    )

  @m_systemTheme.SET
  def _setM_systemTheme(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QIconLoader::m_systemTheme'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('m_systemTheme', value, str)
    #  writes the data member QString QIconLoader::m_systemTheme
    self.uglySide.call('ritual_set_11QIconLoader13m_systemTheme', value)

  @m_iconDirs.SET
  def _setM_iconDirs(self, value: QStringList) -> None:
    """
    Writes Qt's data member 'QStringList QIconLoader::m_iconDirs'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QStringList(value)
    if not isinstance(value, QStringList):
      raise TypeException('m_iconDirs', value, QStringList)
    #  writes the data member QStringList QIconLoader::m_iconDirs
    self.uglySide.call(
        'ritual_set_11QIconLoader10m_iconDirs', self._valueOf(value),
    )

  @m_fallbackDirs.SET
  def _setM_fallbackDirs(self, value: QStringList) -> None:
    """
    Writes Qt's data member 'QStringList QIconLoader::m_fallbackDirs'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QStringList(value)
    if not isinstance(value, QStringList):
      raise TypeException('m_fallbackDirs', value, QStringList)
    #  writes the data member QStringList QIconLoader::m_fallbackDirs
    self.uglySide.call(
        'ritual_set_11QIconLoader14m_fallbackDirs', self._valueOf(value),
    )

  @m_iconName.SET
  def _setM_iconName(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QIconLoader::m_iconName'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('m_iconName', value, str)
    #  writes the data member QString QIconLoader::m_iconName
    self.uglySide.call('ritual_set_11QIconLoader10m_iconName', value)

  @overload(str)
  def setThemeName(self, themeName: str) -> None:
    """
    Calls Qt's 'void QIconLoader::setThemeName(const QString &themeName)'.

    Qt's own words: https://doc.qt.io/qt-6/qiconloader.html#setThemeName

    Parameters
    ----------

    themeName : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void QIconLoader::setThemeName(const QString &themeName)
    self.uglySide.call(
        'ritual_ZN11QIconLoader12setThemeNameERK7QString', themeName,
    )

  @overload(str)
  def setFallbackThemeName(self, themeName: str) -> None:
    """
    Calls Qt's 'void QIconLoader::setFallbackThemeName(const QString
    &themeName)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qiconloader.html#setFallbackThemeName

    Parameters
    ----------

    themeName : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void QIconLoader::setFallbackThemeName(const QString &themeName)
    self.uglySide.call(
        'ritual_ZN11QIconLoader20setFallbackThemeNameERK7QString', themeName,
    )

  @overload(QStringList)
  def setThemeSearchPath(self, searchPaths: QStringList) -> None:
    """
    Calls Qt's 'void QIconLoader::setThemeSearchPath(const QStringList
    &searchPaths)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qiconloader.html#setThemeSearchPath

    Parameters
    ----------

    searchPaths : QStringList
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.
    """
    #  void QIconLoader::setThemeSearchPath(const QStringList &searchPaths)
    self.uglySide.call(
        'ritual_ZN11QIconLoader18setThemeSearchPathERK5QListI7QStringE',
        self._valueOf(searchPaths),
    )

  @overload(QStringList)
  def setFallbackSearchPaths(self, searchPaths: QStringList) -> None:
    """
    Calls Qt's 'void QIconLoader::setFallbackSearchPaths(const QStringList
    &searchPaths)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qiconloader.html#setFallbackSearchPaths

    Parameters
    ----------

    searchPaths : QStringList
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.
    """
    #  void QIconLoader::setFallbackSearchPaths(const QStringList
    #      &searchPaths)
    self.uglySide.call(
        'ritual_ZN11QIconLoader22setFallbackSearchPathsERK5QListI7QStringE',
        self._valueOf(searchPaths),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QIconLoader:
    """
    Gives a new QIconLoader made by Qt's copy constructor: a C++ QIconLoader
    of its own, which Python owns, holding what this one holds.
    """
    return QIconLoader(self)

  def __deepcopy__(self, memo: dict) -> QIconLoader:
    """As '__copy__': C++ copies a QIconLoader whole."""
    return QIconLoader(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'QIconLoader::QIconLoader()', which is
    called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qiconloader.html#QIconLoader
    """
    #  QIconLoader::QIconLoader()
    self._noteCreation(QIconLoader, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN11QIconLoaderC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QIconLoader) -> None:
    """
    Notes what was given, for Qt's 'QIconLoader::QIconLoader(const
    QIconLoader &other)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qiconloader.html#QIconLoader

    Parameters
    ----------

    other : QIconLoader
      Passed on as a value: Qt reads the C++ QIconLoader, which stays
      Python's own.
    """
    #  QIconLoader::QIconLoader(const QIconLoader &other)
    self._noteCreation(QIconLoader, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN11QIconLoaderC1ERKS_', self._valueOf(other),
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

  def theme(self) -> QIconTheme:
    """
    Calls Qt's 'QIconTheme QIconLoader::theme()'.

    Qt's own words: https://doc.qt.io/qt-6/qiconloader.html#theme

    Returns
    -------

    QIconTheme
      A new cute QIconTheme around the copy Qt gave back. Python owns it.
    """
    #  QIconTheme QIconLoader::theme()
    address = self.uglySide.call('ritual_ZN11QIconLoader5themeEv')
    from . import QIconTheme
    return QIconTheme._cuteOwning(address)

  def updateSystemTheme(self) -> None:
    """
    Calls Qt's 'void QIconLoader::updateSystemTheme()'.

    Qt's own words: https://doc.qt.io/qt-6/qiconloader.html#updateSystemTheme
    """
    #  void QIconLoader::updateSystemTheme()
    self.uglySide.call('ritual_ZN11QIconLoader17updateSystemThemeEv')

  def invalidateKey(self) -> None:
    """
    Calls Qt's 'void QIconLoader::invalidateKey()'.

    Qt's own words: https://doc.qt.io/qt-6/qiconloader.html#invalidateKey
    """
    #  void QIconLoader::invalidateKey()
    self.uglySide.call('ritual_ZN11QIconLoader13invalidateKeyEv')

  def ensureInitialized(self) -> None:
    """
    Calls Qt's 'void QIconLoader::ensureInitialized()'.

    Qt's own words: https://doc.qt.io/qt-6/qiconloader.html#ensureInitialized
    """
    #  void QIconLoader::ensureInitialized()
    self.uglySide.call('ritual_ZN11QIconLoader17ensureInitializedEv')

  @staticmethod
  def dirInfo(*__, **_) -> Never:
    """
    Qt's 'QIconDirInfo QIconLoader::dirInfo(int dirindex)': cannot be called
    and cannot be called through the meta-object and cannot be copied: no
    header file has its code, Qt's source does not mark it or its class for
    use from outside Qt or writes it 'inline' or nowhere, and it is no
    signal, slot or invokable function giving back nothing, of a class built
    on QObject, and Qt's source has no code for it that could be told from
    the rest.
    """
    raise NotImplementedError(
        "'QIconLoader.dirInfo' has no cute function yet. Qt's 'QIconDirInfo "
        "QIconLoader::dirInfo(int dirindex)': cannot be called and cannot "
        "be called through the meta-object and cannot be copied: no header "
        "file has its code, Qt's source does not mark it or its class for "
        "use from outside Qt or writes it 'inline' or nowhere, and it is no "
        "signal, slot or invokable function giving back nothing, of a class "
        "built on QObject, and Qt's source has no code for it that could be "
        "told from the rest.")
