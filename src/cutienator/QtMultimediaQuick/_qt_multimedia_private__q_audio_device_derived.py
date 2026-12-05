"""
QtMultimediaPrivate::QAudioDeviceDerived binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtMultimediaQuick/6.12.0/QtMultimediaQuick/private/qtmultimediaquicktypes_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means QtMultimediaPrivate::QAudioDeviceDerived to be private: it
#  declares the class in a header it calls private. cutienator does not care.
#  Qt hands objects of the class out all the same, and a class we are handed
#  is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload

from ..occult import Rituals
from ..QtMultimedia import QAudioDevice


class QAudioDeviceDerived(QAudioDevice):
  """
  The cute side of Qt's QtMultimediaPrivate::QAudioDeviceDerived: a plain
  Python object standing in front of one C++
  QtMultimediaPrivate::QAudioDeviceDerived.

  It is built on the cute 'QAudioDevice', as Qt's
  QtMultimediaPrivate::QAudioDeviceDerived is built on Qt's QAudioDevice, and
  has everything that class has.

  C++ hands a QtMultimediaPrivate::QAudioDeviceDerived around as a copy, so
  every C++ QtMultimediaPrivate::QAudioDeviceDerived behind a cute one is
  Python's own: it is removed, by the ritual named in '__delete_ritual__',
  when the cute object goes.

  What exists
  -----------

  No function of Qt's QtMultimediaPrivate::QAudioDeviceDerived yet. It can be
  made from Python, in 2 ways; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QtMultimediaPrivate::QAudioDeviceDerived::~QAudioDeviceDerived()':
    the destructor: Python removes its C++
    QtMultimediaPrivate::QAudioDeviceDerived by it, and has no other use for
    it.

  What has no ritual
  ------------------

  3 of the 6 functions Qt declares: 3 not a gap.

  What to expect
  --------------

  - The C++ QtMultimediaPrivate::QAudioDeviceDerived is created at the first
    use, not by 'QtMultimediaPrivate::QAudioDeviceDerived(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QtMultimediaPrivate::QAudioDeviceDerived back gives a
    copy the ritual made for Python, in a new cute
    QtMultimediaPrivate::QAudioDeviceDerived.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QtMultimediaPrivate::QAudioDeviceDerived'

  #  Qt's '~QtMultimediaPrivate::QAudioDeviceDerived()'. Naming it makes this
  #  a value class: Python owns every C++
  #  QtMultimediaPrivate::QAudioDeviceDerived behind a cute one, and removes
  #  it by this ritual.
  __delete_ritual__ = (
      'ritual_ZN19QtMultimediaPrivate19QAudioDeviceDerivedD1Ev')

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

  def __copy__(self) -> QAudioDeviceDerived:
    """
    Gives a new QtMultimediaPrivate::QAudioDeviceDerived made by Qt's copy
    constructor: a C++ QtMultimediaPrivate::QAudioDeviceDerived of its own,
    which Python owns, holding what this one holds.
    """
    return QAudioDeviceDerived(self)

  def __deepcopy__(self, memo: dict) -> QAudioDeviceDerived:
    """As '__copy__': C++ copies a QtMultimediaPrivate::QAudioDeviceDerived whole."""
    return QAudioDeviceDerived(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QtMultimediaPrivate::QAudioDeviceDerived::QAudioDeviceDerived()', which
    is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qtmultimediaprivate-qaudiodevicederived.html
    """
    #  QtMultimediaPrivate::QAudioDeviceDerived::QAudioDeviceDerived()
    self._noteCreation(QAudioDeviceDerived, lambda: Rituals.callFrom(
        'QtMultimediaQuick',
        'ritual_ZN19QtMultimediaPrivate19QAudioDeviceDerivedC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QAudioDeviceDerived) -> None:
    """
    Notes what was given, for Qt's
    'QtMultimediaPrivate::QAudioDeviceDerived::QAudioDeviceDerived(const
    QtMultimediaPrivate::QAudioDeviceDerived &other)', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qtmultimediaprivate-qaudiodevicederived.html

    Parameters
    ----------

    other : QAudioDeviceDerived
      Passed on as a value: Qt reads the C++
      QtMultimediaPrivate::QAudioDeviceDerived, which stays Python's own.
    """
    #  QtMultimediaPrivate::QAudioDeviceDerived::QAudioDeviceDerived(const
    #      QtMultimediaPrivate::QAudioDeviceDerived &other)
    self._noteCreation(QAudioDeviceDerived, lambda: Rituals.callFrom(
        'QtMultimediaQuick',
        'ritual_ZN19QtMultimediaPrivate19QAudioDeviceDerivedC1ERKS0_',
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
