"""
QQuickStylePrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuickControls2/6.12.0/QtQuickControls2/private/qquickstyle_p.h, Qt
#  6.12.0. Changes made here are lost.
#
#  Qt means QQuickStylePrivate to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals
from ..QtCore import QStringList

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from ..QtCore import QSettings
  from ..QtGui import QFont, QPalette
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QSettings = WAIT['QSettings']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QQuickStylePrivate(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QQuickStylePrivate: a plain Python object standing in
  front of one C++ QQuickStylePrivate.

  C++ hands a QQuickStylePrivate around as a copy, so every C++
  QQuickStylePrivate behind a cute one is Python's own: it is removed, by the
  ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QQuickStylePrivate that has a ritual and that Python
  can call so far, 14 names in all: 'style', 'effectiveStyleName',
  'fallbackStyle', 'isCustomStyle', 'isResolved', 'isUsingDefaultStyle',
  'init', 'reset', 'configFilePath', 'settings', 'readFont', 'readPalette',
  'isDarkSystemTheme', 'builtInStyles'. It can be made from Python, in 2
  ways; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QQuickStylePrivate::~QQuickStylePrivate()': the destructor: Python
    removes its C++ QQuickStylePrivate by it, and has no other use for it.

  What has no ritual
  ------------------

  1 of the 18 functions Qt declares: 1 cannot be called and cannot be called
  through the meta-object and cannot be copied.

  What to expect
  --------------

  - The C++ QQuickStylePrivate is created at the first use, not by
    'QQuickStylePrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QQuickStylePrivate back gives a copy the ritual made
    for Python, in a new cute QQuickStylePrivate.
  - Each name of Qt's QQuickStylePrivate that has no cute function yet,
    'exists', holds a function that raises 'NotImplementedError', and its
    docstring says why.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  def style() -> str:
    """
    Calls Qt's 'QString QQuickStylePrivate::style()'.

    Qt's own words: https://doc.qt.io/qt-6/qquickstyleprivate.html#style

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QQuickStylePrivate::style()
    return Rituals.callFrom(
        'QtQuickControls2', 'ritual_ZN18QQuickStylePrivate5styleEv',
    )

  @staticmethod
  @overload(str)
  def effectiveStyleName(styleName: str) -> str:
    """
    Calls Qt's 'QString QQuickStylePrivate::effectiveStyleName(const QString
    &styleName)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickstyleprivate.html#effectiveStyleName

    Parameters
    ----------

    styleName : str
      Passed on as it is: a QString is made of it for the call.

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QQuickStylePrivate::effectiveStyleName(const QString
    #      &styleName)
    return Rituals.callFrom(
        'QtQuickControls2',
        'ritual_ZN18QQuickStylePrivate18effectiveStyleNameERK7QString',
        styleName,
    )

  @staticmethod
  def fallbackStyle() -> str:
    """
    Calls Qt's 'QString QQuickStylePrivate::fallbackStyle()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickstyleprivate.html#fallbackStyle

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QQuickStylePrivate::fallbackStyle()
    return Rituals.callFrom(
        'QtQuickControls2', 'ritual_ZN18QQuickStylePrivate13fallbackStyleEv',
    )

  @staticmethod
  def isCustomStyle() -> bool:
    """
    Calls Qt's 'bool QQuickStylePrivate::isCustomStyle()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickstyleprivate.html#isCustomStyle
    """
    #  bool QQuickStylePrivate::isCustomStyle()
    return Rituals.callFrom(
        'QtQuickControls2', 'ritual_ZN18QQuickStylePrivate13isCustomStyleEv',
    )

  @staticmethod
  def isResolved() -> bool:
    """
    Calls Qt's 'bool QQuickStylePrivate::isResolved()'.

    Qt's own words: https://doc.qt.io/qt-6/qquickstyleprivate.html#isResolved
    """
    #  bool QQuickStylePrivate::isResolved()
    return Rituals.callFrom(
        'QtQuickControls2', 'ritual_ZN18QQuickStylePrivate10isResolvedEv',
    )

  @staticmethod
  def isUsingDefaultStyle() -> bool:
    """
    Calls Qt's 'bool QQuickStylePrivate::isUsingDefaultStyle()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickstyleprivate.html#isUsingDefaultStyle
    """
    #  bool QQuickStylePrivate::isUsingDefaultStyle()
    return Rituals.callFrom(
        'QtQuickControls2',
        'ritual_ZN18QQuickStylePrivate19isUsingDefaultStyleEv',
    )

  @staticmethod
  def init() -> None:
    """
    Calls Qt's 'void QQuickStylePrivate::init()'.

    Qt's own words: https://doc.qt.io/qt-6/qquickstyleprivate.html#init
    """
    #  void QQuickStylePrivate::init()
    Rituals.callFrom(
        'QtQuickControls2', 'ritual_ZN18QQuickStylePrivate4initEv',
    )

  @staticmethod
  def reset() -> None:
    """
    Calls Qt's 'void QQuickStylePrivate::reset()'.

    Qt's own words: https://doc.qt.io/qt-6/qquickstyleprivate.html#reset
    """
    #  void QQuickStylePrivate::reset()
    Rituals.callFrom(
        'QtQuickControls2', 'ritual_ZN18QQuickStylePrivate5resetEv',
    )

  @staticmethod
  def configFilePath() -> str:
    """
    Calls Qt's 'QString QQuickStylePrivate::configFilePath()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickstyleprivate.html#configFilePath

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QQuickStylePrivate::configFilePath()
    return Rituals.callFrom(
        'QtQuickControls2',
        'ritual_ZN18QQuickStylePrivate14configFilePathEv',
    )

  @staticmethod
  @overload()
  @overload(str)
  def settings(group: str = '') -> Optional[QSettings]:
    """
    Calls Qt's 'QSharedPointer<QSettings> QQuickStylePrivate::settings(const
    QString &group)'.

    Qt's own words: https://doc.qt.io/qt-6/qquickstyleprivate.html#settings

    Parameters
    ----------

    group : str
      Passed on as it is: a QString is made of it for the call. May be left
      out, as in Qt: it is then ''.

    Returns
    -------

    Optional[QSettings]
      The cute object the QSharedPointer<QSettings> Qt gave back points at,
      which holds a copy of it, so the object lives as long as Python holds
      it; None when it points at none.
    """
    #  QSharedPointer<QSettings> QQuickStylePrivate::settings(const QString
    #      &group)
    address = Rituals.callFrom(
        'QtQuickControls2',
        'ritual_ZN18QQuickStylePrivate8settingsERK7QString',
        group,
    )
    from ..QtCore import QSettings
    return QSettings._cuteShared(
        address,
        'QtQuickControls2',
        'QQuickStylePrivate__qsp_QSettings')

  @staticmethod
  @overload(QSettings)
  @overload(NoneType)
  def readFont(settings: Optional[QSettings]) -> Optional[QFont]:
    """
    Calls Qt's 'const QFont *QQuickStylePrivate::readFont(const
    QSharedPointer<QSettings> &settings)'.

    Qt's own words: https://doc.qt.io/qt-6/qquickstyleprivate.html#readFont

    Parameters
    ----------

    settings : Optional[QSettings]
      Passed on as a QSharedPointer<QSettings> Qt shares the object by: the
      one the object holds, or, for an object Python owned alone, a first
      one, which takes the object over. None is passed on as no object.

    Returns
    -------

    Optional[QFont]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QFont *QQuickStylePrivate::readFont(const
    #      QSharedPointer<QSettings> &settings)
    address = Rituals.callFrom(
        'QtQuickControls2',
        'ritual_ZN18QQuickStylePrivate8readFontERK14QSharedPointerI9QSettin'
        'gsE',
        CuteMixin._sharedOf(settings, 'QtQuickControls2',
        'QQuickStylePrivate__qsp_QSettings'),
    )
    from ..QtGui import QFont
    return QFont._cuteAt(address)

  @staticmethod
  @overload(QSettings)
  @overload(NoneType)
  def readPalette(settings: Optional[QSettings]) -> Optional[QPalette]:
    """
    Calls Qt's 'const QPalette *QQuickStylePrivate::readPalette(const
    QSharedPointer<QSettings> &settings)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickstyleprivate.html#readPalette

    Parameters
    ----------

    settings : Optional[QSettings]
      Passed on as a QSharedPointer<QSettings> Qt shares the object by: the
      one the object holds, or, for an object Python owned alone, a first
      one, which takes the object over. None is passed on as no object.

    Returns
    -------

    Optional[QPalette]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QPalette *QQuickStylePrivate::readPalette(const
    #      QSharedPointer<QSettings> &settings)
    address = Rituals.callFrom(
        'QtQuickControls2',
        'ritual_ZN18QQuickStylePrivate11readPaletteERK14QSharedPointerI9QSe'
        'ttingsE',
        CuteMixin._sharedOf(settings, 'QtQuickControls2',
        'QQuickStylePrivate__qsp_QSettings'),
    )
    from ..QtGui import QPalette
    return QPalette._cuteAt(address)

  @staticmethod
  def isDarkSystemTheme() -> bool:
    """
    Calls Qt's 'bool QQuickStylePrivate::isDarkSystemTheme()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickstyleprivate.html#isDarkSystemTheme
    """
    #  bool QQuickStylePrivate::isDarkSystemTheme()
    return Rituals.callFrom(
        'QtQuickControls2',
        'ritual_ZN18QQuickStylePrivate17isDarkSystemThemeEv',
    )

  @staticmethod
  def builtInStyles() -> QStringList:
    """
    Calls Qt's 'QStringList QQuickStylePrivate::builtInStyles()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickstyleprivate.html#builtInStyles

    Returns
    -------

    QStringList
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QStringList QQuickStylePrivate::builtInStyles()
    address = Rituals.callFrom(
        'QtQuickControls2', 'ritual_ZN18QQuickStylePrivate13builtInStylesEv',
    )
    return QStringList._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQuickStylePrivate'

  #  Qt's '~QQuickStylePrivate()'. Naming it makes this a value class: Python
  #  owns every C++ QQuickStylePrivate behind a cute one, and removes it by
  #  this ritual.
  __delete_ritual__ = 'ritual_ZN18QQuickStylePrivateD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QQuickStylePrivate:
    """
    Gives a new QQuickStylePrivate made by Qt's copy constructor: a C++
    QQuickStylePrivate of its own, which Python owns, holding what this one
    holds.
    """
    return QQuickStylePrivate(self)

  def __deepcopy__(self, memo: dict) -> QQuickStylePrivate:
    """As '__copy__': C++ copies a QQuickStylePrivate whole."""
    return QQuickStylePrivate(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QQuickStylePrivate::QQuickStylePrivate()', which is called at the first
    use.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickstyleprivate.html#QQuickStylePrivate
    """
    #  QQuickStylePrivate::QQuickStylePrivate()
    self._noteCreation(QQuickStylePrivate, lambda: Rituals.callFrom(
        'QtQuickControls2', 'ritual_ZN18QQuickStylePrivateC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QQuickStylePrivate) -> None:
    """
    Notes what was given, for Qt's
    'QQuickStylePrivate::QQuickStylePrivate(const QQuickStylePrivate
    &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickstyleprivate.html#QQuickStylePrivate

    Parameters
    ----------

    other : QQuickStylePrivate
      Passed on as a value: Qt reads the C++ QQuickStylePrivate, which stays
      Python's own.
    """
    #  QQuickStylePrivate::QQuickStylePrivate(const QQuickStylePrivate
    #      &other)
    self._noteCreation(QQuickStylePrivate, lambda: Rituals.callFrom(
        'QtQuickControls2', 'ritual_ZN18QQuickStylePrivateC1ERKS_',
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

  @staticmethod
  def exists(*__, **_) -> Never:
    """
    Qt's 'bool QQuickStylePrivate::exists()': cannot be called and cannot be
    called through the meta-object and cannot be copied: no header file has
    its code, Qt's source does not mark it or its class for use from outside
    Qt or writes it 'inline' or nowhere, and it is no signal, slot or
    invokable function giving back nothing, of a class built on QObject, and
    Qt's source has no code for it that could be told from the rest.
    """
    raise NotImplementedError(
        "'QQuickStylePrivate.exists' has no cute function yet. Qt's 'bool "
        "QQuickStylePrivate::exists()': cannot be called and cannot be "
        "called through the meta-object and cannot be copied: no header "
        "file has its code, Qt's source does not mark it or its class for "
        "use from outside Qt or writes it 'inline' or nowhere, and it is no "
        "signal, slot or invokable function giving back nothing, of a class "
        "built on QObject, and Qt's source has no code for it that could be "
        "told from the rest.")
