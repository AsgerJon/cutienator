"""
QSSGCameraHelpers binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick3DRuntimeRender/6.12.0/QtQuick3DRuntimeRender/ssg/qssgrenderhelpers.h,
#  Qt 6.12.0. Changes made here are lost.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never


class QSSGCameraHelpers(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QSSGCameraHelpers: a plain Python object standing in
  front of one C++ QSSGCameraHelpers.

  C++ hands a QSSGCameraHelpers around as a copy, so every C++
  QSSGCameraHelpers behind a cute one is Python's own: it is removed, by the
  ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's QSSGCameraHelpers yet. It can be made from Python, in 1
  way; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QMatrix4x4 QSSGCameraHelpers::getViewProjectionMatrix(const
    QSSGCameraId cameraId, const QMatrix4x4 *globalTransform)': takes a type
    Python has no way to hand over yet.
  - Qt's 'QSSGCameraHelpers::~QSSGCameraHelpers()': the destructor: Python
    removes its C++ QSSGCameraHelpers by it, and has no other use for it.

  What has no ritual
  ------------------

  1 of the 4 functions Qt declares: 1 not a gap.

  What to expect
  --------------

  - The C++ QSSGCameraHelpers is created at the first use, not by
    'QSSGCameraHelpers(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QSSGCameraHelpers back gives a copy the ritual made
    for Python, in a new cute QSSGCameraHelpers.
  - Each name of Qt's QSSGCameraHelpers that has no cute function yet,
    'getViewProjectionMatrix', holds a function that raises
    'NotImplementedError', and its docstring says why.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QSSGCameraHelpers'

  #  Qt's '~QSSGCameraHelpers()'. Naming it makes this a value class: Python
  #  owns every C++ QSSGCameraHelpers behind a cute one, and removes it by
  #  this ritual.
  __delete_ritual__ = 'ritual_ZN17QSSGCameraHelpersD1Ev'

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

  def __copy__(self) -> QSSGCameraHelpers:
    """
    Gives a new QSSGCameraHelpers made by Qt's copy constructor: a C++
    QSSGCameraHelpers of its own, which Python owns, holding what this one
    holds.
    """
    return QSSGCameraHelpers(self)

  def __deepcopy__(self, memo: dict) -> QSSGCameraHelpers:
    """As '__copy__': C++ copies a QSSGCameraHelpers whole."""
    return QSSGCameraHelpers(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(THIS)
  def __init__(self, other: QSSGCameraHelpers) -> None:
    """
    Notes what was given, for Qt's
    'QSSGCameraHelpers::QSSGCameraHelpers(const QSSGCameraHelpers &other)',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgcamerahelpers.html#QSSGCameraHelpers

    Parameters
    ----------

    other : QSSGCameraHelpers
      Passed on as a value: Qt reads the C++ QSSGCameraHelpers, which stays
      Python's own.
    """
    #  QSSGCameraHelpers::QSSGCameraHelpers(const QSSGCameraHelpers &other)
    self._noteCreation(QSSGCameraHelpers, lambda: Rituals.callFrom(
        'QtQuick3DRuntimeRender', 'ritual_ZN17QSSGCameraHelpersC1ERKS_',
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

  @staticmethod
  def getViewProjectionMatrix(*__, **_) -> Never:
    """
    Qt's 'QMatrix4x4 QSSGCameraHelpers::getViewProjectionMatrix(const
    QSSGCameraId cameraId, const QMatrix4x4 *globalTransform)': takes a type
    Python has no way to hand over yet.
    """
    raise NotImplementedError(
        "'QSSGCameraHelpers.getViewProjectionMatrix' has no cute function "
        "yet. Qt's 'QMatrix4x4 "
        "QSSGCameraHelpers::getViewProjectionMatrix(const QSSGCameraId "
        "cameraId, const QMatrix4x4 *globalTransform)': takes a type Python "
        "has no way to hand over yet.")
