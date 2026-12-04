"""
QSSGDebugDrawSystem binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick3DRuntimeRender/6.12.0/QtQuick3DRuntimeRender/private/qssgdebugdrawsystem_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means QSSGDebugDrawSystem to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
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
  from typing import Never, Optional

  from ..QtGui import QColor, QRhiRenderPassDescriptor
  from ..QtGui import QRhiResourceUpdateBatch, QRhiShaderResourceBindings
  from ..QtGui import QVector3D
  from ..QtQuick3DUtils import QSSGBounds3
  from . import QSSGBufferManager, QSSGModelContext, QSSGRenderSubset
  from . import QSSGRhiContext, QSSGRhiGraphicsPipelineState
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QColor = WAIT['QColor']
  QRhiRenderPassDescriptor = WAIT['QRhiRenderPassDescriptor']
  QRhiResourceUpdateBatch = WAIT['QRhiResourceUpdateBatch']
  QRhiShaderResourceBindings = WAIT['QRhiShaderResourceBindings']
  QSSGBounds3 = WAIT['QSSGBounds3']
  QSSGBufferManager = WAIT['QSSGBufferManager']
  QSSGModelContext = WAIT['QSSGModelContext']
  QSSGRenderSubset = WAIT['QSSGRenderSubset']
  QSSGRhiContext = WAIT['QSSGRhiContext']
  QSSGRhiGraphicsPipelineState = WAIT['QSSGRhiGraphicsPipelineState']
  QVector3D = WAIT['QVector3D']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QSSGDebugDrawSystem(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QSSGDebugDrawSystem: a plain Python object standing
  in front of one C++ QSSGDebugDrawSystem.

  What exists
  -----------

  Every function of Qt's QSSGDebugDrawSystem that has a ritual and that
  Python can call so far, 10 names in all: 'hasContent', 'drawLine',
  'drawBounds', 'drawPoint', 'prepareGeometry', 'recordRenderDebugObjects',
  'setEnabled', 'isEnabled', 'levelOfDetailColor', 'debugNormals'. It can be
  made from Python, in 1 way; see '__init__'. The data members of Qt's
  QSSGDebugDrawSystem that Python can read are attributes, 3 in all:
  'm_indexSize', 'm_pointsSize', 'modes'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QSSGDebugDrawSystem::~QSSGDebugDrawSystem()': the destructor:
    Python never removes a C++ QSSGDebugDrawSystem.
  - Qt's 'void QSSGDebugDrawSystem::generateLine(const LineData &line,
    QVector<VertexData> &vertexArray, QVector<quint32> &indexArray)': names
    'QVector<QSSGDebugDrawSystem::VertexData>', which has no cute class yet.
  - Qt's 'void QSSGDebugDrawSystem::generateBox(const BoundsData &bounds,
    QVector<VertexData> &vertexArray, QVector<quint32> &indexArray)': names
    'QVector<QSSGDebugDrawSystem::VertexData>', which has no cute class yet.
  - Qt's 'reads the data member QVector<LineData>
    QSSGDebugDrawSystem::m_persistentLines': a list of
    'QSSGDebugDrawSystem::LineData', whose class has no rituals of that list,
    so its cute class makes no kind of list of it.
  - Qt's 'reads the data member QVector<LineData>
    QSSGDebugDrawSystem::m_lines': a list of 'QSSGDebugDrawSystem::LineData',
    whose class has no rituals of that list, so its cute class makes no kind
    of list of it.
  - Qt's 'reads the data member QVector<BoundsData>
    QSSGDebugDrawSystem::m_persistentBounds': a list of
    'QSSGDebugDrawSystem::BoundsData', whose class has no rituals of that
    list, so its cute class makes no kind of list of it.
  - Qt's 'reads the data member QVector<BoundsData>
    QSSGDebugDrawSystem::m_bounds': a list of
    'QSSGDebugDrawSystem::BoundsData', whose class has no rituals of that
    list, so its cute class makes no kind of list of it.
  - Qt's 'reads the data member QVector<VertexData>
    QSSGDebugDrawSystem::m_persistentPoints': a list of
    'QSSGDebugDrawSystem::VertexData', whose class has no rituals of that
    list, so its cute class makes no kind of list of it.
  - Qt's 'reads the data member QVector<VertexData>
    QSSGDebugDrawSystem::m_points': a list of
    'QSSGDebugDrawSystem::VertexData', whose class has no rituals of that
    list, so its cute class makes no kind of list of it.

  What has no ritual
  ------------------

  2 of the 17 functions Qt declares: 2 forbidden.

  What to expect
  --------------

  - The C++ QSSGDebugDrawSystem is created at the first use, not by
    'QSSGDebugDrawSystem(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QSSGDebugDrawSystem.
  - Each name of Qt's QSSGDebugDrawSystem that has no cute function yet,
    'generateBox', 'generateLine', holds a function that raises
    'NotImplementedError', and its docstring says why.
  """

  #  The enums Qt writes inside QSSGDebugDrawSystem, each a class in here as
  #  in C++, and the names Qt has for the combinations of its flags enums.

  class Mode(CuteNum, scoped=True):
    """
    The enum 'QSSGDebugDrawSystem::Mode' of Qt, with the 4 names Qt gives in
    it. C++ keeps these names inside the enum, so the class that holds the
    enum does not have them.
    """

    NULL = Kee[int](0)
    MeshLod = Kee[int](1)
    MeshLodNormal = Kee[int](2)
    Other = Kee[int](4)

  #  The classes Qt writes inside QSSGDebugDrawSystem, each a class in here
  #  as in C++.

  class BoundsData(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QSSGDebugDrawSystem::BoundsData: a plain Python
    object standing in front of one C++ QSSGDebugDrawSystem::BoundsData.

    C++ hands a QSSGDebugDrawSystem::BoundsData around as a copy, so every
    C++ QSSGDebugDrawSystem::BoundsData behind a cute one is Python's own: it
    is removed, by the ritual named in '__delete_ritual__', when the cute
    object goes.

    What exists
    -----------

    No function of Qt's QSSGDebugDrawSystem::BoundsData yet. It can be made
    from Python, in 2 ways; see '__init__'. The data members of Qt's
    QSSGDebugDrawSystem::BoundsData that Python can read are attributes, 2 in
    all: 'bounds', 'color'; see the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QSSGDebugDrawSystem::BoundsData::~BoundsData()': the destructor:
      Python removes its C++ QSSGDebugDrawSystem::BoundsData by it, and has
      no other use for it.

    What to expect
    --------------

    - The C++ QSSGDebugDrawSystem::BoundsData is created at the first use,
      not by 'QSSGDebugDrawSystem::BoundsData(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QSSGDebugDrawSystem::BoundsData back gives a copy
      the ritual made for Python, in a new cute
      QSSGDebugDrawSystem::BoundsData.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QSSGDebugDrawSystem::BoundsData'

    #  Qt's '~QSSGDebugDrawSystem::BoundsData()'. Naming it makes this a
    #  value class: Python owns every C++ QSSGDebugDrawSystem::BoundsData
    #  behind a cute one, and removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN19QSSGDebugDrawSystem10BoundsDataD1Ev'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QSSGDebugDrawSystem::BoundsData, each read
    #  and written by rituals of its own. A member that is a value of a class
    #  is read in place: what reading it gives stands for the member itself,
    #  so a change made through it changes this object, as in C++. One that
    #  cannot be changed has no function writing it, and writing it is
    #  refused.
    bounds = Field()
    color = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @bounds.GET
    def _getBounds(self) -> QSSGBounds3:
      """
      Reads Qt's data member 'QSSGBounds3
      QSSGDebugDrawSystem::BoundsData::bounds' in place: what it gives stands
      for the member itself, and a change made through it changes this
      QSSGDebugDrawSystem::BoundsData. It keeps this object alive while it is
      held.
      """
      #  reads the data member QSSGBounds3
      #      QSSGDebugDrawSystem::BoundsData::bounds
      address = self.uglySide.call(
          'ritual_get_19QSSGDebugDrawSystem10BoundsData6bounds',
      )
      from ..QtQuick3DUtils import QSSGBounds3
      return QSSGBounds3._cuteInside(address, self)

    @color.GET
    def _getColor(self) -> QColor:
      """
      Reads Qt's data member 'QColor QSSGDebugDrawSystem::BoundsData::color'
      in place: what it gives stands for the member itself, and a change made
      through it changes this QSSGDebugDrawSystem::BoundsData. It keeps this
      object alive while it is held.
      """
      #  reads the data member QColor QSSGDebugDrawSystem::BoundsData::color
      address = self.uglySide.call(
          'ritual_get_19QSSGDebugDrawSystem10BoundsData5color',
      )
      from ..QtGui import QColor
      return QColor._cuteInside(address, self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @bounds.SET
    def _setBounds(self, value: QSSGBounds3) -> None:
      """
      Writes Qt's data member 'QSSGBounds3
      QSSGDebugDrawSystem::BoundsData::bounds'. Anything but what the member
      holds is refused with 'TypeException'.
      """
      from ..QtQuick3DUtils import QSSGBounds3
      if not isinstance(value, QSSGBounds3):
        raise TypeException('bounds', value, QSSGBounds3)
      #  writes the data member QSSGBounds3
      #      QSSGDebugDrawSystem::BoundsData::bounds
      self.uglySide.call(
          'ritual_set_19QSSGDebugDrawSystem10BoundsData6bounds',
          self._valueOf(value),
      )

    @color.SET
    def _setColor(self, value: QColor) -> None:
      """
      Writes Qt's data member 'QColor
      QSSGDebugDrawSystem::BoundsData::color'. Anything but what the member
      holds is refused with 'TypeException'.
      """
      from ..QtGui import QColor
      if not isinstance(value, QColor):
        raise TypeException('color', value, QColor)
      #  writes the data member QColor QSSGDebugDrawSystem::BoundsData::color
      self.uglySide.call(
          'ritual_set_19QSSGDebugDrawSystem10BoundsData5color',
          self._valueOf(value),
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> BoundsData:
      """
      Gives a new QSSGDebugDrawSystem::BoundsData made by Qt's copy
      constructor: a C++ QSSGDebugDrawSystem::BoundsData of its own, which
      Python owns, holding what this one holds.
      """
      return QSSGDebugDrawSystem.BoundsData(self)

    def __deepcopy__(self, memo: dict) -> BoundsData:
      """As '__copy__': C++ copies a QSSGDebugDrawSystem::BoundsData whole."""
      return QSSGDebugDrawSystem.BoundsData(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QSSGDebugDrawSystem::BoundsData::BoundsData()', which is called at the
      first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qssgdebugdrawsystem-boundsdata.html#BoundsData
      """
      #  QSSGDebugDrawSystem::BoundsData::BoundsData()
      self._noteCreation(
          QSSGDebugDrawSystem.BoundsData, lambda: Rituals.callFrom(
              'QtQuick3DRuntimeRender',
              'ritual_ZN19QSSGDebugDrawSystem10BoundsDataC1Ev'))

    @overload(THIS)
    def __init__(self, other: QSSGDebugDrawSystem.BoundsData) -> None:
      """
      Notes what was given, for Qt's
      'QSSGDebugDrawSystem::BoundsData::BoundsData(const
      QSSGDebugDrawSystem::BoundsData &other)', which is called at the first
      use.

      Qt's own words:
      https://doc.qt.io/qt-6/qssgdebugdrawsystem-boundsdata.html#BoundsData

      Parameters
      ----------

      other : QSSGDebugDrawSystem.BoundsData
        Passed on as a value: Qt reads the C++
        QSSGDebugDrawSystem::BoundsData, which stays Python's own.
      """
      #  QSSGDebugDrawSystem::BoundsData::BoundsData(const
      #      QSSGDebugDrawSystem::BoundsData &other)
      self._noteCreation(
          QSSGDebugDrawSystem.BoundsData, lambda: Rituals.callFrom(
              'QtQuick3DRuntimeRender',
              'ritual_ZN19QSSGDebugDrawSystem10BoundsDataC1ERKS0_',
              self._valueOf(other)))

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

  class LineData(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QSSGDebugDrawSystem::LineData: a plain Python
    object standing in front of one C++ QSSGDebugDrawSystem::LineData.

    C++ hands a QSSGDebugDrawSystem::LineData around as a copy, so every C++
    QSSGDebugDrawSystem::LineData behind a cute one is Python's own: it is
    removed, by the ritual named in '__delete_ritual__', when the cute object
    goes.

    What exists
    -----------

    No function of Qt's QSSGDebugDrawSystem::LineData yet. It can be made
    from Python, in 2 ways; see '__init__'. The data members of Qt's
    QSSGDebugDrawSystem::LineData that Python can read are attributes, 3 in
    all: 'startPoint', 'endPoint', 'color'; see the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QSSGDebugDrawSystem::LineData::~LineData()': the destructor:
      Python removes its C++ QSSGDebugDrawSystem::LineData by it, and has no
      other use for it.

    What to expect
    --------------

    - The C++ QSSGDebugDrawSystem::LineData is created at the first use, not
      by 'QSSGDebugDrawSystem::LineData(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QSSGDebugDrawSystem::LineData back gives a copy the
      ritual made for Python, in a new cute QSSGDebugDrawSystem::LineData.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QSSGDebugDrawSystem::LineData'

    #  Qt's '~QSSGDebugDrawSystem::LineData()'. Naming it makes this a value
    #  class: Python owns every C++ QSSGDebugDrawSystem::LineData behind a
    #  cute one, and removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN19QSSGDebugDrawSystem8LineDataD1Ev'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QSSGDebugDrawSystem::LineData, each read and
    #  written by rituals of its own. A member that is a value of a class is
    #  read in place: what reading it gives stands for the member itself, so
    #  a change made through it changes this object, as in C++. One that
    #  cannot be changed has no function writing it, and writing it is
    #  refused.
    startPoint = Field()
    endPoint = Field()
    color = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @startPoint.GET
    def _getStartPoint(self) -> QVector3D:
      """
      Reads Qt's data member 'QVector3D
      QSSGDebugDrawSystem::LineData::startPoint' in place: what it gives
      stands for the member itself, and a change made through it changes this
      QSSGDebugDrawSystem::LineData. It keeps this object alive while it is
      held.
      """
      #  reads the data member QVector3D
      #      QSSGDebugDrawSystem::LineData::startPoint
      address = self.uglySide.call(
          'ritual_get_19QSSGDebugDrawSystem8LineData10startPoint',
      )
      from ..QtGui import QVector3D
      return QVector3D._cuteInside(address, self)

    @endPoint.GET
    def _getEndPoint(self) -> QVector3D:
      """
      Reads Qt's data member 'QVector3D
      QSSGDebugDrawSystem::LineData::endPoint' in place: what it gives stands
      for the member itself, and a change made through it changes this
      QSSGDebugDrawSystem::LineData. It keeps this object alive while it is
      held.
      """
      #  reads the data member QVector3D
      #      QSSGDebugDrawSystem::LineData::endPoint
      address = self.uglySide.call(
          'ritual_get_19QSSGDebugDrawSystem8LineData8endPoint',
      )
      from ..QtGui import QVector3D
      return QVector3D._cuteInside(address, self)

    @color.GET
    def _getColor(self) -> QColor:
      """
      Reads Qt's data member 'QColor QSSGDebugDrawSystem::LineData::color' in
      place: what it gives stands for the member itself, and a change made
      through it changes this QSSGDebugDrawSystem::LineData. It keeps this
      object alive while it is held.
      """
      #  reads the data member QColor QSSGDebugDrawSystem::LineData::color
      address = self.uglySide.call(
          'ritual_get_19QSSGDebugDrawSystem8LineData5color',
      )
      from ..QtGui import QColor
      return QColor._cuteInside(address, self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @startPoint.SET
    def _setStartPoint(self, value: QVector3D) -> None:
      """
      Writes Qt's data member 'QVector3D
      QSSGDebugDrawSystem::LineData::startPoint'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      from ..QtGui import QVector3D
      if not isinstance(value, QVector3D):
        raise TypeException('startPoint', value, QVector3D)
      #  writes the data member QVector3D
      #      QSSGDebugDrawSystem::LineData::startPoint
      self.uglySide.call(
          'ritual_set_19QSSGDebugDrawSystem8LineData10startPoint',
          self._valueOf(value),
      )

    @endPoint.SET
    def _setEndPoint(self, value: QVector3D) -> None:
      """
      Writes Qt's data member 'QVector3D
      QSSGDebugDrawSystem::LineData::endPoint'. Anything but what the member
      holds is refused with 'TypeException'.
      """
      from ..QtGui import QVector3D
      if not isinstance(value, QVector3D):
        raise TypeException('endPoint', value, QVector3D)
      #  writes the data member QVector3D
      #      QSSGDebugDrawSystem::LineData::endPoint
      self.uglySide.call(
          'ritual_set_19QSSGDebugDrawSystem8LineData8endPoint',
          self._valueOf(value),
      )

    @color.SET
    def _setColor(self, value: QColor) -> None:
      """
      Writes Qt's data member 'QColor QSSGDebugDrawSystem::LineData::color'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      from ..QtGui import QColor
      if not isinstance(value, QColor):
        raise TypeException('color', value, QColor)
      #  writes the data member QColor QSSGDebugDrawSystem::LineData::color
      self.uglySide.call(
          'ritual_set_19QSSGDebugDrawSystem8LineData5color',
          self._valueOf(value),
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> LineData:
      """
      Gives a new QSSGDebugDrawSystem::LineData made by Qt's copy
      constructor: a C++ QSSGDebugDrawSystem::LineData of its own, which
      Python owns, holding what this one holds.
      """
      return QSSGDebugDrawSystem.LineData(self)

    def __deepcopy__(self, memo: dict) -> LineData:
      """As '__copy__': C++ copies a QSSGDebugDrawSystem::LineData whole."""
      return QSSGDebugDrawSystem.LineData(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QSSGDebugDrawSystem::LineData::LineData()', which is called at the
      first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qssgdebugdrawsystem-linedata.html#LineData
      """
      #  QSSGDebugDrawSystem::LineData::LineData()
      self._noteCreation(
          QSSGDebugDrawSystem.LineData, lambda: Rituals.callFrom(
              'QtQuick3DRuntimeRender',
              'ritual_ZN19QSSGDebugDrawSystem8LineDataC1Ev'))

    @overload(THIS)
    def __init__(self, other: QSSGDebugDrawSystem.LineData) -> None:
      """
      Notes what was given, for Qt's
      'QSSGDebugDrawSystem::LineData::LineData(const
      QSSGDebugDrawSystem::LineData &other)', which is called at the first
      use.

      Qt's own words:
      https://doc.qt.io/qt-6/qssgdebugdrawsystem-linedata.html#LineData

      Parameters
      ----------

      other : QSSGDebugDrawSystem.LineData
        Passed on as a value: Qt reads the C++ QSSGDebugDrawSystem::LineData,
        which stays Python's own.
      """
      #  QSSGDebugDrawSystem::LineData::LineData(const
      #      QSSGDebugDrawSystem::LineData &other)
      self._noteCreation(
          QSSGDebugDrawSystem.LineData, lambda: Rituals.callFrom(
              'QtQuick3DRuntimeRender',
              'ritual_ZN19QSSGDebugDrawSystem8LineDataC1ERKS0_',
              self._valueOf(other)))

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

  class VertexData(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QSSGDebugDrawSystem::VertexData: a plain Python
    object standing in front of one C++ QSSGDebugDrawSystem::VertexData.

    C++ hands a QSSGDebugDrawSystem::VertexData around as a copy, so every
    C++ QSSGDebugDrawSystem::VertexData behind a cute one is Python's own: it
    is removed, by the ritual named in '__delete_ritual__', when the cute
    object goes.

    What exists
    -----------

    No function of Qt's QSSGDebugDrawSystem::VertexData yet. It can be made
    from Python, in 2 ways; see '__init__'. The data members of Qt's
    QSSGDebugDrawSystem::VertexData that Python can read are attributes, 2 in
    all: 'position', 'color'; see the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QSSGDebugDrawSystem::VertexData::~VertexData()': the destructor:
      Python removes its C++ QSSGDebugDrawSystem::VertexData by it, and has
      no other use for it.

    What to expect
    --------------

    - The C++ QSSGDebugDrawSystem::VertexData is created at the first use,
      not by 'QSSGDebugDrawSystem::VertexData(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QSSGDebugDrawSystem::VertexData back gives a copy
      the ritual made for Python, in a new cute
      QSSGDebugDrawSystem::VertexData.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QSSGDebugDrawSystem::VertexData'

    #  Qt's '~QSSGDebugDrawSystem::VertexData()'. Naming it makes this a
    #  value class: Python owns every C++ QSSGDebugDrawSystem::VertexData
    #  behind a cute one, and removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN19QSSGDebugDrawSystem10VertexDataD1Ev'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QSSGDebugDrawSystem::VertexData, each read
    #  and written by rituals of its own. A member that is a value of a class
    #  is read in place: what reading it gives stands for the member itself,
    #  so a change made through it changes this object, as in C++. One that
    #  cannot be changed has no function writing it, and writing it is
    #  refused.
    position = Field()
    color = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @position.GET
    def _getPosition(self) -> QVector3D:
      """
      Reads Qt's data member 'QVector3D
      QSSGDebugDrawSystem::VertexData::position' in place: what it gives
      stands for the member itself, and a change made through it changes this
      QSSGDebugDrawSystem::VertexData. It keeps this object alive while it is
      held.
      """
      #  reads the data member QVector3D
      #      QSSGDebugDrawSystem::VertexData::position
      address = self.uglySide.call(
          'ritual_get_19QSSGDebugDrawSystem10VertexData8position',
      )
      from ..QtGui import QVector3D
      return QVector3D._cuteInside(address, self)

    @color.GET
    def _getColor(self) -> QVector3D:
      """
      Reads Qt's data member 'QVector3D
      QSSGDebugDrawSystem::VertexData::color' in place: what it gives stands
      for the member itself, and a change made through it changes this
      QSSGDebugDrawSystem::VertexData. It keeps this object alive while it is
      held.
      """
      #  reads the data member QVector3D
      #      QSSGDebugDrawSystem::VertexData::color
      address = self.uglySide.call(
          'ritual_get_19QSSGDebugDrawSystem10VertexData5color',
      )
      from ..QtGui import QVector3D
      return QVector3D._cuteInside(address, self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @position.SET
    def _setPosition(self, value: QVector3D) -> None:
      """
      Writes Qt's data member 'QVector3D
      QSSGDebugDrawSystem::VertexData::position'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      from ..QtGui import QVector3D
      if not isinstance(value, QVector3D):
        raise TypeException('position', value, QVector3D)
      #  writes the data member QVector3D
      #      QSSGDebugDrawSystem::VertexData::position
      self.uglySide.call(
          'ritual_set_19QSSGDebugDrawSystem10VertexData8position',
          self._valueOf(value),
      )

    @color.SET
    def _setColor(self, value: QVector3D) -> None:
      """
      Writes Qt's data member 'QVector3D
      QSSGDebugDrawSystem::VertexData::color'. Anything but what the member
      holds is refused with 'TypeException'.
      """
      from ..QtGui import QVector3D
      if not isinstance(value, QVector3D):
        raise TypeException('color', value, QVector3D)
      #  writes the data member QVector3D
      #      QSSGDebugDrawSystem::VertexData::color
      self.uglySide.call(
          'ritual_set_19QSSGDebugDrawSystem10VertexData5color',
          self._valueOf(value),
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> VertexData:
      """
      Gives a new QSSGDebugDrawSystem::VertexData made by Qt's copy
      constructor: a C++ QSSGDebugDrawSystem::VertexData of its own, which
      Python owns, holding what this one holds.
      """
      return QSSGDebugDrawSystem.VertexData(self)

    def __deepcopy__(self, memo: dict) -> VertexData:
      """As '__copy__': C++ copies a QSSGDebugDrawSystem::VertexData whole."""
      return QSSGDebugDrawSystem.VertexData(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QSSGDebugDrawSystem::VertexData::VertexData()', which is called at the
      first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qssgdebugdrawsystem-vertexdata.html#VertexData
      """
      #  QSSGDebugDrawSystem::VertexData::VertexData()
      self._noteCreation(
          QSSGDebugDrawSystem.VertexData, lambda: Rituals.callFrom(
              'QtQuick3DRuntimeRender',
              'ritual_ZN19QSSGDebugDrawSystem10VertexDataC1Ev'))

    @overload(THIS)
    def __init__(self, other: QSSGDebugDrawSystem.VertexData) -> None:
      """
      Notes what was given, for Qt's
      'QSSGDebugDrawSystem::VertexData::VertexData(const
      QSSGDebugDrawSystem::VertexData &other)', which is called at the first
      use.

      Qt's own words:
      https://doc.qt.io/qt-6/qssgdebugdrawsystem-vertexdata.html#VertexData

      Parameters
      ----------

      other : QSSGDebugDrawSystem.VertexData
        Passed on as a value: Qt reads the C++
        QSSGDebugDrawSystem::VertexData, which stays Python's own.
      """
      #  QSSGDebugDrawSystem::VertexData::VertexData(const
      #      QSSGDebugDrawSystem::VertexData &other)
      self._noteCreation(
          QSSGDebugDrawSystem.VertexData, lambda: Rituals.callFrom(
              'QtQuick3DRuntimeRender',
              'ritual_ZN19QSSGDebugDrawSystem10VertexDataC1ERKS0_',
              self._valueOf(other)))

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
  @overload(int)
  def levelOfDetailColor(lod: int) -> QColor:
    """
    Calls Qt's 'QColor QSSGDebugDrawSystem::levelOfDetailColor(quint32 lod)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgdebugdrawsystem.html#levelOfDetailColor

    Parameters
    ----------

    lod : int
      Passed on as it is.

    Returns
    -------

    QColor
      A new cute QColor around the copy Qt gave back. Python owns it.
    """
    #  QColor QSSGDebugDrawSystem::levelOfDetailColor(quint32 lod)
    address = Rituals.callFrom(
        'QtQuick3DRuntimeRender',
        'ritual_ZN19QSSGDebugDrawSystem18levelOfDetailColorEj', lod)
    from ..QtGui import QColor
    return QColor._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QSSGDebugDrawSystem'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QSSGDebugDrawSystem, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  m_indexSize = Field()
  m_pointsSize = Field()
  modes = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_indexSize.GET
  def _getM_indexSize(self) -> int:
    """
    Reads Qt's data member 'quint32 QSSGDebugDrawSystem::m_indexSize'.
    """
    #  reads the data member quint32 QSSGDebugDrawSystem::m_indexSize
    return self.uglySide.call(
        'ritual_get_19QSSGDebugDrawSystem11m_indexSize',
    )

  @m_pointsSize.GET
  def _getM_pointsSize(self) -> int:
    """
    Reads Qt's data member 'quint32 QSSGDebugDrawSystem::m_pointsSize'.
    """
    #  reads the data member quint32 QSSGDebugDrawSystem::m_pointsSize
    return self.uglySide.call(
        'ritual_get_19QSSGDebugDrawSystem12m_pointsSize',
    )

  @modes.GET
  def _getModes(self) -> int:
    """
    Reads Qt's data member 'QSSGDebugDrawSystem::ModeFlagT
    QSSGDebugDrawSystem::modes'.
    """
    #  reads the data member ModeFlagT QSSGDebugDrawSystem::modes
    return self.uglySide.call('ritual_get_19QSSGDebugDrawSystem5modes')

  def hasContent(self) -> bool:
    """
    Calls Qt's 'bool QSSGDebugDrawSystem::hasContent() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgdebugdrawsystem.html#hasContent
    """
    #  bool QSSGDebugDrawSystem::hasContent() const
    return self.uglySide.call(
        'ritual_ZNK19QSSGDebugDrawSystem10hasContentEv',
    )

  @overload()
  def isEnabled(self) -> bool:
    """
    Calls Qt's 'bool QSSGDebugDrawSystem::isEnabled() const'.

    Qt's own words: https://doc.qt.io/qt-6/qssgdebugdrawsystem.html#isEnabled
    """
    #  bool QSSGDebugDrawSystem::isEnabled() const
    return self.uglySide.call('ritual_ZNK19QSSGDebugDrawSystem9isEnabledEv')

  @overload(Mode)
  def isEnabled(self, mode: Mode) -> bool:
    """
    Calls Qt's 'bool QSSGDebugDrawSystem::isEnabled(Mode mode) const'.

    Qt's own words: https://doc.qt.io/qt-6/qssgdebugdrawsystem.html#isEnabled

    Parameters
    ----------

    mode : Mode
      Passed on as its number.
    """
    #  bool QSSGDebugDrawSystem::isEnabled(Mode mode) const
    return self.uglySide.call(
        'ritual_ZNK19QSSGDebugDrawSystem9isEnabledENS_4ModeE', mode.value,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_indexSize.SET
  def _setM_indexSize(self, value: int) -> None:
    """
    Writes Qt's data member 'quint32 QSSGDebugDrawSystem::m_indexSize'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_indexSize', value, int)
    #  writes the data member quint32 QSSGDebugDrawSystem::m_indexSize
    self.uglySide.call(
        'ritual_set_19QSSGDebugDrawSystem11m_indexSize', value,
    )

  @m_pointsSize.SET
  def _setM_pointsSize(self, value: int) -> None:
    """
    Writes Qt's data member 'quint32 QSSGDebugDrawSystem::m_pointsSize'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_pointsSize', value, int)
    #  writes the data member quint32 QSSGDebugDrawSystem::m_pointsSize
    self.uglySide.call(
        'ritual_set_19QSSGDebugDrawSystem12m_pointsSize', value,
    )

  @modes.SET
  def _setModes(self, value: int) -> None:
    """
    Writes Qt's data member 'QSSGDebugDrawSystem::ModeFlagT
    QSSGDebugDrawSystem::modes'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('modes', value, int)
    #  writes the data member ModeFlagT QSSGDebugDrawSystem::modes
    self.uglySide.call('ritual_set_19QSSGDebugDrawSystem5modes', value)

  @overload(bool)
  def setEnabled(self, v: bool) -> None:
    """
    Calls Qt's 'void QSSGDebugDrawSystem::setEnabled(bool v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgdebugdrawsystem.html#setEnabled

    Parameters
    ----------

    v : bool
      Passed on as it is.
    """
    #  void QSSGDebugDrawSystem::setEnabled(bool v)
    self.uglySide.call('ritual_ZN19QSSGDebugDrawSystem10setEnabledEb', v)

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
    'QSSGDebugDrawSystem::QSSGDebugDrawSystem()', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgdebugdrawsystem.html#QSSGDebugDrawSystem
    """
    #  QSSGDebugDrawSystem::QSSGDebugDrawSystem()
    self._noteCreation(QSSGDebugDrawSystem, lambda: Rituals.callFrom(
        'QtQuick3DRuntimeRender', 'ritual_ZN19QSSGDebugDrawSystemC1Ev'))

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

  @overload(QVector3D, QVector3D, QColor)
  @overload(QVector3D, QVector3D, QColor, bool)
  def drawLine(
      self,
      startPoint: QVector3D,
      endPoint: QVector3D,
      color: QColor,
      isPersistent: bool = False,
  ) -> None:
    """
    Calls Qt's 'void QSSGDebugDrawSystem::drawLine(const QVector3D
    &startPoint, const QVector3D &endPoint, const QColor &color, bool
    isPersistent)'.

    Qt's own words: https://doc.qt.io/qt-6/qssgdebugdrawsystem.html#drawLine

    Parameters
    ----------

    startPoint : QVector3D
      Passed on as a value: Qt reads the C++ QVector3D, which stays Python's
      own.

    endPoint : QVector3D
      Passed on as a value: Qt reads the C++ QVector3D, which stays Python's
      own.

    color : QColor
      Passed on as a value: Qt reads the C++ QColor, which stays Python's
      own.

    isPersistent : bool
      Passed on as it is. May be left out, as in Qt: it is then False.
    """
    #  void QSSGDebugDrawSystem::drawLine(const QVector3D &startPoint, const
    #      QVector3D &endPoint, const QColor &color, bool isPersistent)
    self.uglySide.call(
        'ritual_ZN19QSSGDebugDrawSystem8drawLineERK9QVector3DS2_RK6QColorb',
        self._valueOf(startPoint), self._valueOf(endPoint),
        self._valueOf(color), isPersistent,
    )

  @overload(QSSGBounds3, QColor)
  @overload(QSSGBounds3, QColor, bool)
  def drawBounds(
      self,
      bounds: QSSGBounds3,
      color: QColor,
      isPersistent: bool = False,
  ) -> None:
    """
    Calls Qt's 'void QSSGDebugDrawSystem::drawBounds(const QSSGBounds3
    &bounds, const QColor &color, bool isPersistent)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgdebugdrawsystem.html#drawBounds

    Parameters
    ----------

    bounds : QSSGBounds3
      Passed on as a value: Qt reads the C++ QSSGBounds3, which stays
      Python's own.

    color : QColor
      Passed on as a value: Qt reads the C++ QColor, which stays Python's
      own.

    isPersistent : bool
      Passed on as it is. May be left out, as in Qt: it is then False.
    """
    #  void QSSGDebugDrawSystem::drawBounds(const QSSGBounds3 &bounds, const
    #      QColor &color, bool isPersistent)
    self.uglySide.call(
        'ritual_ZN19QSSGDebugDrawSystem10drawBoundsERK11QSSGBounds3RK6QColo'
        'rb',
        self._valueOf(bounds), self._valueOf(color), isPersistent,
    )

  @overload(QVector3D, QColor)
  @overload(QVector3D, QColor, bool)
  def drawPoint(
      self,
      vertex: QVector3D,
      color: QColor,
      isPersistent: bool = False,
  ) -> None:
    """
    Calls Qt's 'void QSSGDebugDrawSystem::drawPoint(const QVector3D &vertex,
    const QColor &color, bool isPersistent)'.

    Qt's own words: https://doc.qt.io/qt-6/qssgdebugdrawsystem.html#drawPoint

    Parameters
    ----------

    vertex : QVector3D
      Passed on as a value: Qt reads the C++ QVector3D, which stays Python's
      own.

    color : QColor
      Passed on as a value: Qt reads the C++ QColor, which stays Python's
      own.

    isPersistent : bool
      Passed on as it is. May be left out, as in Qt: it is then False.
    """
    #  void QSSGDebugDrawSystem::drawPoint(const QVector3D &vertex, const
    #      QColor &color, bool isPersistent)
    self.uglySide.call(
        'ritual_ZN19QSSGDebugDrawSystem9drawPointERK9QVector3DRK6QColorb',
        self._valueOf(vertex), self._valueOf(color), isPersistent,
    )

  @overload(QSSGRhiContext, QRhiResourceUpdateBatch)
  @overload(QSSGRhiContext, NoneType)
  @overload(NoneType, QRhiResourceUpdateBatch)
  @overload(NoneType, NoneType)
  def prepareGeometry(
      self,
      rhiCtx: Optional[QSSGRhiContext],
      rub: Optional[QRhiResourceUpdateBatch],
  ) -> None:
    """
    Calls Qt's 'void QSSGDebugDrawSystem::prepareGeometry(QSSGRhiContext
    *rhiCtx, QRhiResourceUpdateBatch *rub)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgdebugdrawsystem.html#prepareGeometry

    Parameters
    ----------

    rhiCtx : Optional[QSSGRhiContext]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    rub : Optional[QRhiResourceUpdateBatch]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QSSGDebugDrawSystem::prepareGeometry(QSSGRhiContext *rhiCtx,
    #      QRhiResourceUpdateBatch *rub)
    self.uglySide.call(
        'ritual_ZN19QSSGDebugDrawSystem15prepareGeometryEP14QSSGRhiContextP'
        '23QRhiResourceUpdateBatch',
        self._addressOf(rhiCtx), self._addressOf(rub),
    )

  @overload(
      QSSGRhiContext, QSSGRhiGraphicsPipelineState,
      QRhiShaderResourceBindings, QRhiRenderPassDescriptor,
  )
  @overload(
      QSSGRhiContext, QSSGRhiGraphicsPipelineState,
      QRhiShaderResourceBindings, NoneType,
  )
  @overload(
      QSSGRhiContext, QSSGRhiGraphicsPipelineState, NoneType,
      QRhiRenderPassDescriptor,
  )
  @overload(QSSGRhiContext, QSSGRhiGraphicsPipelineState, NoneType, NoneType)
  @overload(
      QSSGRhiContext, NoneType, QRhiShaderResourceBindings,
      QRhiRenderPassDescriptor,
  )
  @overload(QSSGRhiContext, NoneType, QRhiShaderResourceBindings, NoneType)
  @overload(QSSGRhiContext, NoneType, NoneType, QRhiRenderPassDescriptor)
  @overload(QSSGRhiContext, NoneType, NoneType, NoneType)
  @overload(
      NoneType, QSSGRhiGraphicsPipelineState, QRhiShaderResourceBindings,
      QRhiRenderPassDescriptor,
  )
  @overload(
      NoneType, QSSGRhiGraphicsPipelineState, QRhiShaderResourceBindings,
      NoneType,
  )
  @overload(
      NoneType, QSSGRhiGraphicsPipelineState, NoneType,
      QRhiRenderPassDescriptor,
  )
  @overload(NoneType, QSSGRhiGraphicsPipelineState, NoneType, NoneType)
  @overload(
      NoneType, NoneType, QRhiShaderResourceBindings,
      QRhiRenderPassDescriptor,
  )
  @overload(NoneType, NoneType, QRhiShaderResourceBindings, NoneType)
  @overload(NoneType, NoneType, NoneType, QRhiRenderPassDescriptor)
  @overload(NoneType, NoneType, NoneType, NoneType)
  def recordRenderDebugObjects(
      self,
      rhiCtx: Optional[QSSGRhiContext],
      ps: Optional[QSSGRhiGraphicsPipelineState],
      srb: Optional[QRhiShaderResourceBindings],
      rpDesc: Optional[QRhiRenderPassDescriptor],
  ) -> None:
    """
    Calls Qt's 'void
    QSSGDebugDrawSystem::recordRenderDebugObjects(QSSGRhiContext *rhiCtx,
    QSSGRhiGraphicsPipelineState *ps, QRhiShaderResourceBindings *srb,
    QRhiRenderPassDescriptor *rpDesc)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgdebugdrawsystem.html#recordRenderDebugObjects

    Parameters
    ----------

    rhiCtx : Optional[QSSGRhiContext]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    ps : Optional[QSSGRhiGraphicsPipelineState]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    srb : Optional[QRhiShaderResourceBindings]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    rpDesc : Optional[QRhiRenderPassDescriptor]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QSSGDebugDrawSystem::recordRenderDebugObjects(QSSGRhiContext
    #      *rhiCtx, QSSGRhiGraphicsPipelineState *ps,
    #      QRhiShaderResourceBindings *srb, QRhiRenderPassDescriptor *rpDesc)
    self.uglySide.call(
        'ritual_ZN19QSSGDebugDrawSystem24recordRenderDebugObjectsEP14QSSGRh'
        'iContextP28QSSGRhiGraphicsPipelineStateP26QRhiShaderResourceBindin'
        'gsP24QRhiRenderPassDescriptor',
        self._addressOf(rhiCtx), self._addressOf(ps), self._addressOf(srb),
        self._addressOf(rpDesc),
    )

  @overload(
      QSSGBufferManager, QSSGModelContext, QSSGRenderSubset, int, float,
  )
  def debugNormals(
      self,
      bufferManager: QSSGBufferManager,
      theModelContext: QSSGModelContext,
      theSubset: QSSGRenderSubset,
      subsetLevelOfDetail: int,
      lineLength: float,
  ) -> None:
    """
    Calls Qt's 'void QSSGDebugDrawSystem::debugNormals(QSSGBufferManager
    &bufferManager, const QSSGModelContext &theModelContext, const
    QSSGRenderSubset &theSubset, quint32 subsetLevelOfDetail, float
    lineLength)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgdebugdrawsystem.html#debugNormals

    Parameters
    ----------

    bufferManager : QSSGBufferManager
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    theModelContext : QSSGModelContext
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    theSubset : QSSGRenderSubset
      Passed on as a value: Qt reads the C++ QSSGRenderSubset, which stays
      Python's own.

    subsetLevelOfDetail : int
      Passed on as it is.

    lineLength : float
      Passed on as it is.
    """
    #  void QSSGDebugDrawSystem::debugNormals(QSSGBufferManager
    #      &bufferManager, const QSSGModelContext &theModelContext, const
    #      QSSGRenderSubset &theSubset, quint32 subsetLevelOfDetail, float
    #      lineLength)
    self.uglySide.call(
        'ritual_ZN19QSSGDebugDrawSystem12debugNormalsER17QSSGBufferManagerR'
        'K16QSSGModelContextRK16QSSGRenderSubsetjf',
        self._addressOf(bufferManager), self._addressOf(theModelContext),
        self._valueOf(theSubset), subsetLevelOfDetail, lineLength,
    )

  @staticmethod
  def generateBox(*__, **_) -> Never:
    """
    Qt's 'void QSSGDebugDrawSystem::generateBox(const BoundsData &bounds,
    QVector<VertexData> &vertexArray, QVector<quint32> &indexArray)': names
    'QVector<QSSGDebugDrawSystem::VertexData>', which has no cute class yet.
    """
    raise NotImplementedError(
        "'QSSGDebugDrawSystem.generateBox' has no cute function yet. Qt's "
        "'void QSSGDebugDrawSystem::generateBox(const BoundsData &bounds, "
        "QVector<VertexData> &vertexArray, QVector<quint32> &indexArray)': "
        "names 'QVector<QSSGDebugDrawSystem::VertexData>', which has no "
        "cute class yet.")

  @staticmethod
  def generateLine(*__, **_) -> Never:
    """
    Qt's 'void QSSGDebugDrawSystem::generateLine(const LineData &line,
    QVector<VertexData> &vertexArray, QVector<quint32> &indexArray)': names
    'QVector<QSSGDebugDrawSystem::VertexData>', which has no cute class yet.
    """
    raise NotImplementedError(
        "'QSSGDebugDrawSystem.generateLine' has no cute function yet. Qt's "
        "'void QSSGDebugDrawSystem::generateLine(const LineData &line, "
        "QVector<VertexData> &vertexArray, QVector<quint32> &indexArray)': "
        "names 'QVector<QSSGDebugDrawSystem::VertexData>', which has no "
        "cute class yet.")
