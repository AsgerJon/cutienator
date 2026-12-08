"""
QGeoProjectionWebMercator binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtLocation/6.12.0/QtLocation/private/qgeoprojection_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means QGeoProjectionWebMercator to be private: it declares the class in
#  a header it calls private. cutienator does not care. Qt hands objects of
#  the class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

import ctypes
from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals
from ..QtCore import QList
from . import QGeoProjection

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Tuple

  from ..QtCore import QPointF, QRectF, QSize
  from ..QtGui import QMatrix4x4
  from ..QtPositioning import QDoubleVector2D, QDoubleVector3D
  from ..QtPositioning import QGeoCoordinate, QGeoShape
  from . import QGeoCameraData
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QDoubleVector2D = WAIT['QDoubleVector2D']
  QGeoCameraData = WAIT['QGeoCameraData']
  QGeoCoordinate = WAIT['QGeoCoordinate']
  QPointF = WAIT['QPointF']
  QRectF = WAIT['QRectF']
  QSize = WAIT['QSize']


class QGeoProjectionWebMercator(QGeoProjection):
  """
  The cute side of Qt's QGeoProjectionWebMercator: a plain Python object
  standing in front of one C++ QGeoProjectionWebMercator.

  It is built on the cute 'QGeoProjection', as Qt's QGeoProjectionWebMercator
  is built on Qt's QGeoProjection, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QGeoProjectionWebMercator that has a ritual and that
  Python can call so far, 37 names in all: 'minimumZoom',
  'projectionTransformation', 'projectionTransformation_centered',
  'qsgTransform', 'centerMercator', 'maximumCenterLatitudeAtZoom',
  'minimumCenterLatitudeAtZoom', 'setVisibleArea', 'setViewportSize',
  'setCameraData', 'cameraData', 'itemPositionToCoordinate',
  'coordinateToItemPosition', 'projectionGroup', 'datum', 'projectionType',
  'anchorCoordinateToPoint', 'setBearing', 'visibleRegion', 'mapWidth',
  'mapHeight', 'geoToMapProjection', 'mapProjectionToGeo',
  'projectionWrapFactor', 'wrapMapProjection', 'unwrapMapProjection',
  'wrappedMapProjectionToItemPosition', 'itemPositionToWrappedMapProjection',
  'geoToWrappedMapProjection', 'wrappedMapProjectionToGeo',
  'quickItemTransformation', 'isProjectable', 'visibleGeometry',
  'visibleGeometryExpanded', 'projectableGeometry', 'setupCamera',
  'updateVisibleRegion'. It can be made from Python, in 1 way; see
  '__init__'. The data members of Qt's QGeoProjectionWebMercator that Python
  can read are attributes, 44 in all: 'm_cameraData', 'm_mapEdgeSize',
  'm_minimumZoom', 'm_cameraCenterXMercator', 'm_cameraCenterYMercator',
  'm_viewportWidth', 'm_viewportHeight', 'm_1_viewportWidth',
  'm_1_viewportHeight', 'm_cameraMatrix', 'm_cameraMatrix0',
  'm_transformation', 'm_transformation0', 'm_quickItemTransformation',
  'm_eye', 'm_up', 'm_center', 'm_view', 'm_viewNormalized', 'm_side',
  'm_centerNearPlane', 'm_sideLengthPixels', 'm_aperture', 'm_nearPlane',
  'm_farPlane', 'm_halfWidth', 'm_halfHeight', 'm_minimumUnprojectableY',
  'm_verticalEstateToSkip', 'm_centerMercator', 'm_eyeMercator',
  'm_eyeMercator0', 'm_viewMercator', 'm_upMercator', 'm_sideMercator',
  'm_centerNearPlaneMercator', 'm_nearPlaneMercator',
  'm_nearPlaneMapIntersection', 'm_visibleRegion', 'm_visibleRegionExpanded',
  'm_projectableRegion', 'm_visibleRegionDirty', 'm_qsgTransform',
  'm_visibleArea'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QGeoProjectionWebMercator::~QGeoProjectionWebMercator()': the
    destructor: Python never removes a C++ QGeoProjectionWebMercator.
  - Qt's 'QPair<QGeoCoordinate, qreal>
    QGeoProjectionWebMercator::fitViewportToGeoRectangle(const QGeoRectangle
    &rectangle, const QMargins &margins) const': gives a type Python has no
    way to take yet.

  What has no ritual
  ------------------

  4 of the 44 functions Qt declares: 2 forbidden; 1 Qt's library has no name
  for it, and its code in Qt's source does not compile apart from its file; 1
  leans on 'QGeoProjectionWebMercator.

  What to expect
  --------------

  - The C++ QGeoProjectionWebMercator is created at the first use, not by
    'QGeoProjectionWebMercator(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QGeoProjectionWebMercator.
  - Each name of Qt's QGeoProjectionWebMercator that has no cute function
    yet, 'fitViewportToGeoRectangle', 'viewportToWrappedMapProjection', holds
    a function that raises 'NotImplementedError', and its docstring says why.
  """

  #  The classes Qt writes inside QGeoProjectionWebMercator, each a class in
  #  here as in C++.

  class Line2D(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QGeoProjectionWebMercator::Line2D: a plain Python
    object standing in front of one C++ QGeoProjectionWebMercator::Line2D.

    C++ hands a QGeoProjectionWebMercator::Line2D around as a copy, so every
    C++ QGeoProjectionWebMercator::Line2D behind a cute one is Python's own:
    it is removed, by the ritual named in '__delete_ritual__', when the cute
    object goes.

    What exists
    -----------

    Every function of Qt's QGeoProjectionWebMercator::Line2D that has a
    ritual and that Python can call so far, 1 name in all: 'isValid'. It can
    be made from Python, in 3 ways; see '__init__'. The data members of Qt's
    QGeoProjectionWebMercator::Line2D that Python can read are attributes, 2
    in all: 'm_point', 'm_direction'; see the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QGeoProjectionWebMercator::Line2D::~Line2D()': the destructor:
      Python removes its C++ QGeoProjectionWebMercator::Line2D by it, and has
      no other use for it.

    What to expect
    --------------

    - The C++ QGeoProjectionWebMercator::Line2D is created at the first use,
      not by 'QGeoProjectionWebMercator::Line2D(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QGeoProjectionWebMercator::Line2D back gives a copy
      the ritual made for Python, in a new cute
      QGeoProjectionWebMercator::Line2D.
    """

    #  The cute classes this class names and is not built on. Each waits
    #  until it is made; see 'WAIT'. A type checker reads the imports at the
    #  top of the file instead.
    if not TYPE_CHECKING:
      QDoubleVector2D = WAIT['QDoubleVector2D']

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QGeoProjectionWebMercator::Line2D'

    #  Qt's '~QGeoProjectionWebMercator::Line2D()'. Naming it makes this a
    #  value class: Python owns every C++ QGeoProjectionWebMercator::Line2D
    #  behind a cute one, and removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN25QGeoProjectionWebMercator6Line2DD1Ev'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QGeoProjectionWebMercator::Line2D, each read
    #  and written by rituals of its own. A member that is a value of a class
    #  is read in place: what reading it gives stands for the member itself,
    #  so a change made through it changes this object, as in C++. One that
    #  cannot be changed has no function writing it, and writing it is
    #  refused.
    m_point = Field()
    m_direction = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @m_point.GET
    def _getM_point(self) -> QDoubleVector2D:
      """
      Reads Qt's data member 'QDoubleVector2D
      QGeoProjectionWebMercator::Line2D::m_point' in place: what it gives
      stands for the member itself, and a change made through it changes this
      QGeoProjectionWebMercator::Line2D. It keeps this object alive while it
      is held.
      """
      #  reads the data member QDoubleVector2D
      #      QGeoProjectionWebMercator::Line2D::m_point
      address = self.uglySide.call(
          'ritual_get_25QGeoProjectionWebMercator6Line2D7m_point',
      )
      from ..QtPositioning import QDoubleVector2D
      return QDoubleVector2D._cuteInside(address, self)

    @m_direction.GET
    def _getM_direction(self) -> QDoubleVector2D:
      """
      Reads Qt's data member 'QDoubleVector2D
      QGeoProjectionWebMercator::Line2D::m_direction' in place: what it gives
      stands for the member itself, and a change made through it changes this
      QGeoProjectionWebMercator::Line2D. It keeps this object alive while it
      is held.
      """
      #  reads the data member QDoubleVector2D
      #      QGeoProjectionWebMercator::Line2D::m_direction
      address = self.uglySide.call(
          'ritual_get_25QGeoProjectionWebMercator6Line2D11m_direction',
      )
      from ..QtPositioning import QDoubleVector2D
      return QDoubleVector2D._cuteInside(address, self)

    def isValid(self) -> bool:
      """
      Calls Qt's 'bool QGeoProjectionWebMercator::Line2D::isValid() const'.

      Qt's own words:
      https://doc.qt.io/qt-6/qgeoprojectionwebmercator-line2d.html#isValid
      """
      #  bool QGeoProjectionWebMercator::Line2D::isValid() const
      return self.uglySide.call(
          'ritual_ZNK25QGeoProjectionWebMercator6Line2D7isValidEv',
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @m_point.SET
    def _setM_point(self, value: QDoubleVector2D) -> None:
      """
      Writes Qt's data member 'QDoubleVector2D
      QGeoProjectionWebMercator::Line2D::m_point'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      from ..QtPositioning import QDoubleVector2D
      if not isinstance(value, QDoubleVector2D):
        raise TypeException('m_point', value, QDoubleVector2D)
      #  writes the data member QDoubleVector2D
      #      QGeoProjectionWebMercator::Line2D::m_point
      self.uglySide.call(
          'ritual_set_25QGeoProjectionWebMercator6Line2D7m_point',
          self._valueOf(value),
      )

    @m_direction.SET
    def _setM_direction(self, value: QDoubleVector2D) -> None:
      """
      Writes Qt's data member 'QDoubleVector2D
      QGeoProjectionWebMercator::Line2D::m_direction'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      from ..QtPositioning import QDoubleVector2D
      if not isinstance(value, QDoubleVector2D):
        raise TypeException('m_direction', value, QDoubleVector2D)
      #  writes the data member QDoubleVector2D
      #      QGeoProjectionWebMercator::Line2D::m_direction
      self.uglySide.call(
          'ritual_set_25QGeoProjectionWebMercator6Line2D11m_direction',
          self._valueOf(value),
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> Line2D:
      """
      Gives a new QGeoProjectionWebMercator::Line2D made by Qt's copy
      constructor: a C++ QGeoProjectionWebMercator::Line2D of its own, which
      Python owns, holding what this one holds.
      """
      return QGeoProjectionWebMercator.Line2D(self)

    def __deepcopy__(self, memo: dict) -> Line2D:
      """As '__copy__': C++ copies a QGeoProjectionWebMercator::Line2D whole."""
      return QGeoProjectionWebMercator.Line2D(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QGeoProjectionWebMercator::Line2D::Line2D()', which is called at the
      first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qgeoprojectionwebmercator-line2d.html#Line2D
      """
      #  QGeoProjectionWebMercator::Line2D::Line2D()
      self._noteCreation(
          QGeoProjectionWebMercator.Line2D, lambda: Rituals.callFrom(
              'QtLocation',
              'ritual_ZN25QGeoProjectionWebMercator6Line2DC1Ev',
          ))

    @overload(QDoubleVector2D, QDoubleVector2D)
    def __init__(
        self,
        linePoint: QDoubleVector2D,
        lineDirection: QDoubleVector2D,
    ) -> None:
      """
      Notes what was given, for Qt's
      'QGeoProjectionWebMercator::Line2D::Line2D(const QDoubleVector2D
      &linePoint, const QDoubleVector2D &lineDirection)', which is called at
      the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qgeoprojectionwebmercator-line2d.html#Line2D

      Parameters
      ----------

      linePoint : QDoubleVector2D
        Passed on as a value: Qt reads the C++ QDoubleVector2D, which stays
        Python's own.

      lineDirection : QDoubleVector2D
        Passed on as a value: Qt reads the C++ QDoubleVector2D, which stays
        Python's own.
      """
      #  QGeoProjectionWebMercator::Line2D::Line2D(const QDoubleVector2D
      #      &linePoint, const QDoubleVector2D &lineDirection)
      self._noteCreation(
          QGeoProjectionWebMercator.Line2D, lambda: Rituals.callFrom(
              'QtLocation',
              'ritual_ZN25QGeoProjectionWebMercator6Line2DC1ERK15QDoubleVec'
              'tor2DS3_',
              self._valueOf(linePoint), self._valueOf(lineDirection),
          ))

    @overload(THIS)
    def __init__(self, other: QGeoProjectionWebMercator.Line2D) -> None:
      """
      Notes what was given, for Qt's
      'QGeoProjectionWebMercator::Line2D::Line2D(const
      QGeoProjectionWebMercator::Line2D &other)', which is called at the
      first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qgeoprojectionwebmercator-line2d.html#Line2D

      Parameters
      ----------

      other : QGeoProjectionWebMercator.Line2D
        Passed on as a value: Qt reads the C++
        QGeoProjectionWebMercator::Line2D, which stays Python's own.
      """
      #  QGeoProjectionWebMercator::Line2D::Line2D(const
      #      QGeoProjectionWebMercator::Line2D &other)
      self._noteCreation(
          QGeoProjectionWebMercator.Line2D, lambda: Rituals.callFrom(
              'QtLocation',
              'ritual_ZN25QGeoProjectionWebMercator6Line2DC1ERKS0_',
              self._valueOf(other),
          ))

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  DOMAIN SPECIFIC  # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  OPTIONAL METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  REQUIRED METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  PARENT METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  PUBLIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  class Plane(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QGeoProjectionWebMercator::Plane: a plain Python
    object standing in front of one C++ QGeoProjectionWebMercator::Plane.

    C++ hands a QGeoProjectionWebMercator::Plane around as a copy, so every
    C++ QGeoProjectionWebMercator::Plane behind a cute one is Python's own:
    it is removed, by the ritual named in '__delete_ritual__', when the cute
    object goes.

    What exists
    -----------

    Every function of Qt's QGeoProjectionWebMercator::Plane that has a ritual
    and that Python can call so far, 2 names in all: 'lineIntersection',
    'isValid'. It can be made from Python, in 3 ways; see '__init__'. The
    data members of Qt's QGeoProjectionWebMercator::Plane that Python can
    read are attributes, 2 in all: 'm_point', 'm_normal'; see the section
    'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QGeoProjectionWebMercator::Plane::~Plane()': the destructor:
      Python removes its C++ QGeoProjectionWebMercator::Plane by it, and has
      no other use for it.

    What has no ritual
    ------------------

    1 of the 8 functions Qt declares: 1 Qt's library has no name for it, and
    its code in Qt's source does not compile apart from its file.

    What to expect
    --------------

    - The C++ QGeoProjectionWebMercator::Plane is created at the first use,
      not by 'QGeoProjectionWebMercator::Plane(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QGeoProjectionWebMercator::Plane back gives a copy
      the ritual made for Python, in a new cute
      QGeoProjectionWebMercator::Plane.
    - Each name of Qt's QGeoProjectionWebMercator::Plane that has no cute
      function yet, 'planeXYIntersection', holds a function that raises
      'NotImplementedError', and its docstring says why.
    """

    #  The cute classes this class names and is not built on. Each waits
    #  until it is made; see 'WAIT'. A type checker reads the imports at the
    #  top of the file instead.
    if not TYPE_CHECKING:
      QDoubleVector3D = WAIT['QDoubleVector3D']

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QGeoProjectionWebMercator::Plane'

    #  Qt's '~QGeoProjectionWebMercator::Plane()'. Naming it makes this a
    #  value class: Python owns every C++ QGeoProjectionWebMercator::Plane
    #  behind a cute one, and removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN25QGeoProjectionWebMercator5PlaneD1Ev'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QGeoProjectionWebMercator::Plane, each read
    #  and written by rituals of its own. A member that is a value of a class
    #  is read in place: what reading it gives stands for the member itself,
    #  so a change made through it changes this object, as in C++. One that
    #  cannot be changed has no function writing it, and writing it is
    #  refused.
    m_point = Field()
    m_normal = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @m_point.GET
    def _getM_point(self) -> QDoubleVector3D:
      """
      Reads Qt's data member 'QDoubleVector3D
      QGeoProjectionWebMercator::Plane::m_point' in place: what it gives
      stands for the member itself, and a change made through it changes this
      QGeoProjectionWebMercator::Plane. It keeps this object alive while it
      is held.
      """
      #  reads the data member QDoubleVector3D
      #      QGeoProjectionWebMercator::Plane::m_point
      address = self.uglySide.call(
          'ritual_get_25QGeoProjectionWebMercator5Plane7m_point',
      )
      from ..QtPositioning import QDoubleVector3D
      return QDoubleVector3D._cuteInside(address, self)

    @m_normal.GET
    def _getM_normal(self) -> QDoubleVector3D:
      """
      Reads Qt's data member 'QDoubleVector3D
      QGeoProjectionWebMercator::Plane::m_normal' in place: what it gives
      stands for the member itself, and a change made through it changes this
      QGeoProjectionWebMercator::Plane. It keeps this object alive while it
      is held.
      """
      #  reads the data member QDoubleVector3D
      #      QGeoProjectionWebMercator::Plane::m_normal
      address = self.uglySide.call(
          'ritual_get_25QGeoProjectionWebMercator5Plane8m_normal',
      )
      from ..QtPositioning import QDoubleVector3D
      return QDoubleVector3D._cuteInside(address, self)

    @overload(QDoubleVector3D, QDoubleVector3D)
    def lineIntersection(
        self,
        linePoint: QDoubleVector3D,
        lineDirection: QDoubleVector3D,
    ) -> QDoubleVector3D:
      """
      Calls Qt's 'QDoubleVector3D
      QGeoProjectionWebMercator::Plane::lineIntersection(const
      QDoubleVector3D &linePoint, const QDoubleVector3D &lineDirection)
      const'.

      Qt's own words:
      https://doc.qt.io/qt-6/qgeoprojectionwebmercator-plane.html

      Parameters
      ----------

      linePoint : QDoubleVector3D
        Passed on as a value: Qt reads the C++ QDoubleVector3D, which stays
        Python's own.

      lineDirection : QDoubleVector3D
        Passed on as a value: Qt reads the C++ QDoubleVector3D, which stays
        Python's own.

      Returns
      -------

      QDoubleVector3D
        A new cute QDoubleVector3D around the copy Qt gave back. Python owns
        it.
      """
      #  QDoubleVector3D
      #      QGeoProjectionWebMercator::Plane::lineIntersection(const
      #      QDoubleVector3D &linePoint, const QDoubleVector3D
      #      &lineDirection) const
      address = self.uglySide.call(
          'ritual_ZNK25QGeoProjectionWebMercator5Plane16lineIntersectionERK'
          '15QDoubleVector3DS3_',
          self._valueOf(linePoint), self._valueOf(lineDirection),
      )
      from ..QtPositioning import QDoubleVector3D
      return QDoubleVector3D._cuteOwning(address)

    @overload(QDoubleVector3D, QDoubleVector3D, float)
    def lineIntersection(
        self,
        linePoint: QDoubleVector3D,
        lineDirection: QDoubleVector3D,
        s: float,
    ) -> Tuple[QDoubleVector3D, float]:
      """
      Calls Qt's 'QDoubleVector3D
      QGeoProjectionWebMercator::Plane::lineIntersection(const
      QDoubleVector3D &linePoint, const QDoubleVector3D &lineDirection,
      double &s) const'.

      Qt's own words:
      https://doc.qt.io/qt-6/qgeoprojectionwebmercator-plane.html

      Parameters
      ----------

      linePoint : QDoubleVector3D
        Passed on as a value: Qt reads the C++ QDoubleVector3D, which stays
        Python's own.

      lineDirection : QDoubleVector3D
        Passed on as a value: Qt reads the C++ QDoubleVector3D, which stays
        Python's own.

      s : float
        Qt reads it and may change it: the number as Qt left it is given back
        after the result.

      Returns
      -------

      Tuple[QDoubleVector3D, float]
        A new cute QDoubleVector3D around the copy Qt gave back. Python owns
        it. Then what Qt left in 's'.
      """
      #  QDoubleVector3D
      #      QGeoProjectionWebMercator::Plane::lineIntersection(const
      #      QDoubleVector3D &linePoint, const QDoubleVector3D
      #      &lineDirection, double &s) const
      s = ctypes.c_double(s)
      address = self.uglySide.call(
          'ritual_ZNK25QGeoProjectionWebMercator5Plane16lineIntersectionERK'
          '15QDoubleVector3DS3_Rd',
          self._valueOf(linePoint), self._valueOf(lineDirection),
          ctypes.addressof(s),
      )
      from ..QtPositioning import QDoubleVector3D
      given = QDoubleVector3D._cuteOwning(address)
      return given, s.value

    def isValid(self) -> bool:
      """
      Calls Qt's 'bool QGeoProjectionWebMercator::Plane::isValid() const'.

      Qt's own words:
      https://doc.qt.io/qt-6/qgeoprojectionwebmercator-plane.html#isValid
      """
      #  bool QGeoProjectionWebMercator::Plane::isValid() const
      return self.uglySide.call(
          'ritual_ZNK25QGeoProjectionWebMercator5Plane7isValidEv',
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @m_point.SET
    def _setM_point(self, value: QDoubleVector3D) -> None:
      """
      Writes Qt's data member 'QDoubleVector3D
      QGeoProjectionWebMercator::Plane::m_point'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      from ..QtPositioning import QDoubleVector3D
      if not isinstance(value, QDoubleVector3D):
        raise TypeException('m_point', value, QDoubleVector3D)
      #  writes the data member QDoubleVector3D
      #      QGeoProjectionWebMercator::Plane::m_point
      self.uglySide.call(
          'ritual_set_25QGeoProjectionWebMercator5Plane7m_point',
          self._valueOf(value),
      )

    @m_normal.SET
    def _setM_normal(self, value: QDoubleVector3D) -> None:
      """
      Writes Qt's data member 'QDoubleVector3D
      QGeoProjectionWebMercator::Plane::m_normal'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      from ..QtPositioning import QDoubleVector3D
      if not isinstance(value, QDoubleVector3D):
        raise TypeException('m_normal', value, QDoubleVector3D)
      #  writes the data member QDoubleVector3D
      #      QGeoProjectionWebMercator::Plane::m_normal
      self.uglySide.call(
          'ritual_set_25QGeoProjectionWebMercator5Plane8m_normal',
          self._valueOf(value),
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> Plane:
      """
      Gives a new QGeoProjectionWebMercator::Plane made by Qt's copy
      constructor: a C++ QGeoProjectionWebMercator::Plane of its own, which
      Python owns, holding what this one holds.
      """
      return QGeoProjectionWebMercator.Plane(self)

    def __deepcopy__(self, memo: dict) -> Plane:
      """As '__copy__': C++ copies a QGeoProjectionWebMercator::Plane whole."""
      return QGeoProjectionWebMercator.Plane(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QGeoProjectionWebMercator::Plane::Plane()', which is called at the
      first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qgeoprojectionwebmercator-plane.html#Plane
      """
      #  QGeoProjectionWebMercator::Plane::Plane()
      self._noteCreation(
          QGeoProjectionWebMercator.Plane, lambda: Rituals.callFrom(
              'QtLocation', 'ritual_ZN25QGeoProjectionWebMercator5PlaneC1Ev',
          ))

    @overload(QDoubleVector3D, QDoubleVector3D)
    def __init__(
        self,
        planePoint: QDoubleVector3D,
        planeNormal: QDoubleVector3D,
    ) -> None:
      """
      Notes what was given, for Qt's
      'QGeoProjectionWebMercator::Plane::Plane(const QDoubleVector3D
      &planePoint, const QDoubleVector3D &planeNormal)', which is called at
      the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qgeoprojectionwebmercator-plane.html#Plane

      Parameters
      ----------

      planePoint : QDoubleVector3D
        Passed on as a value: Qt reads the C++ QDoubleVector3D, which stays
        Python's own.

      planeNormal : QDoubleVector3D
        Passed on as a value: Qt reads the C++ QDoubleVector3D, which stays
        Python's own.
      """
      #  QGeoProjectionWebMercator::Plane::Plane(const QDoubleVector3D
      #      &planePoint, const QDoubleVector3D &planeNormal)
      self._noteCreation(
          QGeoProjectionWebMercator.Plane, lambda: Rituals.callFrom(
              'QtLocation',
              'ritual_ZN25QGeoProjectionWebMercator5PlaneC1ERK15QDoubleVect'
              'or3DS3_',
              self._valueOf(planePoint), self._valueOf(planeNormal),
          ))

    @overload(THIS)
    def __init__(self, other: QGeoProjectionWebMercator.Plane) -> None:
      """
      Notes what was given, for Qt's
      'QGeoProjectionWebMercator::Plane::Plane(const
      QGeoProjectionWebMercator::Plane &other)', which is called at the first
      use.

      Qt's own words:
      https://doc.qt.io/qt-6/qgeoprojectionwebmercator-plane.html#Plane

      Parameters
      ----------

      other : QGeoProjectionWebMercator.Plane
        Passed on as a value: Qt reads the C++
        QGeoProjectionWebMercator::Plane, which stays Python's own.
      """
      #  QGeoProjectionWebMercator::Plane::Plane(const
      #      QGeoProjectionWebMercator::Plane &other)
      self._noteCreation(
          QGeoProjectionWebMercator.Plane, lambda: Rituals.callFrom(
              'QtLocation',
              'ritual_ZN25QGeoProjectionWebMercator5PlaneC1ERKS0_',
              self._valueOf(other),
          ))

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  DOMAIN SPECIFIC  # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  OPTIONAL METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  REQUIRED METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  PARENT METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  PUBLIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @staticmethod
    def planeXYIntersection(*__, **_) -> Never:
      """
      Qt's 'Line2D QGeoProjectionWebMercator::Plane::planeXYIntersection()
      const': Qt's library has no name for it, and its code in Qt's source
      does not compile apart from its file: use of undeclared identifier
      'xyNormal'.
      """
      raise NotImplementedError(
          "'QGeoProjectionWebMercator.Plane.planeXYIntersection' has no "
          "cute function yet. Qt's 'Line2D "
          "QGeoProjectionWebMercator::Plane::planeXYIntersection() const': "
          "Qt's library has no name for it, and its code in Qt's source "
          "does not compile apart from its file: use of undeclared "
          "identifier 'xyNormal'.")

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QGeoProjectionWebMercator'

  #  A C++ QGeoProjectionWebMercator Python makes is of a Cute++ class, in
  #  which Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QGeoProjectionWebMercator'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QGeoProjectionWebMercator, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  m_cameraData = Field()
  m_mapEdgeSize = Field()
  m_minimumZoom = Field()
  m_cameraCenterXMercator = Field()
  m_cameraCenterYMercator = Field()
  m_viewportWidth = Field()
  m_viewportHeight = Field()
  m_1_viewportWidth = Field()
  m_1_viewportHeight = Field()
  m_cameraMatrix = Field()
  m_cameraMatrix0 = Field()
  m_transformation = Field()
  m_transformation0 = Field()
  m_quickItemTransformation = Field()
  m_eye = Field()
  m_up = Field()
  m_center = Field()
  m_view = Field()
  m_viewNormalized = Field()
  m_side = Field()
  m_centerNearPlane = Field()
  m_sideLengthPixels = Field()
  m_aperture = Field()
  m_nearPlane = Field()
  m_farPlane = Field()
  m_halfWidth = Field()
  m_halfHeight = Field()
  m_minimumUnprojectableY = Field()
  m_verticalEstateToSkip = Field()
  m_centerMercator = Field()
  m_eyeMercator = Field()
  m_eyeMercator0 = Field()
  m_viewMercator = Field()
  m_upMercator = Field()
  m_sideMercator = Field()
  m_centerNearPlaneMercator = Field()
  m_nearPlaneMercator = Field()
  m_nearPlaneMapIntersection = Field()
  m_visibleRegion = Field()
  m_visibleRegionExpanded = Field()
  m_projectableRegion = Field()
  m_visibleRegionDirty = Field()
  m_qsgTransform = Field()
  m_visibleArea = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_cameraData.GET
  def _getM_cameraData(self) -> QGeoCameraData:
    """
    Reads Qt's data member 'QGeoCameraData
    QGeoProjectionWebMercator::m_cameraData' in place: what it gives stands
    for the member itself, and a change made through it changes this
    QGeoProjectionWebMercator. It keeps this object alive while it is held.
    """
    #  reads the data member QGeoCameraData
    #      QGeoProjectionWebMercator::m_cameraData
    address = self.uglySide.call(
        'ritual_get_25QGeoProjectionWebMercator12m_cameraData',
    )
    from . import QGeoCameraData
    return QGeoCameraData._cuteInside(address, self)

  @m_mapEdgeSize.GET
  def _getM_mapEdgeSize(self) -> float:
    """
    Reads Qt's data member 'double QGeoProjectionWebMercator::m_mapEdgeSize'.
    """
    #  reads the data member double QGeoProjectionWebMercator::m_mapEdgeSize
    return self.uglySide.call(
        'ritual_get_25QGeoProjectionWebMercator13m_mapEdgeSize',
    )

  @m_minimumZoom.GET
  def _getM_minimumZoom(self) -> float:
    """
    Reads Qt's data member 'double QGeoProjectionWebMercator::m_minimumZoom'.
    """
    #  reads the data member double QGeoProjectionWebMercator::m_minimumZoom
    return self.uglySide.call(
        'ritual_get_25QGeoProjectionWebMercator13m_minimumZoom',
    )

  @m_cameraCenterXMercator.GET
  def _getM_cameraCenterXMercator(self) -> float:
    """
    Reads Qt's data member 'double
    QGeoProjectionWebMercator::m_cameraCenterXMercator'.
    """
    #  reads the data member double
    #      QGeoProjectionWebMercator::m_cameraCenterXMercator
    return self.uglySide.call(
        'ritual_get_25QGeoProjectionWebMercator23m_cameraCenterXMercator',
    )

  @m_cameraCenterYMercator.GET
  def _getM_cameraCenterYMercator(self) -> float:
    """
    Reads Qt's data member 'double
    QGeoProjectionWebMercator::m_cameraCenterYMercator'.
    """
    #  reads the data member double
    #      QGeoProjectionWebMercator::m_cameraCenterYMercator
    return self.uglySide.call(
        'ritual_get_25QGeoProjectionWebMercator23m_cameraCenterYMercator',
    )

  @m_viewportWidth.GET
  def _getM_viewportWidth(self) -> float:
    """
    Reads Qt's data member 'double
    QGeoProjectionWebMercator::m_viewportWidth'.
    """
    #  reads the data member double
    #      QGeoProjectionWebMercator::m_viewportWidth
    return self.uglySide.call(
        'ritual_get_25QGeoProjectionWebMercator15m_viewportWidth',
    )

  @m_viewportHeight.GET
  def _getM_viewportHeight(self) -> float:
    """
    Reads Qt's data member 'double
    QGeoProjectionWebMercator::m_viewportHeight'.
    """
    #  reads the data member double
    #      QGeoProjectionWebMercator::m_viewportHeight
    return self.uglySide.call(
        'ritual_get_25QGeoProjectionWebMercator16m_viewportHeight',
    )

  @m_1_viewportWidth.GET
  def _getM_1_viewportWidth(self) -> float:
    """
    Reads Qt's data member 'double
    QGeoProjectionWebMercator::m_1_viewportWidth'.
    """
    #  reads the data member double
    #      QGeoProjectionWebMercator::m_1_viewportWidth
    return self.uglySide.call(
        'ritual_get_25QGeoProjectionWebMercator17m_1_viewportWidth',
    )

  @m_1_viewportHeight.GET
  def _getM_1_viewportHeight(self) -> float:
    """
    Reads Qt's data member 'double
    QGeoProjectionWebMercator::m_1_viewportHeight'.
    """
    #  reads the data member double
    #      QGeoProjectionWebMercator::m_1_viewportHeight
    return self.uglySide.call(
        'ritual_get_25QGeoProjectionWebMercator18m_1_viewportHeight',
    )

  @m_cameraMatrix.GET
  def _getM_cameraMatrix(self) -> QDoubleMatrix4x4:
    """
    Reads Qt's data member 'QDoubleMatrix4x4
    QGeoProjectionWebMercator::m_cameraMatrix' in place: what it gives stands
    for the member itself, and a change made through it changes this
    QGeoProjectionWebMercator. It keeps this object alive while it is held.
    """
    #  reads the data member QDoubleMatrix4x4
    #      QGeoProjectionWebMercator::m_cameraMatrix
    address = self.uglySide.call(
        'ritual_get_25QGeoProjectionWebMercator14m_cameraMatrix',
    )
    from ..QtPositioning import QDoubleMatrix4x4
    return QDoubleMatrix4x4._cuteInside(address, self)

  @m_cameraMatrix0.GET
  def _getM_cameraMatrix0(self) -> QDoubleMatrix4x4:
    """
    Reads Qt's data member 'QDoubleMatrix4x4
    QGeoProjectionWebMercator::m_cameraMatrix0' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QGeoProjectionWebMercator. It keeps this object alive while it is held.
    """
    #  reads the data member QDoubleMatrix4x4
    #      QGeoProjectionWebMercator::m_cameraMatrix0
    address = self.uglySide.call(
        'ritual_get_25QGeoProjectionWebMercator15m_cameraMatrix0',
    )
    from ..QtPositioning import QDoubleMatrix4x4
    return QDoubleMatrix4x4._cuteInside(address, self)

  @m_transformation.GET
  def _getM_transformation(self) -> QDoubleMatrix4x4:
    """
    Reads Qt's data member 'QDoubleMatrix4x4
    QGeoProjectionWebMercator::m_transformation' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QGeoProjectionWebMercator. It keeps this object alive while it is held.
    """
    #  reads the data member QDoubleMatrix4x4
    #      QGeoProjectionWebMercator::m_transformation
    address = self.uglySide.call(
        'ritual_get_25QGeoProjectionWebMercator16m_transformation',
    )
    from ..QtPositioning import QDoubleMatrix4x4
    return QDoubleMatrix4x4._cuteInside(address, self)

  @m_transformation0.GET
  def _getM_transformation0(self) -> QDoubleMatrix4x4:
    """
    Reads Qt's data member 'QDoubleMatrix4x4
    QGeoProjectionWebMercator::m_transformation0' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QGeoProjectionWebMercator. It keeps this object alive while it is held.
    """
    #  reads the data member QDoubleMatrix4x4
    #      QGeoProjectionWebMercator::m_transformation0
    address = self.uglySide.call(
        'ritual_get_25QGeoProjectionWebMercator17m_transformation0',
    )
    from ..QtPositioning import QDoubleMatrix4x4
    return QDoubleMatrix4x4._cuteInside(address, self)

  @m_quickItemTransformation.GET
  def _getM_quickItemTransformation(self) -> QDoubleMatrix4x4:
    """
    Reads Qt's data member 'QDoubleMatrix4x4
    QGeoProjectionWebMercator::m_quickItemTransformation' in place: what it
    gives stands for the member itself, and a change made through it changes
    this QGeoProjectionWebMercator. It keeps this object alive while it is
    held.
    """
    #  reads the data member QDoubleMatrix4x4
    #      QGeoProjectionWebMercator::m_quickItemTransformation
    address = self.uglySide.call(
        'ritual_get_25QGeoProjectionWebMercator25m_quickItemTransformation',
    )
    from ..QtPositioning import QDoubleMatrix4x4
    return QDoubleMatrix4x4._cuteInside(address, self)

  @m_eye.GET
  def _getM_eye(self) -> QDoubleVector3D:
    """
    Reads Qt's data member 'QDoubleVector3D QGeoProjectionWebMercator::m_eye'
    in place: what it gives stands for the member itself, and a change made
    through it changes this QGeoProjectionWebMercator. It keeps this object
    alive while it is held.
    """
    #  reads the data member QDoubleVector3D QGeoProjectionWebMercator::m_eye
    address = self.uglySide.call(
        'ritual_get_25QGeoProjectionWebMercator5m_eye',
    )
    from ..QtPositioning import QDoubleVector3D
    return QDoubleVector3D._cuteInside(address, self)

  @m_up.GET
  def _getM_up(self) -> QDoubleVector3D:
    """
    Reads Qt's data member 'QDoubleVector3D QGeoProjectionWebMercator::m_up'
    in place: what it gives stands for the member itself, and a change made
    through it changes this QGeoProjectionWebMercator. It keeps this object
    alive while it is held.
    """
    #  reads the data member QDoubleVector3D QGeoProjectionWebMercator::m_up
    address = self.uglySide.call(
        'ritual_get_25QGeoProjectionWebMercator4m_up',
    )
    from ..QtPositioning import QDoubleVector3D
    return QDoubleVector3D._cuteInside(address, self)

  @m_center.GET
  def _getM_center(self) -> QDoubleVector3D:
    """
    Reads Qt's data member 'QDoubleVector3D
    QGeoProjectionWebMercator::m_center' in place: what it gives stands for
    the member itself, and a change made through it changes this
    QGeoProjectionWebMercator. It keeps this object alive while it is held.
    """
    #  reads the data member QDoubleVector3D
    #      QGeoProjectionWebMercator::m_center
    address = self.uglySide.call(
        'ritual_get_25QGeoProjectionWebMercator8m_center',
    )
    from ..QtPositioning import QDoubleVector3D
    return QDoubleVector3D._cuteInside(address, self)

  @m_view.GET
  def _getM_view(self) -> QDoubleVector3D:
    """
    Reads Qt's data member 'QDoubleVector3D
    QGeoProjectionWebMercator::m_view' in place: what it gives stands for the
    member itself, and a change made through it changes this
    QGeoProjectionWebMercator. It keeps this object alive while it is held.
    """
    #  reads the data member QDoubleVector3D
    #      QGeoProjectionWebMercator::m_view
    address = self.uglySide.call(
        'ritual_get_25QGeoProjectionWebMercator6m_view',
    )
    from ..QtPositioning import QDoubleVector3D
    return QDoubleVector3D._cuteInside(address, self)

  @m_viewNormalized.GET
  def _getM_viewNormalized(self) -> QDoubleVector3D:
    """
    Reads Qt's data member 'QDoubleVector3D
    QGeoProjectionWebMercator::m_viewNormalized' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QGeoProjectionWebMercator. It keeps this object alive while it is held.
    """
    #  reads the data member QDoubleVector3D
    #      QGeoProjectionWebMercator::m_viewNormalized
    address = self.uglySide.call(
        'ritual_get_25QGeoProjectionWebMercator16m_viewNormalized',
    )
    from ..QtPositioning import QDoubleVector3D
    return QDoubleVector3D._cuteInside(address, self)

  @m_side.GET
  def _getM_side(self) -> QDoubleVector3D:
    """
    Reads Qt's data member 'QDoubleVector3D
    QGeoProjectionWebMercator::m_side' in place: what it gives stands for the
    member itself, and a change made through it changes this
    QGeoProjectionWebMercator. It keeps this object alive while it is held.
    """
    #  reads the data member QDoubleVector3D
    #      QGeoProjectionWebMercator::m_side
    address = self.uglySide.call(
        'ritual_get_25QGeoProjectionWebMercator6m_side',
    )
    from ..QtPositioning import QDoubleVector3D
    return QDoubleVector3D._cuteInside(address, self)

  @m_centerNearPlane.GET
  def _getM_centerNearPlane(self) -> QDoubleVector3D:
    """
    Reads Qt's data member 'QDoubleVector3D
    QGeoProjectionWebMercator::m_centerNearPlane' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QGeoProjectionWebMercator. It keeps this object alive while it is held.
    """
    #  reads the data member QDoubleVector3D
    #      QGeoProjectionWebMercator::m_centerNearPlane
    address = self.uglySide.call(
        'ritual_get_25QGeoProjectionWebMercator17m_centerNearPlane',
    )
    from ..QtPositioning import QDoubleVector3D
    return QDoubleVector3D._cuteInside(address, self)

  @m_sideLengthPixels.GET
  def _getM_sideLengthPixels(self) -> float:
    """
    Reads Qt's data member 'double
    QGeoProjectionWebMercator::m_sideLengthPixels'.
    """
    #  reads the data member double
    #      QGeoProjectionWebMercator::m_sideLengthPixels
    return self.uglySide.call(
        'ritual_get_25QGeoProjectionWebMercator18m_sideLengthPixels',
    )

  @m_aperture.GET
  def _getM_aperture(self) -> float:
    """
    Reads Qt's data member 'double QGeoProjectionWebMercator::m_aperture'.
    """
    #  reads the data member double QGeoProjectionWebMercator::m_aperture
    return self.uglySide.call(
        'ritual_get_25QGeoProjectionWebMercator10m_aperture',
    )

  @m_nearPlane.GET
  def _getM_nearPlane(self) -> float:
    """
    Reads Qt's data member 'double QGeoProjectionWebMercator::m_nearPlane'.
    """
    #  reads the data member double QGeoProjectionWebMercator::m_nearPlane
    return self.uglySide.call(
        'ritual_get_25QGeoProjectionWebMercator11m_nearPlane',
    )

  @m_farPlane.GET
  def _getM_farPlane(self) -> float:
    """
    Reads Qt's data member 'double QGeoProjectionWebMercator::m_farPlane'.
    """
    #  reads the data member double QGeoProjectionWebMercator::m_farPlane
    return self.uglySide.call(
        'ritual_get_25QGeoProjectionWebMercator10m_farPlane',
    )

  @m_halfWidth.GET
  def _getM_halfWidth(self) -> float:
    """
    Reads Qt's data member 'double QGeoProjectionWebMercator::m_halfWidth'.
    """
    #  reads the data member double QGeoProjectionWebMercator::m_halfWidth
    return self.uglySide.call(
        'ritual_get_25QGeoProjectionWebMercator11m_halfWidth',
    )

  @m_halfHeight.GET
  def _getM_halfHeight(self) -> float:
    """
    Reads Qt's data member 'double QGeoProjectionWebMercator::m_halfHeight'.
    """
    #  reads the data member double QGeoProjectionWebMercator::m_halfHeight
    return self.uglySide.call(
        'ritual_get_25QGeoProjectionWebMercator12m_halfHeight',
    )

  @m_minimumUnprojectableY.GET
  def _getM_minimumUnprojectableY(self) -> float:
    """
    Reads Qt's data member 'double
    QGeoProjectionWebMercator::m_minimumUnprojectableY'.
    """
    #  reads the data member double
    #      QGeoProjectionWebMercator::m_minimumUnprojectableY
    return self.uglySide.call(
        'ritual_get_25QGeoProjectionWebMercator23m_minimumUnprojectableY',
    )

  @m_verticalEstateToSkip.GET
  def _getM_verticalEstateToSkip(self) -> float:
    """
    Reads Qt's data member 'double
    QGeoProjectionWebMercator::m_verticalEstateToSkip'.
    """
    #  reads the data member double
    #      QGeoProjectionWebMercator::m_verticalEstateToSkip
    return self.uglySide.call(
        'ritual_get_25QGeoProjectionWebMercator22m_verticalEstateToSkip',
    )

  @m_centerMercator.GET
  def _getM_centerMercator(self) -> QDoubleVector3D:
    """
    Reads Qt's data member 'QDoubleVector3D
    QGeoProjectionWebMercator::m_centerMercator' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QGeoProjectionWebMercator. It keeps this object alive while it is held.
    """
    #  reads the data member QDoubleVector3D
    #      QGeoProjectionWebMercator::m_centerMercator
    address = self.uglySide.call(
        'ritual_get_25QGeoProjectionWebMercator16m_centerMercator',
    )
    from ..QtPositioning import QDoubleVector3D
    return QDoubleVector3D._cuteInside(address, self)

  @m_eyeMercator.GET
  def _getM_eyeMercator(self) -> QDoubleVector3D:
    """
    Reads Qt's data member 'QDoubleVector3D
    QGeoProjectionWebMercator::m_eyeMercator' in place: what it gives stands
    for the member itself, and a change made through it changes this
    QGeoProjectionWebMercator. It keeps this object alive while it is held.
    """
    #  reads the data member QDoubleVector3D
    #      QGeoProjectionWebMercator::m_eyeMercator
    address = self.uglySide.call(
        'ritual_get_25QGeoProjectionWebMercator13m_eyeMercator',
    )
    from ..QtPositioning import QDoubleVector3D
    return QDoubleVector3D._cuteInside(address, self)

  @m_eyeMercator0.GET
  def _getM_eyeMercator0(self) -> QDoubleVector3D:
    """
    Reads Qt's data member 'QDoubleVector3D
    QGeoProjectionWebMercator::m_eyeMercator0' in place: what it gives stands
    for the member itself, and a change made through it changes this
    QGeoProjectionWebMercator. It keeps this object alive while it is held.
    """
    #  reads the data member QDoubleVector3D
    #      QGeoProjectionWebMercator::m_eyeMercator0
    address = self.uglySide.call(
        'ritual_get_25QGeoProjectionWebMercator14m_eyeMercator0',
    )
    from ..QtPositioning import QDoubleVector3D
    return QDoubleVector3D._cuteInside(address, self)

  @m_viewMercator.GET
  def _getM_viewMercator(self) -> QDoubleVector3D:
    """
    Reads Qt's data member 'QDoubleVector3D
    QGeoProjectionWebMercator::m_viewMercator' in place: what it gives stands
    for the member itself, and a change made through it changes this
    QGeoProjectionWebMercator. It keeps this object alive while it is held.
    """
    #  reads the data member QDoubleVector3D
    #      QGeoProjectionWebMercator::m_viewMercator
    address = self.uglySide.call(
        'ritual_get_25QGeoProjectionWebMercator14m_viewMercator',
    )
    from ..QtPositioning import QDoubleVector3D
    return QDoubleVector3D._cuteInside(address, self)

  @m_upMercator.GET
  def _getM_upMercator(self) -> QDoubleVector3D:
    """
    Reads Qt's data member 'QDoubleVector3D
    QGeoProjectionWebMercator::m_upMercator' in place: what it gives stands
    for the member itself, and a change made through it changes this
    QGeoProjectionWebMercator. It keeps this object alive while it is held.
    """
    #  reads the data member QDoubleVector3D
    #      QGeoProjectionWebMercator::m_upMercator
    address = self.uglySide.call(
        'ritual_get_25QGeoProjectionWebMercator12m_upMercator',
    )
    from ..QtPositioning import QDoubleVector3D
    return QDoubleVector3D._cuteInside(address, self)

  @m_sideMercator.GET
  def _getM_sideMercator(self) -> QDoubleVector3D:
    """
    Reads Qt's data member 'QDoubleVector3D
    QGeoProjectionWebMercator::m_sideMercator' in place: what it gives stands
    for the member itself, and a change made through it changes this
    QGeoProjectionWebMercator. It keeps this object alive while it is held.
    """
    #  reads the data member QDoubleVector3D
    #      QGeoProjectionWebMercator::m_sideMercator
    address = self.uglySide.call(
        'ritual_get_25QGeoProjectionWebMercator14m_sideMercator',
    )
    from ..QtPositioning import QDoubleVector3D
    return QDoubleVector3D._cuteInside(address, self)

  @m_centerNearPlaneMercator.GET
  def _getM_centerNearPlaneMercator(self) -> QDoubleVector3D:
    """
    Reads Qt's data member 'QDoubleVector3D
    QGeoProjectionWebMercator::m_centerNearPlaneMercator' in place: what it
    gives stands for the member itself, and a change made through it changes
    this QGeoProjectionWebMercator. It keeps this object alive while it is
    held.
    """
    #  reads the data member QDoubleVector3D
    #      QGeoProjectionWebMercator::m_centerNearPlaneMercator
    address = self.uglySide.call(
        'ritual_get_25QGeoProjectionWebMercator25m_centerNearPlaneMercator',
    )
    from ..QtPositioning import QDoubleVector3D
    return QDoubleVector3D._cuteInside(address, self)

  @m_nearPlaneMercator.GET
  def _getM_nearPlaneMercator(self) -> float:
    """
    Reads Qt's data member 'double
    QGeoProjectionWebMercator::m_nearPlaneMercator'.
    """
    #  reads the data member double
    #      QGeoProjectionWebMercator::m_nearPlaneMercator
    return self.uglySide.call(
        'ritual_get_25QGeoProjectionWebMercator19m_nearPlaneMercator',
    )

  @m_nearPlaneMapIntersection.GET
  def _getM_nearPlaneMapIntersection(self) -> Line2D:
    """
    Reads Qt's data member 'QGeoProjectionWebMercator::Line2D
    QGeoProjectionWebMercator::m_nearPlaneMapIntersection' in place: what it
    gives stands for the member itself, and a change made through it changes
    this QGeoProjectionWebMercator. It keeps this object alive while it is
    held.
    """
    #  reads the data member Line2D
    #      QGeoProjectionWebMercator::m_nearPlaneMapIntersection
    address = self.uglySide.call(
        'ritual_get_25QGeoProjectionWebMercator26m_nearPlaneMapIntersection',
    )
    return QGeoProjectionWebMercator.Line2D._cuteInside(address, self)

  @m_visibleRegion.GET
  def _getM_visibleRegion(self) -> QList[QDoubleVector2D]:
    """
    Reads Qt's data member 'QList<QDoubleVector2D>
    QGeoProjectionWebMercator::m_visibleRegion' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QGeoProjectionWebMercator. It keeps this object alive while it is held.
    """
    #  reads the data member QList<QDoubleVector2D>
    #      QGeoProjectionWebMercator::m_visibleRegion
    address = self.uglySide.call(
        'ritual_get_25QGeoProjectionWebMercator15m_visibleRegion',
    )
    from ..QtPositioning import QDoubleVector2D
    return QList[QDoubleVector2D]._cuteInside(address, self)

  @m_visibleRegionExpanded.GET
  def _getM_visibleRegionExpanded(self) -> QList[QDoubleVector2D]:
    """
    Reads Qt's data member 'QList<QDoubleVector2D>
    QGeoProjectionWebMercator::m_visibleRegionExpanded' in place: what it
    gives stands for the member itself, and a change made through it changes
    this QGeoProjectionWebMercator. It keeps this object alive while it is
    held.
    """
    #  reads the data member QList<QDoubleVector2D>
    #      QGeoProjectionWebMercator::m_visibleRegionExpanded
    address = self.uglySide.call(
        'ritual_get_25QGeoProjectionWebMercator23m_visibleRegionExpanded',
    )
    from ..QtPositioning import QDoubleVector2D
    return QList[QDoubleVector2D]._cuteInside(address, self)

  @m_projectableRegion.GET
  def _getM_projectableRegion(self) -> QList[QDoubleVector2D]:
    """
    Reads Qt's data member 'QList<QDoubleVector2D>
    QGeoProjectionWebMercator::m_projectableRegion' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QGeoProjectionWebMercator. It keeps this object alive while it is held.
    """
    #  reads the data member QList<QDoubleVector2D>
    #      QGeoProjectionWebMercator::m_projectableRegion
    address = self.uglySide.call(
        'ritual_get_25QGeoProjectionWebMercator19m_projectableRegion',
    )
    from ..QtPositioning import QDoubleVector2D
    return QList[QDoubleVector2D]._cuteInside(address, self)

  @m_visibleRegionDirty.GET
  def _getM_visibleRegionDirty(self) -> bool:
    """
    Reads Qt's data member 'bool
    QGeoProjectionWebMercator::m_visibleRegionDirty'.
    """
    #  reads the data member bool
    #      QGeoProjectionWebMercator::m_visibleRegionDirty
    return self.uglySide.call(
        'ritual_get_25QGeoProjectionWebMercator20m_visibleRegionDirty',
    )

  @m_qsgTransform.GET
  def _getM_qsgTransform(self) -> QMatrix4x4:
    """
    Reads Qt's data member 'QMatrix4x4
    QGeoProjectionWebMercator::m_qsgTransform' in place: what it gives stands
    for the member itself, and a change made through it changes this
    QGeoProjectionWebMercator. It keeps this object alive while it is held.
    """
    #  reads the data member QMatrix4x4
    #      QGeoProjectionWebMercator::m_qsgTransform
    address = self.uglySide.call(
        'ritual_get_25QGeoProjectionWebMercator14m_qsgTransform',
    )
    from ..QtGui import QMatrix4x4
    return QMatrix4x4._cuteInside(address, self)

  @m_visibleArea.GET
  def _getM_visibleArea(self) -> QRectF:
    """
    Reads Qt's data member 'QRectF QGeoProjectionWebMercator::m_visibleArea'
    in place: what it gives stands for the member itself, and a change made
    through it changes this QGeoProjectionWebMercator. It keeps this object
    alive while it is held.
    """
    #  reads the data member QRectF QGeoProjectionWebMercator::m_visibleArea
    address = self.uglySide.call(
        'ritual_get_25QGeoProjectionWebMercator13m_visibleArea',
    )
    from ..QtCore import QRectF
    return QRectF._cuteInside(address, self)

  def minimumZoom(self) -> float:
    """
    Calls Qt's 'double QGeoProjectionWebMercator::minimumZoom() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgeoprojectionwebmercator.html#minimumZoom
    """
    #  double QGeoProjectionWebMercator::minimumZoom() const
    ritual = 'ritual_ZNK25QGeoProjectionWebMercator11minimumZoomEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK25QGeoProjectionWebMercator11minimumZoomEv'
    return self.uglySide.call(ritual)

  def projectionTransformation(self) -> QMatrix4x4:
    """
    Calls Qt's 'QMatrix4x4
    QGeoProjectionWebMercator::projectionTransformation() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgeoprojectionwebmercator.html

    Returns
    -------

    QMatrix4x4
      A new cute QMatrix4x4 around the copy Qt gave back. Python owns it.
    """
    #  QMatrix4x4 QGeoProjectionWebMercator::projectionTransformation() const
    ritual = (
        'ritual_ZNK25QGeoProjectionWebMercator24projectionTransformationEv')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZNK25QGeoProjectionWebMercator24projectionTransformat'
          'ionEv')
    address = self.uglySide.call(ritual)
    from ..QtGui import QMatrix4x4
    return QMatrix4x4._cuteOwning(address)

  def projectionTransformation_centered(self) -> QMatrix4x4:
    """
    Calls Qt's 'QMatrix4x4
    QGeoProjectionWebMercator::projectionTransformation_centered() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgeoprojectionwebmercator.html

    Returns
    -------

    QMatrix4x4
      A new cute QMatrix4x4 around the copy Qt gave back. Python owns it.
    """
    #  QMatrix4x4
    #      QGeoProjectionWebMercator::projectionTransformation_centered()
    #      const
    ritual = (
        'ritual_ZNK25QGeoProjectionWebMercator33projectionTransformation_ce'
        'nteredEv')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZNK25QGeoProjectionWebMercator33projectionTransformat'
          'ion_centeredEv')
    address = self.uglySide.call(ritual)
    from ..QtGui import QMatrix4x4
    return QMatrix4x4._cuteOwning(address)

  def qsgTransform(self) -> QMatrix4x4:
    """
    Calls Qt's 'const QMatrix4x4 &QGeoProjectionWebMercator::qsgTransform()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgeoprojectionwebmercator.html#qsgTransform

    Returns
    -------

    QMatrix4x4
      A new cute QMatrix4x4 around the copy Qt gave back. Python owns it.
    """
    #  const QMatrix4x4 &QGeoProjectionWebMercator::qsgTransform() const
    ritual = 'ritual_ZNK25QGeoProjectionWebMercator12qsgTransformEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK25QGeoProjectionWebMercator12qsgTransformEv'
    address = self.uglySide.call(ritual)
    from ..QtGui import QMatrix4x4
    return QMatrix4x4._cuteOwning(address)

  def centerMercator(self) -> QDoubleVector3D:
    """
    Calls Qt's 'QDoubleVector3D QGeoProjectionWebMercator::centerMercator()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgeoprojectionwebmercator.html#centerMercator

    Returns
    -------

    QDoubleVector3D
      A new cute QDoubleVector3D around the copy Qt gave back. Python owns
      it.
    """
    #  QDoubleVector3D QGeoProjectionWebMercator::centerMercator() const
    ritual = 'ritual_ZNK25QGeoProjectionWebMercator14centerMercatorEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK25QGeoProjectionWebMercator14centerMercatorEv'
    address = self.uglySide.call(ritual)
    from ..QtPositioning import QDoubleVector3D
    return QDoubleVector3D._cuteOwning(address)

  @overload(QGeoCameraData)
  def maximumCenterLatitudeAtZoom(self, cameraData: QGeoCameraData) -> float:
    """
    Calls Qt's 'double
    QGeoProjectionWebMercator::maximumCenterLatitudeAtZoom(const
    QGeoCameraData &cameraData) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgeoprojectionwebmercator.html

    Parameters
    ----------

    cameraData : QGeoCameraData
      Passed on as a value: Qt reads the C++ QGeoCameraData, which stays
      Python's own.
    """
    #  double QGeoProjectionWebMercator::maximumCenterLatitudeAtZoom(const
    #      QGeoCameraData &cameraData) const
    ritual = (
        'ritual_ZNK25QGeoProjectionWebMercator27maximumCenterLatitudeAtZoom'
        'ERK14QGeoCameraData')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZNK25QGeoProjectionWebMercator27maximumCenterLatitude'
          'AtZoomERK14QGeoCameraData')
    return self.uglySide.call(ritual, self._valueOf(cameraData))

  @overload(QGeoCameraData)
  def minimumCenterLatitudeAtZoom(self, cameraData: QGeoCameraData) -> float:
    """
    Calls Qt's 'double
    QGeoProjectionWebMercator::minimumCenterLatitudeAtZoom(const
    QGeoCameraData &cameraData) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgeoprojectionwebmercator.html

    Parameters
    ----------

    cameraData : QGeoCameraData
      Passed on as a value: Qt reads the C++ QGeoCameraData, which stays
      Python's own.
    """
    #  double QGeoProjectionWebMercator::minimumCenterLatitudeAtZoom(const
    #      QGeoCameraData &cameraData) const
    ritual = (
        'ritual_ZNK25QGeoProjectionWebMercator27minimumCenterLatitudeAtZoom'
        'ERK14QGeoCameraData')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZNK25QGeoProjectionWebMercator27minimumCenterLatitude'
          'AtZoomERK14QGeoCameraData')
    return self.uglySide.call(ritual, self._valueOf(cameraData))

  def cameraData(self) -> QGeoCameraData:
    """
    Calls Qt's 'QGeoCameraData QGeoProjectionWebMercator::cameraData()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgeoprojectionwebmercator.html#cameraData

    Returns
    -------

    QGeoCameraData
      A new cute QGeoCameraData around the copy Qt gave back. Python owns it.
    """
    #  QGeoCameraData QGeoProjectionWebMercator::cameraData() const
    ritual = 'ritual_ZNK25QGeoProjectionWebMercator10cameraDataEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK25QGeoProjectionWebMercator10cameraDataEv'
    address = self.uglySide.call(ritual)
    from . import QGeoCameraData
    return QGeoCameraData._cuteOwning(address)

  @overload(QDoubleVector2D)
  @overload(QDoubleVector2D, bool)
  def itemPositionToCoordinate(
      self,
      pos: QDoubleVector2D,
      clipToViewport: bool = True,
  ) -> QGeoCoordinate:
    """
    Calls Qt's 'QGeoCoordinate
    QGeoProjectionWebMercator::itemPositionToCoordinate(const QDoubleVector2D
    &pos, bool clipToViewport) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgeoprojectionwebmercator.html

    Parameters
    ----------

    pos : QDoubleVector2D
      Passed on as a value: Qt reads the C++ QDoubleVector2D, which stays
      Python's own.

    clipToViewport : bool
      Passed on as it is. May be left out, as in Qt: it is then True.

    Returns
    -------

    QGeoCoordinate
      A new cute QGeoCoordinate around the copy Qt gave back. Python owns it.
    """
    #  QGeoCoordinate
    #      QGeoProjectionWebMercator::itemPositionToCoordinate(const
    #      QDoubleVector2D &pos, bool clipToViewport) const
    ritual = (
        'ritual_ZNK25QGeoProjectionWebMercator24itemPositionToCoordinateERK'
        '15QDoubleVector2Db')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZNK25QGeoProjectionWebMercator24itemPositionToCoordin'
          'ateERK15QDoubleVector2Db')
    address = self.uglySide.call(ritual, self._valueOf(pos), clipToViewport)
    from ..QtPositioning import QGeoCoordinate
    return QGeoCoordinate._cuteOwning(address)

  @overload(QGeoCoordinate)
  @overload(QGeoCoordinate, bool)
  def coordinateToItemPosition(
      self,
      coordinate: QGeoCoordinate,
      clipToViewport: bool = True,
  ) -> QDoubleVector2D:
    """
    Calls Qt's 'QDoubleVector2D
    QGeoProjectionWebMercator::coordinateToItemPosition(const QGeoCoordinate
    &coordinate, bool clipToViewport) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgeoprojectionwebmercator.html

    Parameters
    ----------

    coordinate : QGeoCoordinate
      Passed on as a value: Qt reads the C++ QGeoCoordinate, which stays
      Python's own.

    clipToViewport : bool
      Passed on as it is. May be left out, as in Qt: it is then True.

    Returns
    -------

    QDoubleVector2D
      A new cute QDoubleVector2D around the copy Qt gave back. Python owns
      it.
    """
    #  QDoubleVector2D
    #      QGeoProjectionWebMercator::coordinateToItemPosition(const
    #      QGeoCoordinate &coordinate, bool clipToViewport) const
    ritual = (
        'ritual_ZNK25QGeoProjectionWebMercator24coordinateToItemPositionERK'
        '14QGeoCoordinateb')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZNK25QGeoProjectionWebMercator24coordinateToItemPosit'
          'ionERK14QGeoCoordinateb')
    address = self.uglySide.call(
        ritual, self._valueOf(coordinate), clipToViewport,
    )
    from ..QtPositioning import QDoubleVector2D
    return QDoubleVector2D._cuteOwning(address)

  def projectionGroup(self) -> QGeoProjection.ProjectionGroup:
    """
    Calls Qt's 'QGeoProjection::ProjectionGroup
    QGeoProjectionWebMercator::projectionGroup() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgeoprojectionwebmercator.html#projectionGroup

    Returns
    -------

    QGeoProjection.ProjectionGroup
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that
      'QGeoProjection.ProjectionGroup(number)' gives.
    """
    #  QGeoProjection::ProjectionGroup
    #      QGeoProjectionWebMercator::projectionGroup() const
    ritual = 'ritual_ZNK25QGeoProjectionWebMercator15projectionGroupEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK25QGeoProjectionWebMercator15projectionGroupEv'
    return QGeoProjection.ProjectionGroup(self.uglySide.call(ritual))

  def datum(self) -> QGeoProjection.Datum:
    """
    Calls Qt's 'QGeoProjection::Datum QGeoProjectionWebMercator::datum()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgeoprojectionwebmercator.html#datum

    Returns
    -------

    QGeoProjection.Datum
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that
      'QGeoProjection.Datum(number)' gives.
    """
    #  QGeoProjection::Datum QGeoProjectionWebMercator::datum() const
    ritual = 'ritual_ZNK25QGeoProjectionWebMercator5datumEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK25QGeoProjectionWebMercator5datumEv'
    return QGeoProjection.Datum(self.uglySide.call(ritual))

  def projectionType(self) -> QGeoProjection.ProjectionType:
    """
    Calls Qt's 'QGeoProjection::ProjectionType
    QGeoProjectionWebMercator::projectionType() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgeoprojectionwebmercator.html#projectionType

    Returns
    -------

    QGeoProjection.ProjectionType
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that
      'QGeoProjection.ProjectionType(number)' gives.
    """
    #  QGeoProjection::ProjectionType
    #      QGeoProjectionWebMercator::projectionType() const
    ritual = 'ritual_ZNK25QGeoProjectionWebMercator14projectionTypeEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK25QGeoProjectionWebMercator14projectionTypeEv'
    return QGeoProjection.ProjectionType(self.uglySide.call(ritual))

  @overload(QGeoCoordinate, QPointF)
  def anchorCoordinateToPoint(
      self,
      coordinate: QGeoCoordinate,
      anchorPoint: QPointF,
  ) -> QGeoCoordinate:
    """
    Calls Qt's 'QGeoCoordinate
    QGeoProjectionWebMercator::anchorCoordinateToPoint(const QGeoCoordinate
    &coordinate, const QPointF &anchorPoint) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgeoprojectionwebmercator.html

    Parameters
    ----------

    coordinate : QGeoCoordinate
      Passed on as a value: Qt reads the C++ QGeoCoordinate, which stays
      Python's own.

    anchorPoint : QPointF
      Passed on as a value: Qt reads the C++ QPointF, which stays Python's
      own.

    Returns
    -------

    QGeoCoordinate
      A new cute QGeoCoordinate around the copy Qt gave back. Python owns it.
    """
    #  QGeoCoordinate
    #      QGeoProjectionWebMercator::anchorCoordinateToPoint(const
    #      QGeoCoordinate &coordinate, const QPointF &anchorPoint) const
    ritual = (
        'ritual_ZNK25QGeoProjectionWebMercator23anchorCoordinateToPointERK1'
        '4QGeoCoordinateRK7QPointF')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZNK25QGeoProjectionWebMercator23anchorCoordinateToPoi'
          'ntERK14QGeoCoordinateRK7QPointF')
    address = self.uglySide.call(
        ritual,
        self._valueOf(coordinate), self._valueOf(anchorPoint, 'QPointF'),
    )
    from ..QtPositioning import QGeoCoordinate
    return QGeoCoordinate._cuteOwning(address)

  def visibleRegion(self) -> QGeoShape:
    """
    Calls Qt's 'QGeoShape QGeoProjectionWebMercator::visibleRegion() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgeoprojectionwebmercator.html#visibleRegion

    Returns
    -------

    QGeoShape
      A new cute QGeoShape around the copy Qt gave back. Python owns it.
    """
    #  QGeoShape QGeoProjectionWebMercator::visibleRegion() const
    ritual = 'ritual_ZNK25QGeoProjectionWebMercator13visibleRegionEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK25QGeoProjectionWebMercator13visibleRegionEv'
    address = self.uglySide.call(ritual)
    from ..QtPositioning import QGeoShape
    return QGeoShape._cuteOwning(address)

  def mapWidth(self) -> float:
    """
    Calls Qt's 'double QGeoProjectionWebMercator::mapWidth() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgeoprojectionwebmercator.html#mapWidth
    """
    #  double QGeoProjectionWebMercator::mapWidth() const
    return self.uglySide.call(
        'ritual_ZNK25QGeoProjectionWebMercator8mapWidthEv',
    )

  def mapHeight(self) -> float:
    """
    Calls Qt's 'double QGeoProjectionWebMercator::mapHeight() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgeoprojectionwebmercator.html#mapHeight
    """
    #  double QGeoProjectionWebMercator::mapHeight() const
    return self.uglySide.call(
        'ritual_ZNK25QGeoProjectionWebMercator9mapHeightEv',
    )

  @overload(QGeoCoordinate)
  def geoToMapProjection(
      self,
      coordinate: QGeoCoordinate,
  ) -> QDoubleVector2D:
    """
    Calls Qt's 'QDoubleVector2D
    QGeoProjectionWebMercator::geoToMapProjection(const QGeoCoordinate
    &coordinate) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgeoprojectionwebmercator.html#geoToMapProjection

    Parameters
    ----------

    coordinate : QGeoCoordinate
      Passed on as a value: Qt reads the C++ QGeoCoordinate, which stays
      Python's own.

    Returns
    -------

    QDoubleVector2D
      A new cute QDoubleVector2D around the copy Qt gave back. Python owns
      it.
    """
    #  QDoubleVector2D QGeoProjectionWebMercator::geoToMapProjection(const
    #      QGeoCoordinate &coordinate) const
    address = self.uglySide.call(
        'ritual_ZNK25QGeoProjectionWebMercator18geoToMapProjectionERK14QGeo'
        'Coordinate',
        self._valueOf(coordinate),
    )
    from ..QtPositioning import QDoubleVector2D
    return QDoubleVector2D._cuteOwning(address)

  @overload(QDoubleVector2D)
  def mapProjectionToGeo(
      self,
      projection: QDoubleVector2D,
  ) -> QGeoCoordinate:
    """
    Calls Qt's 'QGeoCoordinate
    QGeoProjectionWebMercator::mapProjectionToGeo(const QDoubleVector2D
    &projection) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgeoprojectionwebmercator.html#mapProjectionToGeo

    Parameters
    ----------

    projection : QDoubleVector2D
      Passed on as a value: Qt reads the C++ QDoubleVector2D, which stays
      Python's own.

    Returns
    -------

    QGeoCoordinate
      A new cute QGeoCoordinate around the copy Qt gave back. Python owns it.
    """
    #  QGeoCoordinate QGeoProjectionWebMercator::mapProjectionToGeo(const
    #      QDoubleVector2D &projection) const
    address = self.uglySide.call(
        'ritual_ZNK25QGeoProjectionWebMercator18mapProjectionToGeoERK15QDou'
        'bleVector2D',
        self._valueOf(projection),
    )
    from ..QtPositioning import QGeoCoordinate
    return QGeoCoordinate._cuteOwning(address)

  @overload(QDoubleVector2D)
  def projectionWrapFactor(self, projection: QDoubleVector2D) -> int:
    """
    Calls Qt's 'int QGeoProjectionWebMercator::projectionWrapFactor(const
    QDoubleVector2D &projection) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgeoprojectionwebmercator.html

    Parameters
    ----------

    projection : QDoubleVector2D
      Passed on as a value: Qt reads the C++ QDoubleVector2D, which stays
      Python's own.
    """
    #  int QGeoProjectionWebMercator::projectionWrapFactor(const
    #      QDoubleVector2D &projection) const
    return self.uglySide.call(
        'ritual_ZNK25QGeoProjectionWebMercator20projectionWrapFactorERK15QD'
        'oubleVector2D',
        self._valueOf(projection),
    )

  @overload(QDoubleVector2D)
  def wrapMapProjection(
      self,
      projection: QDoubleVector2D,
  ) -> QDoubleVector2D:
    """
    Calls Qt's 'QDoubleVector2D
    QGeoProjectionWebMercator::wrapMapProjection(const QDoubleVector2D
    &projection) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgeoprojectionwebmercator.html#wrapMapProjection

    Parameters
    ----------

    projection : QDoubleVector2D
      Passed on as a value: Qt reads the C++ QDoubleVector2D, which stays
      Python's own.

    Returns
    -------

    QDoubleVector2D
      A new cute QDoubleVector2D around the copy Qt gave back. Python owns
      it.
    """
    #  QDoubleVector2D QGeoProjectionWebMercator::wrapMapProjection(const
    #      QDoubleVector2D &projection) const
    address = self.uglySide.call(
        'ritual_ZNK25QGeoProjectionWebMercator17wrapMapProjectionERK15QDoub'
        'leVector2D',
        self._valueOf(projection),
    )
    from ..QtPositioning import QDoubleVector2D
    return QDoubleVector2D._cuteOwning(address)

  @overload(QDoubleVector2D)
  def unwrapMapProjection(
      self,
      wrappedProjection: QDoubleVector2D,
  ) -> QDoubleVector2D:
    """
    Calls Qt's 'QDoubleVector2D
    QGeoProjectionWebMercator::unwrapMapProjection(const QDoubleVector2D
    &wrappedProjection) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgeoprojectionwebmercator.html#unwrapMapProjection

    Parameters
    ----------

    wrappedProjection : QDoubleVector2D
      Passed on as a value: Qt reads the C++ QDoubleVector2D, which stays
      Python's own.

    Returns
    -------

    QDoubleVector2D
      A new cute QDoubleVector2D around the copy Qt gave back. Python owns
      it.
    """
    #  QDoubleVector2D QGeoProjectionWebMercator::unwrapMapProjection(const
    #      QDoubleVector2D &wrappedProjection) const
    address = self.uglySide.call(
        'ritual_ZNK25QGeoProjectionWebMercator19unwrapMapProjectionERK15QDo'
        'ubleVector2D',
        self._valueOf(wrappedProjection),
    )
    from ..QtPositioning import QDoubleVector2D
    return QDoubleVector2D._cuteOwning(address)

  @overload(QDoubleVector2D)
  def wrappedMapProjectionToItemPosition(
      self,
      wrappedProjection: QDoubleVector2D,
  ) -> QDoubleVector2D:
    """
    Calls Qt's 'QDoubleVector2D
    QGeoProjectionWebMercator::wrappedMapProjectionToItemPosition(const
    QDoubleVector2D &wrappedProjection) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgeoprojectionwebmercator.html

    Parameters
    ----------

    wrappedProjection : QDoubleVector2D
      Passed on as a value: Qt reads the C++ QDoubleVector2D, which stays
      Python's own.

    Returns
    -------

    QDoubleVector2D
      A new cute QDoubleVector2D around the copy Qt gave back. Python owns
      it.
    """
    #  QDoubleVector2D
    #      QGeoProjectionWebMercator::wrappedMapProjectionToItemPosition(
    #      const QDoubleVector2D &wrappedProjection) const
    address = self.uglySide.call(
        'ritual_ZNK25QGeoProjectionWebMercator34wrappedMapProjectionToItemP'
        'ositionERK15QDoubleVector2D',
        self._valueOf(wrappedProjection),
    )
    from ..QtPositioning import QDoubleVector2D
    return QDoubleVector2D._cuteOwning(address)

  @overload(QDoubleVector2D)
  def itemPositionToWrappedMapProjection(
      self,
      itemPosition: QDoubleVector2D,
  ) -> QDoubleVector2D:
    """
    Calls Qt's 'QDoubleVector2D
    QGeoProjectionWebMercator::itemPositionToWrappedMapProjection(const
    QDoubleVector2D &itemPosition) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgeoprojectionwebmercator.html

    Parameters
    ----------

    itemPosition : QDoubleVector2D
      Passed on as a value: Qt reads the C++ QDoubleVector2D, which stays
      Python's own.

    Returns
    -------

    QDoubleVector2D
      A new cute QDoubleVector2D around the copy Qt gave back. Python owns
      it.
    """
    #  QDoubleVector2D
    #      QGeoProjectionWebMercator::itemPositionToWrappedMapProjection(
    #      const QDoubleVector2D &itemPosition) const
    address = self.uglySide.call(
        'ritual_ZNK25QGeoProjectionWebMercator34itemPositionToWrappedMapPro'
        'jectionERK15QDoubleVector2D',
        self._valueOf(itemPosition),
    )
    from ..QtPositioning import QDoubleVector2D
    return QDoubleVector2D._cuteOwning(address)

  @overload(QGeoCoordinate)
  def geoToWrappedMapProjection(
      self,
      coordinate: QGeoCoordinate,
  ) -> QDoubleVector2D:
    """
    Calls Qt's 'QDoubleVector2D
    QGeoProjectionWebMercator::geoToWrappedMapProjection(const QGeoCoordinate
    &coordinate) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgeoprojectionwebmercator.html

    Parameters
    ----------

    coordinate : QGeoCoordinate
      Passed on as a value: Qt reads the C++ QGeoCoordinate, which stays
      Python's own.

    Returns
    -------

    QDoubleVector2D
      A new cute QDoubleVector2D around the copy Qt gave back. Python owns
      it.
    """
    #  QDoubleVector2D
    #      QGeoProjectionWebMercator::geoToWrappedMapProjection(const
    #      QGeoCoordinate &coordinate) const
    address = self.uglySide.call(
        'ritual_ZNK25QGeoProjectionWebMercator25geoToWrappedMapProjectionER'
        'K14QGeoCoordinate',
        self._valueOf(coordinate),
    )
    from ..QtPositioning import QDoubleVector2D
    return QDoubleVector2D._cuteOwning(address)

  @overload(QDoubleVector2D)
  def wrappedMapProjectionToGeo(
      self,
      wrappedProjection: QDoubleVector2D,
  ) -> QGeoCoordinate:
    """
    Calls Qt's 'QGeoCoordinate
    QGeoProjectionWebMercator::wrappedMapProjectionToGeo(const
    QDoubleVector2D &wrappedProjection) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgeoprojectionwebmercator.html

    Parameters
    ----------

    wrappedProjection : QDoubleVector2D
      Passed on as a value: Qt reads the C++ QDoubleVector2D, which stays
      Python's own.

    Returns
    -------

    QGeoCoordinate
      A new cute QGeoCoordinate around the copy Qt gave back. Python owns it.
    """
    #  QGeoCoordinate
    #      QGeoProjectionWebMercator::wrappedMapProjectionToGeo(const
    #      QDoubleVector2D &wrappedProjection) const
    address = self.uglySide.call(
        'ritual_ZNK25QGeoProjectionWebMercator25wrappedMapProjectionToGeoER'
        'K15QDoubleVector2D',
        self._valueOf(wrappedProjection),
    )
    from ..QtPositioning import QGeoCoordinate
    return QGeoCoordinate._cuteOwning(address)

  @overload(QGeoCoordinate, QPointF, float)
  def quickItemTransformation(
      self,
      coordinate: QGeoCoordinate,
      anchorPoint: QPointF,
      zoomLevel: float,
  ) -> QMatrix4x4:
    """
    Calls Qt's 'QMatrix4x4
    QGeoProjectionWebMercator::quickItemTransformation(const QGeoCoordinate
    &coordinate, const QPointF &anchorPoint, qreal zoomLevel) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgeoprojectionwebmercator.html

    Parameters
    ----------

    coordinate : QGeoCoordinate
      Passed on as a value: Qt reads the C++ QGeoCoordinate, which stays
      Python's own.

    anchorPoint : QPointF
      Passed on as a value: Qt reads the C++ QPointF, which stays Python's
      own.

    zoomLevel : float
      Passed on as it is.

    Returns
    -------

    QMatrix4x4
      A new cute QMatrix4x4 around the copy Qt gave back. Python owns it.
    """
    #  QMatrix4x4 QGeoProjectionWebMercator::quickItemTransformation(const
    #      QGeoCoordinate &coordinate, const QPointF &anchorPoint, qreal
    #      zoomLevel) const
    address = self.uglySide.call(
        'ritual_ZNK25QGeoProjectionWebMercator23quickItemTransformationERK1'
        '4QGeoCoordinateRK7QPointFd',
        self._valueOf(coordinate), self._valueOf(anchorPoint, 'QPointF'),
        zoomLevel,
    )
    from ..QtGui import QMatrix4x4
    return QMatrix4x4._cuteOwning(address)

  @overload(QDoubleVector2D)
  def isProjectable(self, wrappedProjection: QDoubleVector2D) -> bool:
    """
    Calls Qt's 'bool QGeoProjectionWebMercator::isProjectable(const
    QDoubleVector2D &wrappedProjection) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgeoprojectionwebmercator.html#isProjectable

    Parameters
    ----------

    wrappedProjection : QDoubleVector2D
      Passed on as a value: Qt reads the C++ QDoubleVector2D, which stays
      Python's own.
    """
    #  bool QGeoProjectionWebMercator::isProjectable(const QDoubleVector2D
    #      &wrappedProjection) const
    return self.uglySide.call(
        'ritual_ZNK25QGeoProjectionWebMercator13isProjectableERK15QDoubleVe'
        'ctor2D',
        self._valueOf(wrappedProjection),
    )

  def visibleGeometry(self) -> QList[QDoubleVector2D]:
    """
    Calls Qt's 'QList<QDoubleVector2D>
    QGeoProjectionWebMercator::visibleGeometry() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgeoprojectionwebmercator.html#visibleGeometry

    Returns
    -------

    QList[QDoubleVector2D]
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QList<QDoubleVector2D> QGeoProjectionWebMercator::visibleGeometry()
    #      const
    address = self.uglySide.call(
        'ritual_ZNK25QGeoProjectionWebMercator15visibleGeometryEv',
    )
    from ..QtPositioning import QDoubleVector2D
    return QList[QDoubleVector2D]._cuteOwning(address)

  def visibleGeometryExpanded(self) -> QList[QDoubleVector2D]:
    """
    Calls Qt's 'QList<QDoubleVector2D>
    QGeoProjectionWebMercator::visibleGeometryExpanded() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgeoprojectionwebmercator.html

    Returns
    -------

    QList[QDoubleVector2D]
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QList<QDoubleVector2D>
    #      QGeoProjectionWebMercator::visibleGeometryExpanded() const
    address = self.uglySide.call(
        'ritual_ZNK25QGeoProjectionWebMercator23visibleGeometryExpandedEv',
    )
    from ..QtPositioning import QDoubleVector2D
    return QList[QDoubleVector2D]._cuteOwning(address)

  def projectableGeometry(self) -> QList[QDoubleVector2D]:
    """
    Calls Qt's 'QList<QDoubleVector2D>
    QGeoProjectionWebMercator::projectableGeometry() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgeoprojectionwebmercator.html#projectableGeometry

    Returns
    -------

    QList[QDoubleVector2D]
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QList<QDoubleVector2D>
    #      QGeoProjectionWebMercator::projectableGeometry() const
    address = self.uglySide.call(
        'ritual_ZNK25QGeoProjectionWebMercator19projectableGeometryEv',
    )
    from ..QtPositioning import QDoubleVector2D
    return QList[QDoubleVector2D]._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_cameraData.SET
  def _setM_cameraData(self, value: QGeoCameraData) -> None:
    """
    Writes Qt's data member 'QGeoCameraData
    QGeoProjectionWebMercator::m_cameraData'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from . import QGeoCameraData
    if not isinstance(value, QGeoCameraData):
      raise TypeException('m_cameraData', value, QGeoCameraData)
    #  writes the data member QGeoCameraData
    #      QGeoProjectionWebMercator::m_cameraData
    self.uglySide.call(
        'ritual_set_25QGeoProjectionWebMercator12m_cameraData',
        self._valueOf(value),
    )

  @m_mapEdgeSize.SET
  def _setM_mapEdgeSize(self, value: float) -> None:
    """
    Writes Qt's data member 'double
    QGeoProjectionWebMercator::m_mapEdgeSize'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_mapEdgeSize', value, int, float)
    #  writes the data member double QGeoProjectionWebMercator::m_mapEdgeSize
    self.uglySide.call(
        'ritual_set_25QGeoProjectionWebMercator13m_mapEdgeSize', value,
    )

  @m_minimumZoom.SET
  def _setM_minimumZoom(self, value: float) -> None:
    """
    Writes Qt's data member 'double
    QGeoProjectionWebMercator::m_minimumZoom'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_minimumZoom', value, int, float)
    #  writes the data member double QGeoProjectionWebMercator::m_minimumZoom
    self.uglySide.call(
        'ritual_set_25QGeoProjectionWebMercator13m_minimumZoom', value,
    )

  @m_cameraCenterXMercator.SET
  def _setM_cameraCenterXMercator(self, value: float) -> None:
    """
    Writes Qt's data member 'double
    QGeoProjectionWebMercator::m_cameraCenterXMercator'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_cameraCenterXMercator', value, int, float)
    #  writes the data member double
    #      QGeoProjectionWebMercator::m_cameraCenterXMercator
    self.uglySide.call(
        'ritual_set_25QGeoProjectionWebMercator23m_cameraCenterXMercator',
        value,
    )

  @m_cameraCenterYMercator.SET
  def _setM_cameraCenterYMercator(self, value: float) -> None:
    """
    Writes Qt's data member 'double
    QGeoProjectionWebMercator::m_cameraCenterYMercator'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_cameraCenterYMercator', value, int, float)
    #  writes the data member double
    #      QGeoProjectionWebMercator::m_cameraCenterYMercator
    self.uglySide.call(
        'ritual_set_25QGeoProjectionWebMercator23m_cameraCenterYMercator',
        value,
    )

  @m_viewportWidth.SET
  def _setM_viewportWidth(self, value: float) -> None:
    """
    Writes Qt's data member 'double
    QGeoProjectionWebMercator::m_viewportWidth'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_viewportWidth', value, int, float)
    #  writes the data member double
    #      QGeoProjectionWebMercator::m_viewportWidth
    self.uglySide.call(
        'ritual_set_25QGeoProjectionWebMercator15m_viewportWidth', value,
    )

  @m_viewportHeight.SET
  def _setM_viewportHeight(self, value: float) -> None:
    """
    Writes Qt's data member 'double
    QGeoProjectionWebMercator::m_viewportHeight'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_viewportHeight', value, int, float)
    #  writes the data member double
    #      QGeoProjectionWebMercator::m_viewportHeight
    self.uglySide.call(
        'ritual_set_25QGeoProjectionWebMercator16m_viewportHeight', value,
    )

  @m_1_viewportWidth.SET
  def _setM_1_viewportWidth(self, value: float) -> None:
    """
    Writes Qt's data member 'double
    QGeoProjectionWebMercator::m_1_viewportWidth'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_1_viewportWidth', value, int, float)
    #  writes the data member double
    #      QGeoProjectionWebMercator::m_1_viewportWidth
    self.uglySide.call(
        'ritual_set_25QGeoProjectionWebMercator17m_1_viewportWidth', value,
    )

  @m_1_viewportHeight.SET
  def _setM_1_viewportHeight(self, value: float) -> None:
    """
    Writes Qt's data member 'double
    QGeoProjectionWebMercator::m_1_viewportHeight'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_1_viewportHeight', value, int, float)
    #  writes the data member double
    #      QGeoProjectionWebMercator::m_1_viewportHeight
    self.uglySide.call(
        'ritual_set_25QGeoProjectionWebMercator18m_1_viewportHeight', value,
    )

  @m_cameraMatrix.SET
  def _setM_cameraMatrix(self, value: QDoubleMatrix4x4) -> None:
    """
    Writes Qt's data member 'QDoubleMatrix4x4
    QGeoProjectionWebMercator::m_cameraMatrix'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from ..QtPositioning import QDoubleMatrix4x4
    if not isinstance(value, QDoubleMatrix4x4):
      raise TypeException('m_cameraMatrix', value, QDoubleMatrix4x4)
    #  writes the data member QDoubleMatrix4x4
    #      QGeoProjectionWebMercator::m_cameraMatrix
    self.uglySide.call(
        'ritual_set_25QGeoProjectionWebMercator14m_cameraMatrix',
        self._valueOf(value),
    )

  @m_cameraMatrix0.SET
  def _setM_cameraMatrix0(self, value: QDoubleMatrix4x4) -> None:
    """
    Writes Qt's data member 'QDoubleMatrix4x4
    QGeoProjectionWebMercator::m_cameraMatrix0'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from ..QtPositioning import QDoubleMatrix4x4
    if not isinstance(value, QDoubleMatrix4x4):
      raise TypeException('m_cameraMatrix0', value, QDoubleMatrix4x4)
    #  writes the data member QDoubleMatrix4x4
    #      QGeoProjectionWebMercator::m_cameraMatrix0
    self.uglySide.call(
        'ritual_set_25QGeoProjectionWebMercator15m_cameraMatrix0',
        self._valueOf(value),
    )

  @m_transformation.SET
  def _setM_transformation(self, value: QDoubleMatrix4x4) -> None:
    """
    Writes Qt's data member 'QDoubleMatrix4x4
    QGeoProjectionWebMercator::m_transformation'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from ..QtPositioning import QDoubleMatrix4x4
    if not isinstance(value, QDoubleMatrix4x4):
      raise TypeException('m_transformation', value, QDoubleMatrix4x4)
    #  writes the data member QDoubleMatrix4x4
    #      QGeoProjectionWebMercator::m_transformation
    self.uglySide.call(
        'ritual_set_25QGeoProjectionWebMercator16m_transformation',
        self._valueOf(value),
    )

  @m_transformation0.SET
  def _setM_transformation0(self, value: QDoubleMatrix4x4) -> None:
    """
    Writes Qt's data member 'QDoubleMatrix4x4
    QGeoProjectionWebMercator::m_transformation0'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from ..QtPositioning import QDoubleMatrix4x4
    if not isinstance(value, QDoubleMatrix4x4):
      raise TypeException('m_transformation0', value, QDoubleMatrix4x4)
    #  writes the data member QDoubleMatrix4x4
    #      QGeoProjectionWebMercator::m_transformation0
    self.uglySide.call(
        'ritual_set_25QGeoProjectionWebMercator17m_transformation0',
        self._valueOf(value),
    )

  @m_quickItemTransformation.SET
  def _setM_quickItemTransformation(self, value: QDoubleMatrix4x4) -> None:
    """
    Writes Qt's data member 'QDoubleMatrix4x4
    QGeoProjectionWebMercator::m_quickItemTransformation'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    from ..QtPositioning import QDoubleMatrix4x4
    if not isinstance(value, QDoubleMatrix4x4):
      raise TypeException(
          'm_quickItemTransformation', value, QDoubleMatrix4x4)
    #  writes the data member QDoubleMatrix4x4
    #      QGeoProjectionWebMercator::m_quickItemTransformation
    self.uglySide.call(
        'ritual_set_25QGeoProjectionWebMercator25m_quickItemTransformation',
        self._valueOf(value),
    )

  @m_eye.SET
  def _setM_eye(self, value: QDoubleVector3D) -> None:
    """
    Writes Qt's data member 'QDoubleVector3D
    QGeoProjectionWebMercator::m_eye'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from ..QtPositioning import QDoubleVector3D
    if not isinstance(value, QDoubleVector3D):
      raise TypeException('m_eye', value, QDoubleVector3D)
    #  writes the data member QDoubleVector3D
    #      QGeoProjectionWebMercator::m_eye
    self.uglySide.call(
        'ritual_set_25QGeoProjectionWebMercator5m_eye', self._valueOf(value),
    )

  @m_up.SET
  def _setM_up(self, value: QDoubleVector3D) -> None:
    """
    Writes Qt's data member 'QDoubleVector3D
    QGeoProjectionWebMercator::m_up'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from ..QtPositioning import QDoubleVector3D
    if not isinstance(value, QDoubleVector3D):
      raise TypeException('m_up', value, QDoubleVector3D)
    #  writes the data member QDoubleVector3D QGeoProjectionWebMercator::m_up
    self.uglySide.call(
        'ritual_set_25QGeoProjectionWebMercator4m_up', self._valueOf(value),
    )

  @m_center.SET
  def _setM_center(self, value: QDoubleVector3D) -> None:
    """
    Writes Qt's data member 'QDoubleVector3D
    QGeoProjectionWebMercator::m_center'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    from ..QtPositioning import QDoubleVector3D
    if not isinstance(value, QDoubleVector3D):
      raise TypeException('m_center', value, QDoubleVector3D)
    #  writes the data member QDoubleVector3D
    #      QGeoProjectionWebMercator::m_center
    self.uglySide.call(
        'ritual_set_25QGeoProjectionWebMercator8m_center',
        self._valueOf(value),
    )

  @m_view.SET
  def _setM_view(self, value: QDoubleVector3D) -> None:
    """
    Writes Qt's data member 'QDoubleVector3D
    QGeoProjectionWebMercator::m_view'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from ..QtPositioning import QDoubleVector3D
    if not isinstance(value, QDoubleVector3D):
      raise TypeException('m_view', value, QDoubleVector3D)
    #  writes the data member QDoubleVector3D
    #      QGeoProjectionWebMercator::m_view
    self.uglySide.call(
        'ritual_set_25QGeoProjectionWebMercator6m_view',
        self._valueOf(value),
    )

  @m_viewNormalized.SET
  def _setM_viewNormalized(self, value: QDoubleVector3D) -> None:
    """
    Writes Qt's data member 'QDoubleVector3D
    QGeoProjectionWebMercator::m_viewNormalized'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from ..QtPositioning import QDoubleVector3D
    if not isinstance(value, QDoubleVector3D):
      raise TypeException('m_viewNormalized', value, QDoubleVector3D)
    #  writes the data member QDoubleVector3D
    #      QGeoProjectionWebMercator::m_viewNormalized
    self.uglySide.call(
        'ritual_set_25QGeoProjectionWebMercator16m_viewNormalized',
        self._valueOf(value),
    )

  @m_side.SET
  def _setM_side(self, value: QDoubleVector3D) -> None:
    """
    Writes Qt's data member 'QDoubleVector3D
    QGeoProjectionWebMercator::m_side'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from ..QtPositioning import QDoubleVector3D
    if not isinstance(value, QDoubleVector3D):
      raise TypeException('m_side', value, QDoubleVector3D)
    #  writes the data member QDoubleVector3D
    #      QGeoProjectionWebMercator::m_side
    self.uglySide.call(
        'ritual_set_25QGeoProjectionWebMercator6m_side',
        self._valueOf(value),
    )

  @m_centerNearPlane.SET
  def _setM_centerNearPlane(self, value: QDoubleVector3D) -> None:
    """
    Writes Qt's data member 'QDoubleVector3D
    QGeoProjectionWebMercator::m_centerNearPlane'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from ..QtPositioning import QDoubleVector3D
    if not isinstance(value, QDoubleVector3D):
      raise TypeException('m_centerNearPlane', value, QDoubleVector3D)
    #  writes the data member QDoubleVector3D
    #      QGeoProjectionWebMercator::m_centerNearPlane
    self.uglySide.call(
        'ritual_set_25QGeoProjectionWebMercator17m_centerNearPlane',
        self._valueOf(value),
    )

  @m_sideLengthPixels.SET
  def _setM_sideLengthPixels(self, value: float) -> None:
    """
    Writes Qt's data member 'double
    QGeoProjectionWebMercator::m_sideLengthPixels'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_sideLengthPixels', value, int, float)
    #  writes the data member double
    #      QGeoProjectionWebMercator::m_sideLengthPixels
    self.uglySide.call(
        'ritual_set_25QGeoProjectionWebMercator18m_sideLengthPixels', value,
    )

  @m_aperture.SET
  def _setM_aperture(self, value: float) -> None:
    """
    Writes Qt's data member 'double QGeoProjectionWebMercator::m_aperture'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_aperture', value, int, float)
    #  writes the data member double QGeoProjectionWebMercator::m_aperture
    self.uglySide.call(
        'ritual_set_25QGeoProjectionWebMercator10m_aperture', value,
    )

  @m_nearPlane.SET
  def _setM_nearPlane(self, value: float) -> None:
    """
    Writes Qt's data member 'double QGeoProjectionWebMercator::m_nearPlane'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_nearPlane', value, int, float)
    #  writes the data member double QGeoProjectionWebMercator::m_nearPlane
    self.uglySide.call(
        'ritual_set_25QGeoProjectionWebMercator11m_nearPlane', value,
    )

  @m_farPlane.SET
  def _setM_farPlane(self, value: float) -> None:
    """
    Writes Qt's data member 'double QGeoProjectionWebMercator::m_farPlane'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_farPlane', value, int, float)
    #  writes the data member double QGeoProjectionWebMercator::m_farPlane
    self.uglySide.call(
        'ritual_set_25QGeoProjectionWebMercator10m_farPlane', value,
    )

  @m_halfWidth.SET
  def _setM_halfWidth(self, value: float) -> None:
    """
    Writes Qt's data member 'double QGeoProjectionWebMercator::m_halfWidth'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_halfWidth', value, int, float)
    #  writes the data member double QGeoProjectionWebMercator::m_halfWidth
    self.uglySide.call(
        'ritual_set_25QGeoProjectionWebMercator11m_halfWidth', value,
    )

  @m_halfHeight.SET
  def _setM_halfHeight(self, value: float) -> None:
    """
    Writes Qt's data member 'double QGeoProjectionWebMercator::m_halfHeight'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_halfHeight', value, int, float)
    #  writes the data member double QGeoProjectionWebMercator::m_halfHeight
    self.uglySide.call(
        'ritual_set_25QGeoProjectionWebMercator12m_halfHeight', value,
    )

  @m_minimumUnprojectableY.SET
  def _setM_minimumUnprojectableY(self, value: float) -> None:
    """
    Writes Qt's data member 'double
    QGeoProjectionWebMercator::m_minimumUnprojectableY'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_minimumUnprojectableY', value, int, float)
    #  writes the data member double
    #      QGeoProjectionWebMercator::m_minimumUnprojectableY
    self.uglySide.call(
        'ritual_set_25QGeoProjectionWebMercator23m_minimumUnprojectableY',
        value,
    )

  @m_verticalEstateToSkip.SET
  def _setM_verticalEstateToSkip(self, value: float) -> None:
    """
    Writes Qt's data member 'double
    QGeoProjectionWebMercator::m_verticalEstateToSkip'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_verticalEstateToSkip', value, int, float)
    #  writes the data member double
    #      QGeoProjectionWebMercator::m_verticalEstateToSkip
    self.uglySide.call(
        'ritual_set_25QGeoProjectionWebMercator22m_verticalEstateToSkip',
        value,
    )

  @m_centerMercator.SET
  def _setM_centerMercator(self, value: QDoubleVector3D) -> None:
    """
    Writes Qt's data member 'QDoubleVector3D
    QGeoProjectionWebMercator::m_centerMercator'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from ..QtPositioning import QDoubleVector3D
    if not isinstance(value, QDoubleVector3D):
      raise TypeException('m_centerMercator', value, QDoubleVector3D)
    #  writes the data member QDoubleVector3D
    #      QGeoProjectionWebMercator::m_centerMercator
    self.uglySide.call(
        'ritual_set_25QGeoProjectionWebMercator16m_centerMercator',
        self._valueOf(value),
    )

  @m_eyeMercator.SET
  def _setM_eyeMercator(self, value: QDoubleVector3D) -> None:
    """
    Writes Qt's data member 'QDoubleVector3D
    QGeoProjectionWebMercator::m_eyeMercator'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from ..QtPositioning import QDoubleVector3D
    if not isinstance(value, QDoubleVector3D):
      raise TypeException('m_eyeMercator', value, QDoubleVector3D)
    #  writes the data member QDoubleVector3D
    #      QGeoProjectionWebMercator::m_eyeMercator
    self.uglySide.call(
        'ritual_set_25QGeoProjectionWebMercator13m_eyeMercator',
        self._valueOf(value),
    )

  @m_eyeMercator0.SET
  def _setM_eyeMercator0(self, value: QDoubleVector3D) -> None:
    """
    Writes Qt's data member 'QDoubleVector3D
    QGeoProjectionWebMercator::m_eyeMercator0'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from ..QtPositioning import QDoubleVector3D
    if not isinstance(value, QDoubleVector3D):
      raise TypeException('m_eyeMercator0', value, QDoubleVector3D)
    #  writes the data member QDoubleVector3D
    #      QGeoProjectionWebMercator::m_eyeMercator0
    self.uglySide.call(
        'ritual_set_25QGeoProjectionWebMercator14m_eyeMercator0',
        self._valueOf(value),
    )

  @m_viewMercator.SET
  def _setM_viewMercator(self, value: QDoubleVector3D) -> None:
    """
    Writes Qt's data member 'QDoubleVector3D
    QGeoProjectionWebMercator::m_viewMercator'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from ..QtPositioning import QDoubleVector3D
    if not isinstance(value, QDoubleVector3D):
      raise TypeException('m_viewMercator', value, QDoubleVector3D)
    #  writes the data member QDoubleVector3D
    #      QGeoProjectionWebMercator::m_viewMercator
    self.uglySide.call(
        'ritual_set_25QGeoProjectionWebMercator14m_viewMercator',
        self._valueOf(value),
    )

  @m_upMercator.SET
  def _setM_upMercator(self, value: QDoubleVector3D) -> None:
    """
    Writes Qt's data member 'QDoubleVector3D
    QGeoProjectionWebMercator::m_upMercator'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from ..QtPositioning import QDoubleVector3D
    if not isinstance(value, QDoubleVector3D):
      raise TypeException('m_upMercator', value, QDoubleVector3D)
    #  writes the data member QDoubleVector3D
    #      QGeoProjectionWebMercator::m_upMercator
    self.uglySide.call(
        'ritual_set_25QGeoProjectionWebMercator12m_upMercator',
        self._valueOf(value),
    )

  @m_sideMercator.SET
  def _setM_sideMercator(self, value: QDoubleVector3D) -> None:
    """
    Writes Qt's data member 'QDoubleVector3D
    QGeoProjectionWebMercator::m_sideMercator'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from ..QtPositioning import QDoubleVector3D
    if not isinstance(value, QDoubleVector3D):
      raise TypeException('m_sideMercator', value, QDoubleVector3D)
    #  writes the data member QDoubleVector3D
    #      QGeoProjectionWebMercator::m_sideMercator
    self.uglySide.call(
        'ritual_set_25QGeoProjectionWebMercator14m_sideMercator',
        self._valueOf(value),
    )

  @m_centerNearPlaneMercator.SET
  def _setM_centerNearPlaneMercator(self, value: QDoubleVector3D) -> None:
    """
    Writes Qt's data member 'QDoubleVector3D
    QGeoProjectionWebMercator::m_centerNearPlaneMercator'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    from ..QtPositioning import QDoubleVector3D
    if not isinstance(value, QDoubleVector3D):
      raise TypeException(
          'm_centerNearPlaneMercator', value, QDoubleVector3D)
    #  writes the data member QDoubleVector3D
    #      QGeoProjectionWebMercator::m_centerNearPlaneMercator
    self.uglySide.call(
        'ritual_set_25QGeoProjectionWebMercator25m_centerNearPlaneMercator',
        self._valueOf(value),
    )

  @m_nearPlaneMercator.SET
  def _setM_nearPlaneMercator(self, value: float) -> None:
    """
    Writes Qt's data member 'double
    QGeoProjectionWebMercator::m_nearPlaneMercator'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_nearPlaneMercator', value, int, float)
    #  writes the data member double
    #      QGeoProjectionWebMercator::m_nearPlaneMercator
    self.uglySide.call(
        'ritual_set_25QGeoProjectionWebMercator19m_nearPlaneMercator', value,
    )

  @m_nearPlaneMapIntersection.SET
  def _setM_nearPlaneMapIntersection(self, value: Line2D) -> None:
    """
    Writes Qt's data member 'QGeoProjectionWebMercator::Line2D
    QGeoProjectionWebMercator::m_nearPlaneMapIntersection'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, QGeoProjectionWebMercator.Line2D):
      raise TypeException(
          'm_nearPlaneMapIntersection', value, QGeoProjectionWebMercator.Line2D)
    #  writes the data member Line2D
    #      QGeoProjectionWebMercator::m_nearPlaneMapIntersection
    self.uglySide.call(
        'ritual_set_25QGeoProjectionWebMercator26m_nearPlaneMapIntersection',
        self._valueOf(value),
    )

  @m_visibleRegion.SET
  def _setM_visibleRegion(self, value: QList[QDoubleVector2D]) -> None:
    """
    Writes Qt's data member 'QList<QDoubleVector2D>
    QGeoProjectionWebMercator::m_visibleRegion'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from ..QtPositioning import QDoubleVector2D
    if isinstance(value, (list, tuple)):
      value = QList[QDoubleVector2D](value)
    if not isinstance(value, QList[QDoubleVector2D]):
      raise TypeException('m_visibleRegion', value, QList[QDoubleVector2D])
    #  writes the data member QList<QDoubleVector2D>
    #      QGeoProjectionWebMercator::m_visibleRegion
    self.uglySide.call(
        'ritual_set_25QGeoProjectionWebMercator15m_visibleRegion',
        self._valueOf(value),
    )

  @m_visibleRegionExpanded.SET
  def _setM_visibleRegionExpanded(
      self,
      value: QList[QDoubleVector2D],
  ) -> None:
    """
    Writes Qt's data member 'QList<QDoubleVector2D>
    QGeoProjectionWebMercator::m_visibleRegionExpanded'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    from ..QtPositioning import QDoubleVector2D
    if isinstance(value, (list, tuple)):
      value = QList[QDoubleVector2D](value)
    if not isinstance(value, QList[QDoubleVector2D]):
      raise TypeException(
          'm_visibleRegionExpanded', value, QList[QDoubleVector2D])
    #  writes the data member QList<QDoubleVector2D>
    #      QGeoProjectionWebMercator::m_visibleRegionExpanded
    self.uglySide.call(
        'ritual_set_25QGeoProjectionWebMercator23m_visibleRegionExpanded',
        self._valueOf(value),
    )

  @m_projectableRegion.SET
  def _setM_projectableRegion(self, value: QList[QDoubleVector2D]) -> None:
    """
    Writes Qt's data member 'QList<QDoubleVector2D>
    QGeoProjectionWebMercator::m_projectableRegion'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from ..QtPositioning import QDoubleVector2D
    if isinstance(value, (list, tuple)):
      value = QList[QDoubleVector2D](value)
    if not isinstance(value, QList[QDoubleVector2D]):
      raise TypeException(
          'm_projectableRegion', value, QList[QDoubleVector2D])
    #  writes the data member QList<QDoubleVector2D>
    #      QGeoProjectionWebMercator::m_projectableRegion
    self.uglySide.call(
        'ritual_set_25QGeoProjectionWebMercator19m_projectableRegion',
        self._valueOf(value),
    )

  @m_visibleRegionDirty.SET
  def _setM_visibleRegionDirty(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QGeoProjectionWebMercator::m_visibleRegionDirty'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_visibleRegionDirty', value, bool)
    #  writes the data member bool
    #      QGeoProjectionWebMercator::m_visibleRegionDirty
    self.uglySide.call(
        'ritual_set_25QGeoProjectionWebMercator20m_visibleRegionDirty',
        value,
    )

  @m_qsgTransform.SET
  def _setM_qsgTransform(self, value: QMatrix4x4) -> None:
    """
    Writes Qt's data member 'QMatrix4x4
    QGeoProjectionWebMercator::m_qsgTransform'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from ..QtGui import QMatrix4x4
    if not isinstance(value, QMatrix4x4):
      raise TypeException('m_qsgTransform', value, QMatrix4x4)
    #  writes the data member QMatrix4x4
    #      QGeoProjectionWebMercator::m_qsgTransform
    self.uglySide.call(
        'ritual_set_25QGeoProjectionWebMercator14m_qsgTransform',
        self._valueOf(value),
    )

  @m_visibleArea.SET
  def _setM_visibleArea(self, value: QRectF) -> None:
    """
    Writes Qt's data member 'QRectF
    QGeoProjectionWebMercator::m_visibleArea'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from ..QtCore import QRectF
    if not isinstance(value, QRectF):
      raise TypeException('m_visibleArea', value, QRectF)
    #  writes the data member QRectF QGeoProjectionWebMercator::m_visibleArea
    self.uglySide.call(
        'ritual_set_25QGeoProjectionWebMercator13m_visibleArea',
        self._valueOf(value),
    )

  @overload(QRectF)
  def setVisibleArea(self, visibleArea: QRectF) -> None:
    """
    Calls Qt's 'void QGeoProjectionWebMercator::setVisibleArea(const QRectF
    &visibleArea)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgeoprojectionwebmercator.html#setVisibleArea

    Parameters
    ----------

    visibleArea : QRectF
      Passed on as a value: Qt reads the C++ QRectF, which stays Python's
      own.
    """
    #  void QGeoProjectionWebMercator::setVisibleArea(const QRectF
    #      &visibleArea)
    ritual = 'ritual_ZN25QGeoProjectionWebMercator14setVisibleAreaERK6QRectF'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN25QGeoProjectionWebMercator14setVisibleAreaERK6QRec'
          'tF')
    self.uglySide.call(ritual, self._valueOf(visibleArea))

  @overload(QSize)
  def setViewportSize(self, size: QSize) -> None:
    """
    Calls Qt's 'void QGeoProjectionWebMercator::setViewportSize(const QSize
    &size)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgeoprojectionwebmercator.html#setViewportSize

    Parameters
    ----------

    size : QSize
      Passed on as a value: Qt reads the C++ QSize, which stays Python's own.
    """
    #  void QGeoProjectionWebMercator::setViewportSize(const QSize &size)
    ritual = 'ritual_ZN25QGeoProjectionWebMercator15setViewportSizeERK5QSize'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN25QGeoProjectionWebMercator15setViewportSizeERK5QSi'
          'ze')
    self.uglySide.call(ritual, self._valueOf(size))

  @overload(QGeoCameraData)
  @overload(QGeoCameraData, bool)
  def setCameraData(
      self,
      cameraData: QGeoCameraData,
      force: bool = True,
  ) -> None:
    """
    Calls Qt's 'void QGeoProjectionWebMercator::setCameraData(const
    QGeoCameraData &cameraData, bool force)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgeoprojectionwebmercator.html#setCameraData

    Parameters
    ----------

    cameraData : QGeoCameraData
      Passed on as a value: Qt reads the C++ QGeoCameraData, which stays
      Python's own.

    force : bool
      Passed on as it is. May be left out, as in Qt: it is then True.
    """
    #  void QGeoProjectionWebMercator::setCameraData(const QGeoCameraData
    #      &cameraData, bool force)
    ritual = (
        'ritual_ZN25QGeoProjectionWebMercator13setCameraDataERK14QGeoCamera'
        'Datab')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN25QGeoProjectionWebMercator13setCameraDataERK14QGeo'
          'CameraDatab')
    self.uglySide.call(ritual, self._valueOf(cameraData), force)

  @overload(float, QGeoCoordinate)
  def setBearing(self, bearing: float, coordinate: QGeoCoordinate) -> bool:
    """
    Calls Qt's 'bool QGeoProjectionWebMercator::setBearing(qreal bearing,
    const QGeoCoordinate &coordinate)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgeoprojectionwebmercator.html#setBearing

    Parameters
    ----------

    bearing : float
      Passed on as it is.

    coordinate : QGeoCoordinate
      Passed on as a value: Qt reads the C++ QGeoCoordinate, which stays
      Python's own.
    """
    #  bool QGeoProjectionWebMercator::setBearing(qreal bearing, const
    #      QGeoCoordinate &coordinate)
    ritual = (
        'ritual_ZN25QGeoProjectionWebMercator10setBearingEdRK14QGeoCoordina'
        'te')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN25QGeoProjectionWebMercator10setBearingEdRK14QGeoCo'
          'ordinate')
    return self.uglySide.call(ritual, bearing, self._valueOf(coordinate))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QGeoProjectionWebMercator::QGeoProjectionWebMercator()', which is called
    at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qgeoprojectionwebmercator.html
    """
    #  QGeoProjectionWebMercator::QGeoProjectionWebMercator()
    self._noteCreation(QGeoProjectionWebMercator, lambda: Rituals.callFrom(
        'QtLocation', 'ritual_ZN25QGeoProjectionWebMercatorC1Ev',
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

  def setupCamera(self) -> None:
    """
    Calls Qt's 'void QGeoProjectionWebMercator::setupCamera()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgeoprojectionwebmercator.html#setupCamera
    """
    #  void QGeoProjectionWebMercator::setupCamera()
    self.uglySide.call('ritual_ZN25QGeoProjectionWebMercator11setupCameraEv')

  def updateVisibleRegion(self) -> None:
    """
    Calls Qt's 'void QGeoProjectionWebMercator::updateVisibleRegion()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgeoprojectionwebmercator.html#updateVisibleRegion
    """
    #  void QGeoProjectionWebMercator::updateVisibleRegion()
    self.uglySide.call(
        'ritual_ZN25QGeoProjectionWebMercator19updateVisibleRegionEv',
    )

  @staticmethod
  def fitViewportToGeoRectangle(*__, **_) -> Never:
    """
    Qt's 'QPair<QGeoCoordinate, qreal>
    QGeoProjectionWebMercator::fitViewportToGeoRectangle(const QGeoRectangle
    &rectangle, const QMargins &margins) const': gives a type Python has no
    way to take yet.
    """
    raise NotImplementedError(
        "'QGeoProjectionWebMercator.fitViewportToGeoRectangle' has no cute "
        "function yet. Qt's 'QPair<QGeoCoordinate, qreal> "
        "QGeoProjectionWebMercator::fitViewportToGeoRectangle(const "
        "QGeoRectangle &rectangle, const QMargins &margins) const': gives a "
        "type Python has no way to take yet.")

  @staticmethod
  def viewportToWrappedMapProjection(*__, **_) -> Never:
    """
    - Qt's 'QDoubleVector2D
      QGeoProjectionWebMercator::viewportToWrappedMapProjection(const
      QDoubleVector2D &itemPosition, double &s) const': Qt's library has no
      name for it, and its code in Qt's source does not compile apart from
      its file: use of undeclared identifier 'xyPlane'.
    - Qt's 'QDoubleVector2D
      QGeoProjectionWebMercator::viewportToWrappedMapProjection(const
      QDoubleVector2D &itemPosition) const': leans on
      'QGeoProjectionWebMercator::viewportToWrappedMapProjection(
      QDoubleVector2D const&, double&) const', which Qt's source does not
      mark for use from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QGeoProjectionWebMercator.viewportToWrappedMapProjection' has no "
        "cute function yet. Qt's 'QDoubleVector2D "
        "QGeoProjectionWebMercator::viewportToWrappedMapProjection(const "
        "QDoubleVector2D &itemPosition, double &s) const': Qt's library has "
        "no name for it, and its code in Qt's source does not compile apart "
        "from its file: use of undeclared identifier 'xyPlane'. Qt's "
        "'QDoubleVector2D "
        "QGeoProjectionWebMercator::viewportToWrappedMapProjection(const "
        "QDoubleVector2D &itemPosition) const': leans on "
        "'QGeoProjectionWebMercator::viewportToWrappedMapProjection(QDoubleV"
        "ector2D const&, double&) const', which Qt's source does not mark "
        "for use from outside Qt and has no code for that could be taken.")
