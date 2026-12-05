"""
QQuickMaterialTheme binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuickControls2Material/6.12.0/QtQuickControls2Material/private/qquickmaterialtheme_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means QQuickMaterialTheme to be private: it declares the class in a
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

  from . import QQuickMaterialStyle
  from ..QtQuickTemplates2 import QQuickTheme
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QQuickMaterialStyle = WAIT['QQuickMaterialStyle']
  QQuickTheme = WAIT['QQuickTheme']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QQuickMaterialTheme(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QQuickMaterialTheme: a plain Python object standing
  in front of one C++ QQuickMaterialTheme.

  C++ hands a QQuickMaterialTheme around as a copy, so every C++
  QQuickMaterialTheme behind a cute one is Python's own: it is removed, by
  the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QQuickMaterialTheme that has a ritual and that
  Python can call so far, 4 names in all: 'initialize',
  'registerSystemStyle', 'unregisterSystemStyle', 'updateTheme'. It can be
  made from Python, in 2 ways; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QQuickMaterialTheme::~QQuickMaterialTheme()': the destructor:
    Python removes its C++ QQuickMaterialTheme by it, and has no other use
    for it.

  What to expect
  --------------

  - The C++ QQuickMaterialTheme is created at the first use, not by
    'QQuickMaterialTheme(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QQuickMaterialTheme back gives a copy the ritual made
    for Python, in a new cute QQuickMaterialTheme.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(QQuickTheme)
  @overload(NoneType)
  def initialize(theme: Optional[QQuickTheme]) -> None:
    """
    Calls Qt's 'void QQuickMaterialTheme::initialize(QQuickTheme *theme)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickmaterialtheme.html#initialize

    Parameters
    ----------

    theme : Optional[QQuickTheme]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuickMaterialTheme::initialize(QQuickTheme *theme)
    Rituals.callFrom(
        'QtQuickControls2Material',
        'ritual_ZN19QQuickMaterialTheme10initializeEP11QQuickTheme',
        CuteMixin._addressOf(theme),
    )

  @staticmethod
  @overload(QQuickMaterialStyle)
  @overload(NoneType)
  def registerSystemStyle(style: Optional[QQuickMaterialStyle]) -> None:
    """
    Calls Qt's 'void
    QQuickMaterialTheme::registerSystemStyle(QQuickMaterialStyle *style)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickmaterialtheme.html#registerSystemStyle

    Parameters
    ----------

    style : Optional[QQuickMaterialStyle]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuickMaterialTheme::registerSystemStyle(QQuickMaterialStyle
    #      *style)
    Rituals.callFrom(
        'QtQuickControls2Material',
        'ritual_ZN19QQuickMaterialTheme19registerSystemStyleEP19QQuickMater'
        'ialStyle',
        CuteMixin._addressOf(style),
    )

  @staticmethod
  @overload(QQuickMaterialStyle)
  @overload(NoneType)
  def unregisterSystemStyle(style: Optional[QQuickMaterialStyle]) -> None:
    """
    Calls Qt's 'void
    QQuickMaterialTheme::unregisterSystemStyle(QQuickMaterialStyle *style)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickmaterialtheme.html#unregisterSystemStyle

    Parameters
    ----------

    style : Optional[QQuickMaterialStyle]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuickMaterialTheme::unregisterSystemStyle(QQuickMaterialStyle
    #      *style)
    Rituals.callFrom(
        'QtQuickControls2Material',
        'ritual_ZN19QQuickMaterialTheme21unregisterSystemStyleEP19QQuickMat'
        'erialStyle',
        CuteMixin._addressOf(style),
    )

  @staticmethod
  def updateTheme() -> None:
    """
    Calls Qt's 'void QQuickMaterialTheme::updateTheme()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickmaterialtheme.html#updateTheme
    """
    #  void QQuickMaterialTheme::updateTheme()
    Rituals.callFrom(
        'QtQuickControls2Material',
        'ritual_ZN19QQuickMaterialTheme11updateThemeEv',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQuickMaterialTheme'

  #  Qt's '~QQuickMaterialTheme()'. Naming it makes this a value class:
  #  Python owns every C++ QQuickMaterialTheme behind a cute one, and removes
  #  it by this ritual.
  __delete_ritual__ = 'ritual_ZN19QQuickMaterialThemeD1Ev'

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

  def __copy__(self) -> QQuickMaterialTheme:
    """
    Gives a new QQuickMaterialTheme made by Qt's copy constructor: a C++
    QQuickMaterialTheme of its own, which Python owns, holding what this one
    holds.
    """
    return QQuickMaterialTheme(self)

  def __deepcopy__(self, memo: dict) -> QQuickMaterialTheme:
    """As '__copy__': C++ copies a QQuickMaterialTheme whole."""
    return QQuickMaterialTheme(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QQuickMaterialTheme::QQuickMaterialTheme()', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickmaterialtheme.html#QQuickMaterialTheme
    """
    #  QQuickMaterialTheme::QQuickMaterialTheme()
    self._noteCreation(QQuickMaterialTheme, lambda: Rituals.callFrom(
        'QtQuickControls2Material', 'ritual_ZN19QQuickMaterialThemeC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QQuickMaterialTheme) -> None:
    """
    Notes what was given, for Qt's
    'QQuickMaterialTheme::QQuickMaterialTheme(const QQuickMaterialTheme
    &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickmaterialtheme.html#QQuickMaterialTheme

    Parameters
    ----------

    other : QQuickMaterialTheme
      Passed on as a value: Qt reads the C++ QQuickMaterialTheme, which stays
      Python's own.
    """
    #  QQuickMaterialTheme::QQuickMaterialTheme(const QQuickMaterialTheme
    #      &other)
    self._noteCreation(QQuickMaterialTheme, lambda: Rituals.callFrom(
        'QtQuickControls2Material', 'ritual_ZN19QQuickMaterialThemeC1ERKS_',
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
