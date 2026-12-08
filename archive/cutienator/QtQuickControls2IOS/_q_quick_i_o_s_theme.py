"""
QQuickIOSTheme binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuickControls2IOS/6.12.0/QtQuickControls2IOS/private/qquickiostheme_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means QQuickIOSTheme to be private: it declares the class in a header
#  it calls private. cutienator does not care. Qt hands objects of the class
#  out all the same, and a class we are handed is a class we have.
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


class QQuickIOSTheme(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QQuickIOSTheme: a plain Python object standing in
  front of one C++ QQuickIOSTheme.

  C++ hands a QQuickIOSTheme around as a copy, so every C++ QQuickIOSTheme
  behind a cute one is Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QQuickIOSTheme that has a ritual and that Python can
  call so far, 1 name in all: 'initialize'. It can be made from Python, in 2
  ways; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QQuickIOSTheme::~QQuickIOSTheme()': the destructor: Python removes
    its C++ QQuickIOSTheme by it, and has no other use for it.

  What to expect
  --------------

  - The C++ QQuickIOSTheme is created at the first use, not by
    'QQuickIOSTheme(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QQuickIOSTheme back gives a copy the ritual made for
    Python, in a new cute QQuickIOSTheme.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(QQuickTheme)
  @overload(NoneType)
  def initialize(theme: Optional[QQuickTheme]) -> None:
    """
    Calls Qt's 'void QQuickIOSTheme::initialize(QQuickTheme *theme)'.

    Qt's own words: https://doc.qt.io/qt-6/qquickiostheme.html#initialize

    Parameters
    ----------

    theme : Optional[QQuickTheme]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuickIOSTheme::initialize(QQuickTheme *theme)
    Rituals.callFrom(
        'QtQuickControls2IOS',
        'ritual_ZN14QQuickIOSTheme10initializeEP11QQuickTheme',
        CuteMixin._addressOf(theme),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQuickIOSTheme'

  #  Qt's '~QQuickIOSTheme()'. Naming it makes this a value class: Python
  #  owns every C++ QQuickIOSTheme behind a cute one, and removes it by this
  #  ritual.
  __delete_ritual__ = 'ritual_ZN14QQuickIOSThemeD1Ev'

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

  def __copy__(self) -> QQuickIOSTheme:
    """
    Gives a new QQuickIOSTheme made by Qt's copy constructor: a C++
    QQuickIOSTheme of its own, which Python owns, holding what this one
    holds.
    """
    return QQuickIOSTheme(self)

  def __deepcopy__(self, memo: dict) -> QQuickIOSTheme:
    """As '__copy__': C++ copies a QQuickIOSTheme whole."""
    return QQuickIOSTheme(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'QQuickIOSTheme::QQuickIOSTheme()', which
    is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qquickiostheme.html#QQuickIOSTheme
    """
    #  QQuickIOSTheme::QQuickIOSTheme()
    self._noteCreation(QQuickIOSTheme, lambda: Rituals.callFrom(
        'QtQuickControls2IOS', 'ritual_ZN14QQuickIOSThemeC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QQuickIOSTheme) -> None:
    """
    Notes what was given, for Qt's 'QQuickIOSTheme::QQuickIOSTheme(const
    QQuickIOSTheme &other)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qquickiostheme.html#QQuickIOSTheme

    Parameters
    ----------

    other : QQuickIOSTheme
      Passed on as a value: Qt reads the C++ QQuickIOSTheme, which stays
      Python's own.
    """
    #  QQuickIOSTheme::QQuickIOSTheme(const QQuickIOSTheme &other)
    self._noteCreation(QQuickIOSTheme, lambda: Rituals.callFrom(
        'QtQuickControls2IOS', 'ritual_ZN14QQuickIOSThemeC1ERKS_',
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
