"""
QSSGRenderMotionVectorMap binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick3DRuntimeRender/6.12.0/QtQuick3DRuntimeRender/private/qssgrendermotionvectormap_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means QSSGRenderMotionVectorMap to be private: it declares the class in
#  a header it calls private. cutienator does not care. Qt hands objects of
#  the class out all the same, and a class we are handed is a class we have.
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

  from ..QtCore import QSize
  from ..QtGui import QMatrix4x4
  from . import QSSGRenderContextInterface, QSSGRenderImageTexture
  from . import QSSGRenderInstanceTable, QSSGRenderTextureData
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QMatrix4x4 = WAIT['QMatrix4x4']
  QSSGRenderContextInterface = WAIT['QSSGRenderContextInterface']
  QSSGRenderInstanceTable = WAIT['QSSGRenderInstanceTable']
  QSSGRenderTextureData = WAIT['QSSGRenderTextureData']
  QSize = WAIT['QSize']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QSSGRenderMotionVectorMap(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QSSGRenderMotionVectorMap: a plain Python object
  standing in front of one C++ QSSGRenderMotionVectorMap.

  What exists
  -----------

  Every function of Qt's QSSGRenderMotionVectorMap that has a ritual and that
  Python can call so far, 6 names in all: 'endFrame', 'trackMotionData',
  'releaseCachedResources', 'cleanupStaleEntries', 'releaseEntryResources',
  'loadAndReleaseIfNeeded'. It can be made from Python, in 1 way; see
  '__init__'. The data members of Qt's QSSGRenderMotionVectorMap that Python
  can read are attributes, 1 in all: 'm_context'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QSSGRenderMotionVectorMap::~QSSGRenderMotionVectorMap()': the
    destructor: Python never removes a C++ QSSGRenderMotionVectorMap.

  What has no ritual
  ------------------

  2 of the 10 functions Qt declares: 2 forbidden.

  What to expect
  --------------

  - The C++ QSSGRenderMotionVectorMap is created at the first use, not by
    'QSSGRenderMotionVectorMap(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QSSGRenderMotionVectorMap.
  """

  #  The classes Qt writes inside QSSGRenderMotionVectorMap, each a class in
  #  here as in C++.

  class MotionResultData(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QSSGRenderMotionVectorMap::MotionResultData: a
    plain Python object standing in front of one C++
    QSSGRenderMotionVectorMap::MotionResultData.

    C++ hands a QSSGRenderMotionVectorMap::MotionResultData around as a copy,
    so every C++ QSSGRenderMotionVectorMap::MotionResultData behind a cute
    one is Python's own: it is removed, by the ritual named in
    '__delete_ritual__', when the cute object goes.

    What exists
    -----------

    No function of Qt's QSSGRenderMotionVectorMap::MotionResultData yet. It
    can be made from Python, in 2 ways; see '__init__'. The data members of
    Qt's QSSGRenderMotionVectorMap::MotionResultData that Python can read are
    attributes, 7 in all: 'prevModelViewProjection', 'prevInstanceLocal',
    'prevInstanceGlobal', 'prevBoneTexture', 'prevInstanceTexture',
    'currentMorphWeightTexture', 'prevMorphWeightTexture'; see the section
    'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's
      'QSSGRenderMotionVectorMap::MotionResultData::~MotionResultData()': the
      destructor: Python removes its C++
      QSSGRenderMotionVectorMap::MotionResultData by it, and has no other use
      for it.

    What to expect
    --------------

    - The C++ QSSGRenderMotionVectorMap::MotionResultData is created at the
      first use, not by 'QSSGRenderMotionVectorMap::MotionResultData(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QSSGRenderMotionVectorMap::MotionResultData back
      gives a copy the ritual made for Python, in a new cute
      QSSGRenderMotionVectorMap::MotionResultData.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QSSGRenderMotionVectorMap::MotionResultData'

    #  Qt's '~QSSGRenderMotionVectorMap::MotionResultData()'. Naming it makes
    #  this a value class: Python owns every C++
    #  QSSGRenderMotionVectorMap::MotionResultData behind a cute one, and
    #  removes it by this ritual.
    __delete_ritual__ = (
        'ritual_ZN25QSSGRenderMotionVectorMap16MotionResultDataD1Ev')

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QSSGRenderMotionVectorMap::MotionResultData,
    #  each read and written by rituals of its own. A member that is a value
    #  of a class is read in place: what reading it gives stands for the
    #  member itself, so a change made through it changes this object, as in
    #  C++. One that cannot be changed has no function writing it, and
    #  writing it is refused.
    prevModelViewProjection = Field()
    prevInstanceLocal = Field()
    prevInstanceGlobal = Field()
    prevBoneTexture = Field()
    prevInstanceTexture = Field()
    currentMorphWeightTexture = Field()
    prevMorphWeightTexture = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @prevModelViewProjection.GET
    def _getPrevModelViewProjection(self) -> QMatrix4x4:
      """
      Reads Qt's data member 'QMatrix4x4
      QSSGRenderMotionVectorMap::MotionResultData::prevModelViewProjection'
      in place: what it gives stands for the member itself, and a change made
      through it changes this QSSGRenderMotionVectorMap::MotionResultData. It
      keeps this object alive while it is held.
      """
      #  reads the data member QMatrix4x4
      #      QSSGRenderMotionVectorMap::MotionResultData::
      #      prevModelViewProjection
      address = self.uglySide.call(
          'ritual_get_25QSSGRenderMotionVectorMap16MotionResultData23prevMo'
          'delViewProjection',
      )
      from ..QtGui import QMatrix4x4
      return QMatrix4x4._cuteInside(address, self)

    @prevInstanceLocal.GET
    def _getPrevInstanceLocal(self) -> QMatrix4x4:
      """
      Reads Qt's data member 'QMatrix4x4
      QSSGRenderMotionVectorMap::MotionResultData::prevInstanceLocal' in
      place: what it gives stands for the member itself, and a change made
      through it changes this QSSGRenderMotionVectorMap::MotionResultData. It
      keeps this object alive while it is held.
      """
      #  reads the data member QMatrix4x4
      #      QSSGRenderMotionVectorMap::MotionResultData::prevInstanceLocal
      address = self.uglySide.call(
          'ritual_get_25QSSGRenderMotionVectorMap16MotionResultData17prevIn'
          'stanceLocal',
      )
      from ..QtGui import QMatrix4x4
      return QMatrix4x4._cuteInside(address, self)

    @prevInstanceGlobal.GET
    def _getPrevInstanceGlobal(self) -> QMatrix4x4:
      """
      Reads Qt's data member 'QMatrix4x4
      QSSGRenderMotionVectorMap::MotionResultData::prevInstanceGlobal' in
      place: what it gives stands for the member itself, and a change made
      through it changes this QSSGRenderMotionVectorMap::MotionResultData. It
      keeps this object alive while it is held.
      """
      #  reads the data member QMatrix4x4
      #      QSSGRenderMotionVectorMap::MotionResultData::prevInstanceGlobal
      address = self.uglySide.call(
          'ritual_get_25QSSGRenderMotionVectorMap16MotionResultData18prevIn'
          'stanceGlobal',
      )
      from ..QtGui import QMatrix4x4
      return QMatrix4x4._cuteInside(address, self)

    @prevBoneTexture.GET
    def _getPrevBoneTexture(self) -> QSSGRenderImageTexture:
      """
      Reads Qt's data member 'QSSGRenderImageTexture
      QSSGRenderMotionVectorMap::MotionResultData::prevBoneTexture' in place:
      what it gives stands for the member itself, and a change made through
      it changes this QSSGRenderMotionVectorMap::MotionResultData. It keeps
      this object alive while it is held.
      """
      #  reads the data member QSSGRenderImageTexture
      #      QSSGRenderMotionVectorMap::MotionResultData::prevBoneTexture
      address = self.uglySide.call(
          'ritual_get_25QSSGRenderMotionVectorMap16MotionResultData15prevBo'
          'neTexture',
      )
      from . import QSSGRenderImageTexture
      return QSSGRenderImageTexture._cuteInside(address, self)

    @prevInstanceTexture.GET
    def _getPrevInstanceTexture(self) -> QSSGRenderImageTexture:
      """
      Reads Qt's data member 'QSSGRenderImageTexture
      QSSGRenderMotionVectorMap::MotionResultData::prevInstanceTexture' in
      place: what it gives stands for the member itself, and a change made
      through it changes this QSSGRenderMotionVectorMap::MotionResultData. It
      keeps this object alive while it is held.
      """
      #  reads the data member QSSGRenderImageTexture
      #      QSSGRenderMotionVectorMap::MotionResultData::prevInstanceTexture
      address = self.uglySide.call(
          'ritual_get_25QSSGRenderMotionVectorMap16MotionResultData19prevIn'
          'stanceTexture',
      )
      from . import QSSGRenderImageTexture
      return QSSGRenderImageTexture._cuteInside(address, self)

    @currentMorphWeightTexture.GET
    def _getCurrentMorphWeightTexture(self) -> QSSGRenderImageTexture:
      """
      Reads Qt's data member 'QSSGRenderImageTexture
      QSSGRenderMotionVectorMap::MotionResultData::currentMorphWeightTexture'
      in place: what it gives stands for the member itself, and a change made
      through it changes this QSSGRenderMotionVectorMap::MotionResultData. It
      keeps this object alive while it is held.
      """
      #  reads the data member QSSGRenderImageTexture
      #      QSSGRenderMotionVectorMap::MotionResultData::
      #      currentMorphWeightTexture
      address = self.uglySide.call(
          'ritual_get_25QSSGRenderMotionVectorMap16MotionResultData25curren'
          'tMorphWeightTexture',
      )
      from . import QSSGRenderImageTexture
      return QSSGRenderImageTexture._cuteInside(address, self)

    @prevMorphWeightTexture.GET
    def _getPrevMorphWeightTexture(self) -> QSSGRenderImageTexture:
      """
      Reads Qt's data member 'QSSGRenderImageTexture
      QSSGRenderMotionVectorMap::MotionResultData::prevMorphWeightTexture' in
      place: what it gives stands for the member itself, and a change made
      through it changes this QSSGRenderMotionVectorMap::MotionResultData. It
      keeps this object alive while it is held.
      """
      #  reads the data member QSSGRenderImageTexture
      #      QSSGRenderMotionVectorMap::MotionResultData::
      #      prevMorphWeightTexture
      address = self.uglySide.call(
          'ritual_get_25QSSGRenderMotionVectorMap16MotionResultData22prevMo'
          'rphWeightTexture',
      )
      from . import QSSGRenderImageTexture
      return QSSGRenderImageTexture._cuteInside(address, self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @prevModelViewProjection.SET
    def _setPrevModelViewProjection(self, value: QMatrix4x4) -> None:
      """
      Writes Qt's data member 'QMatrix4x4
      QSSGRenderMotionVectorMap::MotionResultData::prevModelViewProjection'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      from ..QtGui import QMatrix4x4
      if not isinstance(value, QMatrix4x4):
        raise TypeException('prevModelViewProjection', value, QMatrix4x4)
      #  writes the data member QMatrix4x4
      #      QSSGRenderMotionVectorMap::MotionResultData::
      #      prevModelViewProjection
      self.uglySide.call(
          'ritual_set_25QSSGRenderMotionVectorMap16MotionResultData23prevMo'
          'delViewProjection',
          self._valueOf(value),
      )

    @prevInstanceLocal.SET
    def _setPrevInstanceLocal(self, value: QMatrix4x4) -> None:
      """
      Writes Qt's data member 'QMatrix4x4
      QSSGRenderMotionVectorMap::MotionResultData::prevInstanceLocal'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      from ..QtGui import QMatrix4x4
      if not isinstance(value, QMatrix4x4):
        raise TypeException('prevInstanceLocal', value, QMatrix4x4)
      #  writes the data member QMatrix4x4
      #      QSSGRenderMotionVectorMap::MotionResultData::prevInstanceLocal
      self.uglySide.call(
          'ritual_set_25QSSGRenderMotionVectorMap16MotionResultData17prevIn'
          'stanceLocal',
          self._valueOf(value),
      )

    @prevInstanceGlobal.SET
    def _setPrevInstanceGlobal(self, value: QMatrix4x4) -> None:
      """
      Writes Qt's data member 'QMatrix4x4
      QSSGRenderMotionVectorMap::MotionResultData::prevInstanceGlobal'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      from ..QtGui import QMatrix4x4
      if not isinstance(value, QMatrix4x4):
        raise TypeException('prevInstanceGlobal', value, QMatrix4x4)
      #  writes the data member QMatrix4x4
      #      QSSGRenderMotionVectorMap::MotionResultData::prevInstanceGlobal
      self.uglySide.call(
          'ritual_set_25QSSGRenderMotionVectorMap16MotionResultData18prevIn'
          'stanceGlobal',
          self._valueOf(value),
      )

    @prevBoneTexture.SET
    def _setPrevBoneTexture(self, value: QSSGRenderImageTexture) -> None:
      """
      Writes Qt's data member 'QSSGRenderImageTexture
      QSSGRenderMotionVectorMap::MotionResultData::prevBoneTexture'. Anything
      but what the member holds is refused with 'TypeException'.
      """
      from . import QSSGRenderImageTexture
      if not isinstance(value, QSSGRenderImageTexture):
        raise TypeException('prevBoneTexture', value, QSSGRenderImageTexture)
      #  writes the data member QSSGRenderImageTexture
      #      QSSGRenderMotionVectorMap::MotionResultData::prevBoneTexture
      self.uglySide.call(
          'ritual_set_25QSSGRenderMotionVectorMap16MotionResultData15prevBo'
          'neTexture',
          self._valueOf(value),
      )

    @prevInstanceTexture.SET
    def _setPrevInstanceTexture(self, value: QSSGRenderImageTexture) -> None:
      """
      Writes Qt's data member 'QSSGRenderImageTexture
      QSSGRenderMotionVectorMap::MotionResultData::prevInstanceTexture'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      from . import QSSGRenderImageTexture
      if not isinstance(value, QSSGRenderImageTexture):
        raise TypeException(
            'prevInstanceTexture', value, QSSGRenderImageTexture)
      #  writes the data member QSSGRenderImageTexture
      #      QSSGRenderMotionVectorMap::MotionResultData::prevInstanceTexture
      self.uglySide.call(
          'ritual_set_25QSSGRenderMotionVectorMap16MotionResultData19prevIn'
          'stanceTexture',
          self._valueOf(value),
      )

    @currentMorphWeightTexture.SET
    def _setCurrentMorphWeightTexture(
        self,
        value: QSSGRenderImageTexture,
    ) -> None:
      """
      Writes Qt's data member 'QSSGRenderImageTexture
      QSSGRenderMotionVectorMap::MotionResultData::currentMorphWeightTexture'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      from . import QSSGRenderImageTexture
      if not isinstance(value, QSSGRenderImageTexture):
        raise TypeException(
            'currentMorphWeightTexture', value, QSSGRenderImageTexture)
      #  writes the data member QSSGRenderImageTexture
      #      QSSGRenderMotionVectorMap::MotionResultData::
      #      currentMorphWeightTexture
      self.uglySide.call(
          'ritual_set_25QSSGRenderMotionVectorMap16MotionResultData25curren'
          'tMorphWeightTexture',
          self._valueOf(value),
      )

    @prevMorphWeightTexture.SET
    def _setPrevMorphWeightTexture(
        self,
        value: QSSGRenderImageTexture,
    ) -> None:
      """
      Writes Qt's data member 'QSSGRenderImageTexture
      QSSGRenderMotionVectorMap::MotionResultData::prevMorphWeightTexture'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      from . import QSSGRenderImageTexture
      if not isinstance(value, QSSGRenderImageTexture):
        raise TypeException(
            'prevMorphWeightTexture', value, QSSGRenderImageTexture)
      #  writes the data member QSSGRenderImageTexture
      #      QSSGRenderMotionVectorMap::MotionResultData::
      #      prevMorphWeightTexture
      self.uglySide.call(
          'ritual_set_25QSSGRenderMotionVectorMap16MotionResultData22prevMo'
          'rphWeightTexture',
          self._valueOf(value),
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> MotionResultData:
      """
      Gives a new QSSGRenderMotionVectorMap::MotionResultData made by Qt's
      copy constructor: a C++ QSSGRenderMotionVectorMap::MotionResultData of
      its own, which Python owns, holding what this one holds.
      """
      return QSSGRenderMotionVectorMap.MotionResultData(self)

    def __deepcopy__(self, memo: dict) -> MotionResultData:
      """As '__copy__': C++ copies a QSSGRenderMotionVectorMap::MotionResultData whole."""
      return QSSGRenderMotionVectorMap.MotionResultData(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QSSGRenderMotionVectorMap::MotionResultData::MotionResultData()',
      which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qssgrendermotionvectormap-motionresultdata.html
      """
      #  QSSGRenderMotionVectorMap::MotionResultData::MotionResultData()
      self._noteCreation(
          QSSGRenderMotionVectorMap.MotionResultData,
          lambda: Rituals.callFrom(
              'QtQuick3DRuntimeRender',
              'ritual_ZN25QSSGRenderMotionVectorMap16MotionResultDataC1Ev',
          ))

    @overload(THIS)
    def __init__(
        self,
        other: QSSGRenderMotionVectorMap.MotionResultData,
    ) -> None:
      """
      Notes what was given, for Qt's
      'QSSGRenderMotionVectorMap::MotionResultData::MotionResultData(const
      QSSGRenderMotionVectorMap::MotionResultData &other)', which is called
      at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qssgrendermotionvectormap-motionresultdata.html

      Parameters
      ----------

      other : QSSGRenderMotionVectorMap.MotionResultData
        Passed on as a value: Qt reads the C++
        QSSGRenderMotionVectorMap::MotionResultData, which stays Python's
        own.
      """
      #  QSSGRenderMotionVectorMap::MotionResultData::MotionResultData(const
      #      QSSGRenderMotionVectorMap::MotionResultData &other)
      self._noteCreation(
          QSSGRenderMotionVectorMap.MotionResultData,
          lambda: Rituals.callFrom(
              'QtQuick3DRuntimeRender',
              'ritual_ZN25QSSGRenderMotionVectorMap16MotionResultDataC1ERKS'
              '0_',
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

  class MotionStoreData(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QSSGRenderMotionVectorMap::MotionStoreData: a plain
    Python object standing in front of one C++
    QSSGRenderMotionVectorMap::MotionStoreData.

    C++ hands a QSSGRenderMotionVectorMap::MotionStoreData around as a copy,
    so every C++ QSSGRenderMotionVectorMap::MotionStoreData behind a cute one
    is Python's own: it is removed, by the ritual named in
    '__delete_ritual__', when the cute object goes.

    What exists
    -----------

    No function of Qt's QSSGRenderMotionVectorMap::MotionStoreData yet. It
    can be made from Python, in 2 ways; see '__init__'. The data members of
    Qt's QSSGRenderMotionVectorMap::MotionStoreData that Python can read are
    attributes, 13 in all: 'prevModelViewProjection', 'prevInstanceLocal',
    'prevInstanceGlobal', 'prevBoneTextureData', 'prevInstanceTextureData',
    'currentMorphWeightTextureData', 'prevMorphWeightTextureData',
    'lastPrevBoneTextureDataSize', 'lastPrevInstanceTextureDataSize',
    'lastPrevMorphWeightTextureDataSize',
    'lastCurrentMorphWeightTextureDataSize', 'frameAge', 'visitedThisFrame';
    see the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QSSGRenderMotionVectorMap::MotionStoreData::~MotionStoreData()':
      the destructor: Python removes its C++
      QSSGRenderMotionVectorMap::MotionStoreData by it, and has no other use
      for it.
    - Qt's 'writes the data member std::shared_ptr<QSSGRenderTextureData>
      QSSGRenderMotionVectorMap::MotionStoreData::prevBoneTextureData': a
      data member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member std::shared_ptr<QSSGRenderTextureData>
      QSSGRenderMotionVectorMap::MotionStoreData::prevInstanceTextureData': a
      data member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member std::shared_ptr<QSSGRenderTextureData>
      QSSGRenderMotionVectorMap::MotionStoreData::
      currentMorphWeightTextureData': a data member of a type Python has no
      way to hand over yet.
    - Qt's 'writes the data member std::shared_ptr<QSSGRenderTextureData>
      QSSGRenderMotionVectorMap::MotionStoreData::
      prevMorphWeightTextureData': a data member of a type Python has no way
      to hand over yet.
    - Qt's 'reads the data member MotionResultData
      QSSGRenderMotionVectorMap::MotionStoreData::cachedResult': names
      'QSSGRenderMotionVectorMap::MotionResultData', which stands beside this
      class inside 'QSSGRenderMotionVectorMap' and cannot be named from here.

    What to expect
    --------------

    - The C++ QSSGRenderMotionVectorMap::MotionStoreData is created at the
      first use, not by 'QSSGRenderMotionVectorMap::MotionStoreData(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QSSGRenderMotionVectorMap::MotionStoreData back
      gives a copy the ritual made for Python, in a new cute
      QSSGRenderMotionVectorMap::MotionStoreData.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QSSGRenderMotionVectorMap::MotionStoreData'

    #  Qt's '~QSSGRenderMotionVectorMap::MotionStoreData()'. Naming it makes
    #  this a value class: Python owns every C++
    #  QSSGRenderMotionVectorMap::MotionStoreData behind a cute one, and
    #  removes it by this ritual.
    __delete_ritual__ = (
        'ritual_ZN25QSSGRenderMotionVectorMap15MotionStoreDataD1Ev')

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QSSGRenderMotionVectorMap::MotionStoreData,
    #  each read and written by rituals of its own. A member that is a value
    #  of a class is read in place: what reading it gives stands for the
    #  member itself, so a change made through it changes this object, as in
    #  C++. One that cannot be changed has no function writing it, and
    #  writing it is refused.
    prevModelViewProjection = Field()
    prevInstanceLocal = Field()
    prevInstanceGlobal = Field()
    prevBoneTextureData = Field()
    prevInstanceTextureData = Field()
    currentMorphWeightTextureData = Field()
    prevMorphWeightTextureData = Field()
    lastPrevBoneTextureDataSize = Field()
    lastPrevInstanceTextureDataSize = Field()
    lastPrevMorphWeightTextureDataSize = Field()
    lastCurrentMorphWeightTextureDataSize = Field()
    frameAge = Field()
    visitedThisFrame = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @prevModelViewProjection.GET
    def _getPrevModelViewProjection(self) -> QMatrix4x4:
      """
      Reads Qt's data member 'QMatrix4x4
      QSSGRenderMotionVectorMap::MotionStoreData::prevModelViewProjection' in
      place: what it gives stands for the member itself, and a change made
      through it changes this QSSGRenderMotionVectorMap::MotionStoreData. It
      keeps this object alive while it is held.
      """
      #  reads the data member QMatrix4x4
      #      QSSGRenderMotionVectorMap::MotionStoreData::
      #      prevModelViewProjection
      address = self.uglySide.call(
          'ritual_get_25QSSGRenderMotionVectorMap15MotionStoreData23prevMod'
          'elViewProjection',
      )
      from ..QtGui import QMatrix4x4
      return QMatrix4x4._cuteInside(address, self)

    @prevInstanceLocal.GET
    def _getPrevInstanceLocal(self) -> QMatrix4x4:
      """
      Reads Qt's data member 'QMatrix4x4
      QSSGRenderMotionVectorMap::MotionStoreData::prevInstanceLocal' in
      place: what it gives stands for the member itself, and a change made
      through it changes this QSSGRenderMotionVectorMap::MotionStoreData. It
      keeps this object alive while it is held.
      """
      #  reads the data member QMatrix4x4
      #      QSSGRenderMotionVectorMap::MotionStoreData::prevInstanceLocal
      address = self.uglySide.call(
          'ritual_get_25QSSGRenderMotionVectorMap15MotionStoreData17prevIns'
          'tanceLocal',
      )
      from ..QtGui import QMatrix4x4
      return QMatrix4x4._cuteInside(address, self)

    @prevInstanceGlobal.GET
    def _getPrevInstanceGlobal(self) -> QMatrix4x4:
      """
      Reads Qt's data member 'QMatrix4x4
      QSSGRenderMotionVectorMap::MotionStoreData::prevInstanceGlobal' in
      place: what it gives stands for the member itself, and a change made
      through it changes this QSSGRenderMotionVectorMap::MotionStoreData. It
      keeps this object alive while it is held.
      """
      #  reads the data member QMatrix4x4
      #      QSSGRenderMotionVectorMap::MotionStoreData::prevInstanceGlobal
      address = self.uglySide.call(
          'ritual_get_25QSSGRenderMotionVectorMap15MotionStoreData18prevIns'
          'tanceGlobal',
      )
      from ..QtGui import QMatrix4x4
      return QMatrix4x4._cuteInside(address, self)

    @prevBoneTextureData.GET
    def _getPrevBoneTextureData(self) -> Optional[QSSGRenderTextureData]:
      """
      Reads Qt's data member 'std::shared_ptr<QSSGRenderTextureData>
      QSSGRenderMotionVectorMap::MotionStoreData::prevBoneTextureData'.
      """
      #  reads the data member std::shared_ptr<QSSGRenderTextureData>
      #      QSSGRenderMotionVectorMap::MotionStoreData::prevBoneTextureData
      address = self.uglySide.call(
          'ritual_get_25QSSGRenderMotionVectorMap15MotionStoreData19prevBon'
          'eTextureData',
      )
      from . import QSSGRenderTextureData
      return QSSGRenderTextureData._cuteShared(
          address,
          'QtQuick3DRuntimeRender',
          (
              'QSSGRenderMotionVectorMap_MotionStoreData__ssp_QSSGRenderTe'
              'xtureData'))

    @prevInstanceTextureData.GET
    def _getPrevInstanceTextureData(self) -> Optional[QSSGRenderTextureData]:
      """
      Reads Qt's data member 'std::shared_ptr<QSSGRenderTextureData>
      QSSGRenderMotionVectorMap::MotionStoreData::prevInstanceTextureData'.
      """
      #  reads the data member std::shared_ptr<QSSGRenderTextureData>
      #      QSSGRenderMotionVectorMap::MotionStoreData::
      #      prevInstanceTextureData
      address = self.uglySide.call(
          'ritual_get_25QSSGRenderMotionVectorMap15MotionStoreData23prevIns'
          'tanceTextureData',
      )
      from . import QSSGRenderTextureData
      return QSSGRenderTextureData._cuteShared(
          address,
          'QtQuick3DRuntimeRender',
          (
              'QSSGRenderMotionVectorMap_MotionStoreData__ssp_QSSGRenderTe'
              'xtureData'))

    @currentMorphWeightTextureData.GET
    def _getCurrentMorphWeightTextureData(
        self,
    ) -> Optional[QSSGRenderTextureData]:
      """
      Reads Qt's data member 'std::shared_ptr<QSSGRenderTextureData>
      QSSGRenderMotionVectorMap::MotionStoreData::currentMorphWeightTextureData'.
      """
      #  reads the data member std::shared_ptr<QSSGRenderTextureData>
      #      QSSGRenderMotionVectorMap::MotionStoreData::
      #      currentMorphWeightTextureData
      address = self.uglySide.call(
          'ritual_get_25QSSGRenderMotionVectorMap15MotionStoreData29current'
          'MorphWeightTextureData',
      )
      from . import QSSGRenderTextureData
      return QSSGRenderTextureData._cuteShared(
          address,
          'QtQuick3DRuntimeRender',
          (
              'QSSGRenderMotionVectorMap_MotionStoreData__ssp_QSSGRenderTe'
              'xtureData'))

    @prevMorphWeightTextureData.GET
    def _getPrevMorphWeightTextureData(
        self,
    ) -> Optional[QSSGRenderTextureData]:
      """
      Reads Qt's data member 'std::shared_ptr<QSSGRenderTextureData>
      QSSGRenderMotionVectorMap::MotionStoreData::prevMorphWeightTextureData'.
      """
      #  reads the data member std::shared_ptr<QSSGRenderTextureData>
      #      QSSGRenderMotionVectorMap::MotionStoreData::
      #      prevMorphWeightTextureData
      address = self.uglySide.call(
          'ritual_get_25QSSGRenderMotionVectorMap15MotionStoreData26prevMor'
          'phWeightTextureData',
      )
      from . import QSSGRenderTextureData
      return QSSGRenderTextureData._cuteShared(
          address,
          'QtQuick3DRuntimeRender',
          (
              'QSSGRenderMotionVectorMap_MotionStoreData__ssp_QSSGRenderTe'
              'xtureData'))

    @lastPrevBoneTextureDataSize.GET
    def _getLastPrevBoneTextureDataSize(self) -> QSize:
      """
      Reads Qt's data member 'QSize
      QSSGRenderMotionVectorMap::MotionStoreData::lastPrevBoneTextureDataSize'
      in place: what it gives stands for the member itself, and a change made
      through it changes this QSSGRenderMotionVectorMap::MotionStoreData. It
      keeps this object alive while it is held.
      """
      #  reads the data member QSize
      #      QSSGRenderMotionVectorMap::MotionStoreData::
      #      lastPrevBoneTextureDataSize
      address = self.uglySide.call(
          'ritual_get_25QSSGRenderMotionVectorMap15MotionStoreData27lastPre'
          'vBoneTextureDataSize',
      )
      from ..QtCore import QSize
      return QSize._cuteInside(address, self)

    @lastPrevInstanceTextureDataSize.GET
    def _getLastPrevInstanceTextureDataSize(self) -> QSize:
      """
      Reads Qt's data member 'QSize
      QSSGRenderMotionVectorMap::MotionStoreData::lastPrevInstanceTextureDataSize'
      in place: what it gives stands for the member itself, and a change made
      through it changes this QSSGRenderMotionVectorMap::MotionStoreData. It
      keeps this object alive while it is held.
      """
      #  reads the data member QSize
      #      QSSGRenderMotionVectorMap::MotionStoreData::
      #      lastPrevInstanceTextureDataSize
      address = self.uglySide.call(
          'ritual_get_25QSSGRenderMotionVectorMap15MotionStoreData31lastPre'
          'vInstanceTextureDataSize',
      )
      from ..QtCore import QSize
      return QSize._cuteInside(address, self)

    @lastPrevMorphWeightTextureDataSize.GET
    def _getLastPrevMorphWeightTextureDataSize(self) -> QSize:
      """
      Reads Qt's data member 'QSize
      QSSGRenderMotionVectorMap::MotionStoreData::lastPrevMorphWeightTextureDataSize'
      in place: what it gives stands for the member itself, and a change made
      through it changes this QSSGRenderMotionVectorMap::MotionStoreData. It
      keeps this object alive while it is held.
      """
      #  reads the data member QSize
      #      QSSGRenderMotionVectorMap::MotionStoreData::
      #      lastPrevMorphWeightTextureDataSize
      address = self.uglySide.call(
          'ritual_get_25QSSGRenderMotionVectorMap15MotionStoreData34lastPre'
          'vMorphWeightTextureDataSize',
      )
      from ..QtCore import QSize
      return QSize._cuteInside(address, self)

    @lastCurrentMorphWeightTextureDataSize.GET
    def _getLastCurrentMorphWeightTextureDataSize(self) -> QSize:
      """
      Reads Qt's data member 'QSize
      QSSGRenderMotionVectorMap::MotionStoreData::lastCurrentMorphWeightTextureDataSize'
      in place: what it gives stands for the member itself, and a change made
      through it changes this QSSGRenderMotionVectorMap::MotionStoreData. It
      keeps this object alive while it is held.
      """
      #  reads the data member QSize
      #      QSSGRenderMotionVectorMap::MotionStoreData::
      #      lastCurrentMorphWeightTextureDataSize
      address = self.uglySide.call(
          'ritual_get_25QSSGRenderMotionVectorMap15MotionStoreData37lastCur'
          'rentMorphWeightTextureDataSize',
      )
      from ..QtCore import QSize
      return QSize._cuteInside(address, self)

    @frameAge.GET
    def _getFrameAge(self) -> int:
      """
      Reads Qt's data member 'int
      QSSGRenderMotionVectorMap::MotionStoreData::frameAge'.
      """
      #  reads the data member int
      #      QSSGRenderMotionVectorMap::MotionStoreData::frameAge
      return self.uglySide.call(
          'ritual_get_25QSSGRenderMotionVectorMap15MotionStoreData8frameAge',
      )

    @visitedThisFrame.GET
    def _getVisitedThisFrame(self) -> bool:
      """
      Reads Qt's data member 'bool
      QSSGRenderMotionVectorMap::MotionStoreData::visitedThisFrame'.
      """
      #  reads the data member bool
      #      QSSGRenderMotionVectorMap::MotionStoreData::visitedThisFrame
      return self.uglySide.call(
          'ritual_get_25QSSGRenderMotionVectorMap15MotionStoreData16visited'
          'ThisFrame',
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @prevModelViewProjection.SET
    def _setPrevModelViewProjection(self, value: QMatrix4x4) -> None:
      """
      Writes Qt's data member 'QMatrix4x4
      QSSGRenderMotionVectorMap::MotionStoreData::prevModelViewProjection'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      from ..QtGui import QMatrix4x4
      if not isinstance(value, QMatrix4x4):
        raise TypeException('prevModelViewProjection', value, QMatrix4x4)
      #  writes the data member QMatrix4x4
      #      QSSGRenderMotionVectorMap::MotionStoreData::
      #      prevModelViewProjection
      self.uglySide.call(
          'ritual_set_25QSSGRenderMotionVectorMap15MotionStoreData23prevMod'
          'elViewProjection',
          self._valueOf(value),
      )

    @prevInstanceLocal.SET
    def _setPrevInstanceLocal(self, value: QMatrix4x4) -> None:
      """
      Writes Qt's data member 'QMatrix4x4
      QSSGRenderMotionVectorMap::MotionStoreData::prevInstanceLocal'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      from ..QtGui import QMatrix4x4
      if not isinstance(value, QMatrix4x4):
        raise TypeException('prevInstanceLocal', value, QMatrix4x4)
      #  writes the data member QMatrix4x4
      #      QSSGRenderMotionVectorMap::MotionStoreData::prevInstanceLocal
      self.uglySide.call(
          'ritual_set_25QSSGRenderMotionVectorMap15MotionStoreData17prevIns'
          'tanceLocal',
          self._valueOf(value),
      )

    @prevInstanceGlobal.SET
    def _setPrevInstanceGlobal(self, value: QMatrix4x4) -> None:
      """
      Writes Qt's data member 'QMatrix4x4
      QSSGRenderMotionVectorMap::MotionStoreData::prevInstanceGlobal'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      from ..QtGui import QMatrix4x4
      if not isinstance(value, QMatrix4x4):
        raise TypeException('prevInstanceGlobal', value, QMatrix4x4)
      #  writes the data member QMatrix4x4
      #      QSSGRenderMotionVectorMap::MotionStoreData::prevInstanceGlobal
      self.uglySide.call(
          'ritual_set_25QSSGRenderMotionVectorMap15MotionStoreData18prevIns'
          'tanceGlobal',
          self._valueOf(value),
      )

    @lastPrevBoneTextureDataSize.SET
    def _setLastPrevBoneTextureDataSize(self, value: QSize) -> None:
      """
      Writes Qt's data member 'QSize
      QSSGRenderMotionVectorMap::MotionStoreData::lastPrevBoneTextureDataSize'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      from ..QtCore import QSize
      if not isinstance(value, QSize):
        raise TypeException('lastPrevBoneTextureDataSize', value, QSize)
      #  writes the data member QSize
      #      QSSGRenderMotionVectorMap::MotionStoreData::
      #      lastPrevBoneTextureDataSize
      self.uglySide.call(
          'ritual_set_25QSSGRenderMotionVectorMap15MotionStoreData27lastPre'
          'vBoneTextureDataSize',
          self._valueOf(value),
      )

    @lastPrevInstanceTextureDataSize.SET
    def _setLastPrevInstanceTextureDataSize(self, value: QSize) -> None:
      """
      Writes Qt's data member 'QSize
      QSSGRenderMotionVectorMap::MotionStoreData::lastPrevInstanceTextureDataSize'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      from ..QtCore import QSize
      if not isinstance(value, QSize):
        raise TypeException('lastPrevInstanceTextureDataSize', value, QSize)
      #  writes the data member QSize
      #      QSSGRenderMotionVectorMap::MotionStoreData::
      #      lastPrevInstanceTextureDataSize
      self.uglySide.call(
          'ritual_set_25QSSGRenderMotionVectorMap15MotionStoreData31lastPre'
          'vInstanceTextureDataSize',
          self._valueOf(value),
      )

    @lastPrevMorphWeightTextureDataSize.SET
    def _setLastPrevMorphWeightTextureDataSize(self, value: QSize) -> None:
      """
      Writes Qt's data member 'QSize
      QSSGRenderMotionVectorMap::MotionStoreData::lastPrevMorphWeightTextureDataSize'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      from ..QtCore import QSize
      if not isinstance(value, QSize):
        raise TypeException(
            'lastPrevMorphWeightTextureDataSize', value, QSize)
      #  writes the data member QSize
      #      QSSGRenderMotionVectorMap::MotionStoreData::
      #      lastPrevMorphWeightTextureDataSize
      self.uglySide.call(
          'ritual_set_25QSSGRenderMotionVectorMap15MotionStoreData34lastPre'
          'vMorphWeightTextureDataSize',
          self._valueOf(value),
      )

    @lastCurrentMorphWeightTextureDataSize.SET
    def _setLastCurrentMorphWeightTextureDataSize(
        self,
        value: QSize,
    ) -> None:
      """
      Writes Qt's data member 'QSize
      QSSGRenderMotionVectorMap::MotionStoreData::lastCurrentMorphWeightTextureDataSize'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      from ..QtCore import QSize
      if not isinstance(value, QSize):
        raise TypeException(
            'lastCurrentMorphWeightTextureDataSize', value, QSize)
      #  writes the data member QSize
      #      QSSGRenderMotionVectorMap::MotionStoreData::
      #      lastCurrentMorphWeightTextureDataSize
      self.uglySide.call(
          'ritual_set_25QSSGRenderMotionVectorMap15MotionStoreData37lastCur'
          'rentMorphWeightTextureDataSize',
          self._valueOf(value),
      )

    @frameAge.SET
    def _setFrameAge(self, value: int) -> None:
      """
      Writes Qt's data member 'int
      QSSGRenderMotionVectorMap::MotionStoreData::frameAge'. Anything but
      what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('frameAge', value, int)
      #  writes the data member int
      #      QSSGRenderMotionVectorMap::MotionStoreData::frameAge
      self.uglySide.call(
          'ritual_set_25QSSGRenderMotionVectorMap15MotionStoreData8frameAge',
          value,
      )

    @visitedThisFrame.SET
    def _setVisitedThisFrame(self, value: bool) -> None:
      """
      Writes Qt's data member 'bool
      QSSGRenderMotionVectorMap::MotionStoreData::visitedThisFrame'. Anything
      but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, bool):
        raise TypeException('visitedThisFrame', value, bool)
      #  writes the data member bool
      #      QSSGRenderMotionVectorMap::MotionStoreData::visitedThisFrame
      self.uglySide.call(
          'ritual_set_25QSSGRenderMotionVectorMap15MotionStoreData16visited'
          'ThisFrame',
          value,
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> MotionStoreData:
      """
      Gives a new QSSGRenderMotionVectorMap::MotionStoreData made by Qt's
      copy constructor: a C++ QSSGRenderMotionVectorMap::MotionStoreData of
      its own, which Python owns, holding what this one holds.
      """
      return QSSGRenderMotionVectorMap.MotionStoreData(self)

    def __deepcopy__(self, memo: dict) -> MotionStoreData:
      """As '__copy__': C++ copies a QSSGRenderMotionVectorMap::MotionStoreData whole."""
      return QSSGRenderMotionVectorMap.MotionStoreData(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QSSGRenderMotionVectorMap::MotionStoreData::MotionStoreData()', which
      is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qssgrendermotionvectormap-motionstoredata.html
      """
      #  QSSGRenderMotionVectorMap::MotionStoreData::MotionStoreData()
      self._noteCreation(
          QSSGRenderMotionVectorMap.MotionStoreData,
          lambda: Rituals.callFrom(
              'QtQuick3DRuntimeRender',
              'ritual_ZN25QSSGRenderMotionVectorMap15MotionStoreDataC1Ev',
          ))

    @overload(THIS)
    def __init__(
        self,
        other: QSSGRenderMotionVectorMap.MotionStoreData,
    ) -> None:
      """
      Notes what was given, for Qt's
      'QSSGRenderMotionVectorMap::MotionStoreData::MotionStoreData(const
      QSSGRenderMotionVectorMap::MotionStoreData &other)', which is called at
      the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qssgrendermotionvectormap-motionstoredata.html

      Parameters
      ----------

      other : QSSGRenderMotionVectorMap.MotionStoreData
        Passed on as a value: Qt reads the C++
        QSSGRenderMotionVectorMap::MotionStoreData, which stays Python's own.
      """
      #  QSSGRenderMotionVectorMap::MotionStoreData::MotionStoreData(const
      #      QSSGRenderMotionVectorMap::MotionStoreData &other)
      self._noteCreation(
          QSSGRenderMotionVectorMap.MotionStoreData,
          lambda: Rituals.callFrom(
              'QtQuick3DRuntimeRender',
              'ritual_ZN25QSSGRenderMotionVectorMap15MotionStoreDataC1ERKS0'
              '_',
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
  __qt_class__ = 'QSSGRenderMotionVectorMap'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QSSGRenderMotionVectorMap, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  m_context = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_context.GET
  def _getM_context(self) -> Optional[QSSGRenderContextInterface]:
    """
    Reads Qt's data member 'const QSSGRenderContextInterface &
    QSSGRenderMotionVectorMap::m_context'.
    """
    #  reads the data member const QSSGRenderContextInterface &
    #      QSSGRenderMotionVectorMap::m_context
    address = self.uglySide.call(
        'ritual_get_25QSSGRenderMotionVectorMap9m_context',
    )
    from . import QSSGRenderContextInterface
    return QSSGRenderContextInterface._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(QSSGRenderContextInterface)
  def __init__(self, inContext: QSSGRenderContextInterface) -> None:
    """
    Notes what was given, for Qt's
    'QSSGRenderMotionVectorMap::QSSGRenderMotionVectorMap(const
    QSSGRenderContextInterface &inContext)', which is called at the first
    use.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgrendermotionvectormap.html

    Parameters
    ----------

    inContext : QSSGRenderContextInterface
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.
    """
    #  QSSGRenderMotionVectorMap::QSSGRenderMotionVectorMap(const
    #      QSSGRenderContextInterface &inContext)
    self._noteCreation(QSSGRenderMotionVectorMap, lambda: Rituals.callFrom(
        'QtQuick3DRuntimeRender',
        'ritual_ZN25QSSGRenderMotionVectorMapC1ERK26QSSGRenderContextInterf'
        'ace',
        self._addressOf(inContext),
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

  def endFrame(self) -> None:
    """
    Calls Qt's 'void QSSGRenderMotionVectorMap::endFrame()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgrendermotionvectormap.html#endFrame
    """
    #  void QSSGRenderMotionVectorMap::endFrame()
    self.uglySide.call('ritual_ZN25QSSGRenderMotionVectorMap8endFrameEv')

  @overload(
      object, QMatrix4x4, QMatrix4x4, QMatrix4x4, QSSGRenderTextureData,
      QSSGRenderInstanceTable, QList['float'],
  )
  @overload(
      object, QMatrix4x4, QMatrix4x4, QMatrix4x4, QSSGRenderTextureData,
      NoneType, QList['float'],
  )
  @overload(
      object, QMatrix4x4, QMatrix4x4, QMatrix4x4, NoneType,
      QSSGRenderInstanceTable, QList['float'],
  )
  @overload(
      object, QMatrix4x4, QMatrix4x4, QMatrix4x4, NoneType, NoneType,
      QList['float'],
  )
  def trackMotionData(
      self,
      modelKey: object,
      currentModelViewProjection: QMatrix4x4,
      currentInstanceLocal: QMatrix4x4,
      currentInstanceGlobal: QMatrix4x4,
      currentBoneTextureData: Optional[QSSGRenderTextureData],
      currentInstanceTable: Optional[QSSGRenderInstanceTable],
      currentMorphWeights: QList['float'],
  ) -> MotionResultData:
    """
    Calls Qt's 'MotionResultData
    QSSGRenderMotionVectorMap::trackMotionData(const void *modelKey, const
    QMatrix4x4 &currentModelViewProjection, const QMatrix4x4
    &currentInstanceLocal, const QMatrix4x4 &currentInstanceGlobal,
    QSSGRenderTextureData *currentBoneTextureData, QSSGRenderInstanceTable
    *currentInstanceTable, const QVector<float> &currentMorphWeights)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgrendermotionvectormap.html#trackMotionData

    Parameters
    ----------

    modelKey : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. An int is taken as an address
      and passed on as it is, and None as no address.

    currentModelViewProjection : QMatrix4x4
      Passed on as a value: Qt reads the C++ QMatrix4x4, which stays Python's
      own.

    currentInstanceLocal : QMatrix4x4
      Passed on as a value: Qt reads the C++ QMatrix4x4, which stays Python's
      own.

    currentInstanceGlobal : QMatrix4x4
      Passed on as a value: Qt reads the C++ QMatrix4x4, which stays Python's
      own.

    currentBoneTextureData : Optional[QSSGRenderTextureData]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    currentInstanceTable : Optional[QSSGRenderInstanceTable]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    currentMorphWeights : QList['float']
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.

    Returns
    -------

    MotionResultData
      A new cute QSSGRenderMotionVectorMap::MotionResultData around the copy
      Qt gave back. Python owns it.
    """
    #  MotionResultData QSSGRenderMotionVectorMap::trackMotionData(const void
    #      *modelKey, const QMatrix4x4 &currentModelViewProjection, const
    #      QMatrix4x4 &currentInstanceLocal, const QMatrix4x4
    #      &currentInstanceGlobal, QSSGRenderTextureData
    #      *currentBoneTextureData, QSSGRenderInstanceTable
    #      *currentInstanceTable, const QVector<float> &currentMorphWeights)
    modelKey = self._memoryOf(modelKey, None, False)
    address = self.uglySide.call(
        'ritual_ZN25QSSGRenderMotionVectorMap15trackMotionDataEPKvRK10QMatr'
        'ix4x4S4_S4_P21QSSGRenderTextureDataP23QSSGRenderInstanceTableRK5QL'
        'istIfE',
        modelKey[0], self._valueOf(currentModelViewProjection),
        self._valueOf(currentInstanceLocal),
        self._valueOf(currentInstanceGlobal),
        self._addressOf(currentBoneTextureData),
        self._addressOf(currentInstanceTable),
        self._valueOf(currentMorphWeights),
    )
    return QSSGRenderMotionVectorMap.MotionResultData._cuteOwning(address)

  def releaseCachedResources(self) -> None:
    """
    Calls Qt's 'void QSSGRenderMotionVectorMap::releaseCachedResources()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgrendermotionvectormap.html
    """
    #  void QSSGRenderMotionVectorMap::releaseCachedResources()
    self.uglySide.call(
        'ritual_ZN25QSSGRenderMotionVectorMap22releaseCachedResourcesEv',
    )

  def cleanupStaleEntries(self) -> None:
    """
    Calls Qt's 'void QSSGRenderMotionVectorMap::cleanupStaleEntries()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgrendermotionvectormap.html#cleanupStaleEntries
    """
    #  void QSSGRenderMotionVectorMap::cleanupStaleEntries()
    self.uglySide.call(
        'ritual_ZN25QSSGRenderMotionVectorMap19cleanupStaleEntriesEv',
    )

  @overload(MotionStoreData)
  def releaseEntryResources(self, entry: MotionStoreData) -> None:
    """
    Calls Qt's 'void
    QSSGRenderMotionVectorMap::releaseEntryResources(MotionStoreData
    &entry)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgrendermotionvectormap.html

    Parameters
    ----------

    entry : MotionStoreData
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.
    """
    #  void QSSGRenderMotionVectorMap::releaseEntryResources(MotionStoreData
    #      &entry)
    self.uglySide.call(
        'ritual_ZN25QSSGRenderMotionVectorMap21releaseEntryResourcesERNS_15'
        'MotionStoreDataE',
        self._addressOf(entry),
    )

  @overload(QSSGRenderTextureData, QSize)
  @overload(NoneType, QSize)
  def loadAndReleaseIfNeeded(
      self,
      textureData: Optional[QSSGRenderTextureData],
      lastSize: QSize,
  ) -> QSSGRenderImageTexture:
    """
    Calls Qt's 'QSSGRenderImageTexture
    QSSGRenderMotionVectorMap::loadAndReleaseIfNeeded(const
    std::shared_ptr<QSSGRenderTextureData> &textureData, QSize lastSize)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgrendermotionvectormap.html

    Parameters
    ----------

    textureData : Optional[QSSGRenderTextureData]
      Passed on as a std::shared_ptr<QSSGRenderTextureData> Qt shares the
      object by: the one the object holds, or, for an object Python owned
      alone, a first one, which takes the object over. None is passed on as
      no object.

    lastSize : QSize
      Passed on as a value: Qt reads the C++ QSize, which stays Python's own.

    Returns
    -------

    QSSGRenderImageTexture
      A new cute QSSGRenderImageTexture around the copy Qt gave back. Python
      owns it.
    """
    #  QSSGRenderImageTexture
    #      QSSGRenderMotionVectorMap::loadAndReleaseIfNeeded(const
    #      std::shared_ptr<QSSGRenderTextureData> &textureData, QSize
    #      lastSize)
    address = self.uglySide.call(
        'ritual_ZN25QSSGRenderMotionVectorMap22loadAndReleaseIfNeededERKSt1'
        '0shared_ptrI21QSSGRenderTextureDataE5QSize',
        self._sharedOf(textureData, 'QtQuick3DRuntimeRender',
        'QSSGRenderMotionVectorMap__ssp_QSSGRenderTextureData'),
        self._valueOf(lastSize),
    )
    from . import QSSGRenderImageTexture
    return QSSGRenderImageTexture._cuteOwning(address)
