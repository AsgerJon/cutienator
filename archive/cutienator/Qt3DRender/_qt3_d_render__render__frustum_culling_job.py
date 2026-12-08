"""
Qt3DRender::Render::FrustumCullingJob binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  Qt3DRender/6.12.0/Qt3DRender/private/frustumcullingjob_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means Qt3DRender::Render::FrustumCullingJob to be private: it declares
#  the class in a header it calls private. cutienator does not care. Qt hands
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
from ..Qt3DCore import Qt3DCore
from . import Qt3DRender

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from ..QtGui import QMatrix4x4, QVector4D
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QMatrix4x4 = WAIT['QMatrix4x4']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class FrustumCullingJob(Qt3DCore.QAspectJob):
  """
  The cute side of Qt's Qt3DRender::Render::FrustumCullingJob: a plain Python
  object standing in front of one C++ Qt3DRender::Render::FrustumCullingJob.

  It is built on the cute 'Qt3DCore::QAspectJob', as Qt's
  Qt3DRender::Render::FrustumCullingJob is built on Qt's
  Qt3DCore::QAspectJob, and has everything that class has.

  What exists
  -----------

  Every function of Qt's Qt3DRender::Render::FrustumCullingJob that has a
  ritual and that Python can call so far, 9 names in all: 'setRoot',
  'setManagers', 'setActive', 'isActive', 'setViewProjection',
  'viewProjection', 'isRequired', 'run', 'cullScene'. It can be made from
  Python, in 1 way; see '__init__'. The data members of Qt's
  Qt3DRender::Render::FrustumCullingJob that Python can read are attributes,
  4 in all: 'm_viewProjection', 'm_root', 'm_manager', 'm_active'; see the
  section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'Qt3DRender::Render::FrustumCullingJob::~FrustumCullingJob()': the
    destructor: Python never removes a C++
    Qt3DRender::Render::FrustumCullingJob.
  - Qt's 'void *Qt3DRender::Render::FrustumCullingJob::operator new(size_t
    s)': an operator Python has no name for.
  - Qt's 'void Qt3DRender::Render::FrustumCullingJob::operator delete(void
    *ptr)': an operator Python has no name for.
  - Qt's 'const std::vector<Entity *>
    &Qt3DRender::Render::FrustumCullingJob::visibleEntities() const': gives
    'std::vector<Qt3DRender::Render::Entity *>', which has no cute class yet.

  What to expect
  --------------

  - The C++ Qt3DRender::Render::FrustumCullingJob is created at the first
    use, not by 'Qt3DRender::Render::FrustumCullingJob(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ Qt3DRender::Render::FrustumCullingJob.
  - Each name of Qt's Qt3DRender::Render::FrustumCullingJob that has no cute
    function yet, 'visibleEntities', holds a function that raises
    'NotImplementedError', and its docstring says why.
  """

  #  The classes Qt writes inside Qt3DRender::Render::FrustumCullingJob, each
  #  a class in here as in C++.

  class Plane(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's Qt3DRender::Render::FrustumCullingJob::Plane: a
    plain Python object standing in front of one C++
    Qt3DRender::Render::FrustumCullingJob::Plane.

    C++ hands a Qt3DRender::Render::FrustumCullingJob::Plane around as a
    copy, so every C++ Qt3DRender::Render::FrustumCullingJob::Plane behind a
    cute one is Python's own: it is removed, by the ritual named in
    '__delete_ritual__', when the cute object goes.

    What exists
    -----------

    No function of Qt's Qt3DRender::Render::FrustumCullingJob::Plane yet. It
    can be made from Python, in 2 ways; see '__init__'. The data members of
    Qt's Qt3DRender::Render::FrustumCullingJob::Plane that Python can read
    are attributes, 3 in all: 'planeEquation', 'normal', 'd'; see the section
    'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'Qt3DRender::Render::FrustumCullingJob::Plane::~Plane()': the
      destructor: Python removes its C++
      Qt3DRender::Render::FrustumCullingJob::Plane by it, and has no other
      use for it.

    What to expect
    --------------

    - The C++ Qt3DRender::Render::FrustumCullingJob::Plane is created at the
      first use, not by 'Qt3DRender::Render::FrustumCullingJob::Plane(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a Qt3DRender::Render::FrustumCullingJob::Plane back
      gives a copy the ritual made for Python, in a new cute
      Qt3DRender::Render::FrustumCullingJob::Plane.
    """

    #  The cute classes this class names and is not built on. Each waits
    #  until it is made; see 'WAIT'. A type checker reads the imports at the
    #  top of the file instead.
    if not TYPE_CHECKING:
      QVector4D = WAIT['QVector4D']

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'Qt3DRender::Render::FrustumCullingJob::Plane'

    #  Qt's '~Qt3DRender::Render::FrustumCullingJob::Plane()'. Naming it
    #  makes this a value class: Python owns every C++
    #  Qt3DRender::Render::FrustumCullingJob::Plane behind a cute one, and
    #  removes it by this ritual.
    __delete_ritual__ = (
        'ritual_ZN10Qt3DRender6Render17FrustumCullingJob5PlaneD1Ev')

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's Qt3DRender::Render::FrustumCullingJob::Plane,
    #  each read and written by rituals of its own. A member that is a value
    #  of a class is read in place: what reading it gives stands for the
    #  member itself, so a change made through it changes this object, as in
    #  C++. One that cannot be changed has no function writing it, and
    #  writing it is refused.
    planeEquation = Field()
    normal = Field()
    d = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @planeEquation.GET
    def _getPlaneEquation(self) -> QVector4D:
      """
      Reads Qt's data member 'Vector4D
      Qt3DRender::Render::FrustumCullingJob::Plane::planeEquation'.
      """
      #  reads the data member const Vector4D
      #      Qt3DRender::Render::FrustumCullingJob::Plane::planeEquation
      address = self.uglySide.call(
          'ritual_get_10Qt3DRender6Render17FrustumCullingJob5Plane13planeEq'
          'uation',
      )
      from ..QtGui import QVector4D
      return QVector4D._cuteOwning(address)

    @normal.GET
    def _getNormal(self) -> QVector3D:
      """
      Reads Qt's data member 'Vector3D
      Qt3DRender::Render::FrustumCullingJob::Plane::normal'.
      """
      #  reads the data member const Vector3D
      #      Qt3DRender::Render::FrustumCullingJob::Plane::normal
      address = self.uglySide.call(
          'ritual_get_10Qt3DRender6Render17FrustumCullingJob5Plane6normal',
      )
      from ..QtGui import QVector3D
      return QVector3D._cuteOwning(address)

    @d.GET
    def _getD(self) -> float:
      """
      Reads Qt's data member 'float
      Qt3DRender::Render::FrustumCullingJob::Plane::d'.
      """
      #  reads the data member const float
      #      Qt3DRender::Render::FrustumCullingJob::Plane::d
      return self.uglySide.call(
          'ritual_get_10Qt3DRender6Render17FrustumCullingJob5Plane1d',
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> Plane:
      """
      Gives a new Qt3DRender::Render::FrustumCullingJob::Plane made by Qt's
      copy constructor: a C++ Qt3DRender::Render::FrustumCullingJob::Plane of
      its own, which Python owns, holding what this one holds.
      """
      return FrustumCullingJob.Plane(self)

    def __deepcopy__(self, memo: dict) -> Plane:
      """As '__copy__': C++ copies a Qt3DRender::Render::FrustumCullingJob::Plane whole."""
      return FrustumCullingJob.Plane(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload(QVector4D)
    def __init__(self, planeEquation: QVector4D) -> None:
      """
      Notes what was given, for Qt's
      'Qt3DRender::Render::FrustumCullingJob::Plane::Plane(const Vector4D
      &planeEquation)', which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qt3drender-render-frustumcullingjob-plane.html

      Parameters
      ----------

      planeEquation : QVector4D
        Passed on as a value: Qt reads the C++ QVector4D, which stays
        Python's own.
      """
      #  Qt3DRender::Render::FrustumCullingJob::Plane::Plane(const Vector4D
      #      &planeEquation)
      self._noteCreation(FrustumCullingJob.Plane, lambda: Rituals.callFrom(
          'Qt3DRender',
          'ritual_ZN10Qt3DRender6Render17FrustumCullingJob5PlaneC1ERK9QVect'
          'or4D',
          self._valueOf(planeEquation),
      ))

    @overload(THIS)
    def __init__(self, other: FrustumCullingJob.Plane) -> None:
      """
      Notes what was given, for Qt's
      'Qt3DRender::Render::FrustumCullingJob::Plane::Plane(const
      Qt3DRender::Render::FrustumCullingJob::Plane &other)', which is called
      at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qt3drender-render-frustumcullingjob-plane.html

      Parameters
      ----------

      other : FrustumCullingJob.Plane
        Passed on as a value: Qt reads the C++
        Qt3DRender::Render::FrustumCullingJob::Plane, which stays Python's
        own.
      """
      #  Qt3DRender::Render::FrustumCullingJob::Plane::Plane(const
      #      Qt3DRender::Render::FrustumCullingJob::Plane &other)
      self._noteCreation(FrustumCullingJob.Plane, lambda: Rituals.callFrom(
          'Qt3DRender',
          'ritual_ZN10Qt3DRender6Render17FrustumCullingJob5PlaneC1ERKS2_',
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

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'Qt3DRender::Render::FrustumCullingJob'

  #  A C++ Qt3DRender::Render::FrustumCullingJob Python makes is of a Cute++
  #  class, in which Python can take functions over. This ritual hands one
  #  over; see 'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_Qt3DRender_Render_FrustumCullingJob'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's Qt3DRender::Render::FrustumCullingJob, each
  #  read and written by rituals of its own. A member that is a value of a
  #  class is read in place: what reading it gives stands for the member
  #  itself, so a change made through it changes this object, as in C++. One
  #  that cannot be changed has no function writing it, and writing it is
  #  refused.
  m_viewProjection = Field()
  m_root = Field()
  m_manager = Field()
  m_active = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_viewProjection.GET
  def _getM_viewProjection(self) -> QMatrix4x4:
    """
    Reads Qt's data member 'Matrix4x4
    Qt3DRender::Render::FrustumCullingJob::m_viewProjection'.
    """
    #  reads the data member Matrix4x4
    #      Qt3DRender::Render::FrustumCullingJob::m_viewProjection
    address = self.uglySide.call(
        'ritual_get_10Qt3DRender6Render17FrustumCullingJob16m_viewProjectio'
        'n',
    )
    from ..QtGui import QMatrix4x4
    return QMatrix4x4._cuteOwning(address)

  @m_root.GET
  def _getM_root(self) -> Optional[Qt3DRender.Render.Entity]:
    """
    Reads Qt's data member 'Qt3DRender::Render::Entity *
    Qt3DRender::Render::FrustumCullingJob::m_root'.
    """
    #  reads the data member Entity *
    #      Qt3DRender::Render::FrustumCullingJob::m_root
    address = self.uglySide.call(
        'ritual_get_10Qt3DRender6Render17FrustumCullingJob6m_root',
    )
    return Qt3DRender.Render.Entity._cuteAt(address)

  @m_manager.GET
  def _getM_manager(self) -> Optional[Qt3DRender.Render.NodeManagers]:
    """
    Reads Qt's data member 'Qt3DRender::Render::NodeManagers *
    Qt3DRender::Render::FrustumCullingJob::m_manager'.
    """
    #  reads the data member NodeManagers *
    #      Qt3DRender::Render::FrustumCullingJob::m_manager
    address = self.uglySide.call(
        'ritual_get_10Qt3DRender6Render17FrustumCullingJob9m_manager',
    )
    return Qt3DRender.Render.NodeManagers._cuteAt(address)

  @m_active.GET
  def _getM_active(self) -> bool:
    """
    Reads Qt's data member 'bool
    Qt3DRender::Render::FrustumCullingJob::m_active'.
    """
    #  reads the data member bool
    #      Qt3DRender::Render::FrustumCullingJob::m_active
    return self.uglySide.call(
        'ritual_get_10Qt3DRender6Render17FrustumCullingJob8m_active',
    )

  def isActive(self) -> bool:
    """
    Calls Qt's 'bool Qt3DRender::Render::FrustumCullingJob::isActive()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-frustumcullingjob.html#isActive
    """
    #  bool Qt3DRender::Render::FrustumCullingJob::isActive() const
    return self.uglySide.call(
        'ritual_ZNK10Qt3DRender6Render17FrustumCullingJob8isActiveEv',
    )

  def viewProjection(self) -> QMatrix4x4:
    """
    Calls Qt's 'Matrix4x4
    Qt3DRender::Render::FrustumCullingJob::viewProjection() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-frustumcullingjob.html

    Returns
    -------

    QMatrix4x4
      A new cute QMatrix4x4 around the copy Qt gave back. Python owns it.
    """
    #  Matrix4x4 Qt3DRender::Render::FrustumCullingJob::viewProjection()
    #      const
    address = self.uglySide.call(
        'ritual_ZNK10Qt3DRender6Render17FrustumCullingJob14viewProjectionEv',
    )
    from ..QtGui import QMatrix4x4
    return QMatrix4x4._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_viewProjection.SET
  def _setM_viewProjection(self, value: QMatrix4x4) -> None:
    """
    Writes Qt's data member 'Matrix4x4
    Qt3DRender::Render::FrustumCullingJob::m_viewProjection'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QMatrix4x4
    if not isinstance(value, QMatrix4x4):
      raise TypeException('m_viewProjection', value, QMatrix4x4)
    #  writes the data member Matrix4x4
    #      Qt3DRender::Render::FrustumCullingJob::m_viewProjection
    self.uglySide.call(
        'ritual_set_10Qt3DRender6Render17FrustumCullingJob16m_viewProjectio'
        'n',
        self._valueOf(value),
    )

  @m_root.SET
  def _setM_root(self, value: Qt3DRender.Render.Entity) -> None:
    """
    Writes Qt's data member 'Qt3DRender::Render::Entity *
    Qt3DRender::Render::FrustumCullingJob::m_root'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DRender.Render.Entity, NoneType)):
      raise TypeException(
          'm_root', value, Qt3DRender.Render.Entity, NoneType)
    #  writes the data member Entity *
    #      Qt3DRender::Render::FrustumCullingJob::m_root
    self.uglySide.call(
        'ritual_set_10Qt3DRender6Render17FrustumCullingJob6m_root',
        self._addressOf(value),
    )

  @m_manager.SET
  def _setM_manager(self, value: Qt3DRender.Render.NodeManagers) -> None:
    """
    Writes Qt's data member 'Qt3DRender::Render::NodeManagers *
    Qt3DRender::Render::FrustumCullingJob::m_manager'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DRender.Render.NodeManagers, NoneType)):
      raise TypeException(
          'm_manager', value, Qt3DRender.Render.NodeManagers, NoneType)
    #  writes the data member NodeManagers *
    #      Qt3DRender::Render::FrustumCullingJob::m_manager
    self.uglySide.call(
        'ritual_set_10Qt3DRender6Render17FrustumCullingJob9m_manager',
        self._addressOf(value),
    )

  @m_active.SET
  def _setM_active(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    Qt3DRender::Render::FrustumCullingJob::m_active'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_active', value, bool)
    #  writes the data member bool
    #      Qt3DRender::Render::FrustumCullingJob::m_active
    self.uglySide.call(
        'ritual_set_10Qt3DRender6Render17FrustumCullingJob8m_active', value,
    )

  @overload(WAIT['Qt3DRender.Render.Entity'])
  @overload(NoneType)
  def setRoot(self, root: Optional[Qt3DRender.Render.Entity]) -> None:
    """
    Calls Qt's 'void Qt3DRender::Render::FrustumCullingJob::setRoot(Entity
    *root)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-frustumcullingjob.html#setRoot

    Parameters
    ----------

    root : Optional[Qt3DRender.Render.Entity]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void Qt3DRender::Render::FrustumCullingJob::setRoot(Entity *root)
    self.uglySide.call(
        'ritual_ZN10Qt3DRender6Render17FrustumCullingJob7setRootEPNS0_6Enti'
        'tyE',
        self._addressOf(root),
    )

  @overload(WAIT['Qt3DRender.Render.NodeManagers'])
  @overload(NoneType)
  def setManagers(
      self,
      manager: Optional[Qt3DRender.Render.NodeManagers],
  ) -> None:
    """
    Calls Qt's 'void
    Qt3DRender::Render::FrustumCullingJob::setManagers(NodeManagers
    *manager)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-frustumcullingjob.html

    Parameters
    ----------

    manager : Optional[Qt3DRender.Render.NodeManagers]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void Qt3DRender::Render::FrustumCullingJob::setManagers(NodeManagers
    #      *manager)
    self.uglySide.call(
        'ritual_ZN10Qt3DRender6Render17FrustumCullingJob11setManagersEPNS0_'
        '12NodeManagersE',
        self._addressOf(manager),
    )

  @overload(bool)
  def setActive(self, active: bool) -> None:
    """
    Calls Qt's 'void Qt3DRender::Render::FrustumCullingJob::setActive(bool
    active)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-frustumcullingjob.html#setActive

    Parameters
    ----------

    active : bool
      Passed on as it is.
    """
    #  void Qt3DRender::Render::FrustumCullingJob::setActive(bool active)
    self.uglySide.call(
        'ritual_ZN10Qt3DRender6Render17FrustumCullingJob9setActiveEb',
        active,
    )

  @overload(QMatrix4x4)
  def setViewProjection(self, viewProjection: QMatrix4x4) -> None:
    """
    Calls Qt's 'void
    Qt3DRender::Render::FrustumCullingJob::setViewProjection(const Matrix4x4
    &viewProjection)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-frustumcullingjob.html

    Parameters
    ----------

    viewProjection : QMatrix4x4
      Passed on as a value: Qt reads the C++ QMatrix4x4, which stays Python's
      own.
    """
    #  void Qt3DRender::Render::FrustumCullingJob::setViewProjection(const
    #      Matrix4x4 &viewProjection)
    self.uglySide.call(
        'ritual_ZN10Qt3DRender6Render17FrustumCullingJob17setViewProjection'
        'ERK10QMatrix4x4',
        self._valueOf(viewProjection),
    )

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
    'Qt3DRender::Render::FrustumCullingJob::FrustumCullingJob()', which is
    called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-frustumcullingjob.html
    """
    #  Qt3DRender::Render::FrustumCullingJob::FrustumCullingJob()
    self._noteCreation(FrustumCullingJob, lambda: Rituals.callFrom(
        'Qt3DRender', 'ritual_ZN10Qt3DRender6Render17FrustumCullingJobC1Ev',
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

  def isRequired(self) -> bool:
    """
    Calls Qt's 'bool Qt3DRender::Render::FrustumCullingJob::isRequired()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-frustumcullingjob.html
    """
    #  bool Qt3DRender::Render::FrustumCullingJob::isRequired()
    ritual = 'ritual_ZN10Qt3DRender6Render17FrustumCullingJob10isRequiredEv'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN10Qt3DRender6Render17FrustumCullingJob10isRequiredE'
          'v')
    return self.uglySide.call(ritual)

  def run(self) -> None:
    """
    Calls Qt's 'void Qt3DRender::Render::FrustumCullingJob::run()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-frustumcullingjob.html#run
    """
    #  void Qt3DRender::Render::FrustumCullingJob::run()
    self.uglySide.call(
        'ritual_ZN10Qt3DRender6Render17FrustumCullingJob3runEv',
    )

  @overload(WAIT['Qt3DRender.Render.Entity'], Plane)
  @overload(WAIT['Qt3DRender.Render.Entity'], NoneType)
  @overload(NoneType, Plane)
  @overload(NoneType, NoneType)
  def cullScene(
      self,
      e: Optional[Qt3DRender.Render.Entity],
      planes: Optional[Plane],
  ) -> None:
    """
    Calls Qt's 'void Qt3DRender::Render::FrustumCullingJob::cullScene(Entity
    *e, const Plane *planes)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-frustumcullingjob.html#cullScene

    Parameters
    ----------

    e : Optional[Qt3DRender.Render.Entity]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    planes : Optional[Plane]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void Qt3DRender::Render::FrustumCullingJob::cullScene(Entity *e, const
    #      Plane *planes)
    self.uglySide.call(
        'ritual_ZN10Qt3DRender6Render17FrustumCullingJob9cullSceneEPNS0_6En'
        'tityEPKNS1_5PlaneE',
        self._addressOf(e), self._addressOf(planes),
    )

  @staticmethod
  def visibleEntities(*__, **_) -> Never:
    """
    Qt's 'const std::vector<Entity *>
    &Qt3DRender::Render::FrustumCullingJob::visibleEntities() const': gives
    'std::vector<Qt3DRender::Render::Entity *>', which has no cute class yet.
    """
    raise NotImplementedError(
        "'Qt3DRender.Render.FrustumCullingJob.visibleEntities' has no cute "
        "function yet. Qt's 'const std::vector<Entity *> "
        "&Qt3DRender::Render::FrustumCullingJob::visibleEntities() const': "
        "gives 'std::vector<Qt3DRender::Render::Entity *>', which has no "
        "cute class yet.")
