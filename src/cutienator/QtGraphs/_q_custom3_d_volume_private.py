"""
QCustom3DVolumePrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtGraphs/6.12.0/QtGraphs/private/qcustom3dvolume_p.h, Qt 6.12.0. Changes
#  made here are lost.
#
#  Qt means QCustom3DVolumePrivate to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import WAIT
from ..occult import Rituals
from ..QtCore import QList
from ..QtGui import QImage
from . import QCustom3DItemPrivate

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from ..QtGui import QQuaternion, QVector3D
  from . import QCustom3DVolume
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QQuaternion = WAIT['QQuaternion']
  QVector3D = WAIT['QVector3D']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QCustom3DVolumePrivate(QCustom3DItemPrivate):
  """
  The cute side of Qt's QCustom3DVolumePrivate: a plain Python object
  standing in front of one C++ QCustom3DVolumePrivate.

  It is built on the cute 'QCustom3DItemPrivate', as Qt's
  QCustom3DVolumePrivate is built on Qt's QCustom3DItemPrivate, and has
  everything that class has.

  What exists
  -----------

  Every function of Qt's QCustom3DVolumePrivate that has a ritual and that
  Python can call so far, 3 names in all: 'q_func', 'resetDirtyBits',
  'multipliedAlphaValue'. It can be made from Python, in 2 ways; see
  '__init__'. The data members of Qt's QCustom3DVolumePrivate that Python can
  read are attributes, 19 in all: 'm_textureWidth', 'm_textureHeight',
  'm_textureDepth', 'm_sliceIndexX', 'm_sliceIndexY', 'm_sliceIndexZ',
  'm_textureFormat', 'm_colorTable', 'm_textureData', 'm_alphaMultiplier',
  'm_preserveOpacity', 'm_useHighDefShader', 'm_drawSlices',
  'm_drawSliceFrames', 'm_sliceFrameColor', 'm_sliceFrameWidths',
  'm_sliceFrameGaps', 'm_sliceFrameThicknesses', 'm_dirtyBitsVolume'; see the
  section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'const QCustom3DVolume *QCustom3DVolumePrivate::q_func() const':
    takes in Python what 'QCustom3DVolume *QCustom3DVolumePrivate::q_func()'
    takes.
  - Qt's 'QCustom3DVolumePrivate::~QCustom3DVolumePrivate()': the destructor:
    Python never removes a C++ QCustom3DVolumePrivate.
  - Qt's 'writes the data member QList<uchar> *
    QCustom3DVolumePrivate::m_textureData': a data member of a type Python
    has no way to hand over yet.

  What has no ritual
  ------------------

  1 of the 8 functions Qt declares: 1 Qt's library has no name for it, and
  its code in Qt's source does not compile apart from its file.

  What to expect
  --------------

  - The C++ QCustom3DVolumePrivate is created at the first use, not by
    'QCustom3DVolumePrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QCustom3DVolumePrivate.
  - Each name of Qt's QCustom3DVolumePrivate that has no cute function yet,
    'renderSlice', holds a function that raises 'NotImplementedError', and
    its docstring says why.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QCustom3DVolumePrivate'
  #  The part of Qt it is of, as another part has a class of its name too.
  __qt_part__ = 'QtGraphs'

  #  A C++ QCustom3DVolumePrivate Python makes is of a Cute++ class, in which
  #  Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QCustom3DVolumePrivate'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QCustom3DVolumePrivate, each read and written
  #  by rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  m_textureWidth = Field()
  m_textureHeight = Field()
  m_textureDepth = Field()
  m_sliceIndexX = Field()
  m_sliceIndexY = Field()
  m_sliceIndexZ = Field()
  m_textureFormat = Field()
  m_colorTable = Field()
  m_textureData = Field()
  m_alphaMultiplier = Field()
  m_preserveOpacity = Field()
  m_useHighDefShader = Field()
  m_drawSlices = Field()
  m_drawSliceFrames = Field()
  m_sliceFrameColor = Field()
  m_sliceFrameWidths = Field()
  m_sliceFrameGaps = Field()
  m_sliceFrameThicknesses = Field()
  m_dirtyBitsVolume = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_textureWidth.GET
  def _getM_textureWidth(self) -> int:
    """
    Reads Qt's data member 'int QCustom3DVolumePrivate::m_textureWidth'.
    """
    #  reads the data member int QCustom3DVolumePrivate::m_textureWidth
    return self.uglySide.call(
        'ritual_get_22QCustom3DVolumePrivate14m_textureWidth',
    )

  @m_textureHeight.GET
  def _getM_textureHeight(self) -> int:
    """
    Reads Qt's data member 'int QCustom3DVolumePrivate::m_textureHeight'.
    """
    #  reads the data member int QCustom3DVolumePrivate::m_textureHeight
    return self.uglySide.call(
        'ritual_get_22QCustom3DVolumePrivate15m_textureHeight',
    )

  @m_textureDepth.GET
  def _getM_textureDepth(self) -> int:
    """
    Reads Qt's data member 'int QCustom3DVolumePrivate::m_textureDepth'.
    """
    #  reads the data member int QCustom3DVolumePrivate::m_textureDepth
    return self.uglySide.call(
        'ritual_get_22QCustom3DVolumePrivate14m_textureDepth',
    )

  @m_sliceIndexX.GET
  def _getM_sliceIndexX(self) -> int:
    """
    Reads Qt's data member 'int QCustom3DVolumePrivate::m_sliceIndexX'.
    """
    #  reads the data member int QCustom3DVolumePrivate::m_sliceIndexX
    return self.uglySide.call(
        'ritual_get_22QCustom3DVolumePrivate13m_sliceIndexX',
    )

  @m_sliceIndexY.GET
  def _getM_sliceIndexY(self) -> int:
    """
    Reads Qt's data member 'int QCustom3DVolumePrivate::m_sliceIndexY'.
    """
    #  reads the data member int QCustom3DVolumePrivate::m_sliceIndexY
    return self.uglySide.call(
        'ritual_get_22QCustom3DVolumePrivate13m_sliceIndexY',
    )

  @m_sliceIndexZ.GET
  def _getM_sliceIndexZ(self) -> int:
    """
    Reads Qt's data member 'int QCustom3DVolumePrivate::m_sliceIndexZ'.
    """
    #  reads the data member int QCustom3DVolumePrivate::m_sliceIndexZ
    return self.uglySide.call(
        'ritual_get_22QCustom3DVolumePrivate13m_sliceIndexZ',
    )

  @m_textureFormat.GET
  def _getM_textureFormat(self) -> QImage.Format:
    """
    Reads Qt's data member 'QImage::Format
    QCustom3DVolumePrivate::m_textureFormat'.
    """
    #  reads the data member QImage::Format
    #      QCustom3DVolumePrivate::m_textureFormat
    return QImage.Format(self.uglySide.call(
        'ritual_get_22QCustom3DVolumePrivate15m_textureFormat',
    ))

  @m_colorTable.GET
  def _getM_colorTable(self) -> QList['quint32']:
    """
    Reads Qt's data member 'QList<QRgb> QCustom3DVolumePrivate::m_colorTable'
    in place: what it gives stands for the member itself, and a change made
    through it changes this QCustom3DVolumePrivate. It keeps this object
    alive while it is held.
    """
    #  reads the data member QList<QRgb> QCustom3DVolumePrivate::m_colorTable
    address = self.uglySide.call(
        'ritual_get_22QCustom3DVolumePrivate12m_colorTable',
    )
    return QList['quint32']._cuteInside(address, self)

  @m_textureData.GET
  def _getM_textureData(self) -> Optional[int]:
    """
    Reads Qt's data member 'QList<uchar> *
    QCustom3DVolumePrivate::m_textureData'.
    """
    #  reads the data member QList<uchar> *
    #      QCustom3DVolumePrivate::m_textureData
    return self.uglySide.call(
        'ritual_get_22QCustom3DVolumePrivate13m_textureData',
    )

  @m_alphaMultiplier.GET
  def _getM_alphaMultiplier(self) -> float:
    """
    Reads Qt's data member 'float QCustom3DVolumePrivate::m_alphaMultiplier'.
    """
    #  reads the data member float QCustom3DVolumePrivate::m_alphaMultiplier
    return self.uglySide.call(
        'ritual_get_22QCustom3DVolumePrivate17m_alphaMultiplier',
    )

  @m_preserveOpacity.GET
  def _getM_preserveOpacity(self) -> bool:
    """
    Reads Qt's data member 'bool QCustom3DVolumePrivate::m_preserveOpacity'.
    """
    #  reads the data member bool QCustom3DVolumePrivate::m_preserveOpacity
    return self.uglySide.call(
        'ritual_get_22QCustom3DVolumePrivate17m_preserveOpacity',
    )

  @m_useHighDefShader.GET
  def _getM_useHighDefShader(self) -> bool:
    """
    Reads Qt's data member 'bool QCustom3DVolumePrivate::m_useHighDefShader'.
    """
    #  reads the data member bool QCustom3DVolumePrivate::m_useHighDefShader
    return self.uglySide.call(
        'ritual_get_22QCustom3DVolumePrivate18m_useHighDefShader',
    )

  @m_drawSlices.GET
  def _getM_drawSlices(self) -> bool:
    """
    Reads Qt's data member 'bool QCustom3DVolumePrivate::m_drawSlices'.
    """
    #  reads the data member bool QCustom3DVolumePrivate::m_drawSlices
    return self.uglySide.call(
        'ritual_get_22QCustom3DVolumePrivate12m_drawSlices',
    )

  @m_drawSliceFrames.GET
  def _getM_drawSliceFrames(self) -> bool:
    """
    Reads Qt's data member 'bool QCustom3DVolumePrivate::m_drawSliceFrames'.
    """
    #  reads the data member bool QCustom3DVolumePrivate::m_drawSliceFrames
    return self.uglySide.call(
        'ritual_get_22QCustom3DVolumePrivate17m_drawSliceFrames',
    )

  @m_sliceFrameColor.GET
  def _getM_sliceFrameColor(self) -> QColor:
    """
    Reads Qt's data member 'QColor QCustom3DVolumePrivate::m_sliceFrameColor'
    in place: what it gives stands for the member itself, and a change made
    through it changes this QCustom3DVolumePrivate. It keeps this object
    alive while it is held.
    """
    #  reads the data member QColor QCustom3DVolumePrivate::m_sliceFrameColor
    address = self.uglySide.call(
        'ritual_get_22QCustom3DVolumePrivate17m_sliceFrameColor',
    )
    from ..QtGui import QColor
    return QColor._cuteInside(address, self)

  @m_sliceFrameWidths.GET
  def _getM_sliceFrameWidths(self) -> QVector3D:
    """
    Reads Qt's data member 'QVector3D
    QCustom3DVolumePrivate::m_sliceFrameWidths' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QCustom3DVolumePrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QVector3D
    #      QCustom3DVolumePrivate::m_sliceFrameWidths
    address = self.uglySide.call(
        'ritual_get_22QCustom3DVolumePrivate18m_sliceFrameWidths',
    )
    from ..QtGui import QVector3D
    return QVector3D._cuteInside(address, self)

  @m_sliceFrameGaps.GET
  def _getM_sliceFrameGaps(self) -> QVector3D:
    """
    Reads Qt's data member 'QVector3D
    QCustom3DVolumePrivate::m_sliceFrameGaps' in place: what it gives stands
    for the member itself, and a change made through it changes this
    QCustom3DVolumePrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QVector3D
    #      QCustom3DVolumePrivate::m_sliceFrameGaps
    address = self.uglySide.call(
        'ritual_get_22QCustom3DVolumePrivate16m_sliceFrameGaps',
    )
    from ..QtGui import QVector3D
    return QVector3D._cuteInside(address, self)

  @m_sliceFrameThicknesses.GET
  def _getM_sliceFrameThicknesses(self) -> QVector3D:
    """
    Reads Qt's data member 'QVector3D
    QCustom3DVolumePrivate::m_sliceFrameThicknesses' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QCustom3DVolumePrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QVector3D
    #      QCustom3DVolumePrivate::m_sliceFrameThicknesses
    address = self.uglySide.call(
        'ritual_get_22QCustom3DVolumePrivate23m_sliceFrameThicknesses',
    )
    from ..QtGui import QVector3D
    return QVector3D._cuteInside(address, self)

  @m_dirtyBitsVolume.GET
  def _getM_dirtyBitsVolume(self) -> QCustomVolumeDirtyBitField:
    """
    Reads Qt's data member 'QCustomVolumeDirtyBitField
    QCustom3DVolumePrivate::m_dirtyBitsVolume' in place: what it gives stands
    for the member itself, and a change made through it changes this
    QCustom3DVolumePrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QCustomVolumeDirtyBitField
    #      QCustom3DVolumePrivate::m_dirtyBitsVolume
    address = self.uglySide.call(
        'ritual_get_22QCustom3DVolumePrivate17m_dirtyBitsVolume',
    )
    from . import QCustomVolumeDirtyBitField
    return QCustomVolumeDirtyBitField._cuteInside(address, self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_textureWidth.SET
  def _setM_textureWidth(self, value: int) -> None:
    """
    Writes Qt's data member 'int QCustom3DVolumePrivate::m_textureWidth'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_textureWidth', value, int)
    #  writes the data member int QCustom3DVolumePrivate::m_textureWidth
    self.uglySide.call(
        'ritual_set_22QCustom3DVolumePrivate14m_textureWidth', value,
    )

  @m_textureHeight.SET
  def _setM_textureHeight(self, value: int) -> None:
    """
    Writes Qt's data member 'int QCustom3DVolumePrivate::m_textureHeight'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_textureHeight', value, int)
    #  writes the data member int QCustom3DVolumePrivate::m_textureHeight
    self.uglySide.call(
        'ritual_set_22QCustom3DVolumePrivate15m_textureHeight', value,
    )

  @m_textureDepth.SET
  def _setM_textureDepth(self, value: int) -> None:
    """
    Writes Qt's data member 'int QCustom3DVolumePrivate::m_textureDepth'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_textureDepth', value, int)
    #  writes the data member int QCustom3DVolumePrivate::m_textureDepth
    self.uglySide.call(
        'ritual_set_22QCustom3DVolumePrivate14m_textureDepth', value,
    )

  @m_sliceIndexX.SET
  def _setM_sliceIndexX(self, value: int) -> None:
    """
    Writes Qt's data member 'int QCustom3DVolumePrivate::m_sliceIndexX'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_sliceIndexX', value, int)
    #  writes the data member int QCustom3DVolumePrivate::m_sliceIndexX
    self.uglySide.call(
        'ritual_set_22QCustom3DVolumePrivate13m_sliceIndexX', value,
    )

  @m_sliceIndexY.SET
  def _setM_sliceIndexY(self, value: int) -> None:
    """
    Writes Qt's data member 'int QCustom3DVolumePrivate::m_sliceIndexY'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_sliceIndexY', value, int)
    #  writes the data member int QCustom3DVolumePrivate::m_sliceIndexY
    self.uglySide.call(
        'ritual_set_22QCustom3DVolumePrivate13m_sliceIndexY', value,
    )

  @m_sliceIndexZ.SET
  def _setM_sliceIndexZ(self, value: int) -> None:
    """
    Writes Qt's data member 'int QCustom3DVolumePrivate::m_sliceIndexZ'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_sliceIndexZ', value, int)
    #  writes the data member int QCustom3DVolumePrivate::m_sliceIndexZ
    self.uglySide.call(
        'ritual_set_22QCustom3DVolumePrivate13m_sliceIndexZ', value,
    )

  @m_textureFormat.SET
  def _setM_textureFormat(self, value: QImage.Format) -> None:
    """
    Writes Qt's data member 'QImage::Format
    QCustom3DVolumePrivate::m_textureFormat'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, QImage.Format):
      raise TypeException('m_textureFormat', value, QImage.Format)
    #  writes the data member QImage::Format
    #      QCustom3DVolumePrivate::m_textureFormat
    self.uglySide.call(
        'ritual_set_22QCustom3DVolumePrivate15m_textureFormat', value.value,
    )

  @m_colorTable.SET
  def _setM_colorTable(self, value: QList['quint32']) -> None:
    """
    Writes Qt's data member 'QList<QRgb>
    QCustom3DVolumePrivate::m_colorTable'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList['quint32'](value)
    if not isinstance(value, QList['quint32']):
      raise TypeException('m_colorTable', value, QList['quint32'])
    #  writes the data member QList<QRgb>
    #      QCustom3DVolumePrivate::m_colorTable
    self.uglySide.call(
        'ritual_set_22QCustom3DVolumePrivate12m_colorTable',
        self._valueOf(value),
    )

  @m_alphaMultiplier.SET
  def _setM_alphaMultiplier(self, value: float) -> None:
    """
    Writes Qt's data member 'float
    QCustom3DVolumePrivate::m_alphaMultiplier'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_alphaMultiplier', value, int, float)
    #  writes the data member float QCustom3DVolumePrivate::m_alphaMultiplier
    self.uglySide.call(
        'ritual_set_22QCustom3DVolumePrivate17m_alphaMultiplier', value,
    )

  @m_preserveOpacity.SET
  def _setM_preserveOpacity(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QCustom3DVolumePrivate::m_preserveOpacity'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_preserveOpacity', value, bool)
    #  writes the data member bool QCustom3DVolumePrivate::m_preserveOpacity
    self.uglySide.call(
        'ritual_set_22QCustom3DVolumePrivate17m_preserveOpacity', value,
    )

  @m_useHighDefShader.SET
  def _setM_useHighDefShader(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QCustom3DVolumePrivate::m_useHighDefShader'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_useHighDefShader', value, bool)
    #  writes the data member bool QCustom3DVolumePrivate::m_useHighDefShader
    self.uglySide.call(
        'ritual_set_22QCustom3DVolumePrivate18m_useHighDefShader', value,
    )

  @m_drawSlices.SET
  def _setM_drawSlices(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QCustom3DVolumePrivate::m_drawSlices'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_drawSlices', value, bool)
    #  writes the data member bool QCustom3DVolumePrivate::m_drawSlices
    self.uglySide.call(
        'ritual_set_22QCustom3DVolumePrivate12m_drawSlices', value,
    )

  @m_drawSliceFrames.SET
  def _setM_drawSliceFrames(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QCustom3DVolumePrivate::m_drawSliceFrames'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_drawSliceFrames', value, bool)
    #  writes the data member bool QCustom3DVolumePrivate::m_drawSliceFrames
    self.uglySide.call(
        'ritual_set_22QCustom3DVolumePrivate17m_drawSliceFrames', value,
    )

  @m_sliceFrameColor.SET
  def _setM_sliceFrameColor(self, value: QColor) -> None:
    """
    Writes Qt's data member 'QColor
    QCustom3DVolumePrivate::m_sliceFrameColor'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from ..QtGui import QColor
    if not isinstance(value, QColor):
      raise TypeException('m_sliceFrameColor', value, QColor)
    #  writes the data member QColor
    #      QCustom3DVolumePrivate::m_sliceFrameColor
    self.uglySide.call(
        'ritual_set_22QCustom3DVolumePrivate17m_sliceFrameColor',
        self._valueOf(value),
    )

  @m_sliceFrameWidths.SET
  def _setM_sliceFrameWidths(self, value: QVector3D) -> None:
    """
    Writes Qt's data member 'QVector3D
    QCustom3DVolumePrivate::m_sliceFrameWidths'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from ..QtGui import QVector3D
    if not isinstance(value, QVector3D):
      raise TypeException('m_sliceFrameWidths', value, QVector3D)
    #  writes the data member QVector3D
    #      QCustom3DVolumePrivate::m_sliceFrameWidths
    self.uglySide.call(
        'ritual_set_22QCustom3DVolumePrivate18m_sliceFrameWidths',
        self._valueOf(value),
    )

  @m_sliceFrameGaps.SET
  def _setM_sliceFrameGaps(self, value: QVector3D) -> None:
    """
    Writes Qt's data member 'QVector3D
    QCustom3DVolumePrivate::m_sliceFrameGaps'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from ..QtGui import QVector3D
    if not isinstance(value, QVector3D):
      raise TypeException('m_sliceFrameGaps', value, QVector3D)
    #  writes the data member QVector3D
    #      QCustom3DVolumePrivate::m_sliceFrameGaps
    self.uglySide.call(
        'ritual_set_22QCustom3DVolumePrivate16m_sliceFrameGaps',
        self._valueOf(value),
    )

  @m_sliceFrameThicknesses.SET
  def _setM_sliceFrameThicknesses(self, value: QVector3D) -> None:
    """
    Writes Qt's data member 'QVector3D
    QCustom3DVolumePrivate::m_sliceFrameThicknesses'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from ..QtGui import QVector3D
    if not isinstance(value, QVector3D):
      raise TypeException('m_sliceFrameThicknesses', value, QVector3D)
    #  writes the data member QVector3D
    #      QCustom3DVolumePrivate::m_sliceFrameThicknesses
    self.uglySide.call(
        'ritual_set_22QCustom3DVolumePrivate23m_sliceFrameThicknesses',
        self._valueOf(value),
    )

  @m_dirtyBitsVolume.SET
  def _setM_dirtyBitsVolume(self, value: QCustomVolumeDirtyBitField) -> None:
    """
    Writes Qt's data member 'QCustomVolumeDirtyBitField
    QCustom3DVolumePrivate::m_dirtyBitsVolume'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from . import QCustomVolumeDirtyBitField
    if not isinstance(value, QCustomVolumeDirtyBitField):
      raise TypeException(
          'm_dirtyBitsVolume', value, QCustomVolumeDirtyBitField)
    #  writes the data member QCustomVolumeDirtyBitField
    #      QCustom3DVolumePrivate::m_dirtyBitsVolume
    self.uglySide.call(
        'ritual_set_22QCustom3DVolumePrivate17m_dirtyBitsVolume',
        self._valueOf(value),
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
    'QCustom3DVolumePrivate::QCustom3DVolumePrivate()', which is called at
    the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qcustom3dvolumeprivate.html#QCustom3DVolumePrivate
    """
    #  QCustom3DVolumePrivate::QCustom3DVolumePrivate()
    self._noteCreation(QCustom3DVolumePrivate, lambda: Rituals.callFrom(
        'QtGraphs', 'ritual_ZN22QCustom3DVolumePrivateC1Ev',
    ))

  @overload(
      QVector3D, QVector3D, QQuaternion, int, int, int, int, QImage.Format,
      QList['quint32'],
  )
  @overload(
      QVector3D, QVector3D, QQuaternion, int, int, int, NoneType,
      QImage.Format, QList['quint32'],
  )
  def __init__(
      self,
      position: QVector3D,
      scaling: QVector3D,
      rotation: QQuaternion,
      textureWidth: int,
      textureHeight: int,
      textureDepth: int,
      textureData: Optional[int],
      textureFormat: QImage.Format,
      colorTable: QList['quint32'],
  ) -> None:
    """
    Notes what was given, for Qt's
    'QCustom3DVolumePrivate::QCustom3DVolumePrivate(QVector3D position,
    QVector3D scaling, const QQuaternion &rotation, int textureWidth, int
    textureHeight, int textureDepth, QList<uchar> *textureData,
    QImage::Format textureFormat, const QList<QRgb> &colorTable)', which is
    called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qcustom3dvolumeprivate.html#QCustom3DVolumePrivate

    Parameters
    ----------

    position : QVector3D
      Passed on as a value: Qt reads the C++ QVector3D, which stays Python's
      own.

    scaling : QVector3D
      Passed on as a value: Qt reads the C++ QVector3D, which stays Python's
      own.

    rotation : QQuaternion
      Passed on as a value: Qt reads the C++ QQuaternion, which stays
      Python's own.

    textureWidth : int
      Passed on as it is.

    textureHeight : int
      Passed on as it is.

    textureDepth : int
      Passed on as it is.

    textureData : Optional[int]
      The address of a 'QList<uchar>', which no cute class stands for, as a
      number: an int, passed on as it is. None is passed on as no address.

    textureFormat : QImage.Format
      Passed on as its number.

    colorTable : QList['quint32']
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.
    """
    #  QCustom3DVolumePrivate::QCustom3DVolumePrivate(QVector3D position,
    #      QVector3D scaling, const QQuaternion &rotation, int textureWidth,
    #      int textureHeight, int textureDepth, QList<uchar> *textureData,
    #      QImage::Format textureFormat, const QList<QRgb> &colorTable)
    self._noteCreation(QCustom3DVolumePrivate, lambda: Rituals.callFrom(
        'QtGraphs',
        'ritual_ZN22QCustom3DVolumePrivateC1E9QVector3DS0_RK11QQuaternionii'
        'iP5QListIhEN6QImage6FormatERKS4_IjE',
        self._valueOf(position), self._valueOf(scaling),
        self._valueOf(rotation), textureWidth, textureHeight, textureDepth,
        textureData, textureFormat.value, self._valueOf(colorTable),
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

  def q_func(self) -> Optional[QCustom3DVolume]:
    """
    Calls Qt's 'QCustom3DVolume *QCustom3DVolumePrivate::q_func()'.

    Qt's own words: https://doc.qt.io/qt-6/qcustom3dvolumeprivate.html#q_func

    Returns
    -------

    Optional[QCustom3DVolume]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QCustom3DVolume *QCustom3DVolumePrivate::q_func()
    address = self.uglySide.call(
        'ritual_ZN22QCustom3DVolumePrivate6q_funcEv',
    )
    from . import QCustom3DVolume
    return QCustom3DVolume._cuteAt(address)

  def resetDirtyBits(self) -> None:
    """
    Calls Qt's 'void QCustom3DVolumePrivate::resetDirtyBits()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcustom3dvolumeprivate.html#resetDirtyBits
    """
    #  void QCustom3DVolumePrivate::resetDirtyBits()
    self.uglySide.call('ritual_ZN22QCustom3DVolumePrivate14resetDirtyBitsEv')

  @overload(int)
  def multipliedAlphaValue(self, alpha: int) -> int:
    """
    Calls Qt's 'int QCustom3DVolumePrivate::multipliedAlphaValue(int alpha)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcustom3dvolumeprivate.html#multipliedAlphaValue

    Parameters
    ----------

    alpha : int
      Passed on as it is.
    """
    #  int QCustom3DVolumePrivate::multipliedAlphaValue(int alpha)
    return self.uglySide.call(
        'ritual_ZN22QCustom3DVolumePrivate20multipliedAlphaValueEi', alpha,
    )

  @staticmethod
  def renderSlice(*__, **_) -> Never:
    """
    Qt's 'QImage QCustom3DVolumePrivate::renderSlice(Qt::Axis axis, int
    index)': Qt's library has no name for it, and its code in Qt's source
    does not compile apart from its file: use of undeclared identifier
    'QGraphs3DCustomVolumeRenderSlice'.
    """
    raise NotImplementedError(
        "'QCustom3DVolumePrivate.renderSlice' has no cute function yet. "
        "Qt's 'QImage QCustom3DVolumePrivate::renderSlice(Qt::Axis axis, "
        "int index)': Qt's library has no name for it, and its code in Qt's "
        "source does not compile apart from its file: use of undeclared "
        "identifier 'QGraphs3DCustomVolumeRenderSlice'.")
