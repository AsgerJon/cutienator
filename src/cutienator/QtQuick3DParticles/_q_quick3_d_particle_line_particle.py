"""
QQuick3DParticleLineParticle binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick3DParticles/6.12.0/QtQuick3DParticles/private/qquick3dparticlelineparticle_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means QQuick3DParticleLineParticle to be private: it declares the class
#  in a header it calls private. cutienator does not care. Qt hands objects
#  of the class out all the same, and a class we are handed is a class we
#  have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.keenum import Kee
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, CuteNum, MetaCute, WAIT
from ..occult import Rituals
from ..QtCore import QList
from . import QQuick3DParticleSpriteParticle

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QMetaObject
  from ..QtGui import QVector3D, QVector4D
  from ..QtQuick3DRuntimeRender import QSSGRenderGraphObject
  from ..QtQuick3D import QQuick3DNode
  from . import QQuick3DParticleEmitter, QQuick3DParticleSystem
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QQuick3DNode = WAIT['QQuick3DNode']
  QQuick3DParticleEmitter = WAIT['QQuick3DParticleEmitter']
  QQuick3DParticleSystem = WAIT['QQuick3DParticleSystem']
  QSSGRenderGraphObject = WAIT['QSSGRenderGraphObject']
  QVector3D = WAIT['QVector3D']
  QVector4D = WAIT['QVector4D']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QQuick3DParticleLineParticle(QQuick3DParticleSpriteParticle):
  """
  The cute side of Qt's QQuick3DParticleLineParticle: a plain Python object
  standing in front of one C++ QQuick3DParticleLineParticle.

  It is built on the cute 'QQuick3DParticleSpriteParticle', as Qt's
  QQuick3DParticleLineParticle is built on Qt's
  QQuick3DParticleSpriteParticle, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QQuick3DParticleLineParticle that has a ritual and
  that Python can call so far, 42 names in all: 'metaObject', 'tr',
  'segmentCount', 'alphaFade', 'scaleMultiplier', 'texcoordMultiplier',
  'length', 'lengthVariation', 'lengthDeltaMin', 'eolFadeOutDuration',
  'texcoordMode', 'setSegmentCount', 'setAlphaFade', 'setScaleMultiplier',
  'setTexcoordMultiplier', 'setLength', 'setLengthVariation',
  'setLengthDeltaMin', 'setEolFadeOutDuration', 'setTexcoordMode',
  'segmentCountChanged', 'alphaFadeChanged', 'scaleMultiplierChanged',
  'texcoordMultiplierChanged', 'lengthChanged', 'lengthVariationChanged',
  'lengthDeltaMinChanged', 'eolFadeOutDurationChanged',
  'texcoordModeChanged', 'updateLineBuffer', 'updateLineNode',
  'handleSegmentCountChanged', 'updateLineSegment', 'clearSegment',
  'handleMaxAmountChanged', 'handleSystemChanged', 'reset',
  'commitParticles', 'nextCurrentIndex', 'saveLineSegment',
  'setParticleData', 'resetParticleData'. It can be made from Python, in 1
  way; see '__init__'. The data members of Qt's QQuick3DParticleLineParticle
  that Python can read are attributes, 12 in all: 'm_lineHeaderData',
  'm_lineData', 'm_fadeOutData', 'm_alphaFade', 'm_scaleMultiplier',
  'm_texcoordMultiplier', 'm_lengthDeltaMin', 'm_length',
  'm_lengthVariation', 'm_segmentCount', 'm_eolFadeOutDuration',
  'm_texcoordMode'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *QQuick3DParticleLineParticle::qt_metacast(const char *a0)':
    one of Qt's own inner workings.
  - Qt's 'int QQuick3DParticleLineParticle::qt_metacall(QMetaObject::Call a0,
    int a1, void **a2)': one of Qt's own inner workings.
  - Qt's 'QQuick3DParticleLineParticle::~QQuick3DParticleLineParticle()': the
    destructor: Python never removes a C++ QQuick3DParticleLineParticle.

  What has no ritual
  ------------------

  2 of the 48 functions Qt declares: 2 not a gap.

  What to expect
  --------------

  - The C++ QQuick3DParticleLineParticle is created at the first use, not by
    'QQuick3DParticleLineParticle(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QQuick3DParticleLineParticle.
  - Qt tells when it has removed the C++ QQuick3DParticleLineParticle. Every
    call on the cute object, and every use of it as an argument, then raises
    'RuntimeError', and nothing reaches C++.
  """

  #  The enums Qt writes inside QQuick3DParticleLineParticle, each a class in
  #  here as in C++, and the names Qt has for the combinations of its flags
  #  enums.

  class TexcoordMode(CuteNum):
    """
    The enum 'QQuick3DParticleLineParticle::TexcoordMode' of Qt, with the 3
    names Qt gives in it.
    """

    Absolute = Kee[int](0)
    Relative = Kee[int](1)
    Fill = Kee[int](2)

  #  The classes Qt writes inside QQuick3DParticleLineParticle, each a class
  #  in here as in C++.

  class FadeOutLineData(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QQuick3DParticleLineParticle::FadeOutLineData: a
    plain Python object standing in front of one C++
    QQuick3DParticleLineParticle::FadeOutLineData.

    C++ hands a QQuick3DParticleLineParticle::FadeOutLineData around as a
    copy, so every C++ QQuick3DParticleLineParticle::FadeOutLineData behind a
    cute one is Python's own: it is removed, by the ritual named in
    '__delete_ritual__', when the cute object goes.

    What exists
    -----------

    No function of Qt's QQuick3DParticleLineParticle::FadeOutLineData yet. It
    can be made from Python, in 2 ways; see '__init__'. The data members of
    Qt's QQuick3DParticleLineParticle::FadeOutLineData that Python can read
    are attributes, 4 in all: 'emitterIndex', 'beginTime', 'endTime',
    'timeFactor'; see the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's
      'QQuick3DParticleLineParticle::FadeOutLineData::~FadeOutLineData()':
      the destructor: Python removes its C++
      QQuick3DParticleLineParticle::FadeOutLineData by it, and has no other
      use for it.
    - Qt's 'reads the data member LineDataHeader
      QQuick3DParticleLineParticle::FadeOutLineData::header': names
      'QQuick3DParticleLineParticle::LineDataHeader', which stands beside
      this class inside 'QQuick3DParticleLineParticle' and cannot be named
      from here.
    - Qt's 'reads the data member QVector<LineData>
      QQuick3DParticleLineParticle::FadeOutLineData::lineData': a list of
      'QQuick3DParticleLineParticle::LineData': names
      'QQuick3DParticleLineParticle::LineData', which stands beside this
      class inside 'QQuick3DParticleLineParticle' and cannot be named from
      here.

    What to expect
    --------------

    - The C++ QQuick3DParticleLineParticle::FadeOutLineData is created at the
      first use, not by 'QQuick3DParticleLineParticle::FadeOutLineData(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QQuick3DParticleLineParticle::FadeOutLineData back
      gives a copy the ritual made for Python, in a new cute
      QQuick3DParticleLineParticle::FadeOutLineData.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QQuick3DParticleLineParticle::FadeOutLineData'

    #  Qt's '~QQuick3DParticleLineParticle::FadeOutLineData()'. Naming it
    #  makes this a value class: Python owns every C++
    #  QQuick3DParticleLineParticle::FadeOutLineData behind a cute one, and
    #  removes it by this ritual.
    __delete_ritual__ = (
        'ritual_ZN28QQuick3DParticleLineParticle15FadeOutLineDataD1Ev')

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's
    #  QQuick3DParticleLineParticle::FadeOutLineData, each read and written
    #  by rituals of its own. A member that is a value of a class is read in
    #  place: what reading it gives stands for the member itself, so a change
    #  made through it changes this object, as in C++. One that cannot be
    #  changed has no function writing it, and writing it is refused.
    emitterIndex = Field()
    beginTime = Field()
    endTime = Field()
    timeFactor = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @emitterIndex.GET
    def _getEmitterIndex(self) -> int:
      """
      Reads Qt's data member 'int
      QQuick3DParticleLineParticle::FadeOutLineData::emitterIndex'.
      """
      #  reads the data member int
      #      QQuick3DParticleLineParticle::FadeOutLineData::emitterIndex
      return self.uglySide.call(
          'ritual_get_28QQuick3DParticleLineParticle15FadeOutLineData12emit'
          'terIndex',
      )

    @beginTime.GET
    def _getBeginTime(self) -> float:
      """
      Reads Qt's data member 'float
      QQuick3DParticleLineParticle::FadeOutLineData::beginTime'.
      """
      #  reads the data member float
      #      QQuick3DParticleLineParticle::FadeOutLineData::beginTime
      return self.uglySide.call(
          'ritual_get_28QQuick3DParticleLineParticle15FadeOutLineData9begin'
          'Time',
      )

    @endTime.GET
    def _getEndTime(self) -> float:
      """
      Reads Qt's data member 'float
      QQuick3DParticleLineParticle::FadeOutLineData::endTime'.
      """
      #  reads the data member float
      #      QQuick3DParticleLineParticle::FadeOutLineData::endTime
      return self.uglySide.call(
          'ritual_get_28QQuick3DParticleLineParticle15FadeOutLineData7endTi'
          'me',
      )

    @timeFactor.GET
    def _getTimeFactor(self) -> float:
      """
      Reads Qt's data member 'float
      QQuick3DParticleLineParticle::FadeOutLineData::timeFactor'.
      """
      #  reads the data member float
      #      QQuick3DParticleLineParticle::FadeOutLineData::timeFactor
      return self.uglySide.call(
          'ritual_get_28QQuick3DParticleLineParticle15FadeOutLineData10time'
          'Factor',
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @emitterIndex.SET
    def _setEmitterIndex(self, value: int) -> None:
      """
      Writes Qt's data member 'int
      QQuick3DParticleLineParticle::FadeOutLineData::emitterIndex'. Anything
      but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('emitterIndex', value, int)
      #  writes the data member int
      #      QQuick3DParticleLineParticle::FadeOutLineData::emitterIndex
      self.uglySide.call(
          'ritual_set_28QQuick3DParticleLineParticle15FadeOutLineData12emit'
          'terIndex',
          value,
      )

    @beginTime.SET
    def _setBeginTime(self, value: float) -> None:
      """
      Writes Qt's data member 'float
      QQuick3DParticleLineParticle::FadeOutLineData::beginTime'. Anything but
      what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, (int, float)):
        raise TypeException('beginTime', value, int, float)
      #  writes the data member float
      #      QQuick3DParticleLineParticle::FadeOutLineData::beginTime
      self.uglySide.call(
          'ritual_set_28QQuick3DParticleLineParticle15FadeOutLineData9begin'
          'Time',
          value,
      )

    @endTime.SET
    def _setEndTime(self, value: float) -> None:
      """
      Writes Qt's data member 'float
      QQuick3DParticleLineParticle::FadeOutLineData::endTime'. Anything but
      what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, (int, float)):
        raise TypeException('endTime', value, int, float)
      #  writes the data member float
      #      QQuick3DParticleLineParticle::FadeOutLineData::endTime
      self.uglySide.call(
          'ritual_set_28QQuick3DParticleLineParticle15FadeOutLineData7endTi'
          'me',
          value,
      )

    @timeFactor.SET
    def _setTimeFactor(self, value: float) -> None:
      """
      Writes Qt's data member 'float
      QQuick3DParticleLineParticle::FadeOutLineData::timeFactor'. Anything
      but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, (int, float)):
        raise TypeException('timeFactor', value, int, float)
      #  writes the data member float
      #      QQuick3DParticleLineParticle::FadeOutLineData::timeFactor
      self.uglySide.call(
          'ritual_set_28QQuick3DParticleLineParticle15FadeOutLineData10time'
          'Factor',
          value,
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> FadeOutLineData:
      """
      Gives a new QQuick3DParticleLineParticle::FadeOutLineData made by Qt's
      copy constructor: a C++ QQuick3DParticleLineParticle::FadeOutLineData
      of its own, which Python owns, holding what this one holds.
      """
      return QQuick3DParticleLineParticle.FadeOutLineData(self)

    def __deepcopy__(self, memo: dict) -> FadeOutLineData:
      """As '__copy__': C++ copies a QQuick3DParticleLineParticle::FadeOutLineData whole."""
      return QQuick3DParticleLineParticle.FadeOutLineData(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QQuick3DParticleLineParticle::FadeOutLineData::FadeOutLineData()',
      which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qquick3dparticlelineparticle-fadeoutlinedata.html
      """
      #  QQuick3DParticleLineParticle::FadeOutLineData::FadeOutLineData()
      self._noteCreation(
          QQuick3DParticleLineParticle.FadeOutLineData,
          lambda: Rituals.callFrom(
              'QtQuick3DParticles',
              'ritual_ZN28QQuick3DParticleLineParticle15FadeOutLineDataC1Ev',
          ))

    @overload(THIS)
    def __init__(
        self,
        other: QQuick3DParticleLineParticle.FadeOutLineData,
    ) -> None:
      """
      Notes what was given, for Qt's
      'QQuick3DParticleLineParticle::FadeOutLineData::FadeOutLineData(const
      QQuick3DParticleLineParticle::FadeOutLineData &other)', which is called
      at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qquick3dparticlelineparticle-fadeoutlinedata.html

      Parameters
      ----------

      other : QQuick3DParticleLineParticle.FadeOutLineData
        Passed on as a value: Qt reads the C++
        QQuick3DParticleLineParticle::FadeOutLineData, which stays Python's
        own.
      """
      #  QQuick3DParticleLineParticle::FadeOutLineData::FadeOutLineData(const
      #      QQuick3DParticleLineParticle::FadeOutLineData &other)
      self._noteCreation(
          QQuick3DParticleLineParticle.FadeOutLineData,
          lambda: Rituals.callFrom(
              'QtQuick3DParticles',
              'ritual_ZN28QQuick3DParticleLineParticle15FadeOutLineDataC1ER'
              'KS0_',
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

  #  Qt's 'QList<QQuick3DParticleLineParticle::FadeOutLineData>': the list of
  #  QQuick3DParticleLineParticle::FadeOutLineData, which
  #  'QList[FadeOutLineData]' gives. It is made here, so that there is one as
  #  soon as there can be a QQuick3DParticleLineParticle::FadeOutLineData.
  QList.createSpecialization(
      FadeOutLineData, 'value',
      make='ritual_list_make_QQuick3DParticleLineParticle__FadeOutLineData',
      add='ritual_list_add_QQuick3DParticleLineParticle__FadeOutLineData',
      size='ritual_list_size_QQuick3DParticleLineParticle__FadeOutLineData',
      at='ritual_list_at_QQuick3DParticleLineParticle__FadeOutLineData',
      drop='ritual_list_drop_QQuick3DParticleLineParticle__FadeOutLineData',
  )

  class LineData(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QQuick3DParticleLineParticle::LineData: a plain
    Python object standing in front of one C++
    QQuick3DParticleLineParticle::LineData.

    C++ hands a QQuick3DParticleLineParticle::LineData around as a copy, so
    every C++ QQuick3DParticleLineParticle::LineData behind a cute one is
    Python's own: it is removed, by the ritual named in '__delete_ritual__',
    when the cute object goes.

    What exists
    -----------

    No function of Qt's QQuick3DParticleLineParticle::LineData yet. It can be
    made from Python, in 2 ways; see '__init__'. The data members of Qt's
    QQuick3DParticleLineParticle::LineData that Python can read are
    attributes, 7 in all: 'position', 'normal', 'color', 'tangent',
    'binormal', 'size', 'length'; see the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QQuick3DParticleLineParticle::LineData::~LineData()': the
      destructor: Python removes its C++
      QQuick3DParticleLineParticle::LineData by it, and has no other use for
      it.

    What to expect
    --------------

    - The C++ QQuick3DParticleLineParticle::LineData is created at the first
      use, not by 'QQuick3DParticleLineParticle::LineData(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QQuick3DParticleLineParticle::LineData back gives a
      copy the ritual made for Python, in a new cute
      QQuick3DParticleLineParticle::LineData.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QQuick3DParticleLineParticle::LineData'

    #  Qt's '~QQuick3DParticleLineParticle::LineData()'. Naming it makes this
    #  a value class: Python owns every C++
    #  QQuick3DParticleLineParticle::LineData behind a cute one, and removes
    #  it by this ritual.
    __delete_ritual__ = (
        'ritual_ZN28QQuick3DParticleLineParticle8LineDataD1Ev')

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QQuick3DParticleLineParticle::LineData, each
    #  read and written by rituals of its own. A member that is a value of a
    #  class is read in place: what reading it gives stands for the member
    #  itself, so a change made through it changes this object, as in C++.
    #  One that cannot be changed has no function writing it, and writing it
    #  is refused.
    position = Field()
    normal = Field()
    color = Field()
    tangent = Field()
    binormal = Field()
    size = Field()
    length = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @position.GET
    def _getPosition(self) -> QVector3D:
      """
      Reads Qt's data member 'QVector3D
      QQuick3DParticleLineParticle::LineData::position' in place: what it
      gives stands for the member itself, and a change made through it
      changes this QQuick3DParticleLineParticle::LineData. It keeps this
      object alive while it is held.
      """
      #  reads the data member QVector3D
      #      QQuick3DParticleLineParticle::LineData::position
      address = self.uglySide.call(
          'ritual_get_28QQuick3DParticleLineParticle8LineData8position',
      )
      from ..QtGui import QVector3D
      return QVector3D._cuteInside(address, self)

    @normal.GET
    def _getNormal(self) -> QVector3D:
      """
      Reads Qt's data member 'QVector3D
      QQuick3DParticleLineParticle::LineData::normal' in place: what it gives
      stands for the member itself, and a change made through it changes this
      QQuick3DParticleLineParticle::LineData. It keeps this object alive
      while it is held.
      """
      #  reads the data member QVector3D
      #      QQuick3DParticleLineParticle::LineData::normal
      address = self.uglySide.call(
          'ritual_get_28QQuick3DParticleLineParticle8LineData6normal',
      )
      from ..QtGui import QVector3D
      return QVector3D._cuteInside(address, self)

    @color.GET
    def _getColor(self) -> QVector4D:
      """
      Reads Qt's data member 'QVector4D
      QQuick3DParticleLineParticle::LineData::color' in place: what it gives
      stands for the member itself, and a change made through it changes this
      QQuick3DParticleLineParticle::LineData. It keeps this object alive
      while it is held.
      """
      #  reads the data member QVector4D
      #      QQuick3DParticleLineParticle::LineData::color
      address = self.uglySide.call(
          'ritual_get_28QQuick3DParticleLineParticle8LineData5color',
      )
      from ..QtGui import QVector4D
      return QVector4D._cuteInside(address, self)

    @tangent.GET
    def _getTangent(self) -> QVector3D:
      """
      Reads Qt's data member 'QVector3D
      QQuick3DParticleLineParticle::LineData::tangent' in place: what it
      gives stands for the member itself, and a change made through it
      changes this QQuick3DParticleLineParticle::LineData. It keeps this
      object alive while it is held.
      """
      #  reads the data member QVector3D
      #      QQuick3DParticleLineParticle::LineData::tangent
      address = self.uglySide.call(
          'ritual_get_28QQuick3DParticleLineParticle8LineData7tangent',
      )
      from ..QtGui import QVector3D
      return QVector3D._cuteInside(address, self)

    @binormal.GET
    def _getBinormal(self) -> QVector3D:
      """
      Reads Qt's data member 'QVector3D
      QQuick3DParticleLineParticle::LineData::binormal' in place: what it
      gives stands for the member itself, and a change made through it
      changes this QQuick3DParticleLineParticle::LineData. It keeps this
      object alive while it is held.
      """
      #  reads the data member QVector3D
      #      QQuick3DParticleLineParticle::LineData::binormal
      address = self.uglySide.call(
          'ritual_get_28QQuick3DParticleLineParticle8LineData8binormal',
      )
      from ..QtGui import QVector3D
      return QVector3D._cuteInside(address, self)

    @size.GET
    def _getSize(self) -> float:
      """
      Reads Qt's data member 'float
      QQuick3DParticleLineParticle::LineData::size'.
      """
      #  reads the data member float
      #      QQuick3DParticleLineParticle::LineData::size
      return self.uglySide.call(
          'ritual_get_28QQuick3DParticleLineParticle8LineData4size',
      )

    @length.GET
    def _getLength(self) -> float:
      """
      Reads Qt's data member 'float
      QQuick3DParticleLineParticle::LineData::length'.
      """
      #  reads the data member float
      #      QQuick3DParticleLineParticle::LineData::length
      return self.uglySide.call(
          'ritual_get_28QQuick3DParticleLineParticle8LineData6length',
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @position.SET
    def _setPosition(self, value: QVector3D) -> None:
      """
      Writes Qt's data member 'QVector3D
      QQuick3DParticleLineParticle::LineData::position'. Anything but what
      the member holds is refused with 'TypeException'.
      """
      from ..QtGui import QVector3D
      if not isinstance(value, QVector3D):
        raise TypeException('position', value, QVector3D)
      #  writes the data member QVector3D
      #      QQuick3DParticleLineParticle::LineData::position
      self.uglySide.call(
          'ritual_set_28QQuick3DParticleLineParticle8LineData8position',
          self._valueOf(value),
      )

    @normal.SET
    def _setNormal(self, value: QVector3D) -> None:
      """
      Writes Qt's data member 'QVector3D
      QQuick3DParticleLineParticle::LineData::normal'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      from ..QtGui import QVector3D
      if not isinstance(value, QVector3D):
        raise TypeException('normal', value, QVector3D)
      #  writes the data member QVector3D
      #      QQuick3DParticleLineParticle::LineData::normal
      self.uglySide.call(
          'ritual_set_28QQuick3DParticleLineParticle8LineData6normal',
          self._valueOf(value),
      )

    @color.SET
    def _setColor(self, value: QVector4D) -> None:
      """
      Writes Qt's data member 'QVector4D
      QQuick3DParticleLineParticle::LineData::color'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      from ..QtGui import QVector4D
      if not isinstance(value, QVector4D):
        raise TypeException('color', value, QVector4D)
      #  writes the data member QVector4D
      #      QQuick3DParticleLineParticle::LineData::color
      self.uglySide.call(
          'ritual_set_28QQuick3DParticleLineParticle8LineData5color',
          self._valueOf(value),
      )

    @tangent.SET
    def _setTangent(self, value: QVector3D) -> None:
      """
      Writes Qt's data member 'QVector3D
      QQuick3DParticleLineParticle::LineData::tangent'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      from ..QtGui import QVector3D
      if not isinstance(value, QVector3D):
        raise TypeException('tangent', value, QVector3D)
      #  writes the data member QVector3D
      #      QQuick3DParticleLineParticle::LineData::tangent
      self.uglySide.call(
          'ritual_set_28QQuick3DParticleLineParticle8LineData7tangent',
          self._valueOf(value),
      )

    @binormal.SET
    def _setBinormal(self, value: QVector3D) -> None:
      """
      Writes Qt's data member 'QVector3D
      QQuick3DParticleLineParticle::LineData::binormal'. Anything but what
      the member holds is refused with 'TypeException'.
      """
      from ..QtGui import QVector3D
      if not isinstance(value, QVector3D):
        raise TypeException('binormal', value, QVector3D)
      #  writes the data member QVector3D
      #      QQuick3DParticleLineParticle::LineData::binormal
      self.uglySide.call(
          'ritual_set_28QQuick3DParticleLineParticle8LineData8binormal',
          self._valueOf(value),
      )

    @size.SET
    def _setSize(self, value: float) -> None:
      """
      Writes Qt's data member 'float
      QQuick3DParticleLineParticle::LineData::size'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      if not isinstance(value, (int, float)):
        raise TypeException('size', value, int, float)
      #  writes the data member float
      #      QQuick3DParticleLineParticle::LineData::size
      self.uglySide.call(
          'ritual_set_28QQuick3DParticleLineParticle8LineData4size', value,
      )

    @length.SET
    def _setLength(self, value: float) -> None:
      """
      Writes Qt's data member 'float
      QQuick3DParticleLineParticle::LineData::length'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      if not isinstance(value, (int, float)):
        raise TypeException('length', value, int, float)
      #  writes the data member float
      #      QQuick3DParticleLineParticle::LineData::length
      self.uglySide.call(
          'ritual_set_28QQuick3DParticleLineParticle8LineData6length', value,
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> LineData:
      """
      Gives a new QQuick3DParticleLineParticle::LineData made by Qt's copy
      constructor: a C++ QQuick3DParticleLineParticle::LineData of its own,
      which Python owns, holding what this one holds.
      """
      return QQuick3DParticleLineParticle.LineData(self)

    def __deepcopy__(self, memo: dict) -> LineData:
      """As '__copy__': C++ copies a QQuick3DParticleLineParticle::LineData whole."""
      return QQuick3DParticleLineParticle.LineData(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QQuick3DParticleLineParticle::LineData::LineData()', which is called
      at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qquick3dparticlelineparticle-linedata.html
      """
      #  QQuick3DParticleLineParticle::LineData::LineData()
      self._noteCreation(
          QQuick3DParticleLineParticle.LineData, lambda: Rituals.callFrom(
              'QtQuick3DParticles',
              'ritual_ZN28QQuick3DParticleLineParticle8LineDataC1Ev',
          ))

    @overload(THIS)
    def __init__(self, other: QQuick3DParticleLineParticle.LineData) -> None:
      """
      Notes what was given, for Qt's
      'QQuick3DParticleLineParticle::LineData::LineData(const
      QQuick3DParticleLineParticle::LineData &other)', which is called at the
      first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qquick3dparticlelineparticle-linedata.html

      Parameters
      ----------

      other : QQuick3DParticleLineParticle.LineData
        Passed on as a value: Qt reads the C++
        QQuick3DParticleLineParticle::LineData, which stays Python's own.
      """
      #  QQuick3DParticleLineParticle::LineData::LineData(const
      #      QQuick3DParticleLineParticle::LineData &other)
      self._noteCreation(
          QQuick3DParticleLineParticle.LineData, lambda: Rituals.callFrom(
              'QtQuick3DParticles',
              'ritual_ZN28QQuick3DParticleLineParticle8LineDataC1ERKS0_',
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

  #  Qt's 'QList<QQuick3DParticleLineParticle::LineData>': the list of
  #  QQuick3DParticleLineParticle::LineData, which 'QList[LineData]' gives.
  #  It is made here, so that there is one as soon as there can be a
  #  QQuick3DParticleLineParticle::LineData.
  QList.createSpecialization(
      LineData, 'value',
      make='ritual_list_make_QQuick3DParticleLineParticle__LineData',
      add='ritual_list_add_QQuick3DParticleLineParticle__LineData',
      size='ritual_list_size_QQuick3DParticleLineParticle__LineData',
      at='ritual_list_at_QQuick3DParticleLineParticle__LineData',
      drop='ritual_list_drop_QQuick3DParticleLineParticle__LineData',
  )

  class LineDataHeader(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QQuick3DParticleLineParticle::LineDataHeader: a
    plain Python object standing in front of one C++
    QQuick3DParticleLineParticle::LineDataHeader.

    C++ hands a QQuick3DParticleLineParticle::LineDataHeader around as a
    copy, so every C++ QQuick3DParticleLineParticle::LineDataHeader behind a
    cute one is Python's own: it is removed, by the ritual named in
    '__delete_ritual__', when the cute object goes.

    What exists
    -----------

    No function of Qt's QQuick3DParticleLineParticle::LineDataHeader yet. It
    can be made from Python, in 2 ways; see '__init__'. The data members of
    Qt's QQuick3DParticleLineParticle::LineDataHeader that Python can read
    are attributes, 4 in all: 'emitterIndex', 'pointCount', 'currentIndex',
    'length'; see the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QQuick3DParticleLineParticle::LineDataHeader::~LineDataHeader()':
      the destructor: Python removes its C++
      QQuick3DParticleLineParticle::LineDataHeader by it, and has no other
      use for it.

    What to expect
    --------------

    - The C++ QQuick3DParticleLineParticle::LineDataHeader is created at the
      first use, not by 'QQuick3DParticleLineParticle::LineDataHeader(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QQuick3DParticleLineParticle::LineDataHeader back
      gives a copy the ritual made for Python, in a new cute
      QQuick3DParticleLineParticle::LineDataHeader.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QQuick3DParticleLineParticle::LineDataHeader'

    #  Qt's '~QQuick3DParticleLineParticle::LineDataHeader()'. Naming it
    #  makes this a value class: Python owns every C++
    #  QQuick3DParticleLineParticle::LineDataHeader behind a cute one, and
    #  removes it by this ritual.
    __delete_ritual__ = (
        'ritual_ZN28QQuick3DParticleLineParticle14LineDataHeaderD1Ev')

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QQuick3DParticleLineParticle::LineDataHeader,
    #  each read and written by rituals of its own. A member that is a value
    #  of a class is read in place: what reading it gives stands for the
    #  member itself, so a change made through it changes this object, as in
    #  C++. One that cannot be changed has no function writing it, and
    #  writing it is refused.
    emitterIndex = Field()
    pointCount = Field()
    currentIndex = Field()
    length = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @emitterIndex.GET
    def _getEmitterIndex(self) -> int:
      """
      Reads Qt's data member 'int
      QQuick3DParticleLineParticle::LineDataHeader::emitterIndex'.
      """
      #  reads the data member int
      #      QQuick3DParticleLineParticle::LineDataHeader::emitterIndex
      return self.uglySide.call(
          'ritual_get_28QQuick3DParticleLineParticle14LineDataHeader12emitt'
          'erIndex',
      )

    @pointCount.GET
    def _getPointCount(self) -> int:
      """
      Reads Qt's data member 'int
      QQuick3DParticleLineParticle::LineDataHeader::pointCount'.
      """
      #  reads the data member int
      #      QQuick3DParticleLineParticle::LineDataHeader::pointCount
      return self.uglySide.call(
          'ritual_get_28QQuick3DParticleLineParticle14LineDataHeader10point'
          'Count',
      )

    @currentIndex.GET
    def _getCurrentIndex(self) -> int:
      """
      Reads Qt's data member 'int
      QQuick3DParticleLineParticle::LineDataHeader::currentIndex'.
      """
      #  reads the data member int
      #      QQuick3DParticleLineParticle::LineDataHeader::currentIndex
      return self.uglySide.call(
          'ritual_get_28QQuick3DParticleLineParticle14LineDataHeader12curre'
          'ntIndex',
      )

    @length.GET
    def _getLength(self) -> float:
      """
      Reads Qt's data member 'float
      QQuick3DParticleLineParticle::LineDataHeader::length'.
      """
      #  reads the data member float
      #      QQuick3DParticleLineParticle::LineDataHeader::length
      return self.uglySide.call(
          'ritual_get_28QQuick3DParticleLineParticle14LineDataHeader6length',
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @emitterIndex.SET
    def _setEmitterIndex(self, value: int) -> None:
      """
      Writes Qt's data member 'int
      QQuick3DParticleLineParticle::LineDataHeader::emitterIndex'. Anything
      but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('emitterIndex', value, int)
      #  writes the data member int
      #      QQuick3DParticleLineParticle::LineDataHeader::emitterIndex
      self.uglySide.call(
          'ritual_set_28QQuick3DParticleLineParticle14LineDataHeader12emitt'
          'erIndex',
          value,
      )

    @pointCount.SET
    def _setPointCount(self, value: int) -> None:
      """
      Writes Qt's data member 'int
      QQuick3DParticleLineParticle::LineDataHeader::pointCount'. Anything but
      what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('pointCount', value, int)
      #  writes the data member int
      #      QQuick3DParticleLineParticle::LineDataHeader::pointCount
      self.uglySide.call(
          'ritual_set_28QQuick3DParticleLineParticle14LineDataHeader10point'
          'Count',
          value,
      )

    @currentIndex.SET
    def _setCurrentIndex(self, value: int) -> None:
      """
      Writes Qt's data member 'int
      QQuick3DParticleLineParticle::LineDataHeader::currentIndex'. Anything
      but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('currentIndex', value, int)
      #  writes the data member int
      #      QQuick3DParticleLineParticle::LineDataHeader::currentIndex
      self.uglySide.call(
          'ritual_set_28QQuick3DParticleLineParticle14LineDataHeader12curre'
          'ntIndex',
          value,
      )

    @length.SET
    def _setLength(self, value: float) -> None:
      """
      Writes Qt's data member 'float
      QQuick3DParticleLineParticle::LineDataHeader::length'. Anything but
      what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, (int, float)):
        raise TypeException('length', value, int, float)
      #  writes the data member float
      #      QQuick3DParticleLineParticle::LineDataHeader::length
      self.uglySide.call(
          'ritual_set_28QQuick3DParticleLineParticle14LineDataHeader6length',
          value,
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> LineDataHeader:
      """
      Gives a new QQuick3DParticleLineParticle::LineDataHeader made by Qt's
      copy constructor: a C++ QQuick3DParticleLineParticle::LineDataHeader of
      its own, which Python owns, holding what this one holds.
      """
      return QQuick3DParticleLineParticle.LineDataHeader(self)

    def __deepcopy__(self, memo: dict) -> LineDataHeader:
      """As '__copy__': C++ copies a QQuick3DParticleLineParticle::LineDataHeader whole."""
      return QQuick3DParticleLineParticle.LineDataHeader(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QQuick3DParticleLineParticle::LineDataHeader::LineDataHeader()', which
      is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qquick3dparticlelineparticle-linedataheader.html
      """
      #  QQuick3DParticleLineParticle::LineDataHeader::LineDataHeader()
      self._noteCreation(
          QQuick3DParticleLineParticle.LineDataHeader,
          lambda: Rituals.callFrom(
              'QtQuick3DParticles',
              'ritual_ZN28QQuick3DParticleLineParticle14LineDataHeaderC1Ev',
          ))

    @overload(THIS)
    def __init__(
        self,
        other: QQuick3DParticleLineParticle.LineDataHeader,
    ) -> None:
      """
      Notes what was given, for Qt's
      'QQuick3DParticleLineParticle::LineDataHeader::LineDataHeader(const
      QQuick3DParticleLineParticle::LineDataHeader &other)', which is called
      at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qquick3dparticlelineparticle-linedataheader.html

      Parameters
      ----------

      other : QQuick3DParticleLineParticle.LineDataHeader
        Passed on as a value: Qt reads the C++
        QQuick3DParticleLineParticle::LineDataHeader, which stays Python's
        own.
      """
      #  QQuick3DParticleLineParticle::LineDataHeader::LineDataHeader(const
      #      QQuick3DParticleLineParticle::LineDataHeader &other)
      self._noteCreation(
          QQuick3DParticleLineParticle.LineDataHeader,
          lambda: Rituals.callFrom(
              'QtQuick3DParticles',
              'ritual_ZN28QQuick3DParticleLineParticle14LineDataHeaderC1ERK'
              'S0_',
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

  #  Qt's 'QList<QQuick3DParticleLineParticle::LineDataHeader>': the list of
  #  QQuick3DParticleLineParticle::LineDataHeader, which
  #  'QList[LineDataHeader]' gives. It is made here, so that there is one as
  #  soon as there can be a QQuick3DParticleLineParticle::LineDataHeader.
  QList.createSpecialization(
      LineDataHeader, 'value',
      make='ritual_list_make_QQuick3DParticleLineParticle__LineDataHeader',
      add='ritual_list_add_QQuick3DParticleLineParticle__LineDataHeader',
      size='ritual_list_size_QQuick3DParticleLineParticle__LineDataHeader',
      at='ritual_list_at_QQuick3DParticleLineParticle__LineDataHeader',
      drop='ritual_list_drop_QQuick3DParticleLineParticle__LineDataHeader',
  )

  class LineParticleUpdateNode(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's
    QQuick3DParticleLineParticle::LineParticleUpdateNode: a plain Python
    object standing in front of one C++
    QQuick3DParticleLineParticle::LineParticleUpdateNode.

    What exists
    -----------

    Every function of Qt's
    QQuick3DParticleLineParticle::LineParticleUpdateNode that has a ritual
    and that Python can call so far, 1 name in all: 'updateSpatialNode'. It
    can be made from Python, in 1 way; see '__init__'.

    What to expect
    --------------

    - The C++ QQuick3DParticleLineParticle::LineParticleUpdateNode is created
      at the first use, not by
      'QQuick3DParticleLineParticle::LineParticleUpdateNode(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - Python never removes the C++
      QQuick3DParticleLineParticle::LineParticleUpdateNode.
    """

    #  The cute classes this class names and is not built on. Each waits
    #  until it is made; see 'WAIT'. A type checker reads the imports at the
    #  top of the file instead.
    if not TYPE_CHECKING:
      QQuick3DNode = WAIT['QQuick3DNode']
      QSSGRenderGraphObject = WAIT['QSSGRenderGraphObject']

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QQuick3DParticleLineParticle::LineParticleUpdateNode'

    #  What C++ makes a QQuick3DParticleLineParticle::LineParticleUpdateNode
    #  of, unasked, where a
    #  QQuick3DParticleLineParticle::LineParticleUpdateNode is taken: the one
    #  argument of each constructor Qt does not declare 'explicit'. A call
    #  given one of these where a
    #  QQuick3DParticleLineParticle::LineParticleUpdateNode is taken makes
    #  one of it; see 'CuteSpace'.
    __implicit_from__ = ('QQuick3DNode',)

    #  A C++ QQuick3DParticleLineParticle::LineParticleUpdateNode Python
    #  makes is of a Cute++ class, in which Python can take functions over.
    #  This ritual hands one over; see 'CuteMixin._takeOver'.
    __take_ritual__ = 'ritual_take_QQuick3DParticleLineParticle_LineParticleUpdateNode'

    #  The functions Qt calls itself that
    #  QQuick3DParticleLineParticle::LineParticleUpdateNode is the first to
    #  declare. A class of a program built on it can write one anew, and Qt
    #  then calls that. For each name: the key C++ knows the function by,
    #  what it gives, and what it takes.
    __virtual_functions__ = {
        'updateSpatialNode': (
            ('_ZN28QQuick3DParticleLineParticle22LineParticleUpdateNode17up'
             'dateSpatialNodeEP21QSSGRenderGraphObject',
             ('address', 'address',
              'QtQuick3DRuntimeRender:QSSGRenderGraphObject'),
             (
                 ('address', 'address',
                  'QtQuick3DRuntimeRender:QSSGRenderGraphObject'),
             )),
        ),
    }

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

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    @overload(QQuick3DNode)
    @overload(NoneType)
    def __init__(self, parent: Optional[QQuick3DNode] = None) -> None:
      """
      Notes what was given, for Qt's
      'QQuick3DParticleLineParticle::LineParticleUpdateNode::
      LineParticleUpdateNode(QQuick3DNode *parent)', which is called at the
      first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qquick3dparticlelineparticle-lineparticleupdatenode.html

      Parameters
      ----------

      parent : Optional[QQuick3DNode]
        Passed on as the address of its C++ object. None is passed on as no
        object. May be left out, as in Qt: it is then None.
      """
      #  QQuick3DParticleLineParticle::LineParticleUpdateNode::
      #      LineParticleUpdateNode(QQuick3DNode *parent)
      self._noteCreation(
          QQuick3DParticleLineParticle.LineParticleUpdateNode,
          lambda: Rituals.callFrom(
              'QtQuick3DParticles',
              'ritual_ZN28QQuick3DParticleLineParticle22LineParticleUpdateN'
              'odeC1EP12QQuick3DNode',
              self._addressOf(parent),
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

    @overload(QSSGRenderGraphObject)
    @overload(NoneType)
    def updateSpatialNode(
        self,
        node: Optional[QSSGRenderGraphObject],
    ) -> Optional[QSSGRenderGraphObject]:
      """
      Calls Qt's 'QSSGRenderGraphObject
      *QQuick3DParticleLineParticle::LineParticleUpdateNode::
      updateSpatialNode(QSSGRenderGraphObject *node)'.

      Qt's own words:
      https://doc.qt.io/qt-6/qquick3dparticlelineparticle-lineparticleupdatenode.html

      Parameters
      ----------

      node : Optional[QSSGRenderGraphObject]
        Passed on as the address of its C++ object. None is passed on as no
        object.

      Returns
      -------

      Optional[QSSGRenderGraphObject]
        The cute object standing for what Qt gave back. None when Qt gave
        back no object.
      """
      #  QSSGRenderGraphObject
      #      *QQuick3DParticleLineParticle::LineParticleUpdateNode::
      #      updateSpatialNode(QSSGRenderGraphObject *node)
      ritual = (
          'ritual_ZN28QQuick3DParticleLineParticle22LineParticleUpdateNode1'
          '7updateSpatialNodeEP21QSSGRenderGraphObject')
      if self.uglySide.isOurs():
        ritual = (
            'ritual_own_ZN28QQuick3DParticleLineParticle22LineParticleUpdat'
            'eNode17updateSpatialNodeEP21QSSGRenderGraphObject')
      address = self.uglySide.call(ritual, self._addressOf(node))
      from ..QtQuick3DRuntimeRender import QSSGRenderGraphObject
      return QSSGRenderGraphObject._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(str)
  @overload(NoneType)
  @overload(str, str)
  @overload(str, NoneType)
  @overload(NoneType, str)
  @overload(NoneType, NoneType)
  @overload(str, str, int)
  @overload(str, NoneType, int)
  @overload(NoneType, str, int)
  @overload(NoneType, NoneType, int)
  def tr(s: Optional[str], c: Optional[str] = None, n: int = -1) -> str:
    """
    Calls Qt's 'QString QQuick3DParticleLineParticle::tr(const char *s, const
    char *c, int n)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dparticlelineparticle.html#tr

    Parameters
    ----------

    s : Optional[str]
      Passed on as the bytes of the text. None is passed on as no text.

    c : Optional[str]
      Passed on as the bytes of the text. None is passed on as no text. May
      be left out, as in Qt: it is then None.

    n : int
      Passed on as it is. May be left out, as in Qt: it is then -1.

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QQuick3DParticleLineParticle::tr(const char *s, const char *c,
    #      int n)
    return Rituals.callFrom(
        'QtQuick3DParticles',
        'ritual_ZN28QQuick3DParticleLineParticle2trEPKcS1_i',
        CuteMixin._bytesOf(s), CuteMixin._bytesOf(c), n,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQuick3DParticleLineParticle'
  #  The signals Qt declares in QQuick3DParticleLineParticle, by name;
  #  'MetaCute' makes each a 'Signal'.
  __qt_signals__ = (
      'segmentCountChanged', 'alphaFadeChanged', 'scaleMultiplierChanged',
      'texcoordMultiplierChanged', 'lengthChanged', 'lengthVariationChanged',
      'lengthDeltaMinChanged', 'eolFadeOutDurationChanged',
      'texcoordModeChanged',
  )

  #  What C++ makes a QQuick3DParticleLineParticle of, unasked, where a
  #  QQuick3DParticleLineParticle is taken: the one argument of each
  #  constructor Qt does not declare 'explicit'. A call given one of these
  #  where a QQuick3DParticleLineParticle is taken makes one of it; see
  #  'CuteSpace'.
  __implicit_from__ = ('QQuick3DNode',)

  #  A C++ QQuick3DParticleLineParticle Python makes is of a Cute++ class, in
  #  which Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QQuick3DParticleLineParticle'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQuick3DParticleLineParticle, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  m_lineHeaderData = Field()
  m_lineData = Field()
  m_fadeOutData = Field()
  m_alphaFade = Field()
  m_scaleMultiplier = Field()
  m_texcoordMultiplier = Field()
  m_lengthDeltaMin = Field()
  m_length = Field()
  m_lengthVariation = Field()
  m_segmentCount = Field()
  m_eolFadeOutDuration = Field()
  m_texcoordMode = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_lineHeaderData.GET
  def _getM_lineHeaderData(self) -> QList[LineDataHeader]:
    """
    Reads Qt's data member
    'QVector<QQuick3DParticleLineParticle::LineDataHeader>
    QQuick3DParticleLineParticle::m_lineHeaderData' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QQuick3DParticleLineParticle. It keeps this object alive while it is
    held.
    """
    #  reads the data member QVector<LineDataHeader>
    #      QQuick3DParticleLineParticle::m_lineHeaderData
    address = self.uglySide.call(
        'ritual_get_28QQuick3DParticleLineParticle16m_lineHeaderData',
    )
    return QList[QQuick3DParticleLineParticle.LineDataHeader]._cuteInside(address, self)

  @m_lineData.GET
  def _getM_lineData(self) -> QList[LineData]:
    """
    Reads Qt's data member 'QVector<QQuick3DParticleLineParticle::LineData>
    QQuick3DParticleLineParticle::m_lineData' in place: what it gives stands
    for the member itself, and a change made through it changes this
    QQuick3DParticleLineParticle. It keeps this object alive while it is
    held.
    """
    #  reads the data member QVector<LineData>
    #      QQuick3DParticleLineParticle::m_lineData
    address = self.uglySide.call(
        'ritual_get_28QQuick3DParticleLineParticle10m_lineData',
    )
    return QList[QQuick3DParticleLineParticle.LineData]._cuteInside(address, self)

  @m_fadeOutData.GET
  def _getM_fadeOutData(self) -> QList[FadeOutLineData]:
    """
    Reads Qt's data member
    'QVector<QQuick3DParticleLineParticle::FadeOutLineData>
    QQuick3DParticleLineParticle::m_fadeOutData' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QQuick3DParticleLineParticle. It keeps this object alive while it is
    held.
    """
    #  reads the data member QVector<FadeOutLineData>
    #      QQuick3DParticleLineParticle::m_fadeOutData
    address = self.uglySide.call(
        'ritual_get_28QQuick3DParticleLineParticle13m_fadeOutData',
    )
    return QList[QQuick3DParticleLineParticle.FadeOutLineData]._cuteInside(address, self)

  @m_alphaFade.GET
  def _getM_alphaFade(self) -> float:
    """
    Reads Qt's data member 'float QQuick3DParticleLineParticle::m_alphaFade'.
    """
    #  reads the data member float QQuick3DParticleLineParticle::m_alphaFade
    return self.uglySide.call(
        'ritual_get_28QQuick3DParticleLineParticle11m_alphaFade',
    )

  @m_scaleMultiplier.GET
  def _getM_scaleMultiplier(self) -> float:
    """
    Reads Qt's data member 'float
    QQuick3DParticleLineParticle::m_scaleMultiplier'.
    """
    #  reads the data member float
    #      QQuick3DParticleLineParticle::m_scaleMultiplier
    return self.uglySide.call(
        'ritual_get_28QQuick3DParticleLineParticle17m_scaleMultiplier',
    )

  @m_texcoordMultiplier.GET
  def _getM_texcoordMultiplier(self) -> float:
    """
    Reads Qt's data member 'float
    QQuick3DParticleLineParticle::m_texcoordMultiplier'.
    """
    #  reads the data member float
    #      QQuick3DParticleLineParticle::m_texcoordMultiplier
    return self.uglySide.call(
        'ritual_get_28QQuick3DParticleLineParticle20m_texcoordMultiplier',
    )

  @m_lengthDeltaMin.GET
  def _getM_lengthDeltaMin(self) -> float:
    """
    Reads Qt's data member 'float
    QQuick3DParticleLineParticle::m_lengthDeltaMin'.
    """
    #  reads the data member float
    #      QQuick3DParticleLineParticle::m_lengthDeltaMin
    return self.uglySide.call(
        'ritual_get_28QQuick3DParticleLineParticle16m_lengthDeltaMin',
    )

  @m_length.GET
  def _getM_length(self) -> float:
    """
    Reads Qt's data member 'float QQuick3DParticleLineParticle::m_length'.
    """
    #  reads the data member float QQuick3DParticleLineParticle::m_length
    return self.uglySide.call(
        'ritual_get_28QQuick3DParticleLineParticle8m_length',
    )

  @m_lengthVariation.GET
  def _getM_lengthVariation(self) -> float:
    """
    Reads Qt's data member 'float
    QQuick3DParticleLineParticle::m_lengthVariation'.
    """
    #  reads the data member float
    #      QQuick3DParticleLineParticle::m_lengthVariation
    return self.uglySide.call(
        'ritual_get_28QQuick3DParticleLineParticle17m_lengthVariation',
    )

  @m_segmentCount.GET
  def _getM_segmentCount(self) -> int:
    """
    Reads Qt's data member 'int
    QQuick3DParticleLineParticle::m_segmentCount'.
    """
    #  reads the data member int QQuick3DParticleLineParticle::m_segmentCount
    return self.uglySide.call(
        'ritual_get_28QQuick3DParticleLineParticle14m_segmentCount',
    )

  @m_eolFadeOutDuration.GET
  def _getM_eolFadeOutDuration(self) -> int:
    """
    Reads Qt's data member 'int
    QQuick3DParticleLineParticle::m_eolFadeOutDuration'.
    """
    #  reads the data member int
    #      QQuick3DParticleLineParticle::m_eolFadeOutDuration
    return self.uglySide.call(
        'ritual_get_28QQuick3DParticleLineParticle20m_eolFadeOutDuration',
    )

  @m_texcoordMode.GET
  def _getM_texcoordMode(self) -> TexcoordMode:
    """
    Reads Qt's data member 'QQuick3DParticleLineParticle::TexcoordMode
    QQuick3DParticleLineParticle::m_texcoordMode'.
    """
    #  reads the data member TexcoordMode
    #      QQuick3DParticleLineParticle::m_texcoordMode
    return QQuick3DParticleLineParticle.TexcoordMode(self.uglySide.call(
        'ritual_get_28QQuick3DParticleLineParticle14m_texcoordMode',
    ))

  def metaObject(self) -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject *QQuick3DParticleLineParticle::metaObject()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dparticlelineparticle.html#metaObject

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *QQuick3DParticleLineParticle::metaObject() const
    address = self.uglySide.call(
        'ritual_ZNK28QQuick3DParticleLineParticle10metaObjectEv',
    )
    from ..QtCore import QMetaObject
    return QMetaObject._cuteAt(address)

  def segmentCount(self) -> int:
    """
    Calls Qt's 'int QQuick3DParticleLineParticle::segmentCount() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dparticlelineparticle.html#segmentCount
    """
    #  int QQuick3DParticleLineParticle::segmentCount() const
    return self.uglySide.call(
        'ritual_ZNK28QQuick3DParticleLineParticle12segmentCountEv',
    )

  def alphaFade(self) -> float:
    """
    Calls Qt's 'float QQuick3DParticleLineParticle::alphaFade() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dparticlelineparticle.html#alphaFade
    """
    #  float QQuick3DParticleLineParticle::alphaFade() const
    return self.uglySide.call(
        'ritual_ZNK28QQuick3DParticleLineParticle9alphaFadeEv',
    )

  def scaleMultiplier(self) -> float:
    """
    Calls Qt's 'float QQuick3DParticleLineParticle::scaleMultiplier() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dparticlelineparticle.html#scaleMultiplier
    """
    #  float QQuick3DParticleLineParticle::scaleMultiplier() const
    return self.uglySide.call(
        'ritual_ZNK28QQuick3DParticleLineParticle15scaleMultiplierEv',
    )

  def texcoordMultiplier(self) -> float:
    """
    Calls Qt's 'float QQuick3DParticleLineParticle::texcoordMultiplier()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dparticlelineparticle.html
    """
    #  float QQuick3DParticleLineParticle::texcoordMultiplier() const
    return self.uglySide.call(
        'ritual_ZNK28QQuick3DParticleLineParticle18texcoordMultiplierEv',
    )

  def length(self) -> float:
    """
    Calls Qt's 'float QQuick3DParticleLineParticle::length() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dparticlelineparticle.html#length
    """
    #  float QQuick3DParticleLineParticle::length() const
    return self.uglySide.call(
        'ritual_ZNK28QQuick3DParticleLineParticle6lengthEv',
    )

  def lengthVariation(self) -> float:
    """
    Calls Qt's 'float QQuick3DParticleLineParticle::lengthVariation() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dparticlelineparticle.html#lengthVariation
    """
    #  float QQuick3DParticleLineParticle::lengthVariation() const
    return self.uglySide.call(
        'ritual_ZNK28QQuick3DParticleLineParticle15lengthVariationEv',
    )

  def lengthDeltaMin(self) -> float:
    """
    Calls Qt's 'float QQuick3DParticleLineParticle::lengthDeltaMin() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dparticlelineparticle.html#lengthDeltaMin
    """
    #  float QQuick3DParticleLineParticle::lengthDeltaMin() const
    return self.uglySide.call(
        'ritual_ZNK28QQuick3DParticleLineParticle14lengthDeltaMinEv',
    )

  def eolFadeOutDuration(self) -> int:
    """
    Calls Qt's 'int QQuick3DParticleLineParticle::eolFadeOutDuration()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dparticlelineparticle.html
    """
    #  int QQuick3DParticleLineParticle::eolFadeOutDuration() const
    return self.uglySide.call(
        'ritual_ZNK28QQuick3DParticleLineParticle18eolFadeOutDurationEv',
    )

  def texcoordMode(self) -> TexcoordMode:
    """
    Calls Qt's 'TexcoordMode QQuick3DParticleLineParticle::texcoordMode()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dparticlelineparticle.html#texcoordMode

    Returns
    -------

    TexcoordMode
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that 'TexcoordMode(number)'
      gives.
    """
    #  TexcoordMode QQuick3DParticleLineParticle::texcoordMode() const
    return QQuick3DParticleLineParticle.TexcoordMode(self.uglySide.call(
        'ritual_ZNK28QQuick3DParticleLineParticle12texcoordModeEv',
    ))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_lineHeaderData.SET
  def _setM_lineHeaderData(self, value: QList[LineDataHeader]) -> None:
    """
    Writes Qt's data member
    'QVector<QQuick3DParticleLineParticle::LineDataHeader>
    QQuick3DParticleLineParticle::m_lineHeaderData'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList[QQuick3DParticleLineParticle.LineDataHeader](value)
    if not isinstance(value, QList[QQuick3DParticleLineParticle.LineDataHeader]):
      raise TypeException(
          'm_lineHeaderData', value, QList[QQuick3DParticleLineParticle.LineDataHeader])
    #  writes the data member QVector<LineDataHeader>
    #      QQuick3DParticleLineParticle::m_lineHeaderData
    self.uglySide.call(
        'ritual_set_28QQuick3DParticleLineParticle16m_lineHeaderData',
        self._valueOf(value),
    )

  @m_lineData.SET
  def _setM_lineData(self, value: QList[LineData]) -> None:
    """
    Writes Qt's data member 'QVector<QQuick3DParticleLineParticle::LineData>
    QQuick3DParticleLineParticle::m_lineData'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList[QQuick3DParticleLineParticle.LineData](value)
    if not isinstance(value, QList[QQuick3DParticleLineParticle.LineData]):
      raise TypeException(
          'm_lineData', value, QList[QQuick3DParticleLineParticle.LineData])
    #  writes the data member QVector<LineData>
    #      QQuick3DParticleLineParticle::m_lineData
    self.uglySide.call(
        'ritual_set_28QQuick3DParticleLineParticle10m_lineData',
        self._valueOf(value),
    )

  @m_fadeOutData.SET
  def _setM_fadeOutData(self, value: QList[FadeOutLineData]) -> None:
    """
    Writes Qt's data member
    'QVector<QQuick3DParticleLineParticle::FadeOutLineData>
    QQuick3DParticleLineParticle::m_fadeOutData'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList[QQuick3DParticleLineParticle.FadeOutLineData](value)
    if not isinstance(value, QList[QQuick3DParticleLineParticle.FadeOutLineData]):
      raise TypeException(
          'm_fadeOutData', value, QList[QQuick3DParticleLineParticle.FadeOutLineData])
    #  writes the data member QVector<FadeOutLineData>
    #      QQuick3DParticleLineParticle::m_fadeOutData
    self.uglySide.call(
        'ritual_set_28QQuick3DParticleLineParticle13m_fadeOutData',
        self._valueOf(value),
    )

  @m_alphaFade.SET
  def _setM_alphaFade(self, value: float) -> None:
    """
    Writes Qt's data member 'float
    QQuick3DParticleLineParticle::m_alphaFade'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_alphaFade', value, int, float)
    #  writes the data member float QQuick3DParticleLineParticle::m_alphaFade
    self.uglySide.call(
        'ritual_set_28QQuick3DParticleLineParticle11m_alphaFade', value,
    )

  @m_scaleMultiplier.SET
  def _setM_scaleMultiplier(self, value: float) -> None:
    """
    Writes Qt's data member 'float
    QQuick3DParticleLineParticle::m_scaleMultiplier'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_scaleMultiplier', value, int, float)
    #  writes the data member float
    #      QQuick3DParticleLineParticle::m_scaleMultiplier
    self.uglySide.call(
        'ritual_set_28QQuick3DParticleLineParticle17m_scaleMultiplier',
        value,
    )

  @m_texcoordMultiplier.SET
  def _setM_texcoordMultiplier(self, value: float) -> None:
    """
    Writes Qt's data member 'float
    QQuick3DParticleLineParticle::m_texcoordMultiplier'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_texcoordMultiplier', value, int, float)
    #  writes the data member float
    #      QQuick3DParticleLineParticle::m_texcoordMultiplier
    self.uglySide.call(
        'ritual_set_28QQuick3DParticleLineParticle20m_texcoordMultiplier',
        value,
    )

  @m_lengthDeltaMin.SET
  def _setM_lengthDeltaMin(self, value: float) -> None:
    """
    Writes Qt's data member 'float
    QQuick3DParticleLineParticle::m_lengthDeltaMin'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_lengthDeltaMin', value, int, float)
    #  writes the data member float
    #      QQuick3DParticleLineParticle::m_lengthDeltaMin
    self.uglySide.call(
        'ritual_set_28QQuick3DParticleLineParticle16m_lengthDeltaMin', value,
    )

  @m_length.SET
  def _setM_length(self, value: float) -> None:
    """
    Writes Qt's data member 'float QQuick3DParticleLineParticle::m_length'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_length', value, int, float)
    #  writes the data member float QQuick3DParticleLineParticle::m_length
    self.uglySide.call(
        'ritual_set_28QQuick3DParticleLineParticle8m_length', value,
    )

  @m_lengthVariation.SET
  def _setM_lengthVariation(self, value: float) -> None:
    """
    Writes Qt's data member 'float
    QQuick3DParticleLineParticle::m_lengthVariation'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_lengthVariation', value, int, float)
    #  writes the data member float
    #      QQuick3DParticleLineParticle::m_lengthVariation
    self.uglySide.call(
        'ritual_set_28QQuick3DParticleLineParticle17m_lengthVariation',
        value,
    )

  @m_segmentCount.SET
  def _setM_segmentCount(self, value: int) -> None:
    """
    Writes Qt's data member 'int
    QQuick3DParticleLineParticle::m_segmentCount'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_segmentCount', value, int)
    #  writes the data member int
    #      QQuick3DParticleLineParticle::m_segmentCount
    self.uglySide.call(
        'ritual_set_28QQuick3DParticleLineParticle14m_segmentCount', value,
    )

  @m_eolFadeOutDuration.SET
  def _setM_eolFadeOutDuration(self, value: int) -> None:
    """
    Writes Qt's data member 'int
    QQuick3DParticleLineParticle::m_eolFadeOutDuration'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_eolFadeOutDuration', value, int)
    #  writes the data member int
    #      QQuick3DParticleLineParticle::m_eolFadeOutDuration
    self.uglySide.call(
        'ritual_set_28QQuick3DParticleLineParticle20m_eolFadeOutDuration',
        value,
    )

  @m_texcoordMode.SET
  def _setM_texcoordMode(self, value: TexcoordMode) -> None:
    """
    Writes Qt's data member 'QQuick3DParticleLineParticle::TexcoordMode
    QQuick3DParticleLineParticle::m_texcoordMode'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, QQuick3DParticleLineParticle.TexcoordMode):
      raise TypeException(
          'm_texcoordMode', value, QQuick3DParticleLineParticle.TexcoordMode)
    #  writes the data member TexcoordMode
    #      QQuick3DParticleLineParticle::m_texcoordMode
    self.uglySide.call(
        'ritual_set_28QQuick3DParticleLineParticle14m_texcoordMode',
        value.value,
    )

  @overload(int)
  def setSegmentCount(self, count: int) -> None:
    """
    Calls Qt's 'void QQuick3DParticleLineParticle::setSegmentCount(int
    count)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dparticlelineparticle.html#setSegmentCount

    Parameters
    ----------

    count : int
      Passed on as it is.
    """
    #  void QQuick3DParticleLineParticle::setSegmentCount(int count)
    self.uglySide.call(
        'ritual_ZN28QQuick3DParticleLineParticle15setSegmentCountEi', count,
    )

  @overload(float)
  def setAlphaFade(self, fade: float) -> None:
    """
    Calls Qt's 'void QQuick3DParticleLineParticle::setAlphaFade(float fade)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dparticlelineparticle.html#setAlphaFade

    Parameters
    ----------

    fade : float
      Passed on as it is.
    """
    #  void QQuick3DParticleLineParticle::setAlphaFade(float fade)
    self.uglySide.call(
        'ritual_ZN28QQuick3DParticleLineParticle12setAlphaFadeEf', fade,
    )

  @overload(float)
  def setScaleMultiplier(self, multiplier: float) -> None:
    """
    Calls Qt's 'void QQuick3DParticleLineParticle::setScaleMultiplier(float
    multiplier)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dparticlelineparticle.html

    Parameters
    ----------

    multiplier : float
      Passed on as it is.
    """
    #  void QQuick3DParticleLineParticle::setScaleMultiplier(float
    #      multiplier)
    self.uglySide.call(
        'ritual_ZN28QQuick3DParticleLineParticle18setScaleMultiplierEf',
        multiplier,
    )

  @overload(float)
  def setTexcoordMultiplier(self, multiplier: float) -> None:
    """
    Calls Qt's 'void
    QQuick3DParticleLineParticle::setTexcoordMultiplier(float multiplier)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dparticlelineparticle.html

    Parameters
    ----------

    multiplier : float
      Passed on as it is.
    """
    #  void QQuick3DParticleLineParticle::setTexcoordMultiplier(float
    #      multiplier)
    self.uglySide.call(
        'ritual_ZN28QQuick3DParticleLineParticle21setTexcoordMultiplierEf',
        multiplier,
    )

  @overload(float)
  def setLength(self, length: float) -> None:
    """
    Calls Qt's 'void QQuick3DParticleLineParticle::setLength(float length)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dparticlelineparticle.html#setLength

    Parameters
    ----------

    length : float
      Passed on as it is.
    """
    #  void QQuick3DParticleLineParticle::setLength(float length)
    self.uglySide.call(
        'ritual_ZN28QQuick3DParticleLineParticle9setLengthEf', length,
    )

  @overload(float)
  def setLengthVariation(self, length: float) -> None:
    """
    Calls Qt's 'void QQuick3DParticleLineParticle::setLengthVariation(float
    length)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dparticlelineparticle.html

    Parameters
    ----------

    length : float
      Passed on as it is.
    """
    #  void QQuick3DParticleLineParticle::setLengthVariation(float length)
    self.uglySide.call(
        'ritual_ZN28QQuick3DParticleLineParticle18setLengthVariationEf',
        length,
    )

  @overload(float)
  def setLengthDeltaMin(self, min: float) -> None:
    """
    Calls Qt's 'void QQuick3DParticleLineParticle::setLengthDeltaMin(float
    min)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dparticlelineparticle.html

    Parameters
    ----------

    min : float
      Passed on as it is.
    """
    #  void QQuick3DParticleLineParticle::setLengthDeltaMin(float min)
    self.uglySide.call(
        'ritual_ZN28QQuick3DParticleLineParticle17setLengthDeltaMinEf', min,
    )

  @overload(int)
  def setEolFadeOutDuration(self, duration: int) -> None:
    """
    Calls Qt's 'void QQuick3DParticleLineParticle::setEolFadeOutDuration(int
    duration)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dparticlelineparticle.html

    Parameters
    ----------

    duration : int
      Passed on as it is.
    """
    #  void QQuick3DParticleLineParticle::setEolFadeOutDuration(int duration)
    self.uglySide.call(
        'ritual_ZN28QQuick3DParticleLineParticle21setEolFadeOutDurationEi',
        duration,
    )

  @overload(TexcoordMode)
  def setTexcoordMode(self, mode: TexcoordMode) -> None:
    """
    Calls Qt's 'void QQuick3DParticleLineParticle::setTexcoordMode(
    QQuick3DParticleLineParticle::TexcoordMode mode)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dparticlelineparticle.html#setTexcoordMode

    Parameters
    ----------

    mode : TexcoordMode
      Passed on as its number.
    """
    #  void QQuick3DParticleLineParticle::setTexcoordMode(
    #      QQuick3DParticleLineParticle::TexcoordMode mode)
    self.uglySide.call(
        'ritual_ZN28QQuick3DParticleLineParticle15setTexcoordModeENS_12Texc'
        'oordModeE',
        mode.value,
    )

  @overload(int, QVector3D, QVector3D, QVector4D, float, float, float)
  def setParticleData(
      self,
      particleIndex: int,
      position: QVector3D,
      rotation: QVector3D,
      color: QVector4D,
      size: float,
      age: float,
      animationFrame: float,
  ) -> None:
    """
    Calls Qt's 'void QQuick3DParticleLineParticle::setParticleData(int
    particleIndex, const QVector3D &position, const QVector3D &rotation,
    const QVector4D &color, float size, float age, float animationFrame)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dparticlelineparticle.html#setParticleData

    Parameters
    ----------

    particleIndex : int
      Passed on as it is.

    position : QVector3D
      Passed on as a value: Qt reads the C++ QVector3D, which stays Python's
      own.

    rotation : QVector3D
      Passed on as a value: Qt reads the C++ QVector3D, which stays Python's
      own.

    color : QVector4D
      Passed on as a value: Qt reads the C++ QVector4D, which stays Python's
      own.

    size : float
      Passed on as it is.

    age : float
      Passed on as it is.

    animationFrame : float
      Passed on as it is.
    """
    #  void QQuick3DParticleLineParticle::setParticleData(int particleIndex,
    #      const QVector3D &position, const QVector3D &rotation, const
    #      QVector4D &color, float size, float age, float animationFrame)
    ritual = (
        'ritual_ZN28QQuick3DParticleLineParticle15setParticleDataEiRK9QVect'
        'or3DS2_RK9QVector4Dfff')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN28QQuick3DParticleLineParticle15setParticleDataEiRK'
          '9QVector3DS2_RK9QVector4Dfff')
    self.uglySide.call(
        ritual,
        particleIndex, self._valueOf(position), self._valueOf(rotation),
        self._valueOf(color), size, age, animationFrame,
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
  @overload(QQuick3DNode)
  @overload(NoneType)
  def __init__(self, parent: Optional[QQuick3DNode] = None) -> None:
    """
    Notes what was given, for Qt's
    'QQuick3DParticleLineParticle::QQuick3DParticleLineParticle(QQuick3DNode
    *parent)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dparticlelineparticle.html

    Parameters
    ----------

    parent : Optional[QQuick3DNode]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.
    """
    #  QQuick3DParticleLineParticle::QQuick3DParticleLineParticle(
    #      QQuick3DNode *parent)
    self._noteCreation(
        QQuick3DParticleLineParticle, lambda: Rituals.callFrom(
            'QtQuick3DParticles',
            'ritual_ZN28QQuick3DParticleLineParticleC1EP12QQuick3DNode',
            self._addressOf(parent),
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

  def segmentCountChanged(self) -> None:
    """
    Calls Qt's 'void QQuick3DParticleLineParticle::segmentCountChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dparticlelineparticle.html
    """
    #  void QQuick3DParticleLineParticle::segmentCountChanged()
    self.uglySide.call(
        'ritual_ZN28QQuick3DParticleLineParticle19segmentCountChangedEv',
    )

  def alphaFadeChanged(self) -> None:
    """
    Calls Qt's 'void QQuick3DParticleLineParticle::alphaFadeChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dparticlelineparticle.html#alphaFadeChanged
    """
    #  void QQuick3DParticleLineParticle::alphaFadeChanged()
    self.uglySide.call(
        'ritual_ZN28QQuick3DParticleLineParticle16alphaFadeChangedEv',
    )

  def scaleMultiplierChanged(self) -> None:
    """
    Calls Qt's 'void QQuick3DParticleLineParticle::scaleMultiplierChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dparticlelineparticle.html
    """
    #  void QQuick3DParticleLineParticle::scaleMultiplierChanged()
    self.uglySide.call(
        'ritual_ZN28QQuick3DParticleLineParticle22scaleMultiplierChangedEv',
    )

  def texcoordMultiplierChanged(self) -> None:
    """
    Calls Qt's 'void
    QQuick3DParticleLineParticle::texcoordMultiplierChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dparticlelineparticle.html
    """
    #  void QQuick3DParticleLineParticle::texcoordMultiplierChanged()
    self.uglySide.call(
        'ritual_ZN28QQuick3DParticleLineParticle25texcoordMultiplierChanged'
        'Ev',
    )

  def lengthChanged(self) -> None:
    """
    Calls Qt's 'void QQuick3DParticleLineParticle::lengthChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dparticlelineparticle.html#lengthChanged
    """
    #  void QQuick3DParticleLineParticle::lengthChanged()
    self.uglySide.call(
        'ritual_ZN28QQuick3DParticleLineParticle13lengthChangedEv',
    )

  def lengthVariationChanged(self) -> None:
    """
    Calls Qt's 'void QQuick3DParticleLineParticle::lengthVariationChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dparticlelineparticle.html
    """
    #  void QQuick3DParticleLineParticle::lengthVariationChanged()
    self.uglySide.call(
        'ritual_ZN28QQuick3DParticleLineParticle22lengthVariationChangedEv',
    )

  def lengthDeltaMinChanged(self) -> None:
    """
    Calls Qt's 'void QQuick3DParticleLineParticle::lengthDeltaMinChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dparticlelineparticle.html
    """
    #  void QQuick3DParticleLineParticle::lengthDeltaMinChanged()
    self.uglySide.call(
        'ritual_ZN28QQuick3DParticleLineParticle21lengthDeltaMinChangedEv',
    )

  def eolFadeOutDurationChanged(self) -> None:
    """
    Calls Qt's 'void
    QQuick3DParticleLineParticle::eolFadeOutDurationChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dparticlelineparticle.html
    """
    #  void QQuick3DParticleLineParticle::eolFadeOutDurationChanged()
    self.uglySide.call(
        'ritual_ZN28QQuick3DParticleLineParticle25eolFadeOutDurationChanged'
        'Ev',
    )

  def texcoordModeChanged(self) -> None:
    """
    Calls Qt's 'void QQuick3DParticleLineParticle::texcoordModeChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dparticlelineparticle.html
    """
    #  void QQuick3DParticleLineParticle::texcoordModeChanged()
    self.uglySide.call(
        'ritual_ZN28QQuick3DParticleLineParticle19texcoordModeChangedEv',
    )

  @overload(LineParticleUpdateNode, QSSGRenderGraphObject)
  @overload(LineParticleUpdateNode, NoneType)
  @overload(NoneType, QSSGRenderGraphObject)
  @overload(NoneType, NoneType)
  def updateLineBuffer(
      self,
      updateNode: Optional[LineParticleUpdateNode],
      node: Optional[QSSGRenderGraphObject],
  ) -> None:
    """
    Calls Qt's 'void
    QQuick3DParticleLineParticle::updateLineBuffer(LineParticleUpdateNode
    *updateNode, QSSGRenderGraphObject *node)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dparticlelineparticle.html#updateLineBuffer

    Parameters
    ----------

    updateNode : Optional[LineParticleUpdateNode]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    node : Optional[QSSGRenderGraphObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuick3DParticleLineParticle::updateLineBuffer(
    #      LineParticleUpdateNode *updateNode, QSSGRenderGraphObject *node)
    self.uglySide.call(
        'ritual_ZN28QQuick3DParticleLineParticle16updateLineBufferEPNS_22Li'
        'neParticleUpdateNodeEP21QSSGRenderGraphObject',
        self._addressOf(updateNode), self._addressOf(node),
    )

  @overload(QSSGRenderGraphObject)
  @overload(NoneType)
  def updateLineNode(
      self,
      node: Optional[QSSGRenderGraphObject],
  ) -> Optional[QSSGRenderGraphObject]:
    """
    Calls Qt's 'QSSGRenderGraphObject
    *QQuick3DParticleLineParticle::updateLineNode(QSSGRenderGraphObject
    *node)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dparticlelineparticle.html#updateLineNode

    Parameters
    ----------

    node : Optional[QSSGRenderGraphObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    Optional[QSSGRenderGraphObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QSSGRenderGraphObject *QQuick3DParticleLineParticle::updateLineNode(
    #      QSSGRenderGraphObject *node)
    address = self.uglySide.call(
        'ritual_ZN28QQuick3DParticleLineParticle14updateLineNodeEP21QSSGRen'
        'derGraphObject',
        self._addressOf(node),
    )
    from ..QtQuick3DRuntimeRender import QSSGRenderGraphObject
    return QSSGRenderGraphObject._cuteAt(address)

  def handleSegmentCountChanged(self) -> None:
    """
    Calls Qt's 'void
    QQuick3DParticleLineParticle::handleSegmentCountChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dparticlelineparticle.html
    """
    #  void QQuick3DParticleLineParticle::handleSegmentCountChanged()
    self.uglySide.call(
        'ritual_ZN28QQuick3DParticleLineParticle25handleSegmentCountChanged'
        'Ev',
    )

  @overload(int)
  def updateLineSegment(self, particleIndex: int) -> None:
    """
    Calls Qt's 'void QQuick3DParticleLineParticle::updateLineSegment(int
    particleIndex)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dparticlelineparticle.html

    Parameters
    ----------

    particleIndex : int
      Passed on as it is.
    """
    #  void QQuick3DParticleLineParticle::updateLineSegment(int
    #      particleIndex)
    self.uglySide.call(
        'ritual_ZN28QQuick3DParticleLineParticle17updateLineSegmentEi',
        particleIndex,
    )

  @overload(int)
  def clearSegment(self, particleIndex: int) -> None:
    """
    Calls Qt's 'void QQuick3DParticleLineParticle::clearSegment(int
    particleIndex)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dparticlelineparticle.html#clearSegment

    Parameters
    ----------

    particleIndex : int
      Passed on as it is.
    """
    #  void QQuick3DParticleLineParticle::clearSegment(int particleIndex)
    self.uglySide.call(
        'ritual_ZN28QQuick3DParticleLineParticle12clearSegmentEi',
        particleIndex,
    )

  @overload(int)
  def handleMaxAmountChanged(self, amount: int) -> None:
    """
    Calls Qt's 'void QQuick3DParticleLineParticle::handleMaxAmountChanged(int
    amount)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dparticlelineparticle.html

    Parameters
    ----------

    amount : int
      Passed on as it is.
    """
    #  void QQuick3DParticleLineParticle::handleMaxAmountChanged(int amount)
    ritual = (
        'ritual_ZN28QQuick3DParticleLineParticle22handleMaxAmountChangedEi')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN28QQuick3DParticleLineParticle22handleMaxAmountChan'
          'gedEi')
    self.uglySide.call(ritual, amount)

  @overload(QQuick3DParticleSystem)
  @overload(NoneType)
  def handleSystemChanged(
      self,
      system: Optional[QQuick3DParticleSystem],
  ) -> None:
    """
    Calls Qt's 'void
    QQuick3DParticleLineParticle::handleSystemChanged(QQuick3DParticleSystem
    *system)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dparticlelineparticle.html

    Parameters
    ----------

    system : Optional[QQuick3DParticleSystem]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuick3DParticleLineParticle::handleSystemChanged(
    #      QQuick3DParticleSystem *system)
    ritual = (
        'ritual_ZN28QQuick3DParticleLineParticle19handleSystemChangedEP22QQ'
        'uick3DParticleSystem')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN28QQuick3DParticleLineParticle19handleSystemChanged'
          'EP22QQuick3DParticleSystem')
    self.uglySide.call(ritual, self._addressOf(system))

  def reset(self) -> None:
    """
    Calls Qt's 'void QQuick3DParticleLineParticle::reset()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dparticlelineparticle.html#reset
    """
    #  void QQuick3DParticleLineParticle::reset()
    ritual = 'ritual_ZN28QQuick3DParticleLineParticle5resetEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN28QQuick3DParticleLineParticle5resetEv'
    self.uglySide.call(ritual)

  @overload(float)
  def commitParticles(self, time: float) -> None:
    """
    Calls Qt's 'void QQuick3DParticleLineParticle::commitParticles(float
    time)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dparticlelineparticle.html#commitParticles

    Parameters
    ----------

    time : float
      Passed on as it is.
    """
    #  void QQuick3DParticleLineParticle::commitParticles(float time)
    ritual = 'ritual_ZN28QQuick3DParticleLineParticle15commitParticlesEf'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN28QQuick3DParticleLineParticle15commitParticlesEf')
    self.uglySide.call(ritual, time)

  @overload(QQuick3DParticleEmitter)
  @overload(NoneType)
  def nextCurrentIndex(
      self,
      emitter: Optional[QQuick3DParticleEmitter],
  ) -> int:
    """
    Calls Qt's 'int QQuick3DParticleLineParticle::nextCurrentIndex(const
    QQuick3DParticleEmitter *emitter)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dparticlelineparticle.html#nextCurrentIndex

    Parameters
    ----------

    emitter : Optional[QQuick3DParticleEmitter]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  int QQuick3DParticleLineParticle::nextCurrentIndex(const
    #      QQuick3DParticleEmitter *emitter)
    ritual = (
        'ritual_ZN28QQuick3DParticleLineParticle16nextCurrentIndexEPK23QQui'
        'ck3DParticleEmitter')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN28QQuick3DParticleLineParticle16nextCurrentIndexEPK'
          '23QQuick3DParticleEmitter')
    return self.uglySide.call(ritual, self._addressOf(emitter))

  @overload(int, float)
  def saveLineSegment(self, particleIndex: int, time: float) -> None:
    """
    Calls Qt's 'void QQuick3DParticleLineParticle::saveLineSegment(int
    particleIndex, float time)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dparticlelineparticle.html#saveLineSegment

    Parameters
    ----------

    particleIndex : int
      Passed on as it is.

    time : float
      Passed on as it is.
    """
    #  void QQuick3DParticleLineParticle::saveLineSegment(int particleIndex,
    #      float time)
    self.uglySide.call(
        'ritual_ZN28QQuick3DParticleLineParticle15saveLineSegmentEif',
        particleIndex, time,
    )

  @overload(int)
  def resetParticleData(self, particleIndex: int) -> None:
    """
    Calls Qt's 'void QQuick3DParticleLineParticle::resetParticleData(int
    particleIndex)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dparticlelineparticle.html

    Parameters
    ----------

    particleIndex : int
      Passed on as it is.
    """
    #  void QQuick3DParticleLineParticle::resetParticleData(int
    #      particleIndex)
    ritual = 'ritual_ZN28QQuick3DParticleLineParticle17resetParticleDataEi'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN28QQuick3DParticleLineParticle17resetParticleDataEi')
    self.uglySide.call(ritual, particleIndex)
