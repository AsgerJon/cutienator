"""
QQuickFluentWinUI3Theme binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuickControls2FluentWinUI3/6.12.0/QtQuickControls2FluentWinUI3/private/qquickfluentwinui3theme_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means QQuickFluentWinUI3Theme to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtGui import QPalette
  from ..QtQuickTemplates2 import QQuickTheme
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QQuickTheme = WAIT['QQuickTheme']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QQuickFluentWinUI3Theme(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QQuickFluentWinUI3Theme: a plain Python object
  standing in front of one C++ QQuickFluentWinUI3Theme.

  C++ hands a QQuickFluentWinUI3Theme around as a copy, so every C++
  QQuickFluentWinUI3Theme behind a cute one is Python's own: it is removed,
  by the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QQuickFluentWinUI3Theme that has a ritual and that
  Python can call so far, 2 names in all: 'initialize',
  'initializeDefaultPalette'. It can be made from Python, in 2 ways; see
  '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QQuickFluentWinUI3Theme::~QQuickFluentWinUI3Theme()': the
    destructor: Python removes its C++ QQuickFluentWinUI3Theme by it, and has
    no other use for it.

  What to expect
  --------------

  - The C++ QQuickFluentWinUI3Theme is created at the first use, not by
    'QQuickFluentWinUI3Theme(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QQuickFluentWinUI3Theme back gives a copy the ritual
    made for Python, in a new cute QQuickFluentWinUI3Theme.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(QQuickTheme)
  @overload(NoneType)
  def initialize(theme: Optional[QQuickTheme]) -> None:
    """
    Calls Qt's 'void QQuickFluentWinUI3Theme::initialize(QQuickTheme
    *theme)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickfluentwinui3theme.html#initialize

    Parameters
    ----------

    theme : Optional[QQuickTheme]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuickFluentWinUI3Theme::initialize(QQuickTheme *theme)
    Rituals.callFrom(
        'QtQuickControls2FluentWinUI3',
        'ritual_ZN23QQuickFluentWinUI3Theme10initializeEP11QQuickTheme',
        CuteMixin._addressOf(theme),
    )

  @staticmethod
  def initializeDefaultPalette() -> QPalette:
    """
    Calls Qt's 'QPalette
    QQuickFluentWinUI3Theme::initializeDefaultPalette()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickfluentwinui3theme.html

    Returns
    -------

    QPalette
      A new cute QPalette around the copy Qt gave back. Python owns it.
    """
    #  QPalette QQuickFluentWinUI3Theme::initializeDefaultPalette()
    address = Rituals.callFrom(
        'QtQuickControls2FluentWinUI3',
        'ritual_ZN23QQuickFluentWinUI3Theme24initializeDefaultPaletteEv',
    )
    from ..QtGui import QPalette
    return QPalette._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQuickFluentWinUI3Theme'

  #  Qt's '~QQuickFluentWinUI3Theme()'. Naming it makes this a value class:
  #  Python owns every C++ QQuickFluentWinUI3Theme behind a cute one, and
  #  removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN23QQuickFluentWinUI3ThemeD1Ev'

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

  def __copy__(self) -> QQuickFluentWinUI3Theme:
    """
    Gives a new QQuickFluentWinUI3Theme made by Qt's copy constructor: a C++
    QQuickFluentWinUI3Theme of its own, which Python owns, holding what this
    one holds.
    """
    return QQuickFluentWinUI3Theme(self)

  def __deepcopy__(self, memo: dict) -> QQuickFluentWinUI3Theme:
    """As '__copy__': C++ copies a QQuickFluentWinUI3Theme whole."""
    return QQuickFluentWinUI3Theme(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QQuickFluentWinUI3Theme::QQuickFluentWinUI3Theme()', which is called at
    the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickfluentwinui3theme.html
    """
    #  QQuickFluentWinUI3Theme::QQuickFluentWinUI3Theme()
    self._noteCreation(QQuickFluentWinUI3Theme, lambda: Rituals.callFrom(
        'QtQuickControls2FluentWinUI3',
        'ritual_ZN23QQuickFluentWinUI3ThemeC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QQuickFluentWinUI3Theme) -> None:
    """
    Notes what was given, for Qt's
    'QQuickFluentWinUI3Theme::QQuickFluentWinUI3Theme(const
    QQuickFluentWinUI3Theme &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickfluentwinui3theme.html

    Parameters
    ----------

    other : QQuickFluentWinUI3Theme
      Passed on as a value: Qt reads the C++ QQuickFluentWinUI3Theme, which
      stays Python's own.
    """
    #  QQuickFluentWinUI3Theme::QQuickFluentWinUI3Theme(const
    #      QQuickFluentWinUI3Theme &other)
    self._noteCreation(QQuickFluentWinUI3Theme, lambda: Rituals.callFrom(
        'QtQuickControls2FluentWinUI3',
        'ritual_ZN23QQuickFluentWinUI3ThemeC1ERKS_',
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
