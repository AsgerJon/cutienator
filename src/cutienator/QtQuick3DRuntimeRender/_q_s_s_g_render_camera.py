"""
QSSGRenderCamera binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick3DRuntimeRender/6.12.0/QtQuick3DRuntimeRender/private/qssgrendercamera_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means QSSGRenderCamera to be private: it declares the class in a header
#  it calls private. cutienator does not care. Qt hands objects of the class
#  out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.keenum import Kee
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, CuteNum, MetaCute, WAIT
from ..occult import Rituals
from ..QtGui import QVector2D
from . import QSSGRenderGraphObject, QSSGRenderNode

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never

  from ..QtCore import QRectF
  from ..QtGui import QMatrix4x4, QVector3D
  from . import QSSGRenderCameraConfiguration, QSSGRenderCameraFieldOfView
  from . import QSSGRenderRay
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QMatrix4x4 = WAIT['QMatrix4x4']
  QRectF = WAIT['QRectF']
  QSSGRenderCameraConfiguration = WAIT['QSSGRenderCameraConfiguration']
  QSSGRenderCameraFieldOfView = WAIT['QSSGRenderCameraFieldOfView']
  QVector3D = WAIT['QVector3D']


class QSSGRenderCamera(QSSGRenderNode):
  """
  The cute side of Qt's QSSGRenderCamera: a plain Python object standing in
  front of one C++ QSSGRenderCamera.

  It is built on the cute 'QSSGRenderNode', as Qt's QSSGRenderCamera is built
  on Qt's QSSGRenderNode, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QSSGRenderCamera that has a ritual and that Python
  can call so far, 14 names in all: 'lookAt', 'calculateProjectionInternal',
  'calculateProjection', 'computeFrustumOrtho', 'computeFrustumPerspective',
  'computeCustomFrustum', 'calculateViewProjectionMatrix',
  'calculateViewProjectionWithoutTranslation', 'unproject', 'isDirty',
  'markDirty', 'clearDirty', 'getLevelOfDetailMultiplier', 'getDpr'. It can
  be made from Python, in 1 way; see '__init__'. The data members of Qt's
  QSSGRenderCamera that Python can read are attributes, 12 in all:
  'clipPlanes', 'fov', 'customFrustum', 'magnification', 'projection',
  'levelOfDetailPixelThreshold', 'layerMask', 'enableFrustumClipping',
  'frustumScale', 'previousInViewport', 'dpr', 'cameraDirtyFlags'; see the
  section 'NAMESPACE'.

  What has no ritual
  ------------------

  1 of the 17 functions Qt declares: 1 cannot be called and cannot be called
  through the meta-object and cannot be copied.

  What to expect
  --------------

  - The C++ QSSGRenderCamera is created at the first use, not by
    'QSSGRenderCamera(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QSSGRenderCamera.
  - Each name of Qt's QSSGRenderCamera that has no cute function yet,
    'setCustomProjection', holds a function that raises
    'NotImplementedError', and its docstring says why.
  - Qt's QSSGRenderCamera has static functions beside functions of the object
    at 'calculateViewProjectionMatrix'. Through an object, as in C++, a call
    only a static function takes is handed to it, through the class.
  """

  #  The enums Qt writes inside QSSGRenderCamera, each a class in here as in
  #  C++, and the names Qt has for the combinations of its flags enums.

  class DirtyFlag(CuteNum, scoped=True):
    """
    The enum 'QSSGRenderCamera::DirtyFlag' of Qt, with the 2 names Qt gives
    in it. C++ keeps these names inside the enum, so the class that holds the
    enum does not have them.
    """

    CameraDirty = Kee[int](1)
    LayerMaskDirty = Kee[int](2)

  #  The classes Qt writes inside QSSGRenderCamera, each a class in here as
  #  in C++.

  class ClipPlanes(QVector2D):
    """
    The cute side of Qt's QSSGRenderCamera::ClipPlanes: a plain Python object
    standing in front of one C++ QSSGRenderCamera::ClipPlanes.

    It is built on the cute 'QVector2D', as Qt's QSSGRenderCamera::ClipPlanes
    is built on Qt's QVector2D, and has everything that class has.

    C++ hands a QSSGRenderCamera::ClipPlanes around as a copy, so every C++
    QSSGRenderCamera::ClipPlanes behind a cute one is Python's own: it is
    removed, by the ritual named in '__delete_ritual__', when the cute object
    goes.

    What exists
    -----------

    Every function of Qt's QSSGRenderCamera::ClipPlanes that has a ritual and
    that Python can call so far, 4 names in all: 'clipNear', 'clipFar',
    'setClipNear', 'setClipFar'. It can be made from Python, in 3 ways; see
    '__init__'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QSSGRenderCamera::ClipPlanes::~ClipPlanes()': the destructor:
      Python removes its C++ QSSGRenderCamera::ClipPlanes by it, and has no
      other use for it.

    What to expect
    --------------

    - The C++ QSSGRenderCamera::ClipPlanes is created at the first use, not
      by 'QSSGRenderCamera::ClipPlanes(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QSSGRenderCamera::ClipPlanes back gives a copy the
      ritual made for Python, in a new cute QSSGRenderCamera::ClipPlanes.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QSSGRenderCamera::ClipPlanes'

    #  Qt's '~QSSGRenderCamera::ClipPlanes()'. Naming it makes this a value
    #  class: Python owns every C++ QSSGRenderCamera::ClipPlanes behind a
    #  cute one, and removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN16QSSGRenderCamera10ClipPlanesD1Ev'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def clipNear(self) -> float:
      """
      Calls Qt's 'float QSSGRenderCamera::ClipPlanes::clipNear() const'.

      Qt's own words:
      https://doc.qt.io/qt-6/qssgrendercamera-clipplanes.html#clipNear
      """
      #  float QSSGRenderCamera::ClipPlanes::clipNear() const
      return self.uglySide.call(
          'ritual_ZNK16QSSGRenderCamera10ClipPlanes8clipNearEv',
      )

    def clipFar(self) -> float:
      """
      Calls Qt's 'float QSSGRenderCamera::ClipPlanes::clipFar() const'.

      Qt's own words:
      https://doc.qt.io/qt-6/qssgrendercamera-clipplanes.html#clipFar
      """
      #  float QSSGRenderCamera::ClipPlanes::clipFar() const
      return self.uglySide.call(
          'ritual_ZNK16QSSGRenderCamera10ClipPlanes7clipFarEv',
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload(float)
    def setClipNear(self, n: float) -> None:
      """
      Calls Qt's 'void QSSGRenderCamera::ClipPlanes::setClipNear(float n)'.

      Qt's own words:
      https://doc.qt.io/qt-6/qssgrendercamera-clipplanes.html#setClipNear

      Parameters
      ----------

      n : float
        Passed on as it is.
      """
      #  void QSSGRenderCamera::ClipPlanes::setClipNear(float n)
      self.uglySide.call(
          'ritual_ZN16QSSGRenderCamera10ClipPlanes11setClipNearEf', n,
      )

    @overload(float)
    def setClipFar(self, f: float) -> None:
      """
      Calls Qt's 'void QSSGRenderCamera::ClipPlanes::setClipFar(float f)'.

      Qt's own words:
      https://doc.qt.io/qt-6/qssgrendercamera-clipplanes.html#setClipFar

      Parameters
      ----------

      f : float
        Passed on as it is.
      """
      #  void QSSGRenderCamera::ClipPlanes::setClipFar(float f)
      self.uglySide.call(
          'ritual_ZN16QSSGRenderCamera10ClipPlanes10setClipFarEf', f,
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> ClipPlanes:
      """
      Gives a new QSSGRenderCamera::ClipPlanes made by Qt's copy constructor:
      a C++ QSSGRenderCamera::ClipPlanes of its own, which Python owns,
      holding what this one holds.
      """
      return QSSGRenderCamera.ClipPlanes(self)

    def __deepcopy__(self, memo: dict) -> ClipPlanes:
      """As '__copy__': C++ copies a QSSGRenderCamera::ClipPlanes whole."""
      return QSSGRenderCamera.ClipPlanes(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QSSGRenderCamera::ClipPlanes::ClipPlanes()', which is called at the
      first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qssgrendercamera-clipplanes.html#ClipPlanes
      """
      #  QSSGRenderCamera::ClipPlanes::ClipPlanes()
      self._noteCreation(
          QSSGRenderCamera.ClipPlanes, lambda: Rituals.callFrom(
              'QtQuick3DRuntimeRender',
              'ritual_ZN16QSSGRenderCamera10ClipPlanesC1Ev',
          ))

    @overload(float, float)
    def __init__(self, n: float, f: float) -> None:
      """
      Notes what was given, for Qt's
      'QSSGRenderCamera::ClipPlanes::ClipPlanes(float n, float f)', which is
      called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qssgrendercamera-clipplanes.html#ClipPlanes

      Parameters
      ----------

      n : float
        Passed on as it is.

      f : float
        Passed on as it is.
      """
      #  QSSGRenderCamera::ClipPlanes::ClipPlanes(float n, float f)
      self._noteCreation(
          QSSGRenderCamera.ClipPlanes, lambda: Rituals.callFrom(
              'QtQuick3DRuntimeRender',
              'ritual_ZN16QSSGRenderCamera10ClipPlanesC1Eff',
              n, f,
          ))

    @overload(THIS)
    def __init__(self, other: QSSGRenderCamera.ClipPlanes) -> None:
      """
      Notes what was given, for Qt's
      'QSSGRenderCamera::ClipPlanes::ClipPlanes(const
      QSSGRenderCamera::ClipPlanes &other)', which is called at the first
      use.

      Qt's own words:
      https://doc.qt.io/qt-6/qssgrendercamera-clipplanes.html#ClipPlanes

      Parameters
      ----------

      other : QSSGRenderCamera.ClipPlanes
        Passed on as a value: Qt reads the C++ QSSGRenderCamera::ClipPlanes,
        which stays Python's own.
      """
      #  QSSGRenderCamera::ClipPlanes::ClipPlanes(const
      #      QSSGRenderCamera::ClipPlanes &other)
      self._noteCreation(
          QSSGRenderCamera.ClipPlanes, lambda: Rituals.callFrom(
              'QtQuick3DRuntimeRender',
              'ritual_ZN16QSSGRenderCamera10ClipPlanesC1ERKS0_',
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

  class Frustum(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QSSGRenderCamera::Frustum: a plain Python object
    standing in front of one C++ QSSGRenderCamera::Frustum.

    C++ hands a QSSGRenderCamera::Frustum around as a copy, so every C++
    QSSGRenderCamera::Frustum behind a cute one is Python's own: it is
    removed, by the ritual named in '__delete_ritual__', when the cute object
    goes.

    What exists
    -----------

    No function of Qt's QSSGRenderCamera::Frustum yet. It can be made from
    Python, in 2 ways; see '__init__'. The data members of Qt's
    QSSGRenderCamera::Frustum that Python can read are attributes, 4 in all:
    'top', 'bottom', 'left', 'right'; see the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QSSGRenderCamera::Frustum::~Frustum()': the destructor: Python
      removes its C++ QSSGRenderCamera::Frustum by it, and has no other use
      for it.

    What to expect
    --------------

    - The C++ QSSGRenderCamera::Frustum is created at the first use, not by
      'QSSGRenderCamera::Frustum(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QSSGRenderCamera::Frustum back gives a copy the
      ritual made for Python, in a new cute QSSGRenderCamera::Frustum.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QSSGRenderCamera::Frustum'

    #  Qt's '~QSSGRenderCamera::Frustum()'. Naming it makes this a value
    #  class: Python owns every C++ QSSGRenderCamera::Frustum behind a cute
    #  one, and removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN16QSSGRenderCamera7FrustumD1Ev'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QSSGRenderCamera::Frustum, each read and
    #  written by rituals of its own. A member that is a value of a class is
    #  read in place: what reading it gives stands for the member itself, so
    #  a change made through it changes this object, as in C++. One that
    #  cannot be changed has no function writing it, and writing it is
    #  refused.
    top = Field()
    bottom = Field()
    left = Field()
    right = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @top.GET
    def _getTop(self) -> float:
      """
      Reads Qt's data member 'float QSSGRenderCamera::Frustum::top'.
      """
      #  reads the data member float QSSGRenderCamera::Frustum::top
      return self.uglySide.call('ritual_get_16QSSGRenderCamera7Frustum3top')

    @bottom.GET
    def _getBottom(self) -> float:
      """
      Reads Qt's data member 'float QSSGRenderCamera::Frustum::bottom'.
      """
      #  reads the data member float QSSGRenderCamera::Frustum::bottom
      return self.uglySide.call(
          'ritual_get_16QSSGRenderCamera7Frustum6bottom',
      )

    @left.GET
    def _getLeft(self) -> float:
      """
      Reads Qt's data member 'float QSSGRenderCamera::Frustum::left'.
      """
      #  reads the data member float QSSGRenderCamera::Frustum::left
      return self.uglySide.call('ritual_get_16QSSGRenderCamera7Frustum4left')

    @right.GET
    def _getRight(self) -> float:
      """
      Reads Qt's data member 'float QSSGRenderCamera::Frustum::right'.
      """
      #  reads the data member float QSSGRenderCamera::Frustum::right
      return self.uglySide.call(
          'ritual_get_16QSSGRenderCamera7Frustum5right',
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @top.SET
    def _setTop(self, value: float) -> None:
      """
      Writes Qt's data member 'float QSSGRenderCamera::Frustum::top'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, (int, float)):
        raise TypeException('top', value, int, float)
      #  writes the data member float QSSGRenderCamera::Frustum::top
      self.uglySide.call('ritual_set_16QSSGRenderCamera7Frustum3top', value)

    @bottom.SET
    def _setBottom(self, value: float) -> None:
      """
      Writes Qt's data member 'float QSSGRenderCamera::Frustum::bottom'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, (int, float)):
        raise TypeException('bottom', value, int, float)
      #  writes the data member float QSSGRenderCamera::Frustum::bottom
      self.uglySide.call(
          'ritual_set_16QSSGRenderCamera7Frustum6bottom', value,
      )

    @left.SET
    def _setLeft(self, value: float) -> None:
      """
      Writes Qt's data member 'float QSSGRenderCamera::Frustum::left'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, (int, float)):
        raise TypeException('left', value, int, float)
      #  writes the data member float QSSGRenderCamera::Frustum::left
      self.uglySide.call('ritual_set_16QSSGRenderCamera7Frustum4left', value)

    @right.SET
    def _setRight(self, value: float) -> None:
      """
      Writes Qt's data member 'float QSSGRenderCamera::Frustum::right'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, (int, float)):
        raise TypeException('right', value, int, float)
      #  writes the data member float QSSGRenderCamera::Frustum::right
      self.uglySide.call(
          'ritual_set_16QSSGRenderCamera7Frustum5right', value,
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> Frustum:
      """
      Gives a new QSSGRenderCamera::Frustum made by Qt's copy constructor: a
      C++ QSSGRenderCamera::Frustum of its own, which Python owns, holding
      what this one holds.
      """
      return QSSGRenderCamera.Frustum(self)

    def __deepcopy__(self, memo: dict) -> Frustum:
      """As '__copy__': C++ copies a QSSGRenderCamera::Frustum whole."""
      return QSSGRenderCamera.Frustum(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's 'QSSGRenderCamera::Frustum::Frustum()',
      which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qssgrendercamera-frustum.html#Frustum
      """
      #  QSSGRenderCamera::Frustum::Frustum()
      self._noteCreation(QSSGRenderCamera.Frustum, lambda: Rituals.callFrom(
          'QtQuick3DRuntimeRender',
          'ritual_ZN16QSSGRenderCamera7FrustumC1Ev',
      ))

    @overload(THIS)
    def __init__(self, other: QSSGRenderCamera.Frustum) -> None:
      """
      Notes what was given, for Qt's
      'QSSGRenderCamera::Frustum::Frustum(const QSSGRenderCamera::Frustum
      &other)', which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qssgrendercamera-frustum.html#Frustum

      Parameters
      ----------

      other : QSSGRenderCamera.Frustum
        Passed on as a value: Qt reads the C++ QSSGRenderCamera::Frustum,
        which stays Python's own.
      """
      #  QSSGRenderCamera::Frustum::Frustum(const QSSGRenderCamera::Frustum
      #      &other)
      self._noteCreation(QSSGRenderCamera.Frustum, lambda: Rituals.callFrom(
          'QtQuick3DRuntimeRender',
          'ritual_ZN16QSSGRenderCamera7FrustumC1ERKS0_',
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

  class Magnification(QVector2D):
    """
    The cute side of Qt's QSSGRenderCamera::Magnification: a plain Python
    object standing in front of one C++ QSSGRenderCamera::Magnification.

    It is built on the cute 'QVector2D', as Qt's
    QSSGRenderCamera::Magnification is built on Qt's QVector2D, and has
    everything that class has.

    C++ hands a QSSGRenderCamera::Magnification around as a copy, so every
    C++ QSSGRenderCamera::Magnification behind a cute one is Python's own: it
    is removed, by the ritual named in '__delete_ritual__', when the cute
    object goes.

    What exists
    -----------

    Every function of Qt's QSSGRenderCamera::Magnification that has a ritual
    and that Python can call so far, 4 names in all: 'horizontal',
    'vertical', 'setHorizontal', 'setVertical'. It can be made from Python,
    in 3 ways; see '__init__'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QSSGRenderCamera::Magnification::~Magnification()': the
      destructor: Python removes its C++ QSSGRenderCamera::Magnification by
      it, and has no other use for it.

    What to expect
    --------------

    - The C++ QSSGRenderCamera::Magnification is created at the first use,
      not by 'QSSGRenderCamera::Magnification(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QSSGRenderCamera::Magnification back gives a copy
      the ritual made for Python, in a new cute
      QSSGRenderCamera::Magnification.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QSSGRenderCamera::Magnification'

    #  Qt's '~QSSGRenderCamera::Magnification()'. Naming it makes this a
    #  value class: Python owns every C++ QSSGRenderCamera::Magnification
    #  behind a cute one, and removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN16QSSGRenderCamera13MagnificationD1Ev'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def horizontal(self) -> float:
      """
      Calls Qt's 'float QSSGRenderCamera::Magnification::horizontal() const'.

      Qt's own words:
      https://doc.qt.io/qt-6/qssgrendercamera-magnification.html#horizontal
      """
      #  float QSSGRenderCamera::Magnification::horizontal() const
      return self.uglySide.call(
          'ritual_ZNK16QSSGRenderCamera13Magnification10horizontalEv',
      )

    def vertical(self) -> float:
      """
      Calls Qt's 'float QSSGRenderCamera::Magnification::vertical() const'.

      Qt's own words:
      https://doc.qt.io/qt-6/qssgrendercamera-magnification.html#vertical
      """
      #  float QSSGRenderCamera::Magnification::vertical() const
      return self.uglySide.call(
          'ritual_ZNK16QSSGRenderCamera13Magnification8verticalEv',
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload(float)
    def setHorizontal(self, h: float) -> None:
      """
      Calls Qt's 'void QSSGRenderCamera::Magnification::setHorizontal(float
      h)'.

      Qt's own words:
      https://doc.qt.io/qt-6/qssgrendercamera-magnification.html

      Parameters
      ----------

      h : float
        Passed on as it is.
      """
      #  void QSSGRenderCamera::Magnification::setHorizontal(float h)
      self.uglySide.call(
          'ritual_ZN16QSSGRenderCamera13Magnification13setHorizontalEf', h,
      )

    @overload(float)
    def setVertical(self, v: float) -> None:
      """
      Calls Qt's 'void QSSGRenderCamera::Magnification::setVertical(float
      v)'.

      Qt's own words:
      https://doc.qt.io/qt-6/qssgrendercamera-magnification.html#setVertical

      Parameters
      ----------

      v : float
        Passed on as it is.
      """
      #  void QSSGRenderCamera::Magnification::setVertical(float v)
      self.uglySide.call(
          'ritual_ZN16QSSGRenderCamera13Magnification11setVerticalEf', v,
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> Magnification:
      """
      Gives a new QSSGRenderCamera::Magnification made by Qt's copy
      constructor: a C++ QSSGRenderCamera::Magnification of its own, which
      Python owns, holding what this one holds.
      """
      return QSSGRenderCamera.Magnification(self)

    def __deepcopy__(self, memo: dict) -> Magnification:
      """As '__copy__': C++ copies a QSSGRenderCamera::Magnification whole."""
      return QSSGRenderCamera.Magnification(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QSSGRenderCamera::Magnification::Magnification()', which is called at
      the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qssgrendercamera-magnification.html
      """
      #  QSSGRenderCamera::Magnification::Magnification()
      self._noteCreation(
          QSSGRenderCamera.Magnification, lambda: Rituals.callFrom(
              'QtQuick3DRuntimeRender',
              'ritual_ZN16QSSGRenderCamera13MagnificationC1Ev',
          ))

    @overload(float, float)
    def __init__(self, h: float, v: float) -> None:
      """
      Notes what was given, for Qt's
      'QSSGRenderCamera::Magnification::Magnification(float h, float v)',
      which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qssgrendercamera-magnification.html

      Parameters
      ----------

      h : float
        Passed on as it is.

      v : float
        Passed on as it is.
      """
      #  QSSGRenderCamera::Magnification::Magnification(float h, float v)
      self._noteCreation(
          QSSGRenderCamera.Magnification, lambda: Rituals.callFrom(
              'QtQuick3DRuntimeRender',
              'ritual_ZN16QSSGRenderCamera13MagnificationC1Eff',
              h, v,
          ))

    @overload(THIS)
    def __init__(self, other: QSSGRenderCamera.Magnification) -> None:
      """
      Notes what was given, for Qt's
      'QSSGRenderCamera::Magnification::Magnification(const
      QSSGRenderCamera::Magnification &other)', which is called at the first
      use.

      Qt's own words:
      https://doc.qt.io/qt-6/qssgrendercamera-magnification.html

      Parameters
      ----------

      other : QSSGRenderCamera.Magnification
        Passed on as a value: Qt reads the C++
        QSSGRenderCamera::Magnification, which stays Python's own.
      """
      #  QSSGRenderCamera::Magnification::Magnification(const
      #      QSSGRenderCamera::Magnification &other)
      self._noteCreation(
          QSSGRenderCamera.Magnification, lambda: Rituals.callFrom(
              'QtQuick3DRuntimeRender',
              'ritual_ZN16QSSGRenderCamera13MagnificationC1ERKS0_',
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
  @overload(THIS, QRectF, QSSGRenderCameraConfiguration)
  def calculateProjectionInternal(
      camera: QSSGRenderCamera,
      inViewport: QRectF,
      config: QSSGRenderCameraConfiguration,
  ) -> bool:
    """
    Calls Qt's 'bool
    QSSGRenderCamera::calculateProjectionInternal(QSSGRenderCamera &camera,
    const QRectF &inViewport, Configuration config)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgrendercamera.html#calculateProjectionInternal

    Parameters
    ----------

    camera : QSSGRenderCamera
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    inViewport : QRectF
      Passed on as a value: Qt reads the C++ QRectF, which stays Python's
      own.

    config : QSSGRenderCameraConfiguration
      Passed on as a value: Qt reads the C++ QSSGRenderCameraConfiguration,
      which stays Python's own.
    """
    #  bool QSSGRenderCamera::calculateProjectionInternal(QSSGRenderCamera
    #      &camera, const QRectF &inViewport, Configuration config)
    return Rituals.callFrom(
        'QtQuick3DRuntimeRender',
        'ritual_ZN16QSSGRenderCamera27calculateProjectionInternalERS_RK6QRe'
        'ctF29QSSGRenderCameraConfiguration',
        CuteMixin._addressOf(camera), CuteMixin._valueOf(inViewport),
        CuteMixin._valueOf(config),
    )

  @staticmethod
  @overload(
      QRectF, ClipPlanes, Magnification, QSSGRenderCameraConfiguration,
      QMatrix4x4,
  )
  def computeFrustumOrtho(
      inViewport: QRectF,
      clipPlanes: ClipPlanes,
      magnification: Magnification,
      config: QSSGRenderCameraConfiguration,
      outProjection: QMatrix4x4,
  ) -> bool:
    """
    Calls Qt's 'bool QSSGRenderCamera::computeFrustumOrtho(QRectF inViewport,
    QSSGRenderCamera::ClipPlanes clipPlanes, QSSGRenderCamera::Magnification
    magnification, Configuration config, QMatrix4x4 &outProjection)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgrendercamera.html#computeFrustumOrtho

    Parameters
    ----------

    inViewport : QRectF
      Passed on as a value: Qt reads the C++ QRectF, which stays Python's
      own.

    clipPlanes : ClipPlanes
      Passed on as a value: Qt reads the C++ QSSGRenderCamera::ClipPlanes,
      which stays Python's own.

    magnification : Magnification
      Passed on as a value: Qt reads the C++ QSSGRenderCamera::Magnification,
      which stays Python's own.

    config : QSSGRenderCameraConfiguration
      Passed on as a value: Qt reads the C++ QSSGRenderCameraConfiguration,
      which stays Python's own.

    outProjection : QMatrix4x4
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.
    """
    #  bool QSSGRenderCamera::computeFrustumOrtho(QRectF inViewport,
    #      QSSGRenderCamera::ClipPlanes clipPlanes,
    #      QSSGRenderCamera::Magnification magnification, Configuration
    #      config, QMatrix4x4 &outProjection)
    return Rituals.callFrom(
        'QtQuick3DRuntimeRender',
        'ritual_ZN16QSSGRenderCamera19computeFrustumOrthoE6QRectFNS_10ClipP'
        'lanesENS_13MagnificationE29QSSGRenderCameraConfigurationR10QMatrix'
        '4x4',
        CuteMixin._valueOf(inViewport), CuteMixin._valueOf(clipPlanes),
        CuteMixin._valueOf(magnification), CuteMixin._valueOf(config),
        CuteMixin._addressOf(outProjection),
    )

  @staticmethod
  @overload(QRectF, QSSGRenderCameraFieldOfView, ClipPlanes, QMatrix4x4)
  def computeFrustumPerspective(
      inViewport: QRectF,
      fov: QSSGRenderCameraFieldOfView,
      clipPlanes: ClipPlanes,
      outProjection: QMatrix4x4,
  ) -> bool:
    """
    Calls Qt's 'bool QSSGRenderCamera::computeFrustumPerspective(QRectF
    inViewport, FieldOfView fov, QSSGRenderCamera::ClipPlanes clipPlanes,
    QMatrix4x4 &outProjection)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgrendercamera.html#computeFrustumPerspective

    Parameters
    ----------

    inViewport : QRectF
      Passed on as a value: Qt reads the C++ QRectF, which stays Python's
      own.

    fov : QSSGRenderCameraFieldOfView
      Passed on as a value: Qt reads the C++ QSSGRenderCameraFieldOfView,
      which stays Python's own.

    clipPlanes : ClipPlanes
      Passed on as a value: Qt reads the C++ QSSGRenderCamera::ClipPlanes,
      which stays Python's own.

    outProjection : QMatrix4x4
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.
    """
    #  bool QSSGRenderCamera::computeFrustumPerspective(QRectF inViewport,
    #      FieldOfView fov, QSSGRenderCamera::ClipPlanes clipPlanes,
    #      QMatrix4x4 &outProjection)
    return Rituals.callFrom(
        'QtQuick3DRuntimeRender',
        'ritual_ZN16QSSGRenderCamera25computeFrustumPerspectiveE6QRectF27QS'
        'SGRenderCameraFieldOfViewNS_10ClipPlanesER10QMatrix4x4',
        CuteMixin._valueOf(inViewport), CuteMixin._valueOf(fov),
        CuteMixin._valueOf(clipPlanes), CuteMixin._addressOf(outProjection),
    )

  @staticmethod
  @overload(Frustum, ClipPlanes, QMatrix4x4)
  def computeCustomFrustum(
      frustum: Frustum,
      clipPlanes: ClipPlanes,
      outProjection: QMatrix4x4,
  ) -> bool:
    """
    Calls Qt's 'bool
    QSSGRenderCamera::computeCustomFrustum(QSSGRenderCamera::Frustum frustum,
    QSSGRenderCamera::ClipPlanes clipPlanes, QMatrix4x4 &outProjection)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgrendercamera.html#computeCustomFrustum

    Parameters
    ----------

    frustum : Frustum
      Passed on as a value: Qt reads the C++ QSSGRenderCamera::Frustum, which
      stays Python's own.

    clipPlanes : ClipPlanes
      Passed on as a value: Qt reads the C++ QSSGRenderCamera::ClipPlanes,
      which stays Python's own.

    outProjection : QMatrix4x4
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.
    """
    #  bool QSSGRenderCamera::computeCustomFrustum(QSSGRenderCamera::Frustum
    #      frustum, QSSGRenderCamera::ClipPlanes clipPlanes, QMatrix4x4
    #      &outProjection)
    return Rituals.callFrom(
        'QtQuick3DRuntimeRender',
        'ritual_ZN16QSSGRenderCamera20computeCustomFrustumENS_7FrustumENS_1'
        '0ClipPlanesER10QMatrix4x4',
        CuteMixin._valueOf(frustum), CuteMixin._valueOf(clipPlanes),
        CuteMixin._addressOf(outProjection),
    )

  @staticmethod
  @overload(QMatrix4x4, QMatrix4x4, QMatrix4x4)
  def calculateViewProjectionMatrix(
      globalTransform: QMatrix4x4,
      projection: QMatrix4x4,
      outMatrix: QMatrix4x4,
  ) -> None:
    """
    Calls Qt's 'void QSSGRenderCamera::calculateViewProjectionMatrix(const
    QMatrix4x4 &globalTransform, const QMatrix4x4 &projection, QMatrix4x4
    &outMatrix)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgrendercamera.html

    Parameters
    ----------

    globalTransform : QMatrix4x4
      Passed on as a value: Qt reads the C++ QMatrix4x4, which stays Python's
      own.

    projection : QMatrix4x4
      Passed on as a value: Qt reads the C++ QMatrix4x4, which stays Python's
      own.

    outMatrix : QMatrix4x4
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.
    """
    #  void QSSGRenderCamera::calculateViewProjectionMatrix(const QMatrix4x4
    #      &globalTransform, const QMatrix4x4 &projection, QMatrix4x4
    #      &outMatrix)
    Rituals.callFrom(
        'QtQuick3DRuntimeRender',
        'ritual_ZN16QSSGRenderCamera29calculateViewProjectionMatrixERK10QMa'
        'trix4x4S2_RS0_',
        CuteMixin._valueOf(globalTransform), CuteMixin._valueOf(projection),
        CuteMixin._addressOf(outMatrix),
    )

  @overload(QMatrix4x4, QMatrix4x4)
  def calculateViewProjectionMatrix(
      self,
      globalTransform: QMatrix4x4,
      outMatrix: QMatrix4x4,
  ) -> None:
    """
    Calls Qt's 'void QSSGRenderCamera::calculateViewProjectionMatrix(const
    QMatrix4x4 &globalTransform, QMatrix4x4 &outMatrix) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgrendercamera.html

    Parameters
    ----------

    globalTransform : QMatrix4x4
      Passed on as a value: Qt reads the C++ QMatrix4x4, which stays Python's
      own.

    outMatrix : QMatrix4x4
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.
    """
    #  void QSSGRenderCamera::calculateViewProjectionMatrix(const QMatrix4x4
    #      &globalTransform, QMatrix4x4 &outMatrix) const
    self.uglySide.call(
        'ritual_ZNK16QSSGRenderCamera29calculateViewProjectionMatrixERK10QM'
        'atrix4x4RS0_',
        self._valueOf(globalTransform), self._addressOf(outMatrix),
    )

  @overload(QMatrix4x4, QMatrix4x4, QMatrix4x4)
  def calculateViewProjectionMatrix(
      self,
      *args: object,
      **kwargs: object,
  ) -> None:
    """
    Qt lets a static function be called through an object as well as through
    the class. This is the same call as
    'QSSGRenderCamera.calculateViewProjectionMatrix(...)', which calls Qt's
    'static void QSSGRenderCamera::calculateViewProjectionMatrix(const
    QMatrix4x4 &globalTransform, const QMatrix4x4 &projection, QMatrix4x4
    &outMatrix)'.
    """
    return QSSGRenderCamera.calculateViewProjectionMatrix(*args, **kwargs)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QSSGRenderCamera'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QSSGRenderCamera, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  clipPlanes = Field()
  fov = Field()
  customFrustum = Field()
  magnification = Field()
  projection = Field()
  levelOfDetailPixelThreshold = Field()
  layerMask = Field()
  enableFrustumClipping = Field()
  frustumScale = Field()
  previousInViewport = Field()
  dpr = Field()
  cameraDirtyFlags = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @clipPlanes.GET
  def _getClipPlanes(self) -> ClipPlanes:
    """
    Reads Qt's data member 'QSSGRenderCamera::ClipPlanes
    QSSGRenderCamera::clipPlanes' in place: what it gives stands for the
    member itself, and a change made through it changes this
    QSSGRenderCamera. It keeps this object alive while it is held.
    """
    #  reads the data member ClipPlanes QSSGRenderCamera::clipPlanes
    address = self.uglySide.call('ritual_get_16QSSGRenderCamera10clipPlanes')
    return QSSGRenderCamera.ClipPlanes._cuteInside(address, self)

  @fov.GET
  def _getFov(self) -> QSSGRenderCameraFieldOfView:
    """
    Reads Qt's data member 'QSSGRenderCamera::FieldOfView
    QSSGRenderCamera::fov' in place: what it gives stands for the member
    itself, and a change made through it changes this QSSGRenderCamera. It
    keeps this object alive while it is held.
    """
    #  reads the data member FieldOfView QSSGRenderCamera::fov
    address = self.uglySide.call('ritual_get_16QSSGRenderCamera3fov')
    from . import QSSGRenderCameraFieldOfView
    return QSSGRenderCameraFieldOfView._cuteInside(address, self)

  @customFrustum.GET
  def _getCustomFrustum(self) -> Frustum:
    """
    Reads Qt's data member 'QSSGRenderCamera::Frustum
    QSSGRenderCamera::customFrustum' in place: what it gives stands for the
    member itself, and a change made through it changes this
    QSSGRenderCamera. It keeps this object alive while it is held.
    """
    #  reads the data member Frustum QSSGRenderCamera::customFrustum
    address = self.uglySide.call(
        'ritual_get_16QSSGRenderCamera13customFrustum',
    )
    return QSSGRenderCamera.Frustum._cuteInside(address, self)

  @magnification.GET
  def _getMagnification(self) -> Magnification:
    """
    Reads Qt's data member 'QSSGRenderCamera::Magnification
    QSSGRenderCamera::magnification' in place: what it gives stands for the
    member itself, and a change made through it changes this
    QSSGRenderCamera. It keeps this object alive while it is held.
    """
    #  reads the data member Magnification QSSGRenderCamera::magnification
    address = self.uglySide.call(
        'ritual_get_16QSSGRenderCamera13magnification',
    )
    return QSSGRenderCamera.Magnification._cuteInside(address, self)

  @projection.GET
  def _getProjection(self) -> QMatrix4x4:
    """
    Reads Qt's data member 'QMatrix4x4 QSSGRenderCamera::projection' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QSSGRenderCamera. It keeps this object alive
    while it is held.
    """
    #  reads the data member QMatrix4x4 QSSGRenderCamera::projection
    address = self.uglySide.call('ritual_get_16QSSGRenderCamera10projection')
    from ..QtGui import QMatrix4x4
    return QMatrix4x4._cuteInside(address, self)

  @levelOfDetailPixelThreshold.GET
  def _getLevelOfDetailPixelThreshold(self) -> float:
    """
    Reads Qt's data member 'float
    QSSGRenderCamera::levelOfDetailPixelThreshold'.
    """
    #  reads the data member float
    #      QSSGRenderCamera::levelOfDetailPixelThreshold
    return self.uglySide.call(
        'ritual_get_16QSSGRenderCamera27levelOfDetailPixelThreshold',
    )

  @layerMask.GET
  def _getLayerMask(self) -> int:
    """
    Reads Qt's data member 'quint32 QSSGRenderCamera::layerMask'.
    """
    #  reads the data member quint32 QSSGRenderCamera::layerMask
    return self.uglySide.call('ritual_get_16QSSGRenderCamera9layerMask')

  @enableFrustumClipping.GET
  def _getEnableFrustumClipping(self) -> bool:
    """
    Reads Qt's data member 'bool QSSGRenderCamera::enableFrustumClipping'.
    """
    #  reads the data member bool QSSGRenderCamera::enableFrustumClipping
    return self.uglySide.call(
        'ritual_get_16QSSGRenderCamera21enableFrustumClipping',
    )

  @frustumScale.GET
  def _getFrustumScale(self) -> QVector2D:
    """
    Reads Qt's data member 'QVector2D QSSGRenderCamera::frustumScale' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QSSGRenderCamera. It keeps this object alive
    while it is held.
    """
    #  reads the data member QVector2D QSSGRenderCamera::frustumScale
    address = self.uglySide.call(
        'ritual_get_16QSSGRenderCamera12frustumScale',
    )
    from ..QtGui import QVector2D
    return QVector2D._cuteInside(address, self)

  @previousInViewport.GET
  def _getPreviousInViewport(self) -> QRectF:
    """
    Reads Qt's data member 'QRectF QSSGRenderCamera::previousInViewport' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QSSGRenderCamera. It keeps this object alive
    while it is held.
    """
    #  reads the data member QRectF QSSGRenderCamera::previousInViewport
    address = self.uglySide.call(
        'ritual_get_16QSSGRenderCamera18previousInViewport',
    )
    from ..QtCore import QRectF
    return QRectF._cuteInside(address, self)

  @dpr.GET
  def _getDpr(self) -> float:
    """
    Reads Qt's data member 'float QSSGRenderCamera::dpr'.
    """
    #  reads the data member float QSSGRenderCamera::dpr
    return self.uglySide.call('ritual_get_16QSSGRenderCamera3dpr')

  @cameraDirtyFlags.GET
  def _getCameraDirtyFlags(self) -> int:
    """
    Reads Qt's data member 'QSSGRenderCamera::FlagT
    QSSGRenderCamera::cameraDirtyFlags'.
    """
    #  reads the data member FlagT QSSGRenderCamera::cameraDirtyFlags
    return self.uglySide.call(
        'ritual_get_16QSSGRenderCamera16cameraDirtyFlags',
    )

  @overload(QMatrix4x4, QVector2D, QRectF)
  def unproject(
      self,
      globalTransform: QMatrix4x4,
      inLayerRelativeMouseCoords: QVector2D,
      inViewport: QRectF,
  ) -> QSSGRenderRay:
    """
    Calls Qt's 'QSSGRenderRay QSSGRenderCamera::unproject(const QMatrix4x4
    &globalTransform, const QVector2D &inLayerRelativeMouseCoords, const
    QRectF &inViewport) const'.

    Qt's own words: https://doc.qt.io/qt-6/qssgrendercamera.html#unproject

    Parameters
    ----------

    globalTransform : QMatrix4x4
      Passed on as a value: Qt reads the C++ QMatrix4x4, which stays Python's
      own.

    inLayerRelativeMouseCoords : QVector2D
      Passed on as a value: Qt reads the C++ QVector2D, which stays Python's
      own.

    inViewport : QRectF
      Passed on as a value: Qt reads the C++ QRectF, which stays Python's
      own.

    Returns
    -------

    QSSGRenderRay
      A new cute QSSGRenderRay around the copy Qt gave back. Python owns it.
    """
    #  QSSGRenderRay QSSGRenderCamera::unproject(const QMatrix4x4
    #      &globalTransform, const QVector2D &inLayerRelativeMouseCoords,
    #      const QRectF &inViewport) const
    address = self.uglySide.call(
        'ritual_ZNK16QSSGRenderCamera9unprojectERK10QMatrix4x4RK9QVector2DR'
        'K6QRectF',
        self._valueOf(globalTransform),
        self._valueOf(inLayerRelativeMouseCoords), self._valueOf(inViewport),
    )
    from . import QSSGRenderRay
    return QSSGRenderRay._cuteOwning(address)

  @overload(DirtyFlag)
  def isDirty(self, dirtyFlag: DirtyFlag) -> bool:
    """
    Calls Qt's 'bool QSSGRenderCamera::isDirty(DirtyFlag dirtyFlag) const'.

    Qt's own words: https://doc.qt.io/qt-6/qssgrendercamera.html#isDirty

    Parameters
    ----------

    dirtyFlag : DirtyFlag
      Passed on as its number.
    """
    #  bool QSSGRenderCamera::isDirty(DirtyFlag dirtyFlag) const
    return self.uglySide.call(
        'ritual_ZNK16QSSGRenderCamera7isDirtyENS_9DirtyFlagE',
        dirtyFlag.value,
    )

  def getLevelOfDetailMultiplier(self) -> float:
    """
    Calls Qt's 'float QSSGRenderCamera::getLevelOfDetailMultiplier() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgrendercamera.html#getLevelOfDetailMultiplier
    """
    #  float QSSGRenderCamera::getLevelOfDetailMultiplier() const
    return self.uglySide.call(
        'ritual_ZNK16QSSGRenderCamera26getLevelOfDetailMultiplierEv',
    )

  def getDpr(self) -> float:
    """
    Calls Qt's 'float QSSGRenderCamera::getDpr() const'.

    Qt's own words: https://doc.qt.io/qt-6/qssgrendercamera.html#getDpr
    """
    #  float QSSGRenderCamera::getDpr() const
    return self.uglySide.call('ritual_ZNK16QSSGRenderCamera6getDprEv')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @clipPlanes.SET
  def _setClipPlanes(self, value: ClipPlanes) -> None:
    """
    Writes Qt's data member 'QSSGRenderCamera::ClipPlanes
    QSSGRenderCamera::clipPlanes'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, QSSGRenderCamera.ClipPlanes):
      raise TypeException('clipPlanes', value, QSSGRenderCamera.ClipPlanes)
    #  writes the data member ClipPlanes QSSGRenderCamera::clipPlanes
    self.uglySide.call(
        'ritual_set_16QSSGRenderCamera10clipPlanes', self._valueOf(value),
    )

  @fov.SET
  def _setFov(self, value: QSSGRenderCameraFieldOfView) -> None:
    """
    Writes Qt's data member 'QSSGRenderCamera::FieldOfView
    QSSGRenderCamera::fov'. Anything but what the member holds is refused
    with 'TypeException'.
    """
    from . import QSSGRenderCameraFieldOfView
    if not isinstance(value, QSSGRenderCameraFieldOfView):
      raise TypeException('fov', value, QSSGRenderCameraFieldOfView)
    #  writes the data member FieldOfView QSSGRenderCamera::fov
    self.uglySide.call(
        'ritual_set_16QSSGRenderCamera3fov', self._valueOf(value),
    )

  @customFrustum.SET
  def _setCustomFrustum(self, value: Frustum) -> None:
    """
    Writes Qt's data member 'QSSGRenderCamera::Frustum
    QSSGRenderCamera::customFrustum'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, QSSGRenderCamera.Frustum):
      raise TypeException('customFrustum', value, QSSGRenderCamera.Frustum)
    #  writes the data member Frustum QSSGRenderCamera::customFrustum
    self.uglySide.call(
        'ritual_set_16QSSGRenderCamera13customFrustum', self._valueOf(value),
    )

  @magnification.SET
  def _setMagnification(self, value: Magnification) -> None:
    """
    Writes Qt's data member 'QSSGRenderCamera::Magnification
    QSSGRenderCamera::magnification'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, QSSGRenderCamera.Magnification):
      raise TypeException(
          'magnification', value, QSSGRenderCamera.Magnification)
    #  writes the data member Magnification QSSGRenderCamera::magnification
    self.uglySide.call(
        'ritual_set_16QSSGRenderCamera13magnification', self._valueOf(value),
    )

  @projection.SET
  def _setProjection(self, value: QMatrix4x4) -> None:
    """
    Writes Qt's data member 'QMatrix4x4 QSSGRenderCamera::projection'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QMatrix4x4
    if not isinstance(value, QMatrix4x4):
      raise TypeException('projection', value, QMatrix4x4)
    #  writes the data member QMatrix4x4 QSSGRenderCamera::projection
    self.uglySide.call(
        'ritual_set_16QSSGRenderCamera10projection', self._valueOf(value),
    )

  @levelOfDetailPixelThreshold.SET
  def _setLevelOfDetailPixelThreshold(self, value: float) -> None:
    """
    Writes Qt's data member 'float
    QSSGRenderCamera::levelOfDetailPixelThreshold'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('levelOfDetailPixelThreshold', value, int, float)
    #  writes the data member float
    #      QSSGRenderCamera::levelOfDetailPixelThreshold
    self.uglySide.call(
        'ritual_set_16QSSGRenderCamera27levelOfDetailPixelThreshold', value,
    )

  @layerMask.SET
  def _setLayerMask(self, value: int) -> None:
    """
    Writes Qt's data member 'quint32 QSSGRenderCamera::layerMask'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('layerMask', value, int)
    #  writes the data member quint32 QSSGRenderCamera::layerMask
    self.uglySide.call('ritual_set_16QSSGRenderCamera9layerMask', value)

  @enableFrustumClipping.SET
  def _setEnableFrustumClipping(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QSSGRenderCamera::enableFrustumClipping'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('enableFrustumClipping', value, bool)
    #  writes the data member bool QSSGRenderCamera::enableFrustumClipping
    self.uglySide.call(
        'ritual_set_16QSSGRenderCamera21enableFrustumClipping', value,
    )

  @frustumScale.SET
  def _setFrustumScale(self, value: QVector2D) -> None:
    """
    Writes Qt's data member 'QVector2D QSSGRenderCamera::frustumScale'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QVector2D
    if not isinstance(value, QVector2D):
      raise TypeException('frustumScale', value, QVector2D)
    #  writes the data member QVector2D QSSGRenderCamera::frustumScale
    self.uglySide.call(
        'ritual_set_16QSSGRenderCamera12frustumScale', self._valueOf(value),
    )

  @previousInViewport.SET
  def _setPreviousInViewport(self, value: QRectF) -> None:
    """
    Writes Qt's data member 'QRectF QSSGRenderCamera::previousInViewport'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QRectF
    if not isinstance(value, QRectF):
      raise TypeException('previousInViewport', value, QRectF)
    #  writes the data member QRectF QSSGRenderCamera::previousInViewport
    self.uglySide.call(
        'ritual_set_16QSSGRenderCamera18previousInViewport',
        self._valueOf(value),
    )

  @dpr.SET
  def _setDpr(self, value: float) -> None:
    """
    Writes Qt's data member 'float QSSGRenderCamera::dpr'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('dpr', value, int, float)
    #  writes the data member float QSSGRenderCamera::dpr
    self.uglySide.call('ritual_set_16QSSGRenderCamera3dpr', value)

  @cameraDirtyFlags.SET
  def _setCameraDirtyFlags(self, value: int) -> None:
    """
    Writes Qt's data member 'QSSGRenderCamera::FlagT
    QSSGRenderCamera::cameraDirtyFlags'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('cameraDirtyFlags', value, int)
    #  writes the data member FlagT QSSGRenderCamera::cameraDirtyFlags
    self.uglySide.call(
        'ritual_set_16QSSGRenderCamera16cameraDirtyFlags', value,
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

  @overload(QSSGRenderGraphObject.Type)
  def __init__(self, type: QSSGRenderGraphObject.Type) -> None:
    """
    Notes what was given, for Qt's
    'QSSGRenderCamera::QSSGRenderCamera(QSSGRenderGraphObject::Type type)',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgrendercamera.html#QSSGRenderCamera

    Parameters
    ----------

    type : QSSGRenderGraphObject.Type
      Passed on as its number.
    """
    #  QSSGRenderCamera::QSSGRenderCamera(QSSGRenderGraphObject::Type type)
    self._noteCreation(QSSGRenderCamera, lambda: Rituals.callFrom(
        'QtQuick3DRuntimeRender',
        'ritual_ZN16QSSGRenderCameraC1EN21QSSGRenderGraphObject4TypeE',
        type.value,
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

  @overload(QVector3D, QVector3D, QVector3D, QVector3D)
  def lookAt(
      self,
      inCameraPos: QVector3D,
      inUpDir: QVector3D,
      inTargetPos: QVector3D,
      pivot: QVector3D,
  ) -> None:
    """
    Calls Qt's 'void QSSGRenderCamera::lookAt(const QVector3D &inCameraPos,
    const QVector3D &inUpDir, const QVector3D &inTargetPos, const QVector3D
    &pivot)'.

    Qt's own words: https://doc.qt.io/qt-6/qssgrendercamera.html#lookAt

    Parameters
    ----------

    inCameraPos : QVector3D
      Passed on as a value: Qt reads the C++ QVector3D, which stays Python's
      own.

    inUpDir : QVector3D
      Passed on as a value: Qt reads the C++ QVector3D, which stays Python's
      own.

    inTargetPos : QVector3D
      Passed on as a value: Qt reads the C++ QVector3D, which stays Python's
      own.

    pivot : QVector3D
      Passed on as a value: Qt reads the C++ QVector3D, which stays Python's
      own.
    """
    #  void QSSGRenderCamera::lookAt(const QVector3D &inCameraPos, const
    #      QVector3D &inUpDir, const QVector3D &inTargetPos, const QVector3D
    #      &pivot)
    self.uglySide.call(
        'ritual_ZN16QSSGRenderCamera6lookAtERK9QVector3DS2_S2_S2_',
        self._valueOf(inCameraPos), self._valueOf(inUpDir),
        self._valueOf(inTargetPos), self._valueOf(pivot),
    )

  @overload(QRectF, QSSGRenderCameraConfiguration)
  def calculateProjection(
      self,
      inViewport: QRectF,
      config: QSSGRenderCameraConfiguration,
  ) -> bool:
    """
    Calls Qt's 'bool QSSGRenderCamera::calculateProjection(const QRectF
    &inViewport, Configuration config)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgrendercamera.html#calculateProjection

    Parameters
    ----------

    inViewport : QRectF
      Passed on as a value: Qt reads the C++ QRectF, which stays Python's
      own.

    config : QSSGRenderCameraConfiguration
      Passed on as a value: Qt reads the C++ QSSGRenderCameraConfiguration,
      which stays Python's own.
    """
    #  bool QSSGRenderCamera::calculateProjection(const QRectF &inViewport,
    #      Configuration config)
    return self.uglySide.call(
        'ritual_ZN16QSSGRenderCamera19calculateProjectionERK6QRectF29QSSGRe'
        'nderCameraConfiguration',
        self._valueOf(inViewport), self._valueOf(config),
    )

  @overload(QMatrix4x4, float, float, QMatrix4x4)
  def calculateViewProjectionWithoutTranslation(
      self,
      globalTransform: QMatrix4x4,
      near: float,
      far: float,
      outMatrix: QMatrix4x4,
  ) -> None:
    """
    Calls Qt's 'void
    QSSGRenderCamera::calculateViewProjectionWithoutTranslation(const
    QMatrix4x4 &globalTransform, float near, float far, QMatrix4x4
    &outMatrix) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgrendercamera.html

    Parameters
    ----------

    globalTransform : QMatrix4x4
      Passed on as a value: Qt reads the C++ QMatrix4x4, which stays Python's
      own.

    near : float
      Passed on as it is.

    far : float
      Passed on as it is.

    outMatrix : QMatrix4x4
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.
    """
    #  void QSSGRenderCamera::calculateViewProjectionWithoutTranslation(const
    #      QMatrix4x4 &globalTransform, float near, float far, QMatrix4x4
    #      &outMatrix) const
    self.uglySide.call(
        'ritual_ZNK16QSSGRenderCamera41calculateViewProjectionWithoutTransl'
        'ationERK10QMatrix4x4ffRS0_',
        self._valueOf(globalTransform), near, far,
        self._addressOf(outMatrix),
    )

  @overload(DirtyFlag)
  def markDirty(self, dirtyFlag: DirtyFlag) -> None:
    """
    Calls Qt's 'void QSSGRenderCamera::markDirty(DirtyFlag dirtyFlag)'.

    Qt's own words: https://doc.qt.io/qt-6/qssgrendercamera.html#markDirty

    Parameters
    ----------

    dirtyFlag : DirtyFlag
      Passed on as its number.
    """
    #  void QSSGRenderCamera::markDirty(DirtyFlag dirtyFlag)
    self.uglySide.call(
        'ritual_ZN16QSSGRenderCamera9markDirtyENS_9DirtyFlagE',
        dirtyFlag.value,
    )

  @overload(DirtyFlag)
  def clearDirty(self, dirtyFlag: DirtyFlag) -> None:
    """
    Calls Qt's 'void QSSGRenderCamera::clearDirty(DirtyFlag dirtyFlag)'.

    Qt's own words: https://doc.qt.io/qt-6/qssgrendercamera.html#clearDirty

    Parameters
    ----------

    dirtyFlag : DirtyFlag
      Passed on as its number.
    """
    #  void QSSGRenderCamera::clearDirty(DirtyFlag dirtyFlag)
    self.uglySide.call(
        'ritual_ZN16QSSGRenderCamera10clearDirtyENS_9DirtyFlagE',
        dirtyFlag.value,
    )

  @staticmethod
  def setCustomProjection(*__, **_) -> Never:
    """
    Qt's 'void QSSGRenderCamera::setCustomProjection(const QMatrix4x4
    &proj)': cannot be called and cannot be called through the meta-object
    and cannot be copied: no header file has its code, Qt's source does not
    mark it or its class for use from outside Qt or writes it 'inline' or
    nowhere, and it is no signal, slot or invokable function giving back
    nothing, of a class built on QObject, and Qt's source has no code for it
    that could be told from the rest.
    """
    raise NotImplementedError(
        "'QSSGRenderCamera.setCustomProjection' has no cute function yet. "
        "Qt's 'void QSSGRenderCamera::setCustomProjection(const QMatrix4x4 "
        "&proj)': cannot be called and cannot be called through the "
        "meta-object and cannot be copied: no header file has its code, "
        "Qt's source does not mark it or its class for use from outside Qt "
        "or writes it 'inline' or nowhere, and it is no signal, slot or "
        "invokable function giving back nothing, of a class built on "
        "QObject, and Qt's source has no code for it that could be told "
        "from the rest.")
