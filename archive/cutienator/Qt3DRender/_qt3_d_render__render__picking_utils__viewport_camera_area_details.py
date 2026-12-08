"""
Qt3DRender::Render::PickingUtils::ViewportCameraAreaDetails binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  Qt3DRender/6.12.0/Qt3DRender/private/pickboundingvolumeutils_p.h, Qt
#  6.12.0. Changes made here are lost.
#
#  Qt means Qt3DRender::Render::PickingUtils::ViewportCameraAreaDetails to be
#  private: it declares the class in a header it calls private. cutienator
#  does not care. Qt hands objects of the class out all the same, and a class
#  we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals
from ..QtCore import QList

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class ViewportCameraAreaDetails(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's
  Qt3DRender::Render::PickingUtils::ViewportCameraAreaDetails: a plain Python
  object standing in front of one C++
  Qt3DRender::Render::PickingUtils::ViewportCameraAreaDetails.

  C++ hands a Qt3DRender::Render::PickingUtils::ViewportCameraAreaDetails
  around as a copy, so every C++
  Qt3DRender::Render::PickingUtils::ViewportCameraAreaDetails behind a cute
  one is Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's
  Qt3DRender::Render::PickingUtils::ViewportCameraAreaDetails yet. It can be
  made from Python, in 2 ways; see '__init__'. The data members of Qt's
  Qt3DRender::Render::PickingUtils::ViewportCameraAreaDetails that Python can
  read are attributes, 6 in all: 'cameraId', 'viewportNodeId', 'viewport',
  'area', 'surface', 'layersFilters'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'Qt3DRender::Render::PickingUtils::ViewportCameraAreaDetails::
    ~ViewportCameraAreaDetails()': the destructor: Python removes its C++
    Qt3DRender::Render::PickingUtils::ViewportCameraAreaDetails by it, and
    has no other use for it.

  What to expect
  --------------

  - The C++ Qt3DRender::Render::PickingUtils::ViewportCameraAreaDetails is
    created at the first use, not by
    'Qt3DRender::Render::PickingUtils::ViewportCameraAreaDetails(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a
    Qt3DRender::Render::PickingUtils::ViewportCameraAreaDetails back gives a
    copy the ritual made for Python, in a new cute
    Qt3DRender::Render::PickingUtils::ViewportCameraAreaDetails.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'Qt3DRender::Render::PickingUtils::ViewportCameraAreaDetails'

  #  Qt's '~Qt3DRender::Render::PickingUtils::ViewportCameraAreaDetails()'.
  #  Naming it makes this a value class: Python owns every C++
  #  Qt3DRender::Render::PickingUtils::ViewportCameraAreaDetails behind a
  #  cute one, and removes it by this ritual.
  __delete_ritual__ = (
      'ritual_ZN10Qt3DRender6Render12PickingUtils25ViewportCameraAreaDetailsD1Ev')

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's
  #  Qt3DRender::Render::PickingUtils::ViewportCameraAreaDetails, each read
  #  and written by rituals of its own. A member that is a value of a class
  #  is read in place: what reading it gives stands for the member itself, so
  #  a change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  cameraId = Field()
  viewportNodeId = Field()
  viewport = Field()
  area = Field()
  surface = Field()
  layersFilters = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @cameraId.GET
  def _getCameraId(self) -> Qt3DCore.QNodeId:
    """
    Reads Qt's data member 'Qt3DCore::QNodeId
    Qt3DRender::Render::PickingUtils::ViewportCameraAreaDetails::cameraId' in
    place: what it gives stands for the member itself, and a change made
    through it changes this
    Qt3DRender::Render::PickingUtils::ViewportCameraAreaDetails. It keeps
    this object alive while it is held.
    """
    #  reads the data member Qt3DCore::QNodeId
    #      Qt3DRender::Render::PickingUtils::ViewportCameraAreaDetails::
    #      cameraId
    address = self.uglySide.call(
        'ritual_get_10Qt3DRender6Render12PickingUtils25ViewportCameraAreaDe'
        'tails8cameraId',
    )
    return Qt3DCore.QNodeId._cuteInside(address, self)

  @viewportNodeId.GET
  def _getViewportNodeId(self) -> Qt3DCore.QNodeId:
    """
    Reads Qt's data member 'Qt3DCore::QNodeId
    Qt3DRender::Render::PickingUtils::ViewportCameraAreaDetails::viewportNodeId'
    in place: what it gives stands for the member itself, and a change made
    through it changes this
    Qt3DRender::Render::PickingUtils::ViewportCameraAreaDetails. It keeps
    this object alive while it is held.
    """
    #  reads the data member Qt3DCore::QNodeId
    #      Qt3DRender::Render::PickingUtils::ViewportCameraAreaDetails::
    #      viewportNodeId
    address = self.uglySide.call(
        'ritual_get_10Qt3DRender6Render12PickingUtils25ViewportCameraAreaDe'
        'tails14viewportNodeId',
    )
    return Qt3DCore.QNodeId._cuteInside(address, self)

  @viewport.GET
  def _getViewport(self) -> QRectF:
    """
    Reads Qt's data member 'QRectF
    Qt3DRender::Render::PickingUtils::ViewportCameraAreaDetails::viewport' in
    place: what it gives stands for the member itself, and a change made
    through it changes this
    Qt3DRender::Render::PickingUtils::ViewportCameraAreaDetails. It keeps
    this object alive while it is held.
    """
    #  reads the data member QRectF
    #      Qt3DRender::Render::PickingUtils::ViewportCameraAreaDetails::
    #      viewport
    address = self.uglySide.call(
        'ritual_get_10Qt3DRender6Render12PickingUtils25ViewportCameraAreaDe'
        'tails8viewport',
    )
    from ..QtCore import QRectF
    return QRectF._cuteInside(address, self)

  @area.GET
  def _getArea(self) -> QSize:
    """
    Reads Qt's data member 'QSize
    Qt3DRender::Render::PickingUtils::ViewportCameraAreaDetails::area' in
    place: what it gives stands for the member itself, and a change made
    through it changes this
    Qt3DRender::Render::PickingUtils::ViewportCameraAreaDetails. It keeps
    this object alive while it is held.
    """
    #  reads the data member QSize
    #      Qt3DRender::Render::PickingUtils::ViewportCameraAreaDetails::area
    address = self.uglySide.call(
        'ritual_get_10Qt3DRender6Render12PickingUtils25ViewportCameraAreaDe'
        'tails4area',
    )
    from ..QtCore import QSize
    return QSize._cuteInside(address, self)

  @surface.GET
  def _getSurface(self) -> Optional[QSurface]:
    """
    Reads Qt's data member 'QSurface *
    Qt3DRender::Render::PickingUtils::ViewportCameraAreaDetails::surface'.
    """
    #  reads the data member QSurface *
    #      Qt3DRender::Render::PickingUtils::ViewportCameraAreaDetails::
    #      surface
    address = self.uglySide.call(
        'ritual_get_10Qt3DRender6Render12PickingUtils25ViewportCameraAreaDe'
        'tails7surface',
    )
    from ..QtGui import QSurface
    return QSurface._cuteAt(address)

  @layersFilters.GET
  def _getLayersFilters(self) -> QList[Qt3DCore.QNodeId]:
    """
    Reads Qt's data member 'Qt3DCore::QNodeIdVector
    Qt3DRender::Render::PickingUtils::ViewportCameraAreaDetails::layersFilters'
    in place: what it gives stands for the member itself, and a change made
    through it changes this
    Qt3DRender::Render::PickingUtils::ViewportCameraAreaDetails. It keeps
    this object alive while it is held.
    """
    #  reads the data member Qt3DCore::QNodeIdVector
    #      Qt3DRender::Render::PickingUtils::ViewportCameraAreaDetails::
    #      layersFilters
    address = self.uglySide.call(
        'ritual_get_10Qt3DRender6Render12PickingUtils25ViewportCameraAreaDe'
        'tails13layersFilters',
    )
    return QList[Qt3DCore.QNodeId]._cuteInside(address, self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @cameraId.SET
  def _setCameraId(self, value: Qt3DCore.QNodeId) -> None:
    """
    Writes Qt's data member 'Qt3DCore::QNodeId
    Qt3DRender::Render::PickingUtils::ViewportCameraAreaDetails::cameraId'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, Qt3DCore.QNodeId):
      raise TypeException('cameraId', value, Qt3DCore.QNodeId)
    #  writes the data member Qt3DCore::QNodeId
    #      Qt3DRender::Render::PickingUtils::ViewportCameraAreaDetails::
    #      cameraId
    self.uglySide.call(
        'ritual_set_10Qt3DRender6Render12PickingUtils25ViewportCameraAreaDe'
        'tails8cameraId',
        self._valueOf(value),
    )

  @viewportNodeId.SET
  def _setViewportNodeId(self, value: Qt3DCore.QNodeId) -> None:
    """
    Writes Qt's data member 'Qt3DCore::QNodeId
    Qt3DRender::Render::PickingUtils::ViewportCameraAreaDetails::viewportNodeId'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, Qt3DCore.QNodeId):
      raise TypeException('viewportNodeId', value, Qt3DCore.QNodeId)
    #  writes the data member Qt3DCore::QNodeId
    #      Qt3DRender::Render::PickingUtils::ViewportCameraAreaDetails::
    #      viewportNodeId
    self.uglySide.call(
        'ritual_set_10Qt3DRender6Render12PickingUtils25ViewportCameraAreaDe'
        'tails14viewportNodeId',
        self._valueOf(value),
    )

  @viewport.SET
  def _setViewport(self, value: QRectF) -> None:
    """
    Writes Qt's data member 'QRectF
    Qt3DRender::Render::PickingUtils::ViewportCameraAreaDetails::viewport'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QRectF
    if not isinstance(value, QRectF):
      raise TypeException('viewport', value, QRectF)
    #  writes the data member QRectF
    #      Qt3DRender::Render::PickingUtils::ViewportCameraAreaDetails::
    #      viewport
    self.uglySide.call(
        'ritual_set_10Qt3DRender6Render12PickingUtils25ViewportCameraAreaDe'
        'tails8viewport',
        self._valueOf(value),
    )

  @area.SET
  def _setArea(self, value: QSize) -> None:
    """
    Writes Qt's data member 'QSize
    Qt3DRender::Render::PickingUtils::ViewportCameraAreaDetails::area'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QSize
    if not isinstance(value, QSize):
      raise TypeException('area', value, QSize)
    #  writes the data member QSize
    #      Qt3DRender::Render::PickingUtils::ViewportCameraAreaDetails::area
    self.uglySide.call(
        'ritual_set_10Qt3DRender6Render12PickingUtils25ViewportCameraAreaDe'
        'tails4area',
        self._valueOf(value),
    )

  @surface.SET
  def _setSurface(self, value: QSurface) -> None:
    """
    Writes Qt's data member 'QSurface *
    Qt3DRender::Render::PickingUtils::ViewportCameraAreaDetails::surface'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QSurface
    if not isinstance(value, (QSurface, NoneType)):
      raise TypeException('surface', value, QSurface, NoneType)
    #  writes the data member QSurface *
    #      Qt3DRender::Render::PickingUtils::ViewportCameraAreaDetails::
    #      surface
    self.uglySide.call(
        'ritual_set_10Qt3DRender6Render12PickingUtils25ViewportCameraAreaDe'
        'tails7surface',
        self._addressOf(value, 'QSurface'),
    )

  @layersFilters.SET
  def _setLayersFilters(self, value: QList[Qt3DCore.QNodeId]) -> None:
    """
    Writes Qt's data member 'Qt3DCore::QNodeIdVector
    Qt3DRender::Render::PickingUtils::ViewportCameraAreaDetails::layersFilters'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList[Qt3DCore.QNodeId](value)
    if not isinstance(value, QList[Qt3DCore.QNodeId]):
      raise TypeException('layersFilters', value, QList[Qt3DCore.QNodeId])
    #  writes the data member Qt3DCore::QNodeIdVector
    #      Qt3DRender::Render::PickingUtils::ViewportCameraAreaDetails::
    #      layersFilters
    self.uglySide.call(
        'ritual_set_10Qt3DRender6Render12PickingUtils25ViewportCameraAreaDe'
        'tails13layersFilters',
        self._valueOf(value),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> ViewportCameraAreaDetails:
    """
    Gives a new Qt3DRender::Render::PickingUtils::ViewportCameraAreaDetails
    made by Qt's copy constructor: a C++
    Qt3DRender::Render::PickingUtils::ViewportCameraAreaDetails of its own,
    which Python owns, holding what this one holds.
    """
    return ViewportCameraAreaDetails(self)

  def __deepcopy__(self, memo: dict) -> ViewportCameraAreaDetails:
    """As '__copy__': C++ copies a Qt3DRender::Render::PickingUtils::ViewportCameraAreaDetails whole."""
    return ViewportCameraAreaDetails(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'Qt3DRender::Render::PickingUtils::ViewportCameraAreaDetails::
    ViewportCameraAreaDetails()', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-pickingutils-viewportcameraareadetails.html
    """
    #  Qt3DRender::Render::PickingUtils::ViewportCameraAreaDetails::
    #      ViewportCameraAreaDetails()
    self._noteCreation(ViewportCameraAreaDetails, lambda: Rituals.callFrom(
        'Qt3DRender',
        'ritual_ZN10Qt3DRender6Render12PickingUtils25ViewportCameraAreaDeta'
        'ilsC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: ViewportCameraAreaDetails) -> None:
    """
    Notes what was given, for Qt's
    'Qt3DRender::Render::PickingUtils::ViewportCameraAreaDetails::
    ViewportCameraAreaDetails(const
    Qt3DRender::Render::PickingUtils::ViewportCameraAreaDetails &other)',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-pickingutils-viewportcameraareadetails.html

    Parameters
    ----------

    other : ViewportCameraAreaDetails
      Passed on as a value: Qt reads the C++
      Qt3DRender::Render::PickingUtils::ViewportCameraAreaDetails, which
      stays Python's own.
    """
    #  Qt3DRender::Render::PickingUtils::ViewportCameraAreaDetails::
    #      ViewportCameraAreaDetails(const
    #      Qt3DRender::Render::PickingUtils::ViewportCameraAreaDetails
    #      &other)
    self._noteCreation(ViewportCameraAreaDetails, lambda: Rituals.callFrom(
        'Qt3DRender',
        'ritual_ZN10Qt3DRender6Render12PickingUtils25ViewportCameraAreaDeta'
        'ilsC1ERKS2_',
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
