"""
QQuick3D binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick3D/qquick3d.h, Qt 6.12.0. Changes made here are lost, save
#  'idealSurfaceFormat', written by hand on 2026-12-22, and kept by hand; see
#  bin/dev_tooling/by_hand.txt.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from ..QtGui import QSurfaceFormat


class QQuick3D(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QQuick3D: a plain Python object standing in front of
  one C++ QQuick3D.

  C++ hands a QQuick3D around as a copy, so every C++ QQuick3D behind a cute
  one is Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QQuick3D that has a ritual and that Python can call
  so far, 1 name in all: 'idealSurfaceFormat'. It can be made from Python, in
  2 ways; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QQuick3D::~QQuick3D()': the destructor: Python removes its C++
    QQuick3D by it, and has no other use for it.

  What to expect
  --------------

  - The C++ QQuick3D is created by 'QQuick3D(...)' at once where it is handed
    a cute object, a list, a map or memory, which Qt reads as it is then, as
    C++ does; else at the first use.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QQuick3D back gives a copy the ritual made for
    Python, in a new cute QQuick3D.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload()
  @overload(int)
  def idealSurfaceFormat(samples: int = -1) -> QSurfaceFormat:
    """
    Calls Qt's 'QSurfaceFormat QQuick3D::idealSurfaceFormat(int samples)'.

    Qt's own words: https://doc.qt.io/qt-6/qquick3d.html#idealSurfaceFormat

    Parameters
    ----------

    samples : int
      Passed on as it is. May be left out, as in Qt: it is then -1.

    Returns
    -------

    QSurfaceFormat
      A new cute QSurfaceFormat around the copy Qt gave back. Python owns it.

    Raises
    ------

    RuntimeError
      There is no QGuiApplication, which Qt asks without a look.
    """
    from ..QtGui import QGuiApplication
    QGuiApplication._refuseMissing('QQuick3D::idealSurfaceFormat')
    #  QSurfaceFormat QQuick3D::idealSurfaceFormat(int samples)
    address = Rituals.callFrom(
        'QtQuick3D', 'ritual_ZN8QQuick3D18idealSurfaceFormatEi', samples,
    )
    from ..QtGui import QSurfaceFormat
    return QSurfaceFormat._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQuick3D'

  #  Qt's '~QQuick3D()'. Naming it makes this a value class: Python owns
  #  every C++ QQuick3D behind a cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN8QQuick3DD1Ev'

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

  def __copy__(self) -> QQuick3D:
    """
    Gives a new QQuick3D made by Qt's copy constructor: a C++ QQuick3D of its
    own, which Python owns, holding what this one holds.
    """
    return QQuick3D(self)

  def __deepcopy__(self, memo: dict) -> QQuick3D:
    """As '__copy__': C++ copies a QQuick3D whole."""
    return QQuick3D(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'QQuick3D::QQuick3D()', which is called at
    the first use.

    Qt's own words: https://doc.qt.io/qt-6/qquick3d.html#QQuick3D
    """
    #  QQuick3D::QQuick3D()
    self._noteCreation(QQuick3D, lambda: Rituals.callFrom(
        'QtQuick3D', 'ritual_ZN8QQuick3DC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QQuick3D) -> None:
    """
    Calls Qt's 'QQuick3D::QQuick3D(const QQuick3D &other)' at once, as C++
    does: Qt reads what it is handed as it is now.

    Qt's own words: https://doc.qt.io/qt-6/qquick3d.html#QQuick3D

    Parameters
    ----------

    other : QQuick3D
      Passed on as a value: Qt reads the C++ QQuick3D, which stays Python's
      own.
    """
    #  QQuick3D::QQuick3D(const QQuick3D &other)
    self._noteCreation(QQuick3D, lambda: Rituals.callFrom(
        'QtQuick3D', 'ritual_ZN8QQuick3DC1ERKS_', self._valueOf(other),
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
