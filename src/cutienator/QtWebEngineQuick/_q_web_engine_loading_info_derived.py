"""
QWebEngineLoadingInfoDerived binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtWebEngineQuick/6.12.0/QtWebEngineQuick/private/qquickwebengineforeigntypes_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means QWebEngineLoadingInfoDerived to be private: it declares the class
#  in a header it calls private. cutienator does not care. Qt hands objects
#  of the class out all the same, and a class we are handed is a class we
#  have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload

from ..occult import Rituals
from ..QtWebEngineCore import QWebEngineLoadingInfo


class QWebEngineLoadingInfoDerived(QWebEngineLoadingInfo):
  """
  The cute side of Qt's QWebEngineLoadingInfoDerived: a plain Python object
  standing in front of one C++ QWebEngineLoadingInfoDerived.

  It is built on the cute 'QWebEngineLoadingInfo', as Qt's
  QWebEngineLoadingInfoDerived is built on Qt's QWebEngineLoadingInfo, and
  has everything that class has.

  C++ hands a QWebEngineLoadingInfoDerived around as a copy, so every C++
  QWebEngineLoadingInfoDerived behind a cute one is Python's own: it is
  removed, by the ritual named in '__delete_ritual__', when the cute object
  goes.

  What exists
  -----------

  No function of Qt's QWebEngineLoadingInfoDerived yet. It can be made from
  Python, in 2 ways; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QWebEngineLoadingInfoDerived::~QWebEngineLoadingInfoDerived()': the
    destructor: Python removes its C++ QWebEngineLoadingInfoDerived by it,
    and has no other use for it.

  What has no ritual
  ------------------

  3 of the 6 functions Qt declares: 3 not a gap.

  What to expect
  --------------

  - The C++ QWebEngineLoadingInfoDerived is created at the first use, not by
    'QWebEngineLoadingInfoDerived(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QWebEngineLoadingInfoDerived back gives a copy the
    ritual made for Python, in a new cute QWebEngineLoadingInfoDerived.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QWebEngineLoadingInfoDerived'

  #  Qt's '~QWebEngineLoadingInfoDerived()'. Naming it makes this a value
  #  class: Python owns every C++ QWebEngineLoadingInfoDerived behind a cute
  #  one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN28QWebEngineLoadingInfoDerivedD1Ev'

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

  def __copy__(self) -> QWebEngineLoadingInfoDerived:
    """
    Gives a new QWebEngineLoadingInfoDerived made by Qt's copy constructor: a
    C++ QWebEngineLoadingInfoDerived of its own, which Python owns, holding
    what this one holds.
    """
    return QWebEngineLoadingInfoDerived(self)

  def __deepcopy__(self, memo: dict) -> QWebEngineLoadingInfoDerived:
    """As '__copy__': C++ copies a QWebEngineLoadingInfoDerived whole."""
    return QWebEngineLoadingInfoDerived(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QWebEngineLoadingInfoDerived::QWebEngineLoadingInfoDerived()', which is
    called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qwebengineloadinginfoderived.html
    """
    #  QWebEngineLoadingInfoDerived::QWebEngineLoadingInfoDerived()
    self._noteCreation(
        QWebEngineLoadingInfoDerived, lambda: Rituals.callFrom(
            'QtWebEngineQuick',
            'ritual_ZN28QWebEngineLoadingInfoDerivedC1Ev',
        ))

  @overload(THIS)
  def __init__(self, other: QWebEngineLoadingInfoDerived) -> None:
    """
    Notes what was given, for Qt's
    'QWebEngineLoadingInfoDerived::QWebEngineLoadingInfoDerived(const
    QWebEngineLoadingInfoDerived &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qwebengineloadinginfoderived.html

    Parameters
    ----------

    other : QWebEngineLoadingInfoDerived
      Passed on as a value: Qt reads the C++ QWebEngineLoadingInfoDerived,
      which stays Python's own.
    """
    #  QWebEngineLoadingInfoDerived::QWebEngineLoadingInfoDerived(const
    #      QWebEngineLoadingInfoDerived &other)
    self._noteCreation(
        QWebEngineLoadingInfoDerived, lambda: Rituals.callFrom(
            'QtWebEngineQuick',
            'ritual_ZN28QWebEngineLoadingInfoDerivedC1ERKS_',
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
