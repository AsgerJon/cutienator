"""
QQuickStyle binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuickControls2/qquickstyle.h, Qt 6.12.0. Changes made here are lost.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals


class QQuickStyle(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QQuickStyle: a plain Python object standing in front
  of one C++ QQuickStyle.

  C++ hands a QQuickStyle around as a copy, so every C++ QQuickStyle behind a
  cute one is Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QQuickStyle that has a ritual and that Python can
  call so far, 3 names in all: 'name', 'setStyle', 'setFallbackStyle'. It can
  be made from Python, in 2 ways; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QQuickStyle::~QQuickStyle()': the destructor: Python removes its
    C++ QQuickStyle by it, and has no other use for it.

  What to expect
  --------------

  - The C++ QQuickStyle is created by 'QQuickStyle(...)' at once where it is
    handed a cute object, a list, a map or memory, which Qt reads as it is
    then, as C++ does; else at the first use.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QQuickStyle back gives a copy the ritual made for
    Python, in a new cute QQuickStyle.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  def name() -> str:
    """
    Calls Qt's 'QString QQuickStyle::name()'.

    Qt's own words: https://doc.qt.io/qt-6/qquickstyle.html#name

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QQuickStyle::name()
    return Rituals.callFrom(
        'QtQuickControls2', 'ritual_ZN11QQuickStyle4nameEv',
    )

  @staticmethod
  @overload(str)
  def setStyle(style: str) -> None:
    """
    Calls Qt's 'void QQuickStyle::setStyle(const QString &style)'.

    Qt's own words: https://doc.qt.io/qt-6/qquickstyle.html#setStyle

    Parameters
    ----------

    style : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void QQuickStyle::setStyle(const QString &style)
    Rituals.callFrom(
        'QtQuickControls2', 'ritual_ZN11QQuickStyle8setStyleERK7QString',
        style,
    )

  @staticmethod
  @overload(str)
  def setFallbackStyle(style: str) -> None:
    """
    Calls Qt's 'void QQuickStyle::setFallbackStyle(const QString &style)'.

    Qt's own words: https://doc.qt.io/qt-6/qquickstyle.html#setFallbackStyle

    Parameters
    ----------

    style : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void QQuickStyle::setFallbackStyle(const QString &style)
    Rituals.callFrom(
        'QtQuickControls2',
        'ritual_ZN11QQuickStyle16setFallbackStyleERK7QString',
        style,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQuickStyle'

  #  Qt's '~QQuickStyle()'. Naming it makes this a value class: Python owns
  #  every C++ QQuickStyle behind a cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN11QQuickStyleD1Ev'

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

  def __copy__(self) -> QQuickStyle:
    """
    Gives a new QQuickStyle made by Qt's copy constructor: a C++ QQuickStyle
    of its own, which Python owns, holding what this one holds.
    """
    return QQuickStyle(self)

  def __deepcopy__(self, memo: dict) -> QQuickStyle:
    """As '__copy__': C++ copies a QQuickStyle whole."""
    return QQuickStyle(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'QQuickStyle::QQuickStyle()', which is
    called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qquickstyle.html#QQuickStyle
    """
    #  QQuickStyle::QQuickStyle()
    self._noteCreation(QQuickStyle, lambda: Rituals.callFrom(
        'QtQuickControls2', 'ritual_ZN11QQuickStyleC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QQuickStyle) -> None:
    """
    Calls Qt's 'QQuickStyle::QQuickStyle(const QQuickStyle &other)' at once,
    as C++ does: Qt reads what it is handed as it is now.

    Qt's own words: https://doc.qt.io/qt-6/qquickstyle.html#QQuickStyle

    Parameters
    ----------

    other : QQuickStyle
      Passed on as a value: Qt reads the C++ QQuickStyle, which stays
      Python's own.
    """
    #  QQuickStyle::QQuickStyle(const QQuickStyle &other)
    self._noteCreation(QQuickStyle, lambda: Rituals.callFrom(
        'QtQuickControls2', 'ritual_ZN11QQuickStyleC1ERKS_',
        self._valueOf(other),
    ))
    self._getUglySide()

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
