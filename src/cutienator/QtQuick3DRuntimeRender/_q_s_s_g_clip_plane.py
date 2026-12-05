"""
QSSGClipPlane binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick3DRuntimeRender/6.12.0/QtQuick3DRuntimeRender/private/qssgrenderclippingfrustum_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means QSSGClipPlane to be private: it declares the class in a header it
#  calls private. cutienator does not care. Qt hands objects of the class out
#  all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.keenum import Kee
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, CuteNum, MetaCute, WAIT
from ..occult import Rituals

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from ..QtGui import QVector3D
  from ..QtQuick3DUtils import QSSGBounds3
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QSSGBounds3 = WAIT['QSSGBounds3']
  QVector3D = WAIT['QVector3D']


class QSSGClipPlane(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QSSGClipPlane: a plain Python object standing in
  front of one C++ QSSGClipPlane.

  C++ hands a QSSGClipPlane around as a copy, so every C++ QSSGClipPlane
  behind a cute one is Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QSSGClipPlane that has a ritual and that Python can
  call so far, 6 names in all: 'distance', 'intersectWithLine', 'corner',
  'intersect', 'intersectSimple', 'calculateBBoxEdges'. It can be made from
  Python, in 2 ways; see '__init__'. The data members of Qt's QSSGClipPlane
  that Python can read are attributes, 3 in all: 'normal', 'd', 'mEdges'; see
  the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QSSGClipPlane::~QSSGClipPlane()': the destructor: Python removes
    its C++ QSSGClipPlane by it, and has no other use for it.

  What to expect
  --------------

  - The C++ QSSGClipPlane is created at the first use, not by
    'QSSGClipPlane(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QSSGClipPlane back gives a copy the ritual made for
    Python, in a new cute QSSGClipPlane.
  """

  #  The enums Qt writes inside QSSGClipPlane, each a class in here as in
  #  C++, and the names Qt has for the combinations of its flags enums.

  class BoxEdgeID(CuteNum):
    """
    The enum 'QSSGClipPlane::BoxEdgeID' of Qt, with the 4 names Qt gives in
    it.
    """

    NULL = Kee[int](0)
    xMax = Kee[int](1)
    yMax = Kee[int](2)
    zMax = Kee[int](4)

  #  The classes Qt writes inside QSSGClipPlane, each a class in here as in
  #  C++.

  class BoxEdge(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QSSGClipPlane::BoxEdge: a plain Python object
    standing in front of one C++ QSSGClipPlane::BoxEdge.

    C++ hands a QSSGClipPlane::BoxEdge around as a copy, so every C++
    QSSGClipPlane::BoxEdge behind a cute one is Python's own: it is removed,
    by the ritual named in '__delete_ritual__', when the cute object goes.

    What exists
    -----------

    No function of Qt's QSSGClipPlane::BoxEdge yet. It can be made from
    Python, in 2 ways; see '__init__'. The data members of Qt's
    QSSGClipPlane::BoxEdge that Python can read are attributes, 2 in all:
    'lowerEdge', 'upperEdge'; see the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QSSGClipPlane::BoxEdge::~BoxEdge()': the destructor: Python
      removes its C++ QSSGClipPlane::BoxEdge by it, and has no other use for
      it.

    What to expect
    --------------

    - The C++ QSSGClipPlane::BoxEdge is created at the first use, not by
      'QSSGClipPlane::BoxEdge(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QSSGClipPlane::BoxEdge back gives a copy the ritual
      made for Python, in a new cute QSSGClipPlane::BoxEdge.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QSSGClipPlane::BoxEdge'

    #  Qt's '~QSSGClipPlane::BoxEdge()'. Naming it makes this a value class:
    #  Python owns every C++ QSSGClipPlane::BoxEdge behind a cute one, and
    #  removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN13QSSGClipPlane7BoxEdgeD1Ev'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QSSGClipPlane::BoxEdge, each read and written
    #  by rituals of its own. A member that is a value of a class is read in
    #  place: what reading it gives stands for the member itself, so a change
    #  made through it changes this object, as in C++. One that cannot be
    #  changed has no function writing it, and writing it is refused.
    lowerEdge = Field()
    upperEdge = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @lowerEdge.GET
    def _getLowerEdge(self) -> int:
      """
      Reads Qt's data member 'QSSGClipPlane::BoxEdgeFlag
      QSSGClipPlane::BoxEdge::lowerEdge'.
      """
      #  reads the data member BoxEdgeFlag QSSGClipPlane::BoxEdge::lowerEdge
      return self.uglySide.call(
          'ritual_get_13QSSGClipPlane7BoxEdge9lowerEdge',
      )

    @upperEdge.GET
    def _getUpperEdge(self) -> int:
      """
      Reads Qt's data member 'QSSGClipPlane::BoxEdgeFlag
      QSSGClipPlane::BoxEdge::upperEdge'.
      """
      #  reads the data member BoxEdgeFlag QSSGClipPlane::BoxEdge::upperEdge
      return self.uglySide.call(
          'ritual_get_13QSSGClipPlane7BoxEdge9upperEdge',
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @lowerEdge.SET
    def _setLowerEdge(self, value: int) -> None:
      """
      Writes Qt's data member 'QSSGClipPlane::BoxEdgeFlag
      QSSGClipPlane::BoxEdge::lowerEdge'. Anything but what the member holds
      is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('lowerEdge', value, int)
      #  writes the data member BoxEdgeFlag QSSGClipPlane::BoxEdge::lowerEdge
      self.uglySide.call(
          'ritual_set_13QSSGClipPlane7BoxEdge9lowerEdge', value,
      )

    @upperEdge.SET
    def _setUpperEdge(self, value: int) -> None:
      """
      Writes Qt's data member 'QSSGClipPlane::BoxEdgeFlag
      QSSGClipPlane::BoxEdge::upperEdge'. Anything but what the member holds
      is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('upperEdge', value, int)
      #  writes the data member BoxEdgeFlag QSSGClipPlane::BoxEdge::upperEdge
      self.uglySide.call(
          'ritual_set_13QSSGClipPlane7BoxEdge9upperEdge', value,
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> BoxEdge:
      """
      Gives a new QSSGClipPlane::BoxEdge made by Qt's copy constructor: a C++
      QSSGClipPlane::BoxEdge of its own, which Python owns, holding what this
      one holds.
      """
      return QSSGClipPlane.BoxEdge(self)

    def __deepcopy__(self, memo: dict) -> BoxEdge:
      """As '__copy__': C++ copies a QSSGClipPlane::BoxEdge whole."""
      return QSSGClipPlane.BoxEdge(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's 'QSSGClipPlane::BoxEdge::BoxEdge()',
      which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qssgclipplane-boxedge.html#BoxEdge
      """
      #  QSSGClipPlane::BoxEdge::BoxEdge()
      self._noteCreation(QSSGClipPlane.BoxEdge, lambda: Rituals.callFrom(
          'QtQuick3DRuntimeRender', 'ritual_ZN13QSSGClipPlane7BoxEdgeC1Ev',
      ))

    @overload(THIS)
    def __init__(self, other: QSSGClipPlane.BoxEdge) -> None:
      """
      Notes what was given, for Qt's 'QSSGClipPlane::BoxEdge::BoxEdge(const
      QSSGClipPlane::BoxEdge &other)', which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qssgclipplane-boxedge.html#BoxEdge

      Parameters
      ----------

      other : QSSGClipPlane.BoxEdge
        Passed on as a value: Qt reads the C++ QSSGClipPlane::BoxEdge, which
        stays Python's own.
      """
      #  QSSGClipPlane::BoxEdge::BoxEdge(const QSSGClipPlane::BoxEdge &other)
      self._noteCreation(QSSGClipPlane.BoxEdge, lambda: Rituals.callFrom(
          'QtQuick3DRuntimeRender',
          'ritual_ZN13QSSGClipPlane7BoxEdgeC1ERKS0_',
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

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(QSSGBounds3, int)
  def corner(bounds: QSSGBounds3, edge: int) -> QVector3D:
    """
    Calls Qt's 'QVector3D QSSGClipPlane::corner(const QSSGBounds3 &bounds,
    BoxEdgeFlag edge)'.

    Qt's own words: https://doc.qt.io/qt-6/qssgclipplane.html#corner

    Parameters
    ----------

    bounds : QSSGBounds3
      Passed on as a value: Qt reads the C++ QSSGBounds3, which stays
      Python's own.

    edge : int
      Passed on as it is.

    Returns
    -------

    QVector3D
      A new cute QVector3D around the copy Qt gave back. Python owns it.
    """
    #  QVector3D QSSGClipPlane::corner(const QSSGBounds3 &bounds, BoxEdgeFlag
    #      edge)
    address = Rituals.callFrom(
        'QtQuick3DRuntimeRender',
        'ritual_ZN13QSSGClipPlane6cornerERK11QSSGBounds3h',
        CuteMixin._valueOf(bounds), edge,
    )
    from ..QtGui import QVector3D
    return QVector3D._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QSSGClipPlane'

  #  Qt's '~QSSGClipPlane()'. Naming it makes this a value class: Python owns
  #  every C++ QSSGClipPlane behind a cute one, and removes it by this
  #  ritual.
  __delete_ritual__ = 'ritual_ZN13QSSGClipPlaneD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QSSGClipPlane, each read and written by rituals
  #  of its own. A member that is a value of a class is read in place: what
  #  reading it gives stands for the member itself, so a change made through
  #  it changes this object, as in C++. One that cannot be changed has no
  #  function writing it, and writing it is refused.
  normal = Field()
  d = Field()
  mEdges = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @normal.GET
  def _getNormal(self) -> QVector3D:
    """
    Reads Qt's data member 'QVector3D QSSGClipPlane::normal' in place: what
    it gives stands for the member itself, and a change made through it
    changes this QSSGClipPlane. It keeps this object alive while it is held.
    """
    #  reads the data member QVector3D QSSGClipPlane::normal
    address = self.uglySide.call('ritual_get_13QSSGClipPlane6normal')
    from ..QtGui import QVector3D
    return QVector3D._cuteInside(address, self)

  @d.GET
  def _getD(self) -> float:
    """
    Reads Qt's data member 'float QSSGClipPlane::d'.
    """
    #  reads the data member float QSSGClipPlane::d
    return self.uglySide.call('ritual_get_13QSSGClipPlane1d')

  @mEdges.GET
  def _getMEdges(self) -> BoxEdge:
    """
    Reads Qt's data member 'QSSGClipPlane::BoxEdge QSSGClipPlane::mEdges' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QSSGClipPlane. It keeps this object alive while
    it is held.
    """
    #  reads the data member BoxEdge QSSGClipPlane::mEdges
    address = self.uglySide.call('ritual_get_13QSSGClipPlane6mEdges')
    return QSSGClipPlane.BoxEdge._cuteInside(address, self)

  @overload(QVector3D)
  def distance(self, pt: QVector3D) -> float:
    """
    Calls Qt's 'float QSSGClipPlane::distance(const QVector3D &pt) const'.

    Qt's own words: https://doc.qt.io/qt-6/qssgclipplane.html#distance

    Parameters
    ----------

    pt : QVector3D
      Passed on as a value: Qt reads the C++ QVector3D, which stays Python's
      own.
    """
    #  float QSSGClipPlane::distance(const QVector3D &pt) const
    return self.uglySide.call(
        'ritual_ZNK13QSSGClipPlane8distanceERK9QVector3D', self._valueOf(pt),
    )

  @overload(QVector3D, QVector3D)
  def intersectWithLine(self, p0: QVector3D, p1: QVector3D) -> QVector3D:
    """
    Calls Qt's 'QVector3D QSSGClipPlane::intersectWithLine(const QVector3D
    &p0, const QVector3D &p1) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgclipplane.html#intersectWithLine

    Parameters
    ----------

    p0 : QVector3D
      Passed on as a value: Qt reads the C++ QVector3D, which stays Python's
      own.

    p1 : QVector3D
      Passed on as a value: Qt reads the C++ QVector3D, which stays Python's
      own.

    Returns
    -------

    QVector3D
      A new cute QVector3D around the copy Qt gave back. Python owns it.
    """
    #  QVector3D QSSGClipPlane::intersectWithLine(const QVector3D &p0, const
    #      QVector3D &p1) const
    address = self.uglySide.call(
        'ritual_ZNK13QSSGClipPlane17intersectWithLineERK9QVector3DS2_',
        self._valueOf(p0), self._valueOf(p1),
    )
    from ..QtGui import QVector3D
    return QVector3D._cuteOwning(address)

  @overload(QSSGBounds3)
  def intersect(self, bounds: QSSGBounds3) -> int:
    """
    Calls Qt's 'int QSSGClipPlane::intersect(const QSSGBounds3 &bounds)
    const'.

    Qt's own words: https://doc.qt.io/qt-6/qssgclipplane.html#intersect

    Parameters
    ----------

    bounds : QSSGBounds3
      Passed on as a value: Qt reads the C++ QSSGBounds3, which stays
      Python's own.
    """
    #  int QSSGClipPlane::intersect(const QSSGBounds3 &bounds) const
    return self.uglySide.call(
        'ritual_ZNK13QSSGClipPlane9intersectERK11QSSGBounds3',
        self._valueOf(bounds),
    )

  @overload(QSSGBounds3)
  def intersectSimple(self, bounds: QSSGBounds3) -> bool:
    """
    Calls Qt's 'bool QSSGClipPlane::intersectSimple(const QSSGBounds3
    &bounds) const'.

    Qt's own words: https://doc.qt.io/qt-6/qssgclipplane.html#intersectSimple

    Parameters
    ----------

    bounds : QSSGBounds3
      Passed on as a value: Qt reads the C++ QSSGBounds3, which stays
      Python's own.
    """
    #  bool QSSGClipPlane::intersectSimple(const QSSGBounds3 &bounds) const
    return self.uglySide.call(
        'ritual_ZNK13QSSGClipPlane15intersectSimpleERK11QSSGBounds3',
        self._valueOf(bounds),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @normal.SET
  def _setNormal(self, value: QVector3D) -> None:
    """
    Writes Qt's data member 'QVector3D QSSGClipPlane::normal'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QVector3D
    if not isinstance(value, QVector3D):
      raise TypeException('normal', value, QVector3D)
    #  writes the data member QVector3D QSSGClipPlane::normal
    self.uglySide.call(
        'ritual_set_13QSSGClipPlane6normal', self._valueOf(value),
    )

  @d.SET
  def _setD(self, value: float) -> None:
    """
    Writes Qt's data member 'float QSSGClipPlane::d'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('d', value, int, float)
    #  writes the data member float QSSGClipPlane::d
    self.uglySide.call('ritual_set_13QSSGClipPlane1d', value)

  @mEdges.SET
  def _setMEdges(self, value: BoxEdge) -> None:
    """
    Writes Qt's data member 'QSSGClipPlane::BoxEdge QSSGClipPlane::mEdges'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, QSSGClipPlane.BoxEdge):
      raise TypeException('mEdges', value, QSSGClipPlane.BoxEdge)
    #  writes the data member BoxEdge QSSGClipPlane::mEdges
    self.uglySide.call(
        'ritual_set_13QSSGClipPlane6mEdges', self._valueOf(value),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QSSGClipPlane:
    """
    Gives a new QSSGClipPlane made by Qt's copy constructor: a C++
    QSSGClipPlane of its own, which Python owns, holding what this one holds.
    """
    return QSSGClipPlane(self)

  def __deepcopy__(self, memo: dict) -> QSSGClipPlane:
    """As '__copy__': C++ copies a QSSGClipPlane whole."""
    return QSSGClipPlane(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'QSSGClipPlane::QSSGClipPlane()', which is
    called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qssgclipplane.html#QSSGClipPlane
    """
    #  QSSGClipPlane::QSSGClipPlane()
    self._noteCreation(QSSGClipPlane, lambda: Rituals.callFrom(
        'QtQuick3DRuntimeRender', 'ritual_ZN13QSSGClipPlaneC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QSSGClipPlane) -> None:
    """
    Notes what was given, for Qt's 'QSSGClipPlane::QSSGClipPlane(const
    QSSGClipPlane &other)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qssgclipplane.html#QSSGClipPlane

    Parameters
    ----------

    other : QSSGClipPlane
      Passed on as a value: Qt reads the C++ QSSGClipPlane, which stays
      Python's own.
    """
    #  QSSGClipPlane::QSSGClipPlane(const QSSGClipPlane &other)
    self._noteCreation(QSSGClipPlane, lambda: Rituals.callFrom(
        'QtQuick3DRuntimeRender', 'ritual_ZN13QSSGClipPlaneC1ERKS_',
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

  def calculateBBoxEdges(self) -> None:
    """
    Calls Qt's 'void QSSGClipPlane::calculateBBoxEdges()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgclipplane.html#calculateBBoxEdges
    """
    #  void QSSGClipPlane::calculateBBoxEdges()
    self.uglySide.call('ritual_ZN13QSSGClipPlane18calculateBBoxEdgesEv')
