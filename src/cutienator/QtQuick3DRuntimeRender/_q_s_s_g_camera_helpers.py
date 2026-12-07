"""
QSSGCameraHelpers binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick3DRuntimeRender/6.12.0/QtQuick3DRuntimeRender/ssg/qssgrenderhelpers.h,
#  Qt 6.12.0. Changes made here are lost, save 'getViewProjectionMatrix',
#  written by hand on 2026-12-07 and kept by hand; see
#  bin/dev_tooling/by_hand.txt.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional


class QSSGCameraHelpers(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QSSGCameraHelpers: a plain Python object standing in
  front of one C++ QSSGCameraHelpers.

  C++ hands a QSSGCameraHelpers around as a copy, so every C++
  QSSGCameraHelpers behind a cute one is Python's own: it is removed, by the
  ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QSSGCameraHelpers that has a ritual and that Python
  can call so far, 1 name in all: 'getViewProjectionMatrix'. It can be made
  from Python, in 1 way; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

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
  - Qt's 'getViewProjectionMatrix' is written by hand: the generated ritual
    takes the id by its address, which the cute function lays in memory of
    Python's own for the call. Its id and its matrix are checked in the
    function, with 'TypeException', before C++.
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
  @overload(object)
  @overload(object, object)
  def getViewProjectionMatrix(
      cameraId: QSSGCameraId,
      globalTransform: Optional[QMatrix4x4] = None,
  ) -> QMatrix4x4:
    """
    Calls Qt's 'QMatrix4x4 QSSGCameraHelpers::getViewProjectionMatrix(const
    QSSGCameraId cameraId, const QMatrix4x4 *globalTransform)': the view
    projection matrix of the camera, from its projection and the global
    transform given, or else its own local transform. Written by hand: the
    generated ritual takes the id by its address, so the number is laid in
    memory of Python's own for the call. This file brings in neither
    QSSGCameraId nor QMatrix4x4, so the two are checked here, before C++.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgcamerahelpers.html#getViewProjectionMatrix

    Parameters
    ----------

    cameraId : QSSGCameraId
      Passed on as the address of its number. Qt reads the camera at it, so
      it is an id Qt gave, as 'QSSGFrameData.activeCamera' gives, or
      'QSSGCameraId.Invalid', for which Qt warns and gives the identity.

    globalTransform : Optional[QMatrix4x4]
      Passed on as the address of its C++ object, which Qt reads during the
      call; it stays Python's own. May be left out, as in Qt, or None: Qt
      then takes the camera's own local transform.

    Returns
    -------

    QMatrix4x4
      A new cute QMatrix4x4 around the copy Qt gave back. Python owns it.

    Raises
    ------

    TypeException
      'cameraId' is no QSSGCameraId, or 'globalTransform' is neither a
      QMatrix4x4 nor None.

    OverflowError
      The id has a number the 64 bits of Qt's enum do not hold.
    """
    import ctypes
    from worktoy.waitaminute import TypeException
    from ..QtGui import QMatrix4x4
    from ..QtQuick3DUtils import QSSGCameraId
    if not isinstance(cameraId, QSSGCameraId):
      raise TypeException('cameraId', cameraId, QSSGCameraId)
    if not isinstance(globalTransform, (QMatrix4x4, type(None))):
      raise TypeException(
          'globalTransform', globalTransform, QMatrix4x4, type(None))
    if not 0 <= cameraId.value <= 2 ** 64 - 1:
      infoSpec = """Qt keeps a 'QSSGCameraId' in 64 bits, which do not hold
      the number %d."""
      raise OverflowError(' '.join((infoSpec % cameraId.value).split()))
    #  The id as C++ keeps it, a 'quint64', for the ritual to read at its
    #  address.
    held = ctypes.c_uint64(cameraId.value)
    transform = None
    if globalTransform is not None:
      transform = CuteMixin._valueOf(globalTransform)
    #  QMatrix4x4 QSSGCameraHelpers::getViewProjectionMatrix(const
    #      QSSGCameraId cameraId, const QMatrix4x4 *globalTransform)
    address = Rituals.callFrom(
        'QtQuick3DRuntimeRender',
        'ritual_ZN17QSSGCameraHelpers23getViewProjectionMatrixE12QSSGCamer'
        'aIdPK10QMatrix4x4',
        ctypes.addressof(held), transform,
    )
    return QMatrix4x4._cuteOwning(address)
