"""
QSSGRhiContextStats binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick3DRuntimeRender/6.12.0/QtQuick3DRuntimeRender/private/qssgrhicontext_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means QSSGRhiContextStats to be private: it declares the class in a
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
  from typing import Optional

  from ..QtGui import QRhiTextureRenderTarget
  from . import QSSGRenderLayer, QSSGRhiContext
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QRhiTextureRenderTarget = WAIT['QRhiTextureRenderTarget']
  QSSGRenderLayer = WAIT['QSSGRenderLayer']
  QSSGRhiContext = WAIT['QSSGRhiContext']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QSSGRhiContextStats(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QSSGRhiContextStats: a plain Python object standing
  in front of one C++ QSSGRhiContextStats.

  C++ hands a QSSGRhiContextStats around as a copy, so every C++
  QSSGRhiContextStats behind a cute one is Python's own: it is removed, by
  the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QSSGRhiContextStats that has a ritual and that
  Python can call so far, 18 names in all: 'get', 'profilingEnabled',
  'rendererDebugEnabled', 'isEnabled', 'drawIndexed', 'draw',
  'meshDataSizeChanges', 'imageDataSizeChanges',
  'registerMaterialShaderGenerationTime',
  'registerEffectShaderGenerationTime', 'totalDrawCallCountForPass',
  'totalVertexCountForPass', 'start', 'stop', 'beginRenderPass',
  'endRenderPass', 'printRenderPass', 'cleanupLayerInfo'. It can be made from
  Python, in 2 ways; see '__init__'. The data members of Qt's
  QSSGRhiContextStats that Python can read are attributes, 4 in all:
  'globalInfo', 'rhiCtx', 'layerKey', 'dynamicDataSources'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'const QSSGRhiContextStats &QSSGRhiContextStats::get(const
    QSSGRhiContext &rhiCtx)': takes in Python what 'QSSGRhiContextStats
    &QSSGRhiContextStats::get(QSSGRhiContext &rhiCtx)' takes.
  - Qt's 'QSSGRhiContextStats::~QSSGRhiContextStats()': the destructor:
    Python removes its C++ QSSGRhiContextStats by it, and has no other use
    for it.

  What to expect
  --------------

  - The C++ QSSGRhiContextStats is created at the first use, not by
    'QSSGRhiContextStats(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QSSGRhiContextStats back gives a copy the ritual made
    for Python, in a new cute QSSGRhiContextStats.
  """

  #  The classes Qt writes inside QSSGRhiContextStats, each a class in here
  #  as in C++.

  class DrawInfo(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QSSGRhiContextStats::DrawInfo: a plain Python
    object standing in front of one C++ QSSGRhiContextStats::DrawInfo.

    C++ hands a QSSGRhiContextStats::DrawInfo around as a copy, so every C++
    QSSGRhiContextStats::DrawInfo behind a cute one is Python's own: it is
    removed, by the ritual named in '__delete_ritual__', when the cute object
    goes.

    What exists
    -----------

    No function of Qt's QSSGRhiContextStats::DrawInfo yet. It can be made
    from Python, in 2 ways; see '__init__'. The data members of Qt's
    QSSGRhiContextStats::DrawInfo that Python can read are attributes, 2 in
    all: 'callCount', 'vertexOrIndexCount'; see the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QSSGRhiContextStats::DrawInfo::~DrawInfo()': the destructor:
      Python removes its C++ QSSGRhiContextStats::DrawInfo by it, and has no
      other use for it.

    What to expect
    --------------

    - The C++ QSSGRhiContextStats::DrawInfo is created at the first use, not
      by 'QSSGRhiContextStats::DrawInfo(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QSSGRhiContextStats::DrawInfo back gives a copy the
      ritual made for Python, in a new cute QSSGRhiContextStats::DrawInfo.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QSSGRhiContextStats::DrawInfo'

    #  Qt's '~QSSGRhiContextStats::DrawInfo()'. Naming it makes this a value
    #  class: Python owns every C++ QSSGRhiContextStats::DrawInfo behind a
    #  cute one, and removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN19QSSGRhiContextStats8DrawInfoD1Ev'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QSSGRhiContextStats::DrawInfo, each read and
    #  written by rituals of its own. A member that is a value of a class is
    #  read in place: what reading it gives stands for the member itself, so
    #  a change made through it changes this object, as in C++. One that
    #  cannot be changed has no function writing it, and writing it is
    #  refused.
    callCount = Field()
    vertexOrIndexCount = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @callCount.GET
    def _getCallCount(self) -> int:
      """
      Reads Qt's data member 'quint64
      QSSGRhiContextStats::DrawInfo::callCount'.
      """
      #  reads the data member quint64
      #      QSSGRhiContextStats::DrawInfo::callCount
      return self.uglySide.call(
          'ritual_get_19QSSGRhiContextStats8DrawInfo9callCount',
      )

    @vertexOrIndexCount.GET
    def _getVertexOrIndexCount(self) -> int:
      """
      Reads Qt's data member 'quint64
      QSSGRhiContextStats::DrawInfo::vertexOrIndexCount'.
      """
      #  reads the data member quint64
      #      QSSGRhiContextStats::DrawInfo::vertexOrIndexCount
      return self.uglySide.call(
          'ritual_get_19QSSGRhiContextStats8DrawInfo18vertexOrIndexCount',
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @callCount.SET
    def _setCallCount(self, value: int) -> None:
      """
      Writes Qt's data member 'quint64
      QSSGRhiContextStats::DrawInfo::callCount'. Anything but what the member
      holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('callCount', value, int)
      #  writes the data member quint64
      #      QSSGRhiContextStats::DrawInfo::callCount
      self.uglySide.call(
          'ritual_set_19QSSGRhiContextStats8DrawInfo9callCount', value,
      )

    @vertexOrIndexCount.SET
    def _setVertexOrIndexCount(self, value: int) -> None:
      """
      Writes Qt's data member 'quint64
      QSSGRhiContextStats::DrawInfo::vertexOrIndexCount'. Anything but what
      the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('vertexOrIndexCount', value, int)
      #  writes the data member quint64
      #      QSSGRhiContextStats::DrawInfo::vertexOrIndexCount
      self.uglySide.call(
          'ritual_set_19QSSGRhiContextStats8DrawInfo18vertexOrIndexCount',
          value,
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> DrawInfo:
      """
      Gives a new QSSGRhiContextStats::DrawInfo made by Qt's copy
      constructor: a C++ QSSGRhiContextStats::DrawInfo of its own, which
      Python owns, holding what this one holds.
      """
      return QSSGRhiContextStats.DrawInfo(self)

    def __deepcopy__(self, memo: dict) -> DrawInfo:
      """As '__copy__': C++ copies a QSSGRhiContextStats::DrawInfo whole."""
      return QSSGRhiContextStats.DrawInfo(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QSSGRhiContextStats::DrawInfo::DrawInfo()', which is called at the
      first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qssgrhicontextstats-drawinfo.html#DrawInfo
      """
      #  QSSGRhiContextStats::DrawInfo::DrawInfo()
      self._noteCreation(
          QSSGRhiContextStats.DrawInfo, lambda: Rituals.callFrom(
              'QtQuick3DRuntimeRender',
              'ritual_ZN19QSSGRhiContextStats8DrawInfoC1Ev',
          ))

    @overload(THIS)
    def __init__(self, other: QSSGRhiContextStats.DrawInfo) -> None:
      """
      Notes what was given, for Qt's
      'QSSGRhiContextStats::DrawInfo::DrawInfo(const
      QSSGRhiContextStats::DrawInfo &other)', which is called at the first
      use.

      Qt's own words:
      https://doc.qt.io/qt-6/qssgrhicontextstats-drawinfo.html#DrawInfo

      Parameters
      ----------

      other : QSSGRhiContextStats.DrawInfo
        Passed on as a value: Qt reads the C++ QSSGRhiContextStats::DrawInfo,
        which stays Python's own.
      """
      #  QSSGRhiContextStats::DrawInfo::DrawInfo(const
      #      QSSGRhiContextStats::DrawInfo &other)
      self._noteCreation(
          QSSGRhiContextStats.DrawInfo, lambda: Rituals.callFrom(
              'QtQuick3DRuntimeRender',
              'ritual_ZN19QSSGRhiContextStats8DrawInfoC1ERKS0_',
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

  class GlobalInfo(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QSSGRhiContextStats::GlobalInfo: a plain Python
    object standing in front of one C++ QSSGRhiContextStats::GlobalInfo.

    C++ hands a QSSGRhiContextStats::GlobalInfo around as a copy, so every
    C++ QSSGRhiContextStats::GlobalInfo behind a cute one is Python's own: it
    is removed, by the ritual named in '__delete_ritual__', when the cute
    object goes.

    What exists
    -----------

    No function of Qt's QSSGRhiContextStats::GlobalInfo yet. It can be made
    from Python, in 2 ways; see '__init__'. The data members of Qt's
    QSSGRhiContextStats::GlobalInfo that Python can read are attributes, 4 in
    all: 'meshDataSize', 'imageDataSize', 'materialGenerationTime',
    'effectGenerationTime'; see the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QSSGRhiContextStats::GlobalInfo::~GlobalInfo()': the destructor:
      Python removes its C++ QSSGRhiContextStats::GlobalInfo by it, and has
      no other use for it.

    What to expect
    --------------

    - The C++ QSSGRhiContextStats::GlobalInfo is created at the first use,
      not by 'QSSGRhiContextStats::GlobalInfo(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QSSGRhiContextStats::GlobalInfo back gives a copy
      the ritual made for Python, in a new cute
      QSSGRhiContextStats::GlobalInfo.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QSSGRhiContextStats::GlobalInfo'

    #  Qt's '~QSSGRhiContextStats::GlobalInfo()'. Naming it makes this a
    #  value class: Python owns every C++ QSSGRhiContextStats::GlobalInfo
    #  behind a cute one, and removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN19QSSGRhiContextStats10GlobalInfoD1Ev'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QSSGRhiContextStats::GlobalInfo, each read
    #  and written by rituals of its own. A member that is a value of a class
    #  is read in place: what reading it gives stands for the member itself,
    #  so a change made through it changes this object, as in C++. One that
    #  cannot be changed has no function writing it, and writing it is
    #  refused.
    meshDataSize = Field()
    imageDataSize = Field()
    materialGenerationTime = Field()
    effectGenerationTime = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @meshDataSize.GET
    def _getMeshDataSize(self) -> int:
      """
      Reads Qt's data member 'quint64
      QSSGRhiContextStats::GlobalInfo::meshDataSize'.
      """
      #  reads the data member quint64
      #      QSSGRhiContextStats::GlobalInfo::meshDataSize
      return self.uglySide.call(
          'ritual_get_19QSSGRhiContextStats10GlobalInfo12meshDataSize',
      )

    @imageDataSize.GET
    def _getImageDataSize(self) -> int:
      """
      Reads Qt's data member 'quint64
      QSSGRhiContextStats::GlobalInfo::imageDataSize'.
      """
      #  reads the data member quint64
      #      QSSGRhiContextStats::GlobalInfo::imageDataSize
      return self.uglySide.call(
          'ritual_get_19QSSGRhiContextStats10GlobalInfo13imageDataSize',
      )

    @materialGenerationTime.GET
    def _getMaterialGenerationTime(self) -> int:
      """
      Reads Qt's data member 'qint64
      QSSGRhiContextStats::GlobalInfo::materialGenerationTime'.
      """
      #  reads the data member qint64
      #      QSSGRhiContextStats::GlobalInfo::materialGenerationTime
      return self.uglySide.call(
          'ritual_get_19QSSGRhiContextStats10GlobalInfo22materialGeneration'
          'Time',
      )

    @effectGenerationTime.GET
    def _getEffectGenerationTime(self) -> int:
      """
      Reads Qt's data member 'qint64
      QSSGRhiContextStats::GlobalInfo::effectGenerationTime'.
      """
      #  reads the data member qint64
      #      QSSGRhiContextStats::GlobalInfo::effectGenerationTime
      return self.uglySide.call(
          'ritual_get_19QSSGRhiContextStats10GlobalInfo20effectGenerationTi'
          'me',
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @meshDataSize.SET
    def _setMeshDataSize(self, value: int) -> None:
      """
      Writes Qt's data member 'quint64
      QSSGRhiContextStats::GlobalInfo::meshDataSize'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('meshDataSize', value, int)
      #  writes the data member quint64
      #      QSSGRhiContextStats::GlobalInfo::meshDataSize
      self.uglySide.call(
          'ritual_set_19QSSGRhiContextStats10GlobalInfo12meshDataSize',
          value,
      )

    @imageDataSize.SET
    def _setImageDataSize(self, value: int) -> None:
      """
      Writes Qt's data member 'quint64
      QSSGRhiContextStats::GlobalInfo::imageDataSize'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('imageDataSize', value, int)
      #  writes the data member quint64
      #      QSSGRhiContextStats::GlobalInfo::imageDataSize
      self.uglySide.call(
          'ritual_set_19QSSGRhiContextStats10GlobalInfo13imageDataSize',
          value,
      )

    @materialGenerationTime.SET
    def _setMaterialGenerationTime(self, value: int) -> None:
      """
      Writes Qt's data member 'qint64
      QSSGRhiContextStats::GlobalInfo::materialGenerationTime'. Anything but
      what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('materialGenerationTime', value, int)
      #  writes the data member qint64
      #      QSSGRhiContextStats::GlobalInfo::materialGenerationTime
      self.uglySide.call(
          'ritual_set_19QSSGRhiContextStats10GlobalInfo22materialGeneration'
          'Time',
          value,
      )

    @effectGenerationTime.SET
    def _setEffectGenerationTime(self, value: int) -> None:
      """
      Writes Qt's data member 'qint64
      QSSGRhiContextStats::GlobalInfo::effectGenerationTime'. Anything but
      what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('effectGenerationTime', value, int)
      #  writes the data member qint64
      #      QSSGRhiContextStats::GlobalInfo::effectGenerationTime
      self.uglySide.call(
          'ritual_set_19QSSGRhiContextStats10GlobalInfo20effectGenerationTi'
          'me',
          value,
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> GlobalInfo:
      """
      Gives a new QSSGRhiContextStats::GlobalInfo made by Qt's copy
      constructor: a C++ QSSGRhiContextStats::GlobalInfo of its own, which
      Python owns, holding what this one holds.
      """
      return QSSGRhiContextStats.GlobalInfo(self)

    def __deepcopy__(self, memo: dict) -> GlobalInfo:
      """As '__copy__': C++ copies a QSSGRhiContextStats::GlobalInfo whole."""
      return QSSGRhiContextStats.GlobalInfo(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QSSGRhiContextStats::GlobalInfo::GlobalInfo()', which is called at the
      first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qssgrhicontextstats-globalinfo.html#GlobalInfo
      """
      #  QSSGRhiContextStats::GlobalInfo::GlobalInfo()
      self._noteCreation(
          QSSGRhiContextStats.GlobalInfo, lambda: Rituals.callFrom(
              'QtQuick3DRuntimeRender',
              'ritual_ZN19QSSGRhiContextStats10GlobalInfoC1Ev',
          ))

    @overload(THIS)
    def __init__(self, other: QSSGRhiContextStats.GlobalInfo) -> None:
      """
      Notes what was given, for Qt's
      'QSSGRhiContextStats::GlobalInfo::GlobalInfo(const
      QSSGRhiContextStats::GlobalInfo &other)', which is called at the first
      use.

      Qt's own words:
      https://doc.qt.io/qt-6/qssgrhicontextstats-globalinfo.html#GlobalInfo

      Parameters
      ----------

      other : QSSGRhiContextStats.GlobalInfo
        Passed on as a value: Qt reads the C++
        QSSGRhiContextStats::GlobalInfo, which stays Python's own.
      """
      #  QSSGRhiContextStats::GlobalInfo::GlobalInfo(const
      #      QSSGRhiContextStats::GlobalInfo &other)
      self._noteCreation(
          QSSGRhiContextStats.GlobalInfo, lambda: Rituals.callFrom(
              'QtQuick3DRuntimeRender',
              'ritual_ZN19QSSGRhiContextStats10GlobalInfoC1ERKS0_',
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

  class InstancedDrawInfo(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QSSGRhiContextStats::InstancedDrawInfo: a plain
    Python object standing in front of one C++
    QSSGRhiContextStats::InstancedDrawInfo.

    C++ hands a QSSGRhiContextStats::InstancedDrawInfo around as a copy, so
    every C++ QSSGRhiContextStats::InstancedDrawInfo behind a cute one is
    Python's own: it is removed, by the ritual named in '__delete_ritual__',
    when the cute object goes.

    What exists
    -----------

    No function of Qt's QSSGRhiContextStats::InstancedDrawInfo yet. It can be
    made from Python, in 2 ways; see '__init__'. The data members of Qt's
    QSSGRhiContextStats::InstancedDrawInfo that Python can read are
    attributes, 3 in all: 'callCount', 'vertexOrIndexCount', 'instanceCount';
    see the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QSSGRhiContextStats::InstancedDrawInfo::~InstancedDrawInfo()':
      the destructor: Python removes its C++
      QSSGRhiContextStats::InstancedDrawInfo by it, and has no other use for
      it.

    What to expect
    --------------

    - The C++ QSSGRhiContextStats::InstancedDrawInfo is created at the first
      use, not by 'QSSGRhiContextStats::InstancedDrawInfo(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QSSGRhiContextStats::InstancedDrawInfo back gives a
      copy the ritual made for Python, in a new cute
      QSSGRhiContextStats::InstancedDrawInfo.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QSSGRhiContextStats::InstancedDrawInfo'

    #  Qt's '~QSSGRhiContextStats::InstancedDrawInfo()'. Naming it makes this
    #  a value class: Python owns every C++
    #  QSSGRhiContextStats::InstancedDrawInfo behind a cute one, and removes
    #  it by this ritual.
    __delete_ritual__ = (
        'ritual_ZN19QSSGRhiContextStats17InstancedDrawInfoD1Ev')

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QSSGRhiContextStats::InstancedDrawInfo, each
    #  read and written by rituals of its own. A member that is a value of a
    #  class is read in place: what reading it gives stands for the member
    #  itself, so a change made through it changes this object, as in C++.
    #  One that cannot be changed has no function writing it, and writing it
    #  is refused.
    callCount = Field()
    vertexOrIndexCount = Field()
    instanceCount = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @callCount.GET
    def _getCallCount(self) -> int:
      """
      Reads Qt's data member 'quint64
      QSSGRhiContextStats::InstancedDrawInfo::callCount'.
      """
      #  reads the data member quint64
      #      QSSGRhiContextStats::InstancedDrawInfo::callCount
      return self.uglySide.call(
          'ritual_get_19QSSGRhiContextStats17InstancedDrawInfo9callCount',
      )

    @vertexOrIndexCount.GET
    def _getVertexOrIndexCount(self) -> int:
      """
      Reads Qt's data member 'quint64
      QSSGRhiContextStats::InstancedDrawInfo::vertexOrIndexCount'.
      """
      #  reads the data member quint64
      #      QSSGRhiContextStats::InstancedDrawInfo::vertexOrIndexCount
      return self.uglySide.call(
          'ritual_get_19QSSGRhiContextStats17InstancedDrawInfo18vertexOrInd'
          'exCount',
      )

    @instanceCount.GET
    def _getInstanceCount(self) -> int:
      """
      Reads Qt's data member 'quint64
      QSSGRhiContextStats::InstancedDrawInfo::instanceCount'.
      """
      #  reads the data member quint64
      #      QSSGRhiContextStats::InstancedDrawInfo::instanceCount
      return self.uglySide.call(
          'ritual_get_19QSSGRhiContextStats17InstancedDrawInfo13instanceCou'
          'nt',
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @callCount.SET
    def _setCallCount(self, value: int) -> None:
      """
      Writes Qt's data member 'quint64
      QSSGRhiContextStats::InstancedDrawInfo::callCount'. Anything but what
      the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('callCount', value, int)
      #  writes the data member quint64
      #      QSSGRhiContextStats::InstancedDrawInfo::callCount
      self.uglySide.call(
          'ritual_set_19QSSGRhiContextStats17InstancedDrawInfo9callCount',
          value,
      )

    @vertexOrIndexCount.SET
    def _setVertexOrIndexCount(self, value: int) -> None:
      """
      Writes Qt's data member 'quint64
      QSSGRhiContextStats::InstancedDrawInfo::vertexOrIndexCount'. Anything
      but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('vertexOrIndexCount', value, int)
      #  writes the data member quint64
      #      QSSGRhiContextStats::InstancedDrawInfo::vertexOrIndexCount
      self.uglySide.call(
          'ritual_set_19QSSGRhiContextStats17InstancedDrawInfo18vertexOrInd'
          'exCount',
          value,
      )

    @instanceCount.SET
    def _setInstanceCount(self, value: int) -> None:
      """
      Writes Qt's data member 'quint64
      QSSGRhiContextStats::InstancedDrawInfo::instanceCount'. Anything but
      what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('instanceCount', value, int)
      #  writes the data member quint64
      #      QSSGRhiContextStats::InstancedDrawInfo::instanceCount
      self.uglySide.call(
          'ritual_set_19QSSGRhiContextStats17InstancedDrawInfo13instanceCou'
          'nt',
          value,
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> InstancedDrawInfo:
      """
      Gives a new QSSGRhiContextStats::InstancedDrawInfo made by Qt's copy
      constructor: a C++ QSSGRhiContextStats::InstancedDrawInfo of its own,
      which Python owns, holding what this one holds.
      """
      return QSSGRhiContextStats.InstancedDrawInfo(self)

    def __deepcopy__(self, memo: dict) -> InstancedDrawInfo:
      """As '__copy__': C++ copies a QSSGRhiContextStats::InstancedDrawInfo whole."""
      return QSSGRhiContextStats.InstancedDrawInfo(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QSSGRhiContextStats::InstancedDrawInfo::InstancedDrawInfo()', which is
      called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qssgrhicontextstats-instanceddrawinfo.html
      """
      #  QSSGRhiContextStats::InstancedDrawInfo::InstancedDrawInfo()
      self._noteCreation(
          QSSGRhiContextStats.InstancedDrawInfo, lambda: Rituals.callFrom(
              'QtQuick3DRuntimeRender',
              'ritual_ZN19QSSGRhiContextStats17InstancedDrawInfoC1Ev',
          ))

    @overload(THIS)
    def __init__(self, other: QSSGRhiContextStats.InstancedDrawInfo) -> None:
      """
      Notes what was given, for Qt's
      'QSSGRhiContextStats::InstancedDrawInfo::InstancedDrawInfo(const
      QSSGRhiContextStats::InstancedDrawInfo &other)', which is called at the
      first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qssgrhicontextstats-instanceddrawinfo.html

      Parameters
      ----------

      other : QSSGRhiContextStats.InstancedDrawInfo
        Passed on as a value: Qt reads the C++
        QSSGRhiContextStats::InstancedDrawInfo, which stays Python's own.
      """
      #  QSSGRhiContextStats::InstancedDrawInfo::InstancedDrawInfo(const
      #      QSSGRhiContextStats::InstancedDrawInfo &other)
      self._noteCreation(
          QSSGRhiContextStats.InstancedDrawInfo, lambda: Rituals.callFrom(
              'QtQuick3DRuntimeRender',
              'ritual_ZN19QSSGRhiContextStats17InstancedDrawInfoC1ERKS0_',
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

  class PerLayerInfo(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QSSGRhiContextStats::PerLayerInfo: a plain Python
    object standing in front of one C++ QSSGRhiContextStats::PerLayerInfo.

    C++ hands a QSSGRhiContextStats::PerLayerInfo around as a copy, so every
    C++ QSSGRhiContextStats::PerLayerInfo behind a cute one is Python's own:
    it is removed, by the ritual named in '__delete_ritual__', when the cute
    object goes.

    What exists
    -----------

    No function of Qt's QSSGRhiContextStats::PerLayerInfo yet. It can be made
    from Python, in 2 ways; see '__init__'. The data members of Qt's
    QSSGRhiContextStats::PerLayerInfo that Python can read are attributes, 1
    in all: 'currentRenderPassIndex'; see the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QSSGRhiContextStats::PerLayerInfo::~PerLayerInfo()': the
      destructor: Python removes its C++ QSSGRhiContextStats::PerLayerInfo by
      it, and has no other use for it.
    - Qt's 'reads the data member QVector<RenderPassInfo>
      QSSGRhiContextStats::PerLayerInfo::renderPasses': a list of
      'QSSGRhiContextStats::RenderPassInfo': names
      'QSSGRhiContextStats::RenderPassInfo', which stands beside this class
      inside 'QSSGRhiContextStats' and cannot be named from here.
    - Qt's 'reads the data member RenderPassInfo
      QSSGRhiContextStats::PerLayerInfo::externalRenderPass': names
      'QSSGRhiContextStats::RenderPassInfo', which stands beside this class
      inside 'QSSGRhiContextStats' and cannot be named from here.

    What to expect
    --------------

    - The C++ QSSGRhiContextStats::PerLayerInfo is created at the first use,
      not by 'QSSGRhiContextStats::PerLayerInfo(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QSSGRhiContextStats::PerLayerInfo back gives a copy
      the ritual made for Python, in a new cute
      QSSGRhiContextStats::PerLayerInfo.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QSSGRhiContextStats::PerLayerInfo'

    #  Qt's '~QSSGRhiContextStats::PerLayerInfo()'. Naming it makes this a
    #  value class: Python owns every C++ QSSGRhiContextStats::PerLayerInfo
    #  behind a cute one, and removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN19QSSGRhiContextStats12PerLayerInfoD1Ev'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QSSGRhiContextStats::PerLayerInfo, each read
    #  and written by rituals of its own. A member that is a value of a class
    #  is read in place: what reading it gives stands for the member itself,
    #  so a change made through it changes this object, as in C++. One that
    #  cannot be changed has no function writing it, and writing it is
    #  refused.
    currentRenderPassIndex = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @currentRenderPassIndex.GET
    def _getCurrentRenderPassIndex(self) -> int:
      """
      Reads Qt's data member 'int
      QSSGRhiContextStats::PerLayerInfo::currentRenderPassIndex'.
      """
      #  reads the data member int
      #      QSSGRhiContextStats::PerLayerInfo::currentRenderPassIndex
      return self.uglySide.call(
          'ritual_get_19QSSGRhiContextStats12PerLayerInfo22currentRenderPas'
          'sIndex',
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @currentRenderPassIndex.SET
    def _setCurrentRenderPassIndex(self, value: int) -> None:
      """
      Writes Qt's data member 'int
      QSSGRhiContextStats::PerLayerInfo::currentRenderPassIndex'. Anything
      but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('currentRenderPassIndex', value, int)
      #  writes the data member int
      #      QSSGRhiContextStats::PerLayerInfo::currentRenderPassIndex
      self.uglySide.call(
          'ritual_set_19QSSGRhiContextStats12PerLayerInfo22currentRenderPas'
          'sIndex',
          value,
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> PerLayerInfo:
      """
      Gives a new QSSGRhiContextStats::PerLayerInfo made by Qt's copy
      constructor: a C++ QSSGRhiContextStats::PerLayerInfo of its own, which
      Python owns, holding what this one holds.
      """
      return QSSGRhiContextStats.PerLayerInfo(self)

    def __deepcopy__(self, memo: dict) -> PerLayerInfo:
      """As '__copy__': C++ copies a QSSGRhiContextStats::PerLayerInfo whole."""
      return QSSGRhiContextStats.PerLayerInfo(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QSSGRhiContextStats::PerLayerInfo::PerLayerInfo()', which is called at
      the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qssgrhicontextstats-perlayerinfo.html
      """
      #  QSSGRhiContextStats::PerLayerInfo::PerLayerInfo()
      self._noteCreation(
          QSSGRhiContextStats.PerLayerInfo, lambda: Rituals.callFrom(
              'QtQuick3DRuntimeRender',
              'ritual_ZN19QSSGRhiContextStats12PerLayerInfoC1Ev',
          ))

    @overload(THIS)
    def __init__(self, other: QSSGRhiContextStats.PerLayerInfo) -> None:
      """
      Notes what was given, for Qt's
      'QSSGRhiContextStats::PerLayerInfo::PerLayerInfo(const
      QSSGRhiContextStats::PerLayerInfo &other)', which is called at the
      first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qssgrhicontextstats-perlayerinfo.html

      Parameters
      ----------

      other : QSSGRhiContextStats.PerLayerInfo
        Passed on as a value: Qt reads the C++
        QSSGRhiContextStats::PerLayerInfo, which stays Python's own.
      """
      #  QSSGRhiContextStats::PerLayerInfo::PerLayerInfo(const
      #      QSSGRhiContextStats::PerLayerInfo &other)
      self._noteCreation(
          QSSGRhiContextStats.PerLayerInfo, lambda: Rituals.callFrom(
              'QtQuick3DRuntimeRender',
              'ritual_ZN19QSSGRhiContextStats12PerLayerInfoC1ERKS0_',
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

  class RenderPassInfo(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QSSGRhiContextStats::RenderPassInfo: a plain Python
    object standing in front of one C++ QSSGRhiContextStats::RenderPassInfo.

    C++ hands a QSSGRhiContextStats::RenderPassInfo around as a copy, so
    every C++ QSSGRhiContextStats::RenderPassInfo behind a cute one is
    Python's own: it is removed, by the ritual named in '__delete_ritual__',
    when the cute object goes.

    What exists
    -----------

    No function of Qt's QSSGRhiContextStats::RenderPassInfo yet. It can be
    made from Python, in 2 ways; see '__init__'. The data members of Qt's
    QSSGRhiContextStats::RenderPassInfo that Python can read are attributes,
    2 in all: 'rtName', 'pixelSize'; see the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QSSGRhiContextStats::RenderPassInfo::~RenderPassInfo()': the
      destructor: Python removes its C++ QSSGRhiContextStats::RenderPassInfo
      by it, and has no other use for it.
    - Qt's 'reads the data member DrawInfo
      QSSGRhiContextStats::RenderPassInfo::indexedDraws': names
      'QSSGRhiContextStats::DrawInfo', which stands beside this class inside
      'QSSGRhiContextStats' and cannot be named from here.
    - Qt's 'reads the data member DrawInfo
      QSSGRhiContextStats::RenderPassInfo::draws': names
      'QSSGRhiContextStats::DrawInfo', which stands beside this class inside
      'QSSGRhiContextStats' and cannot be named from here.
    - Qt's 'reads the data member InstancedDrawInfo
      QSSGRhiContextStats::RenderPassInfo::instancedIndexedDraws': names
      'QSSGRhiContextStats::InstancedDrawInfo', which stands beside this
      class inside 'QSSGRhiContextStats' and cannot be named from here.
    - Qt's 'reads the data member InstancedDrawInfo
      QSSGRhiContextStats::RenderPassInfo::instancedDraws': names
      'QSSGRhiContextStats::InstancedDrawInfo', which stands beside this
      class inside 'QSSGRhiContextStats' and cannot be named from here.

    What to expect
    --------------

    - The C++ QSSGRhiContextStats::RenderPassInfo is created at the first
      use, not by 'QSSGRhiContextStats::RenderPassInfo(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QSSGRhiContextStats::RenderPassInfo back gives a
      copy the ritual made for Python, in a new cute
      QSSGRhiContextStats::RenderPassInfo.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QSSGRhiContextStats::RenderPassInfo'

    #  Qt's '~QSSGRhiContextStats::RenderPassInfo()'. Naming it makes this a
    #  value class: Python owns every C++ QSSGRhiContextStats::RenderPassInfo
    #  behind a cute one, and removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN19QSSGRhiContextStats14RenderPassInfoD1Ev'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QSSGRhiContextStats::RenderPassInfo, each
    #  read and written by rituals of its own. A member that is a value of a
    #  class is read in place: what reading it gives stands for the member
    #  itself, so a change made through it changes this object, as in C++.
    #  One that cannot be changed has no function writing it, and writing it
    #  is refused.
    rtName = Field()
    pixelSize = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @rtName.GET
    def _getRtName(self) -> QByteArray:
      """
      Reads Qt's data member 'QByteArray
      QSSGRhiContextStats::RenderPassInfo::rtName' in place: what it gives
      stands for the member itself, and a change made through it changes this
      QSSGRhiContextStats::RenderPassInfo. It keeps this object alive while
      it is held.
      """
      #  reads the data member QByteArray
      #      QSSGRhiContextStats::RenderPassInfo::rtName
      address = self.uglySide.call(
          'ritual_get_19QSSGRhiContextStats14RenderPassInfo6rtName',
      )
      from ..QtCore import QByteArray
      return QByteArray._cuteInside(address, self)

    @pixelSize.GET
    def _getPixelSize(self) -> QSize:
      """
      Reads Qt's data member 'QSize
      QSSGRhiContextStats::RenderPassInfo::pixelSize' in place: what it gives
      stands for the member itself, and a change made through it changes this
      QSSGRhiContextStats::RenderPassInfo. It keeps this object alive while
      it is held.
      """
      #  reads the data member QSize
      #      QSSGRhiContextStats::RenderPassInfo::pixelSize
      address = self.uglySide.call(
          'ritual_get_19QSSGRhiContextStats14RenderPassInfo9pixelSize',
      )
      from ..QtCore import QSize
      return QSize._cuteInside(address, self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @rtName.SET
    def _setRtName(self, value: QByteArray) -> None:
      """
      Writes Qt's data member 'QByteArray
      QSSGRhiContextStats::RenderPassInfo::rtName'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      from ..QtCore import QByteArray
      if not isinstance(value, QByteArray):
        raise TypeException('rtName', value, QByteArray)
      #  writes the data member QByteArray
      #      QSSGRhiContextStats::RenderPassInfo::rtName
      self.uglySide.call(
          'ritual_set_19QSSGRhiContextStats14RenderPassInfo6rtName',
          self._valueOf(value),
      )

    @pixelSize.SET
    def _setPixelSize(self, value: QSize) -> None:
      """
      Writes Qt's data member 'QSize
      QSSGRhiContextStats::RenderPassInfo::pixelSize'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      from ..QtCore import QSize
      if not isinstance(value, QSize):
        raise TypeException('pixelSize', value, QSize)
      #  writes the data member QSize
      #      QSSGRhiContextStats::RenderPassInfo::pixelSize
      self.uglySide.call(
          'ritual_set_19QSSGRhiContextStats14RenderPassInfo9pixelSize',
          self._valueOf(value),
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> RenderPassInfo:
      """
      Gives a new QSSGRhiContextStats::RenderPassInfo made by Qt's copy
      constructor: a C++ QSSGRhiContextStats::RenderPassInfo of its own,
      which Python owns, holding what this one holds.
      """
      return QSSGRhiContextStats.RenderPassInfo(self)

    def __deepcopy__(self, memo: dict) -> RenderPassInfo:
      """As '__copy__': C++ copies a QSSGRhiContextStats::RenderPassInfo whole."""
      return QSSGRhiContextStats.RenderPassInfo(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QSSGRhiContextStats::RenderPassInfo::RenderPassInfo()', which is
      called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qssgrhicontextstats-renderpassinfo.html
      """
      #  QSSGRhiContextStats::RenderPassInfo::RenderPassInfo()
      self._noteCreation(
          QSSGRhiContextStats.RenderPassInfo, lambda: Rituals.callFrom(
              'QtQuick3DRuntimeRender',
              'ritual_ZN19QSSGRhiContextStats14RenderPassInfoC1Ev',
          ))

    @overload(THIS)
    def __init__(self, other: QSSGRhiContextStats.RenderPassInfo) -> None:
      """
      Notes what was given, for Qt's
      'QSSGRhiContextStats::RenderPassInfo::RenderPassInfo(const
      QSSGRhiContextStats::RenderPassInfo &other)', which is called at the
      first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qssgrhicontextstats-renderpassinfo.html

      Parameters
      ----------

      other : QSSGRhiContextStats.RenderPassInfo
        Passed on as a value: Qt reads the C++
        QSSGRhiContextStats::RenderPassInfo, which stays Python's own.
      """
      #  QSSGRhiContextStats::RenderPassInfo::RenderPassInfo(const
      #      QSSGRhiContextStats::RenderPassInfo &other)
      self._noteCreation(
          QSSGRhiContextStats.RenderPassInfo, lambda: Rituals.callFrom(
              'QtQuick3DRuntimeRender',
              'ritual_ZN19QSSGRhiContextStats14RenderPassInfoC1ERKS0_',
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

  #  Qt's 'QList<QSSGRhiContextStats::RenderPassInfo>': the list of
  #  QSSGRhiContextStats::RenderPassInfo, which 'QList[RenderPassInfo]'
  #  gives. It is made here, so that there is one as soon as there can be a
  #  QSSGRhiContextStats::RenderPassInfo.
  QList.createSpecialization(
      RenderPassInfo, 'value',
      make='ritual_list_make_QSSGRhiContextStats__RenderPassInfo',
      add='ritual_list_add_QSSGRhiContextStats__RenderPassInfo',
      size='ritual_list_size_QSSGRhiContextStats__RenderPassInfo',
      at='ritual_list_at_QSSGRhiContextStats__RenderPassInfo',
      drop='ritual_list_drop_QSSGRhiContextStats__RenderPassInfo',
  )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(QSSGRhiContext)
  def get(rhiCtx: QSSGRhiContext) -> Optional[QSSGRhiContextStats]:
    """
    Calls Qt's 'QSSGRhiContextStats &QSSGRhiContextStats::get(QSSGRhiContext
    &rhiCtx)'.

    Qt's own words: https://doc.qt.io/qt-6/qssgrhicontextstats.html#get

    Parameters
    ----------

    rhiCtx : QSSGRhiContext
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    Returns
    -------

    Optional[QSSGRhiContextStats]
      The cute object standing for Qt's own object, which Qt keeps owning.
      None when Qt gave back no object.
    """
    #  QSSGRhiContextStats &QSSGRhiContextStats::get(QSSGRhiContext &rhiCtx)
    address = Rituals.callFrom(
        'QtQuick3DRuntimeRender',
        'ritual_ZN19QSSGRhiContextStats3getER14QSSGRhiContext',
        CuteMixin._addressOf(rhiCtx),
    )
    return QSSGRhiContextStats._cuteAt(address)

  @staticmethod
  def profilingEnabled() -> bool:
    """
    Calls Qt's 'bool QSSGRhiContextStats::profilingEnabled()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgrhicontextstats.html#profilingEnabled
    """
    #  bool QSSGRhiContextStats::profilingEnabled()
    return Rituals.callFrom(
        'QtQuick3DRuntimeRender',
        'ritual_ZN19QSSGRhiContextStats16profilingEnabledEv',
    )

  @staticmethod
  def rendererDebugEnabled() -> bool:
    """
    Calls Qt's 'bool QSSGRhiContextStats::rendererDebugEnabled()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgrhicontextstats.html#rendererDebugEnabled
    """
    #  bool QSSGRhiContextStats::rendererDebugEnabled()
    return Rituals.callFrom(
        'QtQuick3DRuntimeRender',
        'ritual_ZN19QSSGRhiContextStats20rendererDebugEnabledEv',
    )

  @staticmethod
  @overload(RenderPassInfo)
  def totalDrawCallCountForPass(pass_: RenderPassInfo) -> int:
    """
    Calls Qt's 'quint64 QSSGRhiContextStats::totalDrawCallCountForPass(const
    QSSGRhiContextStats::RenderPassInfo &pass)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgrhicontextstats.html#totalDrawCallCountForPass

    Parameters
    ----------

    pass_ : RenderPassInfo
      Passed on as a value: Qt reads the C++
      QSSGRhiContextStats::RenderPassInfo, which stays Python's own.
    """
    #  quint64 QSSGRhiContextStats::totalDrawCallCountForPass(const
    #      QSSGRhiContextStats::RenderPassInfo &pass)
    return Rituals.callFrom(
        'QtQuick3DRuntimeRender',
        'ritual_ZN19QSSGRhiContextStats25totalDrawCallCountForPassERKNS_14R'
        'enderPassInfoE',
        CuteMixin._valueOf(pass_),
    )

  @staticmethod
  @overload(RenderPassInfo)
  def totalVertexCountForPass(pass_: RenderPassInfo) -> int:
    """
    Calls Qt's 'quint64 QSSGRhiContextStats::totalVertexCountForPass(const
    QSSGRhiContextStats::RenderPassInfo &pass)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgrhicontextstats.html#totalVertexCountForPass

    Parameters
    ----------

    pass_ : RenderPassInfo
      Passed on as a value: Qt reads the C++
      QSSGRhiContextStats::RenderPassInfo, which stays Python's own.
    """
    #  quint64 QSSGRhiContextStats::totalVertexCountForPass(const
    #      QSSGRhiContextStats::RenderPassInfo &pass)
    return Rituals.callFrom(
        'QtQuick3DRuntimeRender',
        'ritual_ZN19QSSGRhiContextStats23totalVertexCountForPassERKNS_14Ren'
        'derPassInfoE',
        CuteMixin._valueOf(pass_),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QSSGRhiContextStats'

  #  What C++ makes a QSSGRhiContextStats of, unasked, where a
  #  QSSGRhiContextStats is taken: the one argument of each constructor Qt
  #  does not declare 'explicit'. A call given one of these where a
  #  QSSGRhiContextStats is taken makes one of it; see 'CuteSpace'.
  __implicit_from__ = ('QSSGRhiContext',)

  #  Qt's '~QSSGRhiContextStats()'. Naming it makes this a value class:
  #  Python owns every C++ QSSGRhiContextStats behind a cute one, and removes
  #  it by this ritual.
  __delete_ritual__ = 'ritual_ZN19QSSGRhiContextStatsD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QSSGRhiContextStats, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  globalInfo = Field()
  rhiCtx = Field()
  layerKey = Field()
  dynamicDataSources = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @globalInfo.GET
  def _getGlobalInfo(self) -> GlobalInfo:
    """
    Reads Qt's data member 'QSSGRhiContextStats::GlobalInfo
    QSSGRhiContextStats::globalInfo' in place: what it gives stands for the
    member itself, and a change made through it changes this
    QSSGRhiContextStats. It keeps this object alive while it is held.
    """
    #  reads the data member GlobalInfo QSSGRhiContextStats::globalInfo
    address = self.uglySide.call(
        'ritual_get_19QSSGRhiContextStats10globalInfo',
    )
    return QSSGRhiContextStats.GlobalInfo._cuteInside(address, self)

  @rhiCtx.GET
  def _getRhiCtx(self) -> Optional[QSSGRhiContext]:
    """
    Reads Qt's data member 'QSSGRhiContext * QSSGRhiContextStats::rhiCtx'.
    """
    #  reads the data member QSSGRhiContext * QSSGRhiContextStats::rhiCtx
    address = self.uglySide.call('ritual_get_19QSSGRhiContextStats6rhiCtx')
    from . import QSSGRhiContext
    return QSSGRhiContext._cuteAt(address)

  @layerKey.GET
  def _getLayerKey(self) -> Optional[QSSGRenderLayer]:
    """
    Reads Qt's data member 'QSSGRenderLayer * QSSGRhiContextStats::layerKey'.
    """
    #  reads the data member QSSGRenderLayer * QSSGRhiContextStats::layerKey
    address = self.uglySide.call('ritual_get_19QSSGRhiContextStats8layerKey')
    from . import QSSGRenderLayer
    return QSSGRenderLayer._cuteAt(address)

  @dynamicDataSources.GET
  def _getDynamicDataSources(self) -> QSet[QSSGRenderLayer]:
    """
    Reads Qt's data member 'QSet<QSSGRenderLayer *>
    QSSGRhiContextStats::dynamicDataSources' in place: what it gives stands
    for the member itself, and a change made through it changes this
    QSSGRhiContextStats. It keeps this object alive while it is held.
    """
    #  reads the data member QSet<QSSGRenderLayer *>
    #      QSSGRhiContextStats::dynamicDataSources
    address = self.uglySide.call(
        'ritual_get_19QSSGRhiContextStats18dynamicDataSources',
    )
    from . import QSSGRenderLayer
    return QSet[QSSGRenderLayer]._cuteInside(address, self)

  def isEnabled(self) -> bool:
    """
    Calls Qt's 'bool QSSGRhiContextStats::isEnabled() const'.

    Qt's own words: https://doc.qt.io/qt-6/qssgrhicontextstats.html#isEnabled
    """
    #  bool QSSGRhiContextStats::isEnabled() const
    return self.uglySide.call('ritual_ZNK19QSSGRhiContextStats9isEnabledEv')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @globalInfo.SET
  def _setGlobalInfo(self, value: GlobalInfo) -> None:
    """
    Writes Qt's data member 'QSSGRhiContextStats::GlobalInfo
    QSSGRhiContextStats::globalInfo'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, QSSGRhiContextStats.GlobalInfo):
      raise TypeException(
          'globalInfo', value, QSSGRhiContextStats.GlobalInfo)
    #  writes the data member GlobalInfo QSSGRhiContextStats::globalInfo
    self.uglySide.call(
        'ritual_set_19QSSGRhiContextStats10globalInfo', self._valueOf(value),
    )

  @rhiCtx.SET
  def _setRhiCtx(self, value: QSSGRhiContext) -> None:
    """
    Writes Qt's data member 'QSSGRhiContext * QSSGRhiContextStats::rhiCtx'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from . import QSSGRhiContext
    if not isinstance(value, (QSSGRhiContext, NoneType)):
      raise TypeException('rhiCtx', value, QSSGRhiContext, NoneType)
    #  writes the data member QSSGRhiContext * QSSGRhiContextStats::rhiCtx
    self.uglySide.call(
        'ritual_set_19QSSGRhiContextStats6rhiCtx', self._addressOf(value),
    )

  @layerKey.SET
  def _setLayerKey(self, value: QSSGRenderLayer) -> None:
    """
    Writes Qt's data member 'QSSGRenderLayer *
    QSSGRhiContextStats::layerKey'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from . import QSSGRenderLayer
    if not isinstance(value, (QSSGRenderLayer, NoneType)):
      raise TypeException('layerKey', value, QSSGRenderLayer, NoneType)
    #  writes the data member QSSGRenderLayer * QSSGRhiContextStats::layerKey
    self.uglySide.call(
        'ritual_set_19QSSGRhiContextStats8layerKey', self._addressOf(value),
    )

  @dynamicDataSources.SET
  def _setDynamicDataSources(self, value: QSet[QSSGRenderLayer]) -> None:
    """
    Writes Qt's data member 'QSet<QSSGRenderLayer *>
    QSSGRhiContextStats::dynamicDataSources'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from . import QSSGRenderLayer
    if isinstance(value, (list, tuple)):
      value = QSet[QSSGRenderLayer](value)
    if not isinstance(value, QSet[QSSGRenderLayer]):
      raise TypeException('dynamicDataSources', value, QSet[QSSGRenderLayer])
    #  writes the data member QSet<QSSGRenderLayer *>
    #      QSSGRhiContextStats::dynamicDataSources
    self.uglySide.call(
        'ritual_set_19QSSGRhiContextStats18dynamicDataSources',
        self._valueOf(value),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QSSGRhiContextStats:
    """
    Gives a new QSSGRhiContextStats made by Qt's copy constructor: a C++
    QSSGRhiContextStats of its own, which Python owns, holding what this one
    holds.
    """
    return QSSGRhiContextStats(self)

  def __deepcopy__(self, memo: dict) -> QSSGRhiContextStats:
    """As '__copy__': C++ copies a QSSGRhiContextStats whole."""
    return QSSGRhiContextStats(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(QSSGRhiContext)
  def __init__(self, context: QSSGRhiContext) -> None:
    """
    Notes what was given, for Qt's
    'QSSGRhiContextStats::QSSGRhiContextStats(QSSGRhiContext &context)',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgrhicontextstats.html#QSSGRhiContextStats

    Parameters
    ----------

    context : QSSGRhiContext
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.
    """
    #  QSSGRhiContextStats::QSSGRhiContextStats(QSSGRhiContext &context)
    self._noteCreation(QSSGRhiContextStats, lambda: Rituals.callFrom(
        'QtQuick3DRuntimeRender',
        'ritual_ZN19QSSGRhiContextStatsC1ER14QSSGRhiContext',
        self._addressOf(context),
    ))

  @overload(THIS)
  def __init__(self, other: QSSGRhiContextStats) -> None:
    """
    Notes what was given, for Qt's
    'QSSGRhiContextStats::QSSGRhiContextStats(const QSSGRhiContextStats
    &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgrhicontextstats.html#QSSGRhiContextStats

    Parameters
    ----------

    other : QSSGRhiContextStats
      Passed on as a value: Qt reads the C++ QSSGRhiContextStats, which stays
      Python's own.
    """
    #  QSSGRhiContextStats::QSSGRhiContextStats(const QSSGRhiContextStats
    #      &other)
    self._noteCreation(QSSGRhiContextStats, lambda: Rituals.callFrom(
        'QtQuick3DRuntimeRender', 'ritual_ZN19QSSGRhiContextStatsC1ERKS_',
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

  @overload(int, int)
  def drawIndexed(self, indexCount: int, instanceCount: int) -> None:
    """
    Calls Qt's 'void QSSGRhiContextStats::drawIndexed(quint32 indexCount,
    quint32 instanceCount)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgrhicontextstats.html#drawIndexed

    Parameters
    ----------

    indexCount : int
      Passed on as it is.

    instanceCount : int
      Passed on as it is.
    """
    #  void QSSGRhiContextStats::drawIndexed(quint32 indexCount, quint32
    #      instanceCount)
    self.uglySide.call(
        'ritual_ZN19QSSGRhiContextStats11drawIndexedEjj',
        indexCount, instanceCount,
    )

  @overload(int, int)
  def draw(self, vertexCount: int, instanceCount: int) -> None:
    """
    Calls Qt's 'void QSSGRhiContextStats::draw(quint32 vertexCount, quint32
    instanceCount)'.

    Qt's own words: https://doc.qt.io/qt-6/qssgrhicontextstats.html#draw

    Parameters
    ----------

    vertexCount : int
      Passed on as it is.

    instanceCount : int
      Passed on as it is.
    """
    #  void QSSGRhiContextStats::draw(quint32 vertexCount, quint32
    #      instanceCount)
    self.uglySide.call(
        'ritual_ZN19QSSGRhiContextStats4drawEjj', vertexCount, instanceCount,
    )

  @overload(int)
  def meshDataSizeChanges(self, newSize: int) -> None:
    """
    Calls Qt's 'void QSSGRhiContextStats::meshDataSizeChanges(quint64
    newSize)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgrhicontextstats.html#meshDataSizeChanges

    Parameters
    ----------

    newSize : int
      Passed on as it is.
    """
    #  void QSSGRhiContextStats::meshDataSizeChanges(quint64 newSize)
    self.uglySide.call(
        'ritual_ZN19QSSGRhiContextStats19meshDataSizeChangesEy', newSize,
    )

  @overload(int)
  def imageDataSizeChanges(self, newSize: int) -> None:
    """
    Calls Qt's 'void QSSGRhiContextStats::imageDataSizeChanges(quint64
    newSize)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgrhicontextstats.html#imageDataSizeChanges

    Parameters
    ----------

    newSize : int
      Passed on as it is.
    """
    #  void QSSGRhiContextStats::imageDataSizeChanges(quint64 newSize)
    self.uglySide.call(
        'ritual_ZN19QSSGRhiContextStats20imageDataSizeChangesEy', newSize,
    )

  @overload(int)
  def registerMaterialShaderGenerationTime(self, ms: int) -> None:
    """
    Calls Qt's 'void
    QSSGRhiContextStats::registerMaterialShaderGenerationTime(qint64 ms)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgrhicontextstats.html

    Parameters
    ----------

    ms : int
      Passed on as it is.
    """
    #  void QSSGRhiContextStats::registerMaterialShaderGenerationTime(qint64
    #      ms)
    self.uglySide.call(
        'ritual_ZN19QSSGRhiContextStats36registerMaterialShaderGenerationTi'
        'meEx',
        ms,
    )

  @overload(int)
  def registerEffectShaderGenerationTime(self, ms: int) -> None:
    """
    Calls Qt's 'void
    QSSGRhiContextStats::registerEffectShaderGenerationTime(qint64 ms)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgrhicontextstats.html

    Parameters
    ----------

    ms : int
      Passed on as it is.
    """
    #  void QSSGRhiContextStats::registerEffectShaderGenerationTime(qint64
    #      ms)
    self.uglySide.call(
        'ritual_ZN19QSSGRhiContextStats34registerEffectShaderGenerationTime'
        'Ex',
        ms,
    )

  @overload(QSSGRenderLayer)
  @overload(NoneType)
  def start(self, layer: Optional[QSSGRenderLayer]) -> None:
    """
    Calls Qt's 'void QSSGRhiContextStats::start(QSSGRenderLayer *layer)'.

    Qt's own words: https://doc.qt.io/qt-6/qssgrhicontextstats.html#start

    Parameters
    ----------

    layer : Optional[QSSGRenderLayer]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QSSGRhiContextStats::start(QSSGRenderLayer *layer)
    self.uglySide.call(
        'ritual_ZN19QSSGRhiContextStats5startEP15QSSGRenderLayer',
        self._addressOf(layer),
    )

  @overload(QSSGRenderLayer)
  @overload(NoneType)
  def stop(self, layer: Optional[QSSGRenderLayer]) -> None:
    """
    Calls Qt's 'void QSSGRhiContextStats::stop(QSSGRenderLayer *layer)'.

    Qt's own words: https://doc.qt.io/qt-6/qssgrhicontextstats.html#stop

    Parameters
    ----------

    layer : Optional[QSSGRenderLayer]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QSSGRhiContextStats::stop(QSSGRenderLayer *layer)
    self.uglySide.call(
        'ritual_ZN19QSSGRhiContextStats4stopEP15QSSGRenderLayer',
        self._addressOf(layer),
    )

  @overload(QRhiTextureRenderTarget)
  @overload(NoneType)
  def beginRenderPass(self, rt: Optional[QRhiTextureRenderTarget]) -> None:
    """
    Calls Qt's 'void
    QSSGRhiContextStats::beginRenderPass(QRhiTextureRenderTarget *rt)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgrhicontextstats.html#beginRenderPass

    Parameters
    ----------

    rt : Optional[QRhiTextureRenderTarget]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QSSGRhiContextStats::beginRenderPass(QRhiTextureRenderTarget *rt)
    self.uglySide.call(
        'ritual_ZN19QSSGRhiContextStats15beginRenderPassEP23QRhiTextureRend'
        'erTarget',
        self._addressOf(rt),
    )

  def endRenderPass(self) -> None:
    """
    Calls Qt's 'void QSSGRhiContextStats::endRenderPass()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgrhicontextstats.html#endRenderPass
    """
    #  void QSSGRhiContextStats::endRenderPass()
    self.uglySide.call('ritual_ZN19QSSGRhiContextStats13endRenderPassEv')

  @overload(RenderPassInfo)
  def printRenderPass(self, rp: RenderPassInfo) -> None:
    """
    Calls Qt's 'void QSSGRhiContextStats::printRenderPass(const
    RenderPassInfo &rp)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgrhicontextstats.html#printRenderPass

    Parameters
    ----------

    rp : RenderPassInfo
      Passed on as a value: Qt reads the C++
      QSSGRhiContextStats::RenderPassInfo, which stays Python's own.
    """
    #  void QSSGRhiContextStats::printRenderPass(const RenderPassInfo &rp)
    self.uglySide.call(
        'ritual_ZN19QSSGRhiContextStats15printRenderPassERKNS_14RenderPassI'
        'nfoE',
        self._valueOf(rp),
    )

  @overload(QSSGRenderLayer)
  @overload(NoneType)
  def cleanupLayerInfo(self, layer: Optional[QSSGRenderLayer]) -> None:
    """
    Calls Qt's 'void QSSGRhiContextStats::cleanupLayerInfo(QSSGRenderLayer
    *layer)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgrhicontextstats.html#cleanupLayerInfo

    Parameters
    ----------

    layer : Optional[QSSGRenderLayer]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QSSGRhiContextStats::cleanupLayerInfo(QSSGRenderLayer *layer)
    self.uglySide.call(
        'ritual_ZN19QSSGRhiContextStats16cleanupLayerInfoEP15QSSGRenderLaye'
        'r',
        self._addressOf(layer),
    )
