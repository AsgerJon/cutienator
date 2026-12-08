"""
QSceneLoaderForeign binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  Qt3DQuickRender/6.12.0/Qt3DQuickRender/private/qt3dquick3drenderforeign_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means QSceneLoaderForeign to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals


class QSceneLoaderForeign(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QSceneLoaderForeign: a plain Python object standing
  in front of one C++ QSceneLoaderForeign.

  C++ hands a QSceneLoaderForeign around as a copy, so every C++
  QSceneLoaderForeign behind a cute one is Python's own: it is removed, by
  the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's QSceneLoaderForeign yet. It can be made from Python, in
  2 ways; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void QSceneLoaderForeign::qt_qmlMarker_foreign()': one of Qt's own
    inner workings.
  - Qt's 'void QSceneLoaderForeign::qt_qmlMarker_extended()': one of Qt's own
    inner workings.
  - Qt's 'QSceneLoaderForeign::~QSceneLoaderForeign()': the destructor:
    Python removes its C++ QSceneLoaderForeign by it, and has no other use
    for it.

  What has no ritual
  ------------------

  3 of the 8 functions Qt declares: 3 not a gap.

  What to expect
  --------------

  - The C++ QSceneLoaderForeign is created at the first use, not by
    'QSceneLoaderForeign(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QSceneLoaderForeign back gives a copy the ritual made
    for Python, in a new cute QSceneLoaderForeign.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QSceneLoaderForeign'

  #  Qt's '~QSceneLoaderForeign()'. Naming it makes this a value class:
  #  Python owns every C++ QSceneLoaderForeign behind a cute one, and removes
  #  it by this ritual.
  __delete_ritual__ = 'ritual_ZN19QSceneLoaderForeignD1Ev'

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

  def __copy__(self) -> QSceneLoaderForeign:
    """
    Gives a new QSceneLoaderForeign made by Qt's copy constructor: a C++
    QSceneLoaderForeign of its own, which Python owns, holding what this one
    holds.
    """
    return QSceneLoaderForeign(self)

  def __deepcopy__(self, memo: dict) -> QSceneLoaderForeign:
    """As '__copy__': C++ copies a QSceneLoaderForeign whole."""
    return QSceneLoaderForeign(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QSceneLoaderForeign::QSceneLoaderForeign()', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qsceneloaderforeign.html#QSceneLoaderForeign
    """
    #  QSceneLoaderForeign::QSceneLoaderForeign()
    self._noteCreation(QSceneLoaderForeign, lambda: Rituals.callFrom(
        'Qt3DQuickRender', 'ritual_ZN19QSceneLoaderForeignC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QSceneLoaderForeign) -> None:
    """
    Notes what was given, for Qt's
    'QSceneLoaderForeign::QSceneLoaderForeign(const QSceneLoaderForeign
    &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qsceneloaderforeign.html#QSceneLoaderForeign

    Parameters
    ----------

    other : QSceneLoaderForeign
      Passed on as a value: Qt reads the C++ QSceneLoaderForeign, which stays
      Python's own.
    """
    #  QSceneLoaderForeign::QSceneLoaderForeign(const QSceneLoaderForeign
    #      &other)
    self._noteCreation(QSceneLoaderForeign, lambda: Rituals.callFrom(
        'Qt3DQuickRender', 'ritual_ZN19QSceneLoaderForeignC1ERKS_',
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
