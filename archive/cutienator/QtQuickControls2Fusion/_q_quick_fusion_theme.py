"""
QQuickFusionTheme binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuickControls2Fusion/6.12.0/QtQuickControls2Fusion/private/qquickfusiontheme_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means QQuickFusionTheme to be private: it declares the class in a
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

  from ..QtQuickTemplates2 import QQuickTheme
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QQuickTheme = WAIT['QQuickTheme']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QQuickFusionTheme(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QQuickFusionTheme: a plain Python object standing in
  front of one C++ QQuickFusionTheme.

  C++ hands a QQuickFusionTheme around as a copy, so every C++
  QQuickFusionTheme behind a cute one is Python's own: it is removed, by the
  ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QQuickFusionTheme that has a ritual and that Python
  can call so far, 1 name in all: 'initialize'. It can be made from Python,
  in 2 ways; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QQuickFusionTheme::~QQuickFusionTheme()': the destructor: Python
    removes its C++ QQuickFusionTheme by it, and has no other use for it.

  What to expect
  --------------

  - The C++ QQuickFusionTheme is created at the first use, not by
    'QQuickFusionTheme(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QQuickFusionTheme back gives a copy the ritual made
    for Python, in a new cute QQuickFusionTheme.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(QQuickTheme)
  @overload(NoneType)
  def initialize(theme: Optional[QQuickTheme]) -> None:
    """
    Calls Qt's 'void QQuickFusionTheme::initialize(QQuickTheme *theme)'.

    Qt's own words: https://doc.qt.io/qt-6/qquickfusiontheme.html#initialize

    Parameters
    ----------

    theme : Optional[QQuickTheme]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuickFusionTheme::initialize(QQuickTheme *theme)
    Rituals.callFrom(
        'QtQuickControls2Fusion',
        'ritual_ZN17QQuickFusionTheme10initializeEP11QQuickTheme',
        CuteMixin._addressOf(theme),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQuickFusionTheme'

  #  Qt's '~QQuickFusionTheme()'. Naming it makes this a value class: Python
  #  owns every C++ QQuickFusionTheme behind a cute one, and removes it by
  #  this ritual.
  __delete_ritual__ = 'ritual_ZN17QQuickFusionThemeD1Ev'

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

  def __copy__(self) -> QQuickFusionTheme:
    """
    Gives a new QQuickFusionTheme made by Qt's copy constructor: a C++
    QQuickFusionTheme of its own, which Python owns, holding what this one
    holds.
    """
    return QQuickFusionTheme(self)

  def __deepcopy__(self, memo: dict) -> QQuickFusionTheme:
    """As '__copy__': C++ copies a QQuickFusionTheme whole."""
    return QQuickFusionTheme(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'QQuickFusionTheme::QQuickFusionTheme()',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickfusiontheme.html#QQuickFusionTheme
    """
    #  QQuickFusionTheme::QQuickFusionTheme()
    self._noteCreation(QQuickFusionTheme, lambda: Rituals.callFrom(
        'QtQuickControls2Fusion', 'ritual_ZN17QQuickFusionThemeC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QQuickFusionTheme) -> None:
    """
    Notes what was given, for Qt's
    'QQuickFusionTheme::QQuickFusionTheme(const QQuickFusionTheme &other)',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickfusiontheme.html#QQuickFusionTheme

    Parameters
    ----------

    other : QQuickFusionTheme
      Passed on as a value: Qt reads the C++ QQuickFusionTheme, which stays
      Python's own.
    """
    #  QQuickFusionTheme::QQuickFusionTheme(const QQuickFusionTheme &other)
    self._noteCreation(QQuickFusionTheme, lambda: Rituals.callFrom(
        'QtQuickControls2Fusion', 'ritual_ZN17QQuickFusionThemeC1ERKS_',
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
