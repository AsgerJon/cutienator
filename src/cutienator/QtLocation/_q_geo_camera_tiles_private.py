"""
QGeoCameraTilesPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtLocation/6.12.0/QtLocation/private/qgeocameratiles_p_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means QGeoCameraTilesPrivate to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals
from ..QtCore import QList, QSet

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from ..QtPositioning import QDoubleVector3D
  from . import Frustum, QGeoCameraTiles, QGeoTileSpec
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  Frustum = WAIT['Frustum']
  QDoubleVector3D = WAIT['QDoubleVector3D']
  QGeoCameraTiles = WAIT['QGeoCameraTiles']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QGeoCameraTilesPrivate(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QGeoCameraTilesPrivate: a plain Python object
  standing in front of one C++ QGeoCameraTilesPrivate.

  C++ hands a QGeoCameraTilesPrivate around as a copy, so every C++
  QGeoCameraTilesPrivate behind a cute one is Python's own: it is removed, by
  the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QGeoCameraTilesPrivate that has a ritual and that
  Python can call so far, 7 names in all: 'updateMetadata', 'updateGeometry',
  'createFrustum', 'frustumFootprint', 'clipFootprintToMap',
  'tilesFromPolygon', 'get'. It can be made from Python, in 2 ways; see
  '__init__'. The data members of Qt's QGeoCameraTilesPrivate that Python can
  read are attributes, 13 in all: 'm_pluginString', 'm_mapType',
  'm_mapVersion', 'm_camera', 'm_screenSize', 'm_visibleArea', 'm_tileSize',
  'm_tiles', 'm_intZoomLevel', 'm_sideLength', 'm_dirtyGeometry',
  'm_dirtyMetadata', 'm_viewExpansion'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QPair<PolygonVector, PolygonVector>
    QGeoCameraTilesPrivate::splitPolygonAtAxisValue(const PolygonVector
    &polygon, int axis, double value) const': gives a type Python has no way
    to take yet.
  - Qt's 'QList<QPair<double, int>>
    QGeoCameraTilesPrivate::tileIntersections(double p1, int t1, double p2,
    int t2) const': gives a type Python has no way to take yet.
  - Qt's 'QGeoCameraTilesPrivate::~QGeoCameraTilesPrivate()': the destructor:
    Python removes its C++ QGeoCameraTilesPrivate by it, and has no other use
    for it.

  What to expect
  --------------

  - The C++ QGeoCameraTilesPrivate is created at the first use, not by
    'QGeoCameraTilesPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QGeoCameraTilesPrivate back gives a copy the ritual
    made for Python, in a new cute QGeoCameraTilesPrivate.
  - Each name of Qt's QGeoCameraTilesPrivate that has no cute function yet,
    'splitPolygonAtAxisValue', 'tileIntersections', holds a function that
    raises 'NotImplementedError', and its docstring says why.
  """

  #  The classes Qt writes inside QGeoCameraTilesPrivate, each a class in
  #  here as in C++.

  class ClippedFootprint(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QGeoCameraTilesPrivate::ClippedFootprint: a plain
    Python object standing in front of one C++
    QGeoCameraTilesPrivate::ClippedFootprint.

    C++ hands a QGeoCameraTilesPrivate::ClippedFootprint around as a copy, so
    every C++ QGeoCameraTilesPrivate::ClippedFootprint behind a cute one is
    Python's own: it is removed, by the ritual named in '__delete_ritual__',
    when the cute object goes.

    What exists
    -----------

    No function of Qt's QGeoCameraTilesPrivate::ClippedFootprint yet. It can
    be made from Python, in 3 ways; see '__init__'. The data members of Qt's
    QGeoCameraTilesPrivate::ClippedFootprint that Python can read are
    attributes, 3 in all: 'left', 'mid', 'right'; see the section
    'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QGeoCameraTilesPrivate::ClippedFootprint::~ClippedFootprint()':
      the destructor: Python removes its C++
      QGeoCameraTilesPrivate::ClippedFootprint by it, and has no other use
      for it.

    What to expect
    --------------

    - The C++ QGeoCameraTilesPrivate::ClippedFootprint is created at the
      first use, not by 'QGeoCameraTilesPrivate::ClippedFootprint(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QGeoCameraTilesPrivate::ClippedFootprint back gives
      a copy the ritual made for Python, in a new cute
      QGeoCameraTilesPrivate::ClippedFootprint.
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
    __qt_class__ = 'QGeoCameraTilesPrivate::ClippedFootprint'

    #  Qt's '~QGeoCameraTilesPrivate::ClippedFootprint()'. Naming it makes
    #  this a value class: Python owns every C++
    #  QGeoCameraTilesPrivate::ClippedFootprint behind a cute one, and
    #  removes it by this ritual.
    __delete_ritual__ = (
        'ritual_ZN22QGeoCameraTilesPrivate16ClippedFootprintD1Ev')

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QGeoCameraTilesPrivate::ClippedFootprint,
    #  each read and written by rituals of its own. A member that is a value
    #  of a class is read in place: what reading it gives stands for the
    #  member itself, so a change made through it changes this object, as in
    #  C++. One that cannot be changed has no function writing it, and
    #  writing it is refused.
    left = Field()
    mid = Field()
    right = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @left.GET
    def _getLeft(self) -> QList[QDoubleVector3D]:
      """
      Reads Qt's data member 'PolygonVector
      QGeoCameraTilesPrivate::ClippedFootprint::left' in place: what it gives
      stands for the member itself, and a change made through it changes this
      QGeoCameraTilesPrivate::ClippedFootprint. It keeps this object alive
      while it is held.
      """
      #  reads the data member PolygonVector
      #      QGeoCameraTilesPrivate::ClippedFootprint::left
      address = self.uglySide.call(
          'ritual_get_22QGeoCameraTilesPrivate16ClippedFootprint4left',
      )
      from ..QtPositioning import QDoubleVector3D
      return QList[QDoubleVector3D]._cuteInside(address, self)

    @mid.GET
    def _getMid(self) -> QList[QDoubleVector3D]:
      """
      Reads Qt's data member 'PolygonVector
      QGeoCameraTilesPrivate::ClippedFootprint::mid' in place: what it gives
      stands for the member itself, and a change made through it changes this
      QGeoCameraTilesPrivate::ClippedFootprint. It keeps this object alive
      while it is held.
      """
      #  reads the data member PolygonVector
      #      QGeoCameraTilesPrivate::ClippedFootprint::mid
      address = self.uglySide.call(
          'ritual_get_22QGeoCameraTilesPrivate16ClippedFootprint3mid',
      )
      from ..QtPositioning import QDoubleVector3D
      return QList[QDoubleVector3D]._cuteInside(address, self)

    @right.GET
    def _getRight(self) -> QList[QDoubleVector3D]:
      """
      Reads Qt's data member 'PolygonVector
      QGeoCameraTilesPrivate::ClippedFootprint::right' in place: what it
      gives stands for the member itself, and a change made through it
      changes this QGeoCameraTilesPrivate::ClippedFootprint. It keeps this
      object alive while it is held.
      """
      #  reads the data member PolygonVector
      #      QGeoCameraTilesPrivate::ClippedFootprint::right
      address = self.uglySide.call(
          'ritual_get_22QGeoCameraTilesPrivate16ClippedFootprint5right',
      )
      from ..QtPositioning import QDoubleVector3D
      return QList[QDoubleVector3D]._cuteInside(address, self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @left.SET
    def _setLeft(self, value: QList[QDoubleVector3D]) -> None:
      """
      Writes Qt's data member 'PolygonVector
      QGeoCameraTilesPrivate::ClippedFootprint::left'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      from ..QtPositioning import QDoubleVector3D
      if isinstance(value, (list, tuple)):
        value = QList[QDoubleVector3D](value)
      if not isinstance(value, QList[QDoubleVector3D]):
        raise TypeException('left', value, QList[QDoubleVector3D])
      #  writes the data member PolygonVector
      #      QGeoCameraTilesPrivate::ClippedFootprint::left
      self.uglySide.call(
          'ritual_set_22QGeoCameraTilesPrivate16ClippedFootprint4left',
          self._valueOf(value),
      )

    @mid.SET
    def _setMid(self, value: QList[QDoubleVector3D]) -> None:
      """
      Writes Qt's data member 'PolygonVector
      QGeoCameraTilesPrivate::ClippedFootprint::mid'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      from ..QtPositioning import QDoubleVector3D
      if isinstance(value, (list, tuple)):
        value = QList[QDoubleVector3D](value)
      if not isinstance(value, QList[QDoubleVector3D]):
        raise TypeException('mid', value, QList[QDoubleVector3D])
      #  writes the data member PolygonVector
      #      QGeoCameraTilesPrivate::ClippedFootprint::mid
      self.uglySide.call(
          'ritual_set_22QGeoCameraTilesPrivate16ClippedFootprint3mid',
          self._valueOf(value),
      )

    @right.SET
    def _setRight(self, value: QList[QDoubleVector3D]) -> None:
      """
      Writes Qt's data member 'PolygonVector
      QGeoCameraTilesPrivate::ClippedFootprint::right'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      from ..QtPositioning import QDoubleVector3D
      if isinstance(value, (list, tuple)):
        value = QList[QDoubleVector3D](value)
      if not isinstance(value, QList[QDoubleVector3D]):
        raise TypeException('right', value, QList[QDoubleVector3D])
      #  writes the data member PolygonVector
      #      QGeoCameraTilesPrivate::ClippedFootprint::right
      self.uglySide.call(
          'ritual_set_22QGeoCameraTilesPrivate16ClippedFootprint5right',
          self._valueOf(value),
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> ClippedFootprint:
      """
      Gives a new QGeoCameraTilesPrivate::ClippedFootprint made by Qt's copy
      constructor: a C++ QGeoCameraTilesPrivate::ClippedFootprint of its own,
      which Python owns, holding what this one holds.
      """
      return QGeoCameraTilesPrivate.ClippedFootprint(self)

    def __deepcopy__(self, memo: dict) -> ClippedFootprint:
      """As '__copy__': C++ copies a QGeoCameraTilesPrivate::ClippedFootprint whole."""
      return QGeoCameraTilesPrivate.ClippedFootprint(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QGeoCameraTilesPrivate::ClippedFootprint::ClippedFootprint()', which
      is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qgeocameratilesprivate-clippedfootprint.html
      """
      #  QGeoCameraTilesPrivate::ClippedFootprint::ClippedFootprint()
      self._noteCreation(
          QGeoCameraTilesPrivate.ClippedFootprint, lambda: Rituals.callFrom(
              'QtLocation',
              'ritual_ZN22QGeoCameraTilesPrivate16ClippedFootprintC1Ev',
          ))

    @overload(
        QList[QDoubleVector3D], QList[QDoubleVector3D],
        QList[QDoubleVector3D],
    )
    def __init__(
        self,
        left_: QList[QDoubleVector3D],
        mid_: QList[QDoubleVector3D],
        right_: QList[QDoubleVector3D],
    ) -> None:
      """
      Notes what was given, for Qt's
      'QGeoCameraTilesPrivate::ClippedFootprint::ClippedFootprint(const
      PolygonVector &left_, const PolygonVector &mid_, const PolygonVector
      &right_)', which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qgeocameratilesprivate-clippedfootprint.html

      Parameters
      ----------

      left_ : QList[QDoubleVector3D]
        Passed on as a list of Qt: Qt reads the C++ list, which stays
        Python's own. A list or tuple of Python is made into one first, and
        refused when an element does not fit.

      mid_ : QList[QDoubleVector3D]
        Passed on as a list of Qt: Qt reads the C++ list, which stays
        Python's own. A list or tuple of Python is made into one first, and
        refused when an element does not fit.

      right_ : QList[QDoubleVector3D]
        Passed on as a list of Qt: Qt reads the C++ list, which stays
        Python's own. A list or tuple of Python is made into one first, and
        refused when an element does not fit.
      """
      #  QGeoCameraTilesPrivate::ClippedFootprint::ClippedFootprint(const
      #      PolygonVector &left_, const PolygonVector &mid_, const
      #      PolygonVector &right_)
      self._noteCreation(
          QGeoCameraTilesPrivate.ClippedFootprint, lambda: Rituals.callFrom(
              'QtLocation',
              'ritual_ZN22QGeoCameraTilesPrivate16ClippedFootprintC1ERK5QLi'
              'stI15QDoubleVector3DES5_S5_',
              self._valueOf(left_), self._valueOf(mid_),
              self._valueOf(right_),
          ))

    @overload(THIS)
    def __init__(
        self,
        other: QGeoCameraTilesPrivate.ClippedFootprint,
    ) -> None:
      """
      Notes what was given, for Qt's
      'QGeoCameraTilesPrivate::ClippedFootprint::ClippedFootprint(const
      QGeoCameraTilesPrivate::ClippedFootprint &other)', which is called at
      the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qgeocameratilesprivate-clippedfootprint.html

      Parameters
      ----------

      other : QGeoCameraTilesPrivate.ClippedFootprint
        Passed on as a value: Qt reads the C++
        QGeoCameraTilesPrivate::ClippedFootprint, which stays Python's own.
      """
      #  QGeoCameraTilesPrivate::ClippedFootprint::ClippedFootprint(const
      #      QGeoCameraTilesPrivate::ClippedFootprint &other)
      self._noteCreation(
          QGeoCameraTilesPrivate.ClippedFootprint, lambda: Rituals.callFrom(
              'QtLocation',
              'ritual_ZN22QGeoCameraTilesPrivate16ClippedFootprintC1ERKS0_',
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

  class TileMap(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QGeoCameraTilesPrivate::TileMap: a plain Python
    object standing in front of one C++ QGeoCameraTilesPrivate::TileMap.

    C++ hands a QGeoCameraTilesPrivate::TileMap around as a copy, so every
    C++ QGeoCameraTilesPrivate::TileMap behind a cute one is Python's own: it
    is removed, by the ritual named in '__delete_ritual__', when the cute
    object goes.

    What exists
    -----------

    Every function of Qt's QGeoCameraTilesPrivate::TileMap that has a ritual
    and that Python can call so far, 1 name in all: 'add'. It can be made
    from Python, in 2 ways; see '__init__'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QGeoCameraTilesPrivate::TileMap::~TileMap()': the destructor:
      Python removes its C++ QGeoCameraTilesPrivate::TileMap by it, and has
      no other use for it.

    What to expect
    --------------

    - The C++ QGeoCameraTilesPrivate::TileMap is created at the first use,
      not by 'QGeoCameraTilesPrivate::TileMap(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QGeoCameraTilesPrivate::TileMap back gives a copy
      the ritual made for Python, in a new cute
      QGeoCameraTilesPrivate::TileMap.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QGeoCameraTilesPrivate::TileMap'

    #  Qt's '~QGeoCameraTilesPrivate::TileMap()'. Naming it makes this a
    #  value class: Python owns every C++ QGeoCameraTilesPrivate::TileMap
    #  behind a cute one, and removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN22QGeoCameraTilesPrivate7TileMapD1Ev'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> TileMap:
      """
      Gives a new QGeoCameraTilesPrivate::TileMap made by Qt's copy
      constructor: a C++ QGeoCameraTilesPrivate::TileMap of its own, which
      Python owns, holding what this one holds.
      """
      return QGeoCameraTilesPrivate.TileMap(self)

    def __deepcopy__(self, memo: dict) -> TileMap:
      """As '__copy__': C++ copies a QGeoCameraTilesPrivate::TileMap whole."""
      return QGeoCameraTilesPrivate.TileMap(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QGeoCameraTilesPrivate::TileMap::TileMap()', which is called at the
      first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qgeocameratilesprivate-tilemap.html#TileMap
      """
      #  QGeoCameraTilesPrivate::TileMap::TileMap()
      self._noteCreation(
          QGeoCameraTilesPrivate.TileMap, lambda: Rituals.callFrom(
              'QtLocation', 'ritual_ZN22QGeoCameraTilesPrivate7TileMapC1Ev',
          ))

    @overload(THIS)
    def __init__(self, other: QGeoCameraTilesPrivate.TileMap) -> None:
      """
      Notes what was given, for Qt's
      'QGeoCameraTilesPrivate::TileMap::TileMap(const
      QGeoCameraTilesPrivate::TileMap &other)', which is called at the first
      use.

      Qt's own words:
      https://doc.qt.io/qt-6/qgeocameratilesprivate-tilemap.html#TileMap

      Parameters
      ----------

      other : QGeoCameraTilesPrivate.TileMap
        Passed on as a value: Qt reads the C++
        QGeoCameraTilesPrivate::TileMap, which stays Python's own.
      """
      #  QGeoCameraTilesPrivate::TileMap::TileMap(const
      #      QGeoCameraTilesPrivate::TileMap &other)
      self._noteCreation(
          QGeoCameraTilesPrivate.TileMap, lambda: Rituals.callFrom(
              'QtLocation',
              'ritual_ZN22QGeoCameraTilesPrivate7TileMapC1ERKS0_',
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

    @overload(int, int)
    def add(self, tileX: int, tileY: int) -> None:
      """
      Calls Qt's 'void QGeoCameraTilesPrivate::TileMap::add(int tileX, int
      tileY)'.

      Qt's own words:
      https://doc.qt.io/qt-6/qgeocameratilesprivate-tilemap.html#add

      Parameters
      ----------

      tileX : int
        Passed on as it is.

      tileY : int
        Passed on as it is.
      """
      #  void QGeoCameraTilesPrivate::TileMap::add(int tileX, int tileY)
      self.uglySide.call(
          'ritual_ZN22QGeoCameraTilesPrivate7TileMap3addEii', tileX, tileY,
      )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(QGeoCameraTiles)
  @overload(NoneType)
  def get(o: Optional[QGeoCameraTiles]) -> Optional[QGeoCameraTilesPrivate]:
    """
    Calls Qt's 'QGeoCameraTilesPrivate
    *QGeoCameraTilesPrivate::get(QGeoCameraTiles *o)'.

    Qt's own words: https://doc.qt.io/qt-6/qgeocameratilesprivate.html#get

    Parameters
    ----------

    o : Optional[QGeoCameraTiles]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    Optional[QGeoCameraTilesPrivate]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QGeoCameraTilesPrivate *QGeoCameraTilesPrivate::get(QGeoCameraTiles
    #      *o)
    address = Rituals.callFrom(
        'QtLocation',
        'ritual_ZN22QGeoCameraTilesPrivate3getEP15QGeoCameraTiles',
        CuteMixin._addressOf(o),
    )
    return QGeoCameraTilesPrivate._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QGeoCameraTilesPrivate'

  #  Qt's '~QGeoCameraTilesPrivate()'. Naming it makes this a value class:
  #  Python owns every C++ QGeoCameraTilesPrivate behind a cute one, and
  #  removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN22QGeoCameraTilesPrivateD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QGeoCameraTilesPrivate, each read and written
  #  by rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  m_pluginString = Field()
  m_mapType = Field()
  m_mapVersion = Field()
  m_camera = Field()
  m_screenSize = Field()
  m_visibleArea = Field()
  m_tileSize = Field()
  m_tiles = Field()
  m_intZoomLevel = Field()
  m_sideLength = Field()
  m_dirtyGeometry = Field()
  m_dirtyMetadata = Field()
  m_viewExpansion = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_pluginString.GET
  def _getM_pluginString(self) -> str:
    """
    Reads Qt's data member 'QString QGeoCameraTilesPrivate::m_pluginString'.
    """
    #  reads the data member QString QGeoCameraTilesPrivate::m_pluginString
    return self.uglySide.call(
        'ritual_get_22QGeoCameraTilesPrivate14m_pluginString',
    )

  @m_mapType.GET
  def _getM_mapType(self) -> QGeoMapType:
    """
    Reads Qt's data member 'QGeoMapType QGeoCameraTilesPrivate::m_mapType' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QGeoCameraTilesPrivate. It keeps this object
    alive while it is held.
    """
    #  reads the data member QGeoMapType QGeoCameraTilesPrivate::m_mapType
    address = self.uglySide.call(
        'ritual_get_22QGeoCameraTilesPrivate9m_mapType',
    )
    from . import QGeoMapType
    return QGeoMapType._cuteInside(address, self)

  @m_mapVersion.GET
  def _getM_mapVersion(self) -> int:
    """
    Reads Qt's data member 'int QGeoCameraTilesPrivate::m_mapVersion'.
    """
    #  reads the data member int QGeoCameraTilesPrivate::m_mapVersion
    return self.uglySide.call(
        'ritual_get_22QGeoCameraTilesPrivate12m_mapVersion',
    )

  @m_camera.GET
  def _getM_camera(self) -> QGeoCameraData:
    """
    Reads Qt's data member 'QGeoCameraData QGeoCameraTilesPrivate::m_camera'
    in place: what it gives stands for the member itself, and a change made
    through it changes this QGeoCameraTilesPrivate. It keeps this object
    alive while it is held.
    """
    #  reads the data member QGeoCameraData QGeoCameraTilesPrivate::m_camera
    address = self.uglySide.call(
        'ritual_get_22QGeoCameraTilesPrivate8m_camera',
    )
    from . import QGeoCameraData
    return QGeoCameraData._cuteInside(address, self)

  @m_screenSize.GET
  def _getM_screenSize(self) -> QSize:
    """
    Reads Qt's data member 'QSize QGeoCameraTilesPrivate::m_screenSize' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QGeoCameraTilesPrivate. It keeps this object
    alive while it is held.
    """
    #  reads the data member QSize QGeoCameraTilesPrivate::m_screenSize
    address = self.uglySide.call(
        'ritual_get_22QGeoCameraTilesPrivate12m_screenSize',
    )
    from ..QtCore import QSize
    return QSize._cuteInside(address, self)

  @m_visibleArea.GET
  def _getM_visibleArea(self) -> QRectF:
    """
    Reads Qt's data member 'QRectF QGeoCameraTilesPrivate::m_visibleArea' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QGeoCameraTilesPrivate. It keeps this object
    alive while it is held.
    """
    #  reads the data member QRectF QGeoCameraTilesPrivate::m_visibleArea
    address = self.uglySide.call(
        'ritual_get_22QGeoCameraTilesPrivate13m_visibleArea',
    )
    from ..QtCore import QRectF
    return QRectF._cuteInside(address, self)

  @m_tileSize.GET
  def _getM_tileSize(self) -> int:
    """
    Reads Qt's data member 'int QGeoCameraTilesPrivate::m_tileSize'.
    """
    #  reads the data member int QGeoCameraTilesPrivate::m_tileSize
    return self.uglySide.call(
        'ritual_get_22QGeoCameraTilesPrivate10m_tileSize',
    )

  @m_tiles.GET
  def _getM_tiles(self) -> QSet[QGeoTileSpec]:
    """
    Reads Qt's data member 'QSet<QGeoTileSpec>
    QGeoCameraTilesPrivate::m_tiles' in place: what it gives stands for the
    member itself, and a change made through it changes this
    QGeoCameraTilesPrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QSet<QGeoTileSpec>
    #      QGeoCameraTilesPrivate::m_tiles
    address = self.uglySide.call(
        'ritual_get_22QGeoCameraTilesPrivate7m_tiles',
    )
    from . import QGeoTileSpec
    return QSet[QGeoTileSpec]._cuteInside(address, self)

  @m_intZoomLevel.GET
  def _getM_intZoomLevel(self) -> int:
    """
    Reads Qt's data member 'int QGeoCameraTilesPrivate::m_intZoomLevel'.
    """
    #  reads the data member int QGeoCameraTilesPrivate::m_intZoomLevel
    return self.uglySide.call(
        'ritual_get_22QGeoCameraTilesPrivate14m_intZoomLevel',
    )

  @m_sideLength.GET
  def _getM_sideLength(self) -> int:
    """
    Reads Qt's data member 'int QGeoCameraTilesPrivate::m_sideLength'.
    """
    #  reads the data member int QGeoCameraTilesPrivate::m_sideLength
    return self.uglySide.call(
        'ritual_get_22QGeoCameraTilesPrivate12m_sideLength',
    )

  @m_dirtyGeometry.GET
  def _getM_dirtyGeometry(self) -> bool:
    """
    Reads Qt's data member 'bool QGeoCameraTilesPrivate::m_dirtyGeometry'.
    """
    #  reads the data member bool QGeoCameraTilesPrivate::m_dirtyGeometry
    return self.uglySide.call(
        'ritual_get_22QGeoCameraTilesPrivate15m_dirtyGeometry',
    )

  @m_dirtyMetadata.GET
  def _getM_dirtyMetadata(self) -> bool:
    """
    Reads Qt's data member 'bool QGeoCameraTilesPrivate::m_dirtyMetadata'.
    """
    #  reads the data member bool QGeoCameraTilesPrivate::m_dirtyMetadata
    return self.uglySide.call(
        'ritual_get_22QGeoCameraTilesPrivate15m_dirtyMetadata',
    )

  @m_viewExpansion.GET
  def _getM_viewExpansion(self) -> float:
    """
    Reads Qt's data member 'double QGeoCameraTilesPrivate::m_viewExpansion'.
    """
    #  reads the data member double QGeoCameraTilesPrivate::m_viewExpansion
    return self.uglySide.call(
        'ritual_get_22QGeoCameraTilesPrivate15m_viewExpansion',
    )

  @overload(float)
  def createFrustum(self, viewExpansion: float) -> Frustum:
    """
    Calls Qt's 'Frustum QGeoCameraTilesPrivate::createFrustum(double
    viewExpansion) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgeocameratilesprivate.html#createFrustum

    Parameters
    ----------

    viewExpansion : float
      Passed on as it is.

    Returns
    -------

    Frustum
      A new cute Frustum around the copy Qt gave back. Python owns it.
    """
    #  Frustum QGeoCameraTilesPrivate::createFrustum(double viewExpansion)
    #      const
    address = self.uglySide.call(
        'ritual_ZNK22QGeoCameraTilesPrivate13createFrustumEd', viewExpansion,
    )
    from . import Frustum
    return Frustum._cuteOwning(address)

  @overload(Frustum)
  def frustumFootprint(self, frustum: Frustum) -> QList[QDoubleVector3D]:
    """
    Calls Qt's 'PolygonVector QGeoCameraTilesPrivate::frustumFootprint(const
    Frustum &frustum) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgeocameratilesprivate.html#frustumFootprint

    Parameters
    ----------

    frustum : Frustum
      Passed on as a value: Qt reads the C++ Frustum, which stays Python's
      own.

    Returns
    -------

    QList[QDoubleVector3D]
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  PolygonVector QGeoCameraTilesPrivate::frustumFootprint(const Frustum
    #      &frustum) const
    address = self.uglySide.call(
        'ritual_ZNK22QGeoCameraTilesPrivate16frustumFootprintERK7Frustum',
        self._valueOf(frustum),
    )
    from ..QtPositioning import QDoubleVector3D
    return QList[QDoubleVector3D]._cuteOwning(address)

  @overload(QList[QDoubleVector3D])
  def clipFootprintToMap(
      self,
      footprint: QList[QDoubleVector3D],
  ) -> ClippedFootprint:
    """
    Calls Qt's 'ClippedFootprint
    QGeoCameraTilesPrivate::clipFootprintToMap(const PolygonVector
    &footprint) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgeocameratilesprivate.html#clipFootprintToMap

    Parameters
    ----------

    footprint : QList[QDoubleVector3D]
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.

    Returns
    -------

    ClippedFootprint
      A new cute QGeoCameraTilesPrivate::ClippedFootprint around the copy Qt
      gave back. Python owns it.
    """
    #  ClippedFootprint QGeoCameraTilesPrivate::clipFootprintToMap(const
    #      PolygonVector &footprint) const
    address = self.uglySide.call(
        'ritual_ZNK22QGeoCameraTilesPrivate18clipFootprintToMapERK5QListI15'
        'QDoubleVector3DE',
        self._valueOf(footprint),
    )
    return QGeoCameraTilesPrivate.ClippedFootprint._cuteOwning(address)

  @overload(QList[QDoubleVector3D])
  def tilesFromPolygon(
      self,
      polygon: QList[QDoubleVector3D],
  ) -> QSet[QGeoTileSpec]:
    """
    Calls Qt's 'QSet<QGeoTileSpec>
    QGeoCameraTilesPrivate::tilesFromPolygon(const PolygonVector &polygon)
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgeocameratilesprivate.html#tilesFromPolygon

    Parameters
    ----------

    polygon : QList[QDoubleVector3D]
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.

    Returns
    -------

    QSet[QGeoTileSpec]
      A new cute set around the copy Qt gave back. Python owns it.
    """
    #  QSet<QGeoTileSpec> QGeoCameraTilesPrivate::tilesFromPolygon(const
    #      PolygonVector &polygon) const
    address = self.uglySide.call(
        'ritual_ZNK22QGeoCameraTilesPrivate16tilesFromPolygonERK5QListI15QD'
        'oubleVector3DE',
        self._valueOf(polygon),
    )
    from . import QGeoTileSpec
    return QSet[QGeoTileSpec]._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_pluginString.SET
  def _setM_pluginString(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QGeoCameraTilesPrivate::m_pluginString'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('m_pluginString', value, str)
    #  writes the data member QString QGeoCameraTilesPrivate::m_pluginString
    self.uglySide.call(
        'ritual_set_22QGeoCameraTilesPrivate14m_pluginString', value,
    )

  @m_mapType.SET
  def _setM_mapType(self, value: QGeoMapType) -> None:
    """
    Writes Qt's data member 'QGeoMapType QGeoCameraTilesPrivate::m_mapType'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from . import QGeoMapType
    if not isinstance(value, QGeoMapType):
      raise TypeException('m_mapType', value, QGeoMapType)
    #  writes the data member QGeoMapType QGeoCameraTilesPrivate::m_mapType
    self.uglySide.call(
        'ritual_set_22QGeoCameraTilesPrivate9m_mapType',
        self._valueOf(value),
    )

  @m_mapVersion.SET
  def _setM_mapVersion(self, value: int) -> None:
    """
    Writes Qt's data member 'int QGeoCameraTilesPrivate::m_mapVersion'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_mapVersion', value, int)
    #  writes the data member int QGeoCameraTilesPrivate::m_mapVersion
    self.uglySide.call(
        'ritual_set_22QGeoCameraTilesPrivate12m_mapVersion', value,
    )

  @m_camera.SET
  def _setM_camera(self, value: QGeoCameraData) -> None:
    """
    Writes Qt's data member 'QGeoCameraData
    QGeoCameraTilesPrivate::m_camera'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from . import QGeoCameraData
    if not isinstance(value, QGeoCameraData):
      raise TypeException('m_camera', value, QGeoCameraData)
    #  writes the data member QGeoCameraData QGeoCameraTilesPrivate::m_camera
    self.uglySide.call(
        'ritual_set_22QGeoCameraTilesPrivate8m_camera', self._valueOf(value),
    )

  @m_screenSize.SET
  def _setM_screenSize(self, value: QSize) -> None:
    """
    Writes Qt's data member 'QSize QGeoCameraTilesPrivate::m_screenSize'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QSize
    if not isinstance(value, QSize):
      raise TypeException('m_screenSize', value, QSize)
    #  writes the data member QSize QGeoCameraTilesPrivate::m_screenSize
    self.uglySide.call(
        'ritual_set_22QGeoCameraTilesPrivate12m_screenSize',
        self._valueOf(value),
    )

  @m_visibleArea.SET
  def _setM_visibleArea(self, value: QRectF) -> None:
    """
    Writes Qt's data member 'QRectF QGeoCameraTilesPrivate::m_visibleArea'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QRectF
    if not isinstance(value, QRectF):
      raise TypeException('m_visibleArea', value, QRectF)
    #  writes the data member QRectF QGeoCameraTilesPrivate::m_visibleArea
    self.uglySide.call(
        'ritual_set_22QGeoCameraTilesPrivate13m_visibleArea',
        self._valueOf(value),
    )

  @m_tileSize.SET
  def _setM_tileSize(self, value: int) -> None:
    """
    Writes Qt's data member 'int QGeoCameraTilesPrivate::m_tileSize'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_tileSize', value, int)
    #  writes the data member int QGeoCameraTilesPrivate::m_tileSize
    self.uglySide.call(
        'ritual_set_22QGeoCameraTilesPrivate10m_tileSize', value,
    )

  @m_tiles.SET
  def _setM_tiles(self, value: QSet[QGeoTileSpec]) -> None:
    """
    Writes Qt's data member 'QSet<QGeoTileSpec>
    QGeoCameraTilesPrivate::m_tiles'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from . import QGeoTileSpec
    if isinstance(value, (list, tuple)):
      value = QSet[QGeoTileSpec](value)
    if not isinstance(value, QSet[QGeoTileSpec]):
      raise TypeException('m_tiles', value, QSet[QGeoTileSpec])
    #  writes the data member QSet<QGeoTileSpec>
    #      QGeoCameraTilesPrivate::m_tiles
    self.uglySide.call(
        'ritual_set_22QGeoCameraTilesPrivate7m_tiles', self._valueOf(value),
    )

  @m_intZoomLevel.SET
  def _setM_intZoomLevel(self, value: int) -> None:
    """
    Writes Qt's data member 'int QGeoCameraTilesPrivate::m_intZoomLevel'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_intZoomLevel', value, int)
    #  writes the data member int QGeoCameraTilesPrivate::m_intZoomLevel
    self.uglySide.call(
        'ritual_set_22QGeoCameraTilesPrivate14m_intZoomLevel', value,
    )

  @m_sideLength.SET
  def _setM_sideLength(self, value: int) -> None:
    """
    Writes Qt's data member 'int QGeoCameraTilesPrivate::m_sideLength'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_sideLength', value, int)
    #  writes the data member int QGeoCameraTilesPrivate::m_sideLength
    self.uglySide.call(
        'ritual_set_22QGeoCameraTilesPrivate12m_sideLength', value,
    )

  @m_dirtyGeometry.SET
  def _setM_dirtyGeometry(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QGeoCameraTilesPrivate::m_dirtyGeometry'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_dirtyGeometry', value, bool)
    #  writes the data member bool QGeoCameraTilesPrivate::m_dirtyGeometry
    self.uglySide.call(
        'ritual_set_22QGeoCameraTilesPrivate15m_dirtyGeometry', value,
    )

  @m_dirtyMetadata.SET
  def _setM_dirtyMetadata(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QGeoCameraTilesPrivate::m_dirtyMetadata'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_dirtyMetadata', value, bool)
    #  writes the data member bool QGeoCameraTilesPrivate::m_dirtyMetadata
    self.uglySide.call(
        'ritual_set_22QGeoCameraTilesPrivate15m_dirtyMetadata', value,
    )

  @m_viewExpansion.SET
  def _setM_viewExpansion(self, value: float) -> None:
    """
    Writes Qt's data member 'double QGeoCameraTilesPrivate::m_viewExpansion'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_viewExpansion', value, int, float)
    #  writes the data member double QGeoCameraTilesPrivate::m_viewExpansion
    self.uglySide.call(
        'ritual_set_22QGeoCameraTilesPrivate15m_viewExpansion', value,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QGeoCameraTilesPrivate:
    """
    Gives a new QGeoCameraTilesPrivate made by Qt's copy constructor: a C++
    QGeoCameraTilesPrivate of its own, which Python owns, holding what this
    one holds.
    """
    return QGeoCameraTilesPrivate(self)

  def __deepcopy__(self, memo: dict) -> QGeoCameraTilesPrivate:
    """As '__copy__': C++ copies a QGeoCameraTilesPrivate whole."""
    return QGeoCameraTilesPrivate(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QGeoCameraTilesPrivate::QGeoCameraTilesPrivate()', which is called at
    the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qgeocameratilesprivate.html#QGeoCameraTilesPrivate
    """
    #  QGeoCameraTilesPrivate::QGeoCameraTilesPrivate()
    self._noteCreation(QGeoCameraTilesPrivate, lambda: Rituals.callFrom(
        'QtLocation', 'ritual_ZN22QGeoCameraTilesPrivateC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QGeoCameraTilesPrivate) -> None:
    """
    Notes what was given, for Qt's
    'QGeoCameraTilesPrivate::QGeoCameraTilesPrivate(const
    QGeoCameraTilesPrivate &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qgeocameratilesprivate.html#QGeoCameraTilesPrivate

    Parameters
    ----------

    other : QGeoCameraTilesPrivate
      Passed on as a value: Qt reads the C++ QGeoCameraTilesPrivate, which
      stays Python's own.
    """
    #  QGeoCameraTilesPrivate::QGeoCameraTilesPrivate(const
    #      QGeoCameraTilesPrivate &other)
    self._noteCreation(QGeoCameraTilesPrivate, lambda: Rituals.callFrom(
        'QtLocation', 'ritual_ZN22QGeoCameraTilesPrivateC1ERKS_',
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

  def updateMetadata(self) -> None:
    """
    Calls Qt's 'void QGeoCameraTilesPrivate::updateMetadata()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgeocameratilesprivate.html#updateMetadata
    """
    #  void QGeoCameraTilesPrivate::updateMetadata()
    self.uglySide.call('ritual_ZN22QGeoCameraTilesPrivate14updateMetadataEv')

  def updateGeometry(self) -> None:
    """
    Calls Qt's 'void QGeoCameraTilesPrivate::updateGeometry()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgeocameratilesprivate.html#updateGeometry
    """
    #  void QGeoCameraTilesPrivate::updateGeometry()
    self.uglySide.call('ritual_ZN22QGeoCameraTilesPrivate14updateGeometryEv')

  @staticmethod
  def splitPolygonAtAxisValue(*__, **_) -> Never:
    """
    Qt's 'QPair<PolygonVector, PolygonVector>
    QGeoCameraTilesPrivate::splitPolygonAtAxisValue(const PolygonVector
    &polygon, int axis, double value) const': gives a type Python has no way
    to take yet.
    """
    raise NotImplementedError(
        "'QGeoCameraTilesPrivate.splitPolygonAtAxisValue' has no cute "
        "function yet. Qt's 'QPair<PolygonVector, PolygonVector> "
        "QGeoCameraTilesPrivate::splitPolygonAtAxisValue(const "
        "PolygonVector &polygon, int axis, double value) const': gives a "
        "type Python has no way to take yet.")

  @staticmethod
  def tileIntersections(*__, **_) -> Never:
    """
    Qt's 'QList<QPair<double, int>>
    QGeoCameraTilesPrivate::tileIntersections(double p1, int t1, double p2,
    int t2) const': gives a type Python has no way to take yet.
    """
    raise NotImplementedError(
        "'QGeoCameraTilesPrivate.tileIntersections' has no cute function "
        "yet. Qt's 'QList<QPair<double, int>> "
        "QGeoCameraTilesPrivate::tileIntersections(double p1, int t1, "
        "double p2, int t2) const': gives a type Python has no way to take "
        "yet.")
