"""
QtMultimediaPrivate::QMediaMetaDataForeign binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtMultimediaQuick/6.12.0/QtMultimediaQuick/private/qtmultimediaquicktypes_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means QtMultimediaPrivate::QMediaMetaDataForeign to be private: it
#  declares the class in a header it calls private. cutienator does not care.
#  Qt hands objects of the class out all the same, and a class we are handed
#  is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals


class QMediaMetaDataForeign(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QtMultimediaPrivate::QMediaMetaDataForeign: a plain
  Python object standing in front of one C++
  QtMultimediaPrivate::QMediaMetaDataForeign.

  C++ hands a QtMultimediaPrivate::QMediaMetaDataForeign around as a copy, so
  every C++ QtMultimediaPrivate::QMediaMetaDataForeign behind a cute one is
  Python's own: it is removed, by the ritual named in '__delete_ritual__',
  when the cute object goes.

  What exists
  -----------

  No function of Qt's QtMultimediaPrivate::QMediaMetaDataForeign yet. It can
  be made from Python, in 2 ways; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void
    QtMultimediaPrivate::QMediaMetaDataForeign::qt_qmlMarker_foreign()': one
    of Qt's own inner workings.
  - Qt's
    'QtMultimediaPrivate::QMediaMetaDataForeign::~QMediaMetaDataForeign()':
    the destructor: Python removes its C++
    QtMultimediaPrivate::QMediaMetaDataForeign by it, and has no other use
    for it.

  What has no ritual
  ------------------

  3 of the 7 functions Qt declares: 3 not a gap.

  What to expect
  --------------

  - The C++ QtMultimediaPrivate::QMediaMetaDataForeign is created at the
    first use, not by 'QtMultimediaPrivate::QMediaMetaDataForeign(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QtMultimediaPrivate::QMediaMetaDataForeign back gives
    a copy the ritual made for Python, in a new cute
    QtMultimediaPrivate::QMediaMetaDataForeign.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QtMultimediaPrivate::QMediaMetaDataForeign'

  #  Qt's '~QtMultimediaPrivate::QMediaMetaDataForeign()'. Naming it makes
  #  this a value class: Python owns every C++
  #  QtMultimediaPrivate::QMediaMetaDataForeign behind a cute one, and
  #  removes it by this ritual.
  __delete_ritual__ = (
      'ritual_ZN19QtMultimediaPrivate21QMediaMetaDataForeignD1Ev')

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

  def __copy__(self) -> QMediaMetaDataForeign:
    """
    Gives a new QtMultimediaPrivate::QMediaMetaDataForeign made by Qt's copy
    constructor: a C++ QtMultimediaPrivate::QMediaMetaDataForeign of its own,
    which Python owns, holding what this one holds.
    """
    return QMediaMetaDataForeign(self)

  def __deepcopy__(self, memo: dict) -> QMediaMetaDataForeign:
    """As '__copy__': C++ copies a QtMultimediaPrivate::QMediaMetaDataForeign whole."""
    return QMediaMetaDataForeign(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QtMultimediaPrivate::QMediaMetaDataForeign::QMediaMetaDataForeign()',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qtmultimediaprivate-qmediametadataforeign.html
    """
    #  QtMultimediaPrivate::QMediaMetaDataForeign::QMediaMetaDataForeign()
    self._noteCreation(QMediaMetaDataForeign, lambda: Rituals.callFrom(
        'QtMultimediaQuick',
        'ritual_ZN19QtMultimediaPrivate21QMediaMetaDataForeignC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QMediaMetaDataForeign) -> None:
    """
    Notes what was given, for Qt's
    'QtMultimediaPrivate::QMediaMetaDataForeign::QMediaMetaDataForeign(const
    QtMultimediaPrivate::QMediaMetaDataForeign &other)', which is called at
    the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qtmultimediaprivate-qmediametadataforeign.html

    Parameters
    ----------

    other : QMediaMetaDataForeign
      Passed on as a value: Qt reads the C++
      QtMultimediaPrivate::QMediaMetaDataForeign, which stays Python's own.
    """
    #  QtMultimediaPrivate::QMediaMetaDataForeign::QMediaMetaDataForeign(
    #      const QtMultimediaPrivate::QMediaMetaDataForeign &other)
    self._noteCreation(QMediaMetaDataForeign, lambda: Rituals.callFrom(
        'QtMultimediaQuick',
        'ritual_ZN19QtMultimediaPrivate21QMediaMetaDataForeignC1ERKS0_',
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
