"""
Qt3DRender::CameraLensRequest binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  Qt3DRender/6.12.0/Qt3DRender/private/qcameralens_p.h, Qt 6.12.0. Changes
#  made here are lost.
#
#  Qt means Qt3DRender::CameraLensRequest to be private: it declares the
#  class in a header it calls private. cutienator does not care. Qt hands
#  objects of the class out all the same, and a class we are handed is a
#  class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals


class CameraLensRequest(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's Qt3DRender::CameraLensRequest: a plain Python object
  standing in front of one C++ Qt3DRender::CameraLensRequest.

  C++ hands a Qt3DRender::CameraLensRequest around as a copy, so every C++
  Qt3DRender::CameraLensRequest behind a cute one is Python's own: it is
  removed, by the ritual named in '__delete_ritual__', when the cute object
  goes.

  What exists
  -----------

  Every function of Qt's Qt3DRender::CameraLensRequest that has a ritual and
  that Python can call so far, 1 name in all: '__bool__'. It can be made from
  Python, in 2 ways; see '__init__'. The data members of Qt's
  Qt3DRender::CameraLensRequest that Python can read are attributes, 3 in
  all: 'requestId', 'cameraId', 'entityId'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'Qt3DRender::CameraLensRequest::~CameraLensRequest()': the
    destructor: Python removes its C++ Qt3DRender::CameraLensRequest by it,
    and has no other use for it.

  What to expect
  --------------

  - The C++ Qt3DRender::CameraLensRequest is created at the first use, not by
    'Qt3DRender::CameraLensRequest(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a Qt3DRender::CameraLensRequest back gives a copy the
    ritual made for Python, in a new cute Qt3DRender::CameraLensRequest.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'Qt3DRender::CameraLensRequest'

  #  Qt's '~Qt3DRender::CameraLensRequest()'. Naming it makes this a value
  #  class: Python owns every C++ Qt3DRender::CameraLensRequest behind a cute
  #  one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN10Qt3DRender17CameraLensRequestD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's Qt3DRender::CameraLensRequest, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  requestId = Field()
  cameraId = Field()
  entityId = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @requestId.GET
  def _getRequestId(self) -> Qt3DCore.QNodeId:
    """
    Reads Qt's data member 'Qt3DCore::QNodeId
    Qt3DRender::CameraLensRequest::requestId' in place: what it gives stands
    for the member itself, and a change made through it changes this
    Qt3DRender::CameraLensRequest. It keeps this object alive while it is
    held.
    """
    #  reads the data member Qt3DCore::QNodeId
    #      Qt3DRender::CameraLensRequest::requestId
    address = self.uglySide.call(
        'ritual_get_10Qt3DRender17CameraLensRequest9requestId',
    )
    return Qt3DCore.QNodeId._cuteInside(address, self)

  @cameraId.GET
  def _getCameraId(self) -> Qt3DCore.QNodeId:
    """
    Reads Qt's data member 'Qt3DCore::QNodeId
    Qt3DRender::CameraLensRequest::cameraId' in place: what it gives stands
    for the member itself, and a change made through it changes this
    Qt3DRender::CameraLensRequest. It keeps this object alive while it is
    held.
    """
    #  reads the data member Qt3DCore::QNodeId
    #      Qt3DRender::CameraLensRequest::cameraId
    address = self.uglySide.call(
        'ritual_get_10Qt3DRender17CameraLensRequest8cameraId',
    )
    return Qt3DCore.QNodeId._cuteInside(address, self)

  @entityId.GET
  def _getEntityId(self) -> Qt3DCore.QNodeId:
    """
    Reads Qt's data member 'Qt3DCore::QNodeId
    Qt3DRender::CameraLensRequest::entityId' in place: what it gives stands
    for the member itself, and a change made through it changes this
    Qt3DRender::CameraLensRequest. It keeps this object alive while it is
    held.
    """
    #  reads the data member Qt3DCore::QNodeId
    #      Qt3DRender::CameraLensRequest::entityId
    address = self.uglySide.call(
        'ritual_get_10Qt3DRender17CameraLensRequest8entityId',
    )
    return Qt3DCore.QNodeId._cuteInside(address, self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @requestId.SET
  def _setRequestId(self, value: Qt3DCore.QNodeId) -> None:
    """
    Writes Qt's data member 'Qt3DCore::QNodeId
    Qt3DRender::CameraLensRequest::requestId'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, Qt3DCore.QNodeId):
      raise TypeException('requestId', value, Qt3DCore.QNodeId)
    #  writes the data member Qt3DCore::QNodeId
    #      Qt3DRender::CameraLensRequest::requestId
    self.uglySide.call(
        'ritual_set_10Qt3DRender17CameraLensRequest9requestId',
        self._valueOf(value),
    )

  @cameraId.SET
  def _setCameraId(self, value: Qt3DCore.QNodeId) -> None:
    """
    Writes Qt's data member 'Qt3DCore::QNodeId
    Qt3DRender::CameraLensRequest::cameraId'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, Qt3DCore.QNodeId):
      raise TypeException('cameraId', value, Qt3DCore.QNodeId)
    #  writes the data member Qt3DCore::QNodeId
    #      Qt3DRender::CameraLensRequest::cameraId
    self.uglySide.call(
        'ritual_set_10Qt3DRender17CameraLensRequest8cameraId',
        self._valueOf(value),
    )

  @entityId.SET
  def _setEntityId(self, value: Qt3DCore.QNodeId) -> None:
    """
    Writes Qt's data member 'Qt3DCore::QNodeId
    Qt3DRender::CameraLensRequest::entityId'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, Qt3DCore.QNodeId):
      raise TypeException('entityId', value, Qt3DCore.QNodeId)
    #  writes the data member Qt3DCore::QNodeId
    #      Qt3DRender::CameraLensRequest::entityId
    self.uglySide.call(
        'ritual_set_10Qt3DRender17CameraLensRequest8entityId',
        self._valueOf(value),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> CameraLensRequest:
    """
    Gives a new Qt3DRender::CameraLensRequest made by Qt's copy constructor:
    a C++ Qt3DRender::CameraLensRequest of its own, which Python owns,
    holding what this one holds.
    """
    return CameraLensRequest(self)

  def __deepcopy__(self, memo: dict) -> CameraLensRequest:
    """As '__copy__': C++ copies a Qt3DRender::CameraLensRequest whole."""
    return CameraLensRequest(self)

  def __bool__(self) -> bool:
    """
    Calls Qt's 'bool Qt3DRender::CameraLensRequest::operator bool() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-cameralensrequest.html#operator bool
    """
    #  bool Qt3DRender::CameraLensRequest::operator bool() const
    return self.uglySide.call(
        'ritual_ZNK10Qt3DRender17CameraLensRequestcvbEv',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'Qt3DRender::CameraLensRequest::CameraLensRequest()', which is called at
    the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-cameralensrequest.html
    """
    #  Qt3DRender::CameraLensRequest::CameraLensRequest()
    self._noteCreation(CameraLensRequest, lambda: Rituals.callFrom(
        'Qt3DRender', 'ritual_ZN10Qt3DRender17CameraLensRequestC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: CameraLensRequest) -> None:
    """
    Notes what was given, for Qt's
    'Qt3DRender::CameraLensRequest::CameraLensRequest(const
    Qt3DRender::CameraLensRequest &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-cameralensrequest.html

    Parameters
    ----------

    other : CameraLensRequest
      Passed on as a value: Qt reads the C++ Qt3DRender::CameraLensRequest,
      which stays Python's own.
    """
    #  Qt3DRender::CameraLensRequest::CameraLensRequest(const
    #      Qt3DRender::CameraLensRequest &other)
    self._noteCreation(CameraLensRequest, lambda: Rituals.callFrom(
        'Qt3DRender', 'ritual_ZN10Qt3DRender17CameraLensRequestC1ERKS0_',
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
