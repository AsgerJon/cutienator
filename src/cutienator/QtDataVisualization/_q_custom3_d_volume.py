"""
QCustom3DVolume binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtDataVisualization/qcustom3dvolume.h, Qt 6.12.0. Changes made here are
#  lost, save 'setSubTextureData', '_cuteSliceFits', written by hand on
#  2026-12-18, and 'setTextureData', '__init__', 'renderSlice',
#  '_cuteTextureFits', '_cuteTextureNeed', '_cuteSliceNeed',
#  '_cuteImageFits', written by hand on 2026-12-22, and 'textureData',
#  'createTextureData', '_cuteImagesFit', written by hand on 2026-12-22, and
#  kept by hand; see bin/dev_tooling/by_hand.txt.
from __future__ import annotations

import ctypes
from typing import TYPE_CHECKING

from worktoy.dispatch import overload

from ..cute import CuteMixin, WAIT
from ..occult import Rituals
from ..QtCore import Qt, QList, QObject
from ..QtGui import QImage
from . import QCustom3DItem

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QMetaObject
  from ..QtGui import QColor, QQuaternion, QVector3D
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QColor = WAIT['QColor']
  QQuaternion = WAIT['QQuaternion']
  QVector3D = WAIT['QVector3D']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QCustom3DVolume(QCustom3DItem):
  """
  The cute side of Qt's QCustom3DVolume: a plain Python object standing in
  front of one C++ QCustom3DVolume.

  It is built on the cute 'QCustom3DItem', as Qt's QCustom3DVolume is built
  on Qt's QCustom3DItem, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QCustom3DVolume that has a ritual and that Python
  can call so far, 62 names in all: 'metaObject', 'tr', 'setTextureWidth',
  'textureWidth', 'setTextureHeight', 'textureHeight', 'setTextureDepth',
  'textureDepth', 'setTextureDimensions', 'textureDataWidth',
  'setSliceIndexX', 'sliceIndexX', 'setSliceIndexY', 'sliceIndexY',
  'setSliceIndexZ', 'sliceIndexZ', 'setSliceIndices', 'setColorTable',
  'colorTable', 'setTextureData', 'createTextureData', 'textureData',
  'setSubTextureData', 'setTextureFormat', 'textureFormat',
  'setAlphaMultiplier', 'alphaMultiplier', 'setPreserveOpacity',
  'preserveOpacity', 'setUseHighDefShader', 'useHighDefShader',
  'setDrawSlices', 'drawSlices', 'setDrawSliceFrames', 'drawSliceFrames',
  'setSliceFrameColor', 'sliceFrameColor', 'setSliceFrameWidths',
  'sliceFrameWidths', 'setSliceFrameGaps', 'sliceFrameGaps',
  'setSliceFrameThicknesses', 'sliceFrameThicknesses', 'renderSlice',
  'textureWidthChanged', 'textureHeightChanged', 'textureDepthChanged',
  'sliceIndexXChanged', 'sliceIndexYChanged', 'sliceIndexZChanged',
  'colorTableChanged', 'textureDataChanged', 'textureFormatChanged',
  'alphaMultiplierChanged', 'preserveOpacityChanged',
  'useHighDefShaderChanged', 'drawSlicesChanged', 'drawSliceFramesChanged',
  'sliceFrameColorChanged', 'sliceFrameWidthsChanged',
  'sliceFrameGapsChanged', 'sliceFrameThicknessesChanged'. It can be made
  from Python, in 2 ways; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *QCustom3DVolume::qt_metacast(const char *a0)': one of Qt's
    own inner workings.
  - Qt's 'int QCustom3DVolume::qt_metacall(QMetaObject::Call a0, int a1, void
    **a2)': one of Qt's own inner workings.
  - Qt's 'QCustom3DVolume::~QCustom3DVolume()': the destructor: Python never
    removes a C++ QCustom3DVolume.

  What has no ritual
  ------------------

  6 of the 74 functions Qt declares: 4 not a gap; 2 forbidden.

  What to expect
  --------------

  - The C++ QCustom3DVolume is created by 'QCustom3DVolume(...)' at once, as
    Qt watches it from then on.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QCustom3DVolume.
  - Qt tells when it has removed the C++ QCustom3DVolume. Every call on the
    cute object, and every use of it as an argument, then raises
    'RuntimeError', and nothing reaches C++.
  """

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
    Calls Qt's 'QString QCustom3DVolume::tr(const char *s, const char *c, int
    n)'.

    Qt's own words: https://doc.qt.io/qt-6/qcustom3dvolume.html#tr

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
    #  QString QCustom3DVolume::tr(const char *s, const char *c, int n)
    return Rituals.callFrom(
        'QtDataVisualization', 'ritual_ZN15QCustom3DVolume2trEPKcS1_i',
        CuteMixin._bytesOf(s), CuteMixin._bytesOf(c), n,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QCustom3DVolume'
  #  The part of Qt it is of, as another part has a class of its name too.
  __qt_part__ = 'QtDataVisualization'
  #  The signals Qt declares in QCustom3DVolume, by name; 'MetaCute' makes
  #  each a 'Signal'.
  __qt_signals__ = (
      'textureWidthChanged', 'textureHeightChanged', 'textureDepthChanged',
      'sliceIndexXChanged', 'sliceIndexYChanged', 'sliceIndexZChanged',
      'colorTableChanged', 'textureDataChanged', 'textureFormatChanged',
      'alphaMultiplierChanged', 'preserveOpacityChanged',
      'useHighDefShaderChanged', 'drawSlicesChanged',
      'drawSliceFramesChanged', 'sliceFrameColorChanged',
      'sliceFrameWidthsChanged', 'sliceFrameGapsChanged',
      'sliceFrameThicknessesChanged',
  )

  #  A C++ QCustom3DVolume Python makes is of a Cute++ class, in which Python
  #  can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QCustom3DVolume'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def metaObject(self) -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject *QCustom3DVolume::metaObject() const'.

    Qt's own words: https://doc.qt.io/qt-6/qcustom3dvolume.html#metaObject

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *QCustom3DVolume::metaObject() const
    address = self.uglySide.call('ritual_ZNK15QCustom3DVolume10metaObjectEv')
    from ..QtCore import QMetaObject
    return QMetaObject._cuteAt(address)

  def textureWidth(self) -> int:
    """
    Calls Qt's 'int QCustom3DVolume::textureWidth() const'.

    Qt's own words: https://doc.qt.io/qt-6/qcustom3dvolume.html#textureWidth
    """
    #  int QCustom3DVolume::textureWidth() const
    return self.uglySide.call('ritual_ZNK15QCustom3DVolume12textureWidthEv')

  def textureHeight(self) -> int:
    """
    Calls Qt's 'int QCustom3DVolume::textureHeight() const'.

    Qt's own words: https://doc.qt.io/qt-6/qcustom3dvolume.html#textureHeight
    """
    #  int QCustom3DVolume::textureHeight() const
    return self.uglySide.call('ritual_ZNK15QCustom3DVolume13textureHeightEv')

  def textureDepth(self) -> int:
    """
    Calls Qt's 'int QCustom3DVolume::textureDepth() const'.

    Qt's own words: https://doc.qt.io/qt-6/qcustom3dvolume.html#textureDepth
    """
    #  int QCustom3DVolume::textureDepth() const
    return self.uglySide.call('ritual_ZNK15QCustom3DVolume12textureDepthEv')

  def textureDataWidth(self) -> int:
    """
    Calls Qt's 'int QCustom3DVolume::textureDataWidth() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcustom3dvolume.html#textureDataWidth
    """
    #  int QCustom3DVolume::textureDataWidth() const
    return self.uglySide.call(
        'ritual_ZNK15QCustom3DVolume16textureDataWidthEv',
    )

  def sliceIndexX(self) -> int:
    """
    Calls Qt's 'int QCustom3DVolume::sliceIndexX() const'.

    Qt's own words: https://doc.qt.io/qt-6/qcustom3dvolume.html#sliceIndexX
    """
    #  int QCustom3DVolume::sliceIndexX() const
    return self.uglySide.call('ritual_ZNK15QCustom3DVolume11sliceIndexXEv')

  def sliceIndexY(self) -> int:
    """
    Calls Qt's 'int QCustom3DVolume::sliceIndexY() const'.

    Qt's own words: https://doc.qt.io/qt-6/qcustom3dvolume.html#sliceIndexY
    """
    #  int QCustom3DVolume::sliceIndexY() const
    return self.uglySide.call('ritual_ZNK15QCustom3DVolume11sliceIndexYEv')

  def sliceIndexZ(self) -> int:
    """
    Calls Qt's 'int QCustom3DVolume::sliceIndexZ() const'.

    Qt's own words: https://doc.qt.io/qt-6/qcustom3dvolume.html#sliceIndexZ
    """
    #  int QCustom3DVolume::sliceIndexZ() const
    return self.uglySide.call('ritual_ZNK15QCustom3DVolume11sliceIndexZEv')

  def colorTable(self) -> QList['quint32']:
    """
    Calls Qt's 'QList<QRgb> QCustom3DVolume::colorTable() const'.

    Qt's own words: https://doc.qt.io/qt-6/qcustom3dvolume.html#colorTable

    Returns
    -------

    QList['quint32']
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QList<QRgb> QCustom3DVolume::colorTable() const
    address = self.uglySide.call('ritual_ZNK15QCustom3DVolume10colorTableEv')
    return QList['quint32']._cuteOwning(address)

  def textureData(self) -> Optional[bytes]:
    """
    Calls Qt's 'QList<uchar> *QCustom3DVolume::textureData() const'.

    Qt's own words: https://doc.qt.io/qt-6/qcustom3dvolume.html#textureData

    Returns
    -------

    Optional[bytes]
      A copy of the bytes of the texture; None for a volume with no data.
    """
    #  QList<uchar> *QCustom3DVolume::textureData() const
    held = self.uglySide.call('ritual_ZNK15QCustom3DVolume11textureDataEv')
    if held is None:
      return None
    size = Rituals.callFrom('QtCore', 'ritual_list_size_quint8', held)
    if not size:
      return b''
    first = Rituals.callFrom('QtCore', 'ritual_cute_list_data_quint8', held)
    return bytes((ctypes.c_ubyte * size).from_address(first))

  def textureFormat(self) -> QImage.Format:
    """
    Calls Qt's 'QImage::Format QCustom3DVolume::textureFormat() const'.

    Qt's own words: https://doc.qt.io/qt-6/qcustom3dvolume.html#textureFormat

    Returns
    -------

    QImage.Format
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that 'QImage.Format(number)'
      gives.
    """
    #  QImage::Format QCustom3DVolume::textureFormat() const
    return QImage.Format(self.uglySide.call(
        'ritual_ZNK15QCustom3DVolume13textureFormatEv',
    ))

  def alphaMultiplier(self) -> float:
    """
    Calls Qt's 'float QCustom3DVolume::alphaMultiplier() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcustom3dvolume.html#alphaMultiplier
    """
    #  float QCustom3DVolume::alphaMultiplier() const
    return self.uglySide.call(
        'ritual_ZNK15QCustom3DVolume15alphaMultiplierEv',
    )

  def preserveOpacity(self) -> bool:
    """
    Calls Qt's 'bool QCustom3DVolume::preserveOpacity() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcustom3dvolume.html#preserveOpacity
    """
    #  bool QCustom3DVolume::preserveOpacity() const
    return self.uglySide.call(
        'ritual_ZNK15QCustom3DVolume15preserveOpacityEv',
    )

  def useHighDefShader(self) -> bool:
    """
    Calls Qt's 'bool QCustom3DVolume::useHighDefShader() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcustom3dvolume.html#useHighDefShader
    """
    #  bool QCustom3DVolume::useHighDefShader() const
    return self.uglySide.call(
        'ritual_ZNK15QCustom3DVolume16useHighDefShaderEv',
    )

  def drawSlices(self) -> bool:
    """
    Calls Qt's 'bool QCustom3DVolume::drawSlices() const'.

    Qt's own words: https://doc.qt.io/qt-6/qcustom3dvolume.html#drawSlices
    """
    #  bool QCustom3DVolume::drawSlices() const
    return self.uglySide.call('ritual_ZNK15QCustom3DVolume10drawSlicesEv')

  def drawSliceFrames(self) -> bool:
    """
    Calls Qt's 'bool QCustom3DVolume::drawSliceFrames() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcustom3dvolume.html#drawSliceFrames
    """
    #  bool QCustom3DVolume::drawSliceFrames() const
    return self.uglySide.call(
        'ritual_ZNK15QCustom3DVolume15drawSliceFramesEv',
    )

  def sliceFrameColor(self) -> QColor:
    """
    Calls Qt's 'QColor QCustom3DVolume::sliceFrameColor() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcustom3dvolume.html#sliceFrameColor

    Returns
    -------

    QColor
      A new cute QColor around the copy Qt gave back. Python owns it.
    """
    #  QColor QCustom3DVolume::sliceFrameColor() const
    address = self.uglySide.call(
        'ritual_ZNK15QCustom3DVolume15sliceFrameColorEv',
    )
    from ..QtGui import QColor
    return QColor._cuteOwning(address)

  def sliceFrameWidths(self) -> QVector3D:
    """
    Calls Qt's 'QVector3D QCustom3DVolume::sliceFrameWidths() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcustom3dvolume.html#sliceFrameWidths

    Returns
    -------

    QVector3D
      A new cute QVector3D around the copy Qt gave back. Python owns it.
    """
    #  QVector3D QCustom3DVolume::sliceFrameWidths() const
    address = self.uglySide.call(
        'ritual_ZNK15QCustom3DVolume16sliceFrameWidthsEv',
    )
    from ..QtGui import QVector3D
    return QVector3D._cuteOwning(address)

  def sliceFrameGaps(self) -> QVector3D:
    """
    Calls Qt's 'QVector3D QCustom3DVolume::sliceFrameGaps() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcustom3dvolume.html#sliceFrameGaps

    Returns
    -------

    QVector3D
      A new cute QVector3D around the copy Qt gave back. Python owns it.
    """
    #  QVector3D QCustom3DVolume::sliceFrameGaps() const
    address = self.uglySide.call(
        'ritual_ZNK15QCustom3DVolume14sliceFrameGapsEv',
    )
    from ..QtGui import QVector3D
    return QVector3D._cuteOwning(address)

  def sliceFrameThicknesses(self) -> QVector3D:
    """
    Calls Qt's 'QVector3D QCustom3DVolume::sliceFrameThicknesses() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcustom3dvolume.html#sliceFrameThicknesses

    Returns
    -------

    QVector3D
      A new cute QVector3D around the copy Qt gave back. Python owns it.
    """
    #  QVector3D QCustom3DVolume::sliceFrameThicknesses() const
    address = self.uglySide.call(
        'ritual_ZNK15QCustom3DVolume21sliceFrameThicknessesEv',
    )
    from ..QtGui import QVector3D
    return QVector3D._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(int)
  def setTextureWidth(self, value: int) -> None:
    """
    Calls Qt's 'void QCustom3DVolume::setTextureWidth(int value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcustom3dvolume.html#setTextureWidth

    Parameters
    ----------

    value : int
      Passed on as it is.
    """
    #  void QCustom3DVolume::setTextureWidth(int value)
    self.uglySide.call(
        'ritual_ZN15QCustom3DVolume15setTextureWidthEi', value,
    )

  @overload(int)
  def setTextureHeight(self, value: int) -> None:
    """
    Calls Qt's 'void QCustom3DVolume::setTextureHeight(int value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcustom3dvolume.html#setTextureHeight

    Parameters
    ----------

    value : int
      Passed on as it is.
    """
    #  void QCustom3DVolume::setTextureHeight(int value)
    self.uglySide.call(
        'ritual_ZN15QCustom3DVolume16setTextureHeightEi', value,
    )

  @overload(int)
  def setTextureDepth(self, value: int) -> None:
    """
    Calls Qt's 'void QCustom3DVolume::setTextureDepth(int value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcustom3dvolume.html#setTextureDepth

    Parameters
    ----------

    value : int
      Passed on as it is.
    """
    #  void QCustom3DVolume::setTextureDepth(int value)
    self.uglySide.call(
        'ritual_ZN15QCustom3DVolume15setTextureDepthEi', value,
    )

  @overload(int, int, int)
  def setTextureDimensions(
      self,
      width: int,
      height: int,
      depth: int,
  ) -> None:
    """
    Calls Qt's 'void QCustom3DVolume::setTextureDimensions(int width, int
    height, int depth)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcustom3dvolume.html#setTextureDimensions

    Parameters
    ----------

    width : int
      Passed on as it is.

    height : int
      Passed on as it is.

    depth : int
      Passed on as it is.
    """
    #  void QCustom3DVolume::setTextureDimensions(int width, int height, int
    #      depth)
    self.uglySide.call(
        'ritual_ZN15QCustom3DVolume20setTextureDimensionsEiii',
        width, height, depth,
    )

  @overload(int)
  def setSliceIndexX(self, value: int) -> None:
    """
    Calls Qt's 'void QCustom3DVolume::setSliceIndexX(int value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcustom3dvolume.html#setSliceIndexX

    Parameters
    ----------

    value : int
      Passed on as it is.
    """
    #  void QCustom3DVolume::setSliceIndexX(int value)
    self.uglySide.call('ritual_ZN15QCustom3DVolume14setSliceIndexXEi', value)

  @overload(int)
  def setSliceIndexY(self, value: int) -> None:
    """
    Calls Qt's 'void QCustom3DVolume::setSliceIndexY(int value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcustom3dvolume.html#setSliceIndexY

    Parameters
    ----------

    value : int
      Passed on as it is.
    """
    #  void QCustom3DVolume::setSliceIndexY(int value)
    self.uglySide.call('ritual_ZN15QCustom3DVolume14setSliceIndexYEi', value)

  @overload(int)
  def setSliceIndexZ(self, value: int) -> None:
    """
    Calls Qt's 'void QCustom3DVolume::setSliceIndexZ(int value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcustom3dvolume.html#setSliceIndexZ

    Parameters
    ----------

    value : int
      Passed on as it is.
    """
    #  void QCustom3DVolume::setSliceIndexZ(int value)
    self.uglySide.call('ritual_ZN15QCustom3DVolume14setSliceIndexZEi', value)

  @overload(int, int, int)
  def setSliceIndices(self, x: int, y: int, z: int) -> None:
    """
    Calls Qt's 'void QCustom3DVolume::setSliceIndices(int x, int y, int z)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcustom3dvolume.html#setSliceIndices

    Parameters
    ----------

    x : int
      Passed on as it is.

    y : int
      Passed on as it is.

    z : int
      Passed on as it is.
    """
    #  void QCustom3DVolume::setSliceIndices(int x, int y, int z)
    self.uglySide.call(
        'ritual_ZN15QCustom3DVolume15setSliceIndicesEiii', x, y, z,
    )

  @overload(QList['quint32'])
  def setColorTable(self, colors: QList['quint32']) -> None:
    """
    Calls Qt's 'void QCustom3DVolume::setColorTable(const QList<QRgb>
    &colors)'.

    Qt's own words: https://doc.qt.io/qt-6/qcustom3dvolume.html#setColorTable

    Parameters
    ----------

    colors : QList['quint32']
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.
    """
    #  void QCustom3DVolume::setColorTable(const QList<QRgb> &colors)
    self.uglySide.call(
        'ritual_ZN15QCustom3DVolume13setColorTableERK5QListIjE',
        self._valueOf(colors),
    )

  @overload(object)
  def setTextureData(self, data: Optional[Any]) -> None:
    """
    Calls Qt's 'void QCustom3DVolume::setTextureData(QList<uchar> *data)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcustom3dvolume.html#setTextureData

    Parameters
    ----------

    data : Optional[Any]
      The bytes of the texture, as many as 'textureDataWidth',
      'textureHeight' and 'textureDepth' multiplied: any object with the
      buffer protocol, as bytes, a bytearray or an array of numpy, a list or
      tuple of numbers from 0 to 255, or a 'QList['uchar']'. Qt is given a
      new list of its own holding them, so what is handed over stays the
      program's. None is passed on as no data.

    Raises
    ------

    TypeException
      'data' holds no bytes, as an int, which is no address here.

    TypeError
      A list or tuple of Python holds something else than numbers.

    ValueError
      A number of a list or tuple is no byte.
    """
    #  void QCustom3DVolume::setTextureData(QList<uchar> *data)
    self.uglySide.call(
        'ritual_ZN15QCustom3DVolume14setTextureDataEP5QListIhE',
        QList._bytesToOwn(data, 'QCustom3DVolume::setTextureData'),
    )

  @overload(Qt.Axis, int, QImage)
  def setSubTextureData(
      self,
      axis: Qt.Axis,
      index: int,
      image: QImage,
  ) -> None:
    """
    Calls Qt's 'void QCustom3DVolume::setSubTextureData(Qt::Axis axis, int
    index, const QImage &image)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcustom3dvolume.html#setSubTextureData

    Parameters
    ----------

    axis : Qt.Axis
      Passed on as its number.

    index : int
      Passed on as it is.

    image : QImage
      Passed on as a value: Qt reads the C++ QImage, which stays Python's
      own.

    Raises
    ------

    ValueError
      The volume has no texture data, or less than its sizes say, which Qt
      reads and writes without a look, or the image holds fewer bytes than
      Qt copies out of it; see '_cuteImageFits'.
    """
    #  void QCustom3DVolume::setSubTextureData(Qt::Axis axis, int index,
    #      const QImage &image)
    self._cuteTextureFits('QCustom3DVolume::setSubTextureData')
    self._cuteImageFits(axis, image)
    self.uglySide.call(
        'ritual_ZN15QCustom3DVolume17setSubTextureDataEN2Qt4AxisEiRK6QImage',
        axis.value, index, self._valueOf(image),
    )

  @overload(Qt.Axis, int, object)
  def setSubTextureData(
      self,
      axis: Qt.Axis,
      index: int,
      data: object,
  ) -> None:
    """
    Calls Qt's 'void QCustom3DVolume::setSubTextureData(Qt::Axis axis, int
    index, const uchar *data)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcustom3dvolume.html#setSubTextureData

    Parameters
    ----------

    axis : Qt.Axis
      Passed on as its number.

    index : int
      Passed on as it is.

    data : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array, of at least the bytes of one
      slice along the axis: of the texture's width and height for
      Qt.Axis.ZAxis, of its width and depth for Qt.Axis.YAxis, of its height
      and depth for Qt.Axis.XAxis: Qt reads so many there without a look, and
      a smaller one is refused. Qt is handed where it begins. A list or tuple
      of numbers is made into numbers as C has them for the call. An int is
      taken as an address and passed on as it is, as in C++. None is taken,
      and Qt then does nothing.

    Raises
    ------

    ValueError
      The volume has no texture data, or less than its sizes say, which Qt
      reads without a look, or the memory holds fewer bytes than a slice
      along the axis, which Qt copies.
    """
    #  void QCustom3DVolume::setSubTextureData(Qt::Axis axis, int index,
    #      const uchar *data)
    data = self._memoryOf(data, ctypes.c_ubyte, False)
    self._cuteSliceFits(axis, data)
    self.uglySide.call(
        'ritual_ZN15QCustom3DVolume17setSubTextureDataEN2Qt4AxisEiPKh',
        axis.value, index, data[0],
    )

  @overload(QImage.Format)
  def setTextureFormat(self, format: QImage.Format) -> None:
    """
    Calls Qt's 'void QCustom3DVolume::setTextureFormat(QImage::Format
    format)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcustom3dvolume.html#setTextureFormat

    Parameters
    ----------

    format : QImage.Format
      Passed on as its number.
    """
    #  void QCustom3DVolume::setTextureFormat(QImage::Format format)
    self.uglySide.call(
        'ritual_ZN15QCustom3DVolume16setTextureFormatEN6QImage6FormatE',
        format.value,
    )

  @overload(float)
  def setAlphaMultiplier(self, mult: float) -> None:
    """
    Calls Qt's 'void QCustom3DVolume::setAlphaMultiplier(float mult)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcustom3dvolume.html#setAlphaMultiplier

    Parameters
    ----------

    mult : float
      Passed on as it is.
    """
    #  void QCustom3DVolume::setAlphaMultiplier(float mult)
    self.uglySide.call(
        'ritual_ZN15QCustom3DVolume18setAlphaMultiplierEf', mult,
    )

  @overload(bool)
  def setPreserveOpacity(self, enable: bool) -> None:
    """
    Calls Qt's 'void QCustom3DVolume::setPreserveOpacity(bool enable)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcustom3dvolume.html#setPreserveOpacity

    Parameters
    ----------

    enable : bool
      Passed on as it is.
    """
    #  void QCustom3DVolume::setPreserveOpacity(bool enable)
    self.uglySide.call(
        'ritual_ZN15QCustom3DVolume18setPreserveOpacityEb', enable,
    )

  @overload(bool)
  def setUseHighDefShader(self, enable: bool) -> None:
    """
    Calls Qt's 'void QCustom3DVolume::setUseHighDefShader(bool enable)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcustom3dvolume.html#setUseHighDefShader

    Parameters
    ----------

    enable : bool
      Passed on as it is.
    """
    #  void QCustom3DVolume::setUseHighDefShader(bool enable)
    self.uglySide.call(
        'ritual_ZN15QCustom3DVolume19setUseHighDefShaderEb', enable,
    )

  @overload(bool)
  def setDrawSlices(self, enable: bool) -> None:
    """
    Calls Qt's 'void QCustom3DVolume::setDrawSlices(bool enable)'.

    Qt's own words: https://doc.qt.io/qt-6/qcustom3dvolume.html#setDrawSlices

    Parameters
    ----------

    enable : bool
      Passed on as it is.
    """
    #  void QCustom3DVolume::setDrawSlices(bool enable)
    self.uglySide.call('ritual_ZN15QCustom3DVolume13setDrawSlicesEb', enable)

  @overload(bool)
  def setDrawSliceFrames(self, enable: bool) -> None:
    """
    Calls Qt's 'void QCustom3DVolume::setDrawSliceFrames(bool enable)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcustom3dvolume.html#setDrawSliceFrames

    Parameters
    ----------

    enable : bool
      Passed on as it is.
    """
    #  void QCustom3DVolume::setDrawSliceFrames(bool enable)
    self.uglySide.call(
        'ritual_ZN15QCustom3DVolume18setDrawSliceFramesEb', enable,
    )

  @overload(QColor)
  def setSliceFrameColor(self, color: QColor) -> None:
    """
    Calls Qt's 'void QCustom3DVolume::setSliceFrameColor(const QColor
    &color)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcustom3dvolume.html#setSliceFrameColor

    Parameters
    ----------

    color : QColor
      Passed on as a value: Qt reads the C++ QColor, which stays Python's
      own.
    """
    #  void QCustom3DVolume::setSliceFrameColor(const QColor &color)
    self.uglySide.call(
        'ritual_ZN15QCustom3DVolume18setSliceFrameColorERK6QColor',
        self._valueOf(color),
    )

  @overload(QVector3D)
  def setSliceFrameWidths(self, values: QVector3D) -> None:
    """
    Calls Qt's 'void QCustom3DVolume::setSliceFrameWidths(const QVector3D
    &values)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcustom3dvolume.html#setSliceFrameWidths

    Parameters
    ----------

    values : QVector3D
      Passed on as a value: Qt reads the C++ QVector3D, which stays Python's
      own.
    """
    #  void QCustom3DVolume::setSliceFrameWidths(const QVector3D &values)
    self.uglySide.call(
        'ritual_ZN15QCustom3DVolume19setSliceFrameWidthsERK9QVector3D',
        self._valueOf(values),
    )

  @overload(QVector3D)
  def setSliceFrameGaps(self, values: QVector3D) -> None:
    """
    Calls Qt's 'void QCustom3DVolume::setSliceFrameGaps(const QVector3D
    &values)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcustom3dvolume.html#setSliceFrameGaps

    Parameters
    ----------

    values : QVector3D
      Passed on as a value: Qt reads the C++ QVector3D, which stays Python's
      own.
    """
    #  void QCustom3DVolume::setSliceFrameGaps(const QVector3D &values)
    self.uglySide.call(
        'ritual_ZN15QCustom3DVolume17setSliceFrameGapsERK9QVector3D',
        self._valueOf(values),
    )

  @overload(QVector3D)
  def setSliceFrameThicknesses(self, values: QVector3D) -> None:
    """
    Calls Qt's 'void QCustom3DVolume::setSliceFrameThicknesses(const
    QVector3D &values)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcustom3dvolume.html#setSliceFrameThicknesses

    Parameters
    ----------

    values : QVector3D
      Passed on as a value: Qt reads the C++ QVector3D, which stays Python's
      own.
    """
    #  void QCustom3DVolume::setSliceFrameThicknesses(const QVector3D
    #      &values)
    self.uglySide.call(
        'ritual_ZN15QCustom3DVolume24setSliceFrameThicknessesERK9QVector3D',
        self._valueOf(values),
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
  @overload(QObject)
  @overload(NoneType)
  def __init__(self, parent: Optional[QObject] = None) -> None:
    """
    Calls Qt's 'QCustom3DVolume::QCustom3DVolume(QObject *parent)' at once:
    Qt watches the object from then on.

    Qt's own words:
    https://doc.qt.io/qt-6/qcustom3dvolume.html#QCustom3DVolume

    Parameters
    ----------

    parent : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.
    """
    #  QCustom3DVolume::QCustom3DVolume(QObject *parent)
    self._noteCreation(QCustom3DVolume, lambda: Rituals.callFrom(
        'QtDataVisualization', 'ritual_ZN15QCustom3DVolumeC1EP7QObject',
        self._addressOf(parent),
    ))

  @overload(
      QVector3D, QVector3D, QQuaternion, int, int, int, object,
      QImage.Format, QList['quint32'],
  )
  @overload(
      QVector3D, QVector3D, QQuaternion, int, int, int, object,
      QImage.Format, QList['quint32'], QObject,
  )
  @overload(
      QVector3D, QVector3D, QQuaternion, int, int, int, object,
      QImage.Format, QList['quint32'], NoneType,
  )
  def __init__(
      self,
      position: QVector3D,
      scaling: QVector3D,
      rotation: QQuaternion,
      textureWidth: int,
      textureHeight: int,
      textureDepth: int,
      textureData: Optional[Any],
      textureFormat: QImage.Format,
      colorTable: QList['quint32'],
      parent: Optional[QObject] = None,
  ) -> None:
    """
    Calls Qt's 'QCustom3DVolume::QCustom3DVolume(const QVector3D &position,
    const QVector3D &scaling, const QQuaternion &rotation, int textureWidth,
    int textureHeight, int textureDepth, QList<uchar> *textureData,
    QImage::Format textureFormat, const QList<QRgb> &colorTable, QObject
    *parent)' at once: Qt watches the object from then on.

    Qt's own words:
    https://doc.qt.io/qt-6/qcustom3dvolume.html#QCustom3DVolume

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

    textureData : Optional[Any]
      The bytes of the texture, as many as 'textureDataWidth',
      'textureHeight' and 'textureDepth' multiplied: any object with the
      buffer protocol, as bytes, a bytearray or an array of numpy, a list or
      tuple of numbers from 0 to 255, or a 'QList['uchar']'. Qt is given a
      new list of its own holding them, so what is handed over stays the
      program's. None is passed on as no data.

    textureFormat : QImage.Format
      Passed on as its number.

    colorTable : QList['quint32']
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.

    parent : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.

    Raises
    ------

    TypeException
      'textureData' holds no bytes, as an int, which is no address here.

    TypeError
      A list or tuple of Python holds something else than numbers.

    ValueError
      A number of a list or tuple is no byte, or the bytes are fewer than
      the sizes say.
    """
    #  QCustom3DVolume::QCustom3DVolume(const QVector3D &position, const
    #      QVector3D &scaling, const QQuaternion &rotation, int textureWidth,
    #      int textureHeight, int textureDepth, QList<uchar> *textureData,
    #      QImage::Format textureFormat, const QList<QRgb> &colorTable,
    #      QObject *parent)
    data = QList._bytesToOwn(
        textureData, 'QCustom3DVolume::QCustom3DVolume',
        self._cuteTextureNeed(
            textureWidth, textureHeight, textureDepth, textureFormat))
    self._noteCreation(QCustom3DVolume, lambda: Rituals.callFrom(
        'QtDataVisualization',
        'ritual_ZN15QCustom3DVolumeC1ERK9QVector3DS2_RK11QQuaternioniiiP5QL'
        'istIhEN6QImage6FormatERKS6_IjEP7QObject',
        self._valueOf(position), self._valueOf(scaling),
        self._valueOf(rotation), textureWidth, textureHeight, textureDepth,
        data, textureFormat.value, self._valueOf(colorTable),
        self._addressOf(parent),
    ))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  DOMAIN SPECIFIC  # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def _cuteSliceFits(
      self,
      axis: Qt.Axis,
      given: Tuple[Optional[int], Any],
  ) -> None:
    """
    Looks at a slice handed to 'setSubTextureData' before Qt copies it into
    the texture data: Qt reads the size of that data without a look, so the
    volume has to have some, and copies a whole slice from the memory, of
    the texture's height and depth along Qt.Axis.XAxis, its width and
    depth along Qt.Axis.YAxis, and its width and height along the other.
    None makes Qt do nothing, and is left alone.

    Parameters
    ----------

    axis : Qt.Axis
      The axis the slice is across.

    given : Tuple[Optional[int], Any]
      What '_memoryOf' gave for the memory.

    Raises
    ------

    ValueError
      The volume has no texture data, or less than its sizes say, or the
      memory holds fewer bytes than a slice.
    """
    if given[0] is None:
      return
    self._cuteTextureFits('QCustom3DVolume::setSubTextureData')
    self._memoryHolds(given, self._cuteSliceNeed(axis), 1,
                      'QCustom3DVolume::setSubTextureData')

  def _cuteSliceNeed(self, axis: Qt.Axis) -> int:
    """Gives how many bytes Qt copies for a slice across an axis. Written by
    hand on 2026-12-18, in a function of its own since 2026-12-22 (the
    ledger's P208)."""
    if axis is Qt.Axis.XAxis:
      each = 4
      if QCustom3DVolume.textureFormat(self) is (
          QImage.Format.Format_Indexed8):
        each = 1
      return each * QCustom3DVolume.textureHeight(self) * (
          QCustom3DVolume.textureDepth(self))
    if axis is Qt.Axis.YAxis:
      return QCustom3DVolume.textureDepth(self) * (
          QCustom3DVolume.textureDataWidth(self))
    return QCustom3DVolume.textureHeight(self) * (
        QCustom3DVolume.textureDataWidth(self))

  def _cuteImageFits(self, axis: Qt.Axis, image: QImage) -> None:
    """
    Looks whether an image handed to 'setSubTextureData' holds as many bytes
    as Qt copies out of it. With one byte for a point Qt copies lines of
    'textureDataWidth' bytes, 10 for a width of 7, while a line of the image
    has 8: it reads past the image then. An image of other sizes or of
    another format Qt itself leaves alone, or turns into one that fits.
    Written by hand on 2026-12-22 (the ledger's P208).

    Parameters
    ----------

    axis : Qt.Axis
      The axis the slice is across.

    image : QImage
      The slice.

    Raises
    ------

    ValueError
      The image holds fewer bytes than Qt copies.
    """
    width = QCustom3DVolume.textureWidth(self)
    height = QCustom3DVolume.textureHeight(self)
    if axis is Qt.Axis.XAxis:
      width = QCustom3DVolume.textureDepth(self)
    elif axis is Qt.Axis.YAxis:
      height = QCustom3DVolume.textureDepth(self)
    if (image.width(), image.height()) != (width, height):
      return
    if image.format() is not QCustom3DVolume.textureFormat(self):
      return
    need, held = self._cuteSliceNeed(axis), image.sizeInBytes()
    if held >= need:
      return
    infoSpec = """Qt's 'QCustom3DVolume::setSubTextureData' copies %d bytes
    out of the image, without a look, and it holds %d: hand it the bytes of
    the slice, in lines of 'textureDataWidth', in the place of the image."""
    raise ValueError(' '.join((infoSpec % (need, held)).split()))

  @staticmethod
  def _cuteImagesFit(images: QList[QImage]) -> None:
    """
    Looks whether Qt can make a texture of images: it copies as many bytes
    out of each as the first has, or, of images of the format
    'Format_Indexed8', the last, and looks at the size of some alone. Written
    by hand on 2026-12-22 (the ledger's P215).

    Raises
    ------

    ValueError
      The images are of different sizes, a line of one takes another room in
      memory than that of the last, or all of them hold more bytes than Qt
      counts in an int.
    """
    given = [*images]
    if not given:
      return
    grey = QImage.Format.Format_Indexed8
    sizes = [(image.width(), image.height()) for image in given]
    for place, size in enumerate(sizes):
      if size != sizes[0]:
        infoSpec = """Qt makes a texture of images of one size: the first is
        of %d by %d, and the one at place %d of %d by %d."""
        info = infoSpec % (*sizes[0], place, *size)
        raise ValueError(' '.join(info.split()))
    line = 4 * sizes[0][0]
    if all(image.format() is grey for image in given):
      line = given[-1].bytesPerLine()
      for place, image in enumerate(given):
        if image.bytesPerLine() != line:
          infoSpec = """Qt copies %d bytes for each line of an image, as the
          last has them, and the image at place %d has %d."""
          info = infoSpec % (line, place, image.bytesPerLine())
          raise ValueError(' '.join(info.split()))
    size = line * sizes[0][1] * len(given)
    if size > 2 ** 31 - 1:
      infoSpec = """Qt counts the bytes of a texture in an int, and these
      images have %d."""
      raise ValueError(' '.join((infoSpec % size).split()))
    CuteMixin._roomFor(size, 1, 'QCustom3DVolume::createTextureData')

  @staticmethod
  def _cuteTextureNeed(
      width: int,
      height: int,
      depth: int,
      format: QImage.Format,
  ) -> int:
    """Gives how many bytes the texture of a volume of such sizes has, as
    Qt counts them in 'textureDataWidth': a size below 0 is none, and each
    format but one byte for a point has four. Written by hand on 2026-12-22
    (the ledger's P208)."""
    width, height, depth = max(width, 0), max(height, 0), max(depth, 0)
    if format is QImage.Format.Format_Indexed8:
      return (width + width % 4) * height * depth
    return 4 * width * height * depth

  def _cuteTextureFits(self, function: str) -> None:
    """
    Looks whether the texture data holds as much as the sizes of the
    texture say, for the functions of Qt that read or write there by the
    sizes alone. Written by hand on 2026-12-22 (the ledger's P208).

    Parameters
    ----------

    function : str
      The function of Qt, for the words of the error.

    Raises
    ------

    ValueError
      The volume has no texture data, or less than its sizes say.
    """
    need = self._cuteTextureNeed(
        QCustom3DVolume.textureWidth(self),
        QCustom3DVolume.textureHeight(self),
        QCustom3DVolume.textureDepth(self),
        QCustom3DVolume.textureFormat(self))
    address, held = self.uglySide.call(
        'ritual_ZNK15QCustom3DVolume11textureDataEv'), 0
    if address is not None:
      held = Rituals.callFrom('QtCore', 'ritual_list_size_quint8', address)
      if held >= need:
        return
    infoSpec = """Qt's '%s' reads the texture data by the sizes of the
    texture, without a look: %d bytes, and this volume holds %s: hand it
    as many by 'setTextureData' first."""
    said = 'none' if address is None else held
    info = infoSpec % (function, need, said)
    raise ValueError(' '.join(info.split()))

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

  @overload(QList[QImage])
  def createTextureData(self, images: QList[QImage]) -> Optional[bytes]:
    """
    Calls Qt's 'QList<uchar> *QCustom3DVolume::createTextureData(const
    QList<QImage *> &images)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcustom3dvolume.html#createTextureData

    Parameters
    ----------

    images : QList[QImage]
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.

    Returns
    -------

    Optional[bytes]
      What 'textureData' gives then: a copy of the bytes, or None for no
      images.

    Raises
    ------

    ValueError
      The images are not all of the same size, or hold fewer bytes than Qt
      copies out of each; see '_cuteImagesFit'.
    """
    self._cuteImagesFit(images)
    #  QList<uchar> *QCustom3DVolume::createTextureData(const QList<QImage *>
    #      &images)
    self.uglySide.call(
        'ritual_ZN15QCustom3DVolume17createTextureDataERK5QListIP6QImageE',
        self._valueOf(images),
    )
    return QCustom3DVolume.textureData(self)

  @overload(Qt.Axis, int)
  def renderSlice(self, axis: Qt.Axis, index: int) -> QImage:
    """
    Calls Qt's 'QImage QCustom3DVolume::renderSlice(Qt::Axis axis, int
    index)'.

    Qt's own words: https://doc.qt.io/qt-6/qcustom3dvolume.html#renderSlice

    Parameters
    ----------

    axis : Qt.Axis
      Passed on as its number.

    index : int
      Passed on as it is.

    Returns
    -------

    QImage
      A new cute QImage around the copy Qt gave back. Python owns it.

    Raises
    ------

    ValueError
      The volume has such a slice, and no texture data, or less than its
      sizes say, which Qt reads without a look.
    """
    #  QImage QCustom3DVolume::renderSlice(Qt::Axis axis, int index)
    count = QCustom3DVolume.textureDepth(self)
    if axis is Qt.Axis.XAxis:
      count = QCustom3DVolume.textureWidth(self)
    elif axis is Qt.Axis.YAxis:
      count = QCustom3DVolume.textureHeight(self)
    if 0 <= index < count:
      self._cuteTextureFits('QCustom3DVolume::renderSlice')
    address = self.uglySide.call(
        'ritual_ZN15QCustom3DVolume11renderSliceEN2Qt4AxisEi',
        axis.value, index,
    )
    return QImage._cuteOwning(address)

  @overload(int)
  def textureWidthChanged(self, value: int) -> None:
    """
    Calls Qt's 'void QCustom3DVolume::textureWidthChanged(int value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcustom3dvolume.html#textureWidthChanged

    Parameters
    ----------

    value : int
      Passed on as it is.
    """
    #  void QCustom3DVolume::textureWidthChanged(int value)
    self.uglySide.call(
        'ritual_ZN15QCustom3DVolume19textureWidthChangedEi', value,
    )

  @overload(int)
  def textureHeightChanged(self, value: int) -> None:
    """
    Calls Qt's 'void QCustom3DVolume::textureHeightChanged(int value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcustom3dvolume.html#textureHeightChanged

    Parameters
    ----------

    value : int
      Passed on as it is.
    """
    #  void QCustom3DVolume::textureHeightChanged(int value)
    self.uglySide.call(
        'ritual_ZN15QCustom3DVolume20textureHeightChangedEi', value,
    )

  @overload(int)
  def textureDepthChanged(self, value: int) -> None:
    """
    Calls Qt's 'void QCustom3DVolume::textureDepthChanged(int value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcustom3dvolume.html#textureDepthChanged

    Parameters
    ----------

    value : int
      Passed on as it is.
    """
    #  void QCustom3DVolume::textureDepthChanged(int value)
    self.uglySide.call(
        'ritual_ZN15QCustom3DVolume19textureDepthChangedEi', value,
    )

  @overload(int)
  def sliceIndexXChanged(self, value: int) -> None:
    """
    Calls Qt's 'void QCustom3DVolume::sliceIndexXChanged(int value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcustom3dvolume.html#sliceIndexXChanged

    Parameters
    ----------

    value : int
      Passed on as it is.
    """
    #  void QCustom3DVolume::sliceIndexXChanged(int value)
    self.uglySide.call(
        'ritual_ZN15QCustom3DVolume18sliceIndexXChangedEi', value,
    )

  @overload(int)
  def sliceIndexYChanged(self, value: int) -> None:
    """
    Calls Qt's 'void QCustom3DVolume::sliceIndexYChanged(int value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcustom3dvolume.html#sliceIndexYChanged

    Parameters
    ----------

    value : int
      Passed on as it is.
    """
    #  void QCustom3DVolume::sliceIndexYChanged(int value)
    self.uglySide.call(
        'ritual_ZN15QCustom3DVolume18sliceIndexYChangedEi', value,
    )

  @overload(int)
  def sliceIndexZChanged(self, value: int) -> None:
    """
    Calls Qt's 'void QCustom3DVolume::sliceIndexZChanged(int value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcustom3dvolume.html#sliceIndexZChanged

    Parameters
    ----------

    value : int
      Passed on as it is.
    """
    #  void QCustom3DVolume::sliceIndexZChanged(int value)
    self.uglySide.call(
        'ritual_ZN15QCustom3DVolume18sliceIndexZChangedEi', value,
    )

  def colorTableChanged(self) -> None:
    """
    Calls Qt's 'void QCustom3DVolume::colorTableChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcustom3dvolume.html#colorTableChanged
    """
    #  void QCustom3DVolume::colorTableChanged()
    self.uglySide.call('ritual_ZN15QCustom3DVolume17colorTableChangedEv')

  @overload(int)
  @overload(NoneType)
  def textureDataChanged(self, data: Optional[int]) -> None:
    """
    Calls Qt's 'void QCustom3DVolume::textureDataChanged(QList<uchar>
    *data)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcustom3dvolume.html#textureDataChanged

    Parameters
    ----------

    data : Optional[int]
      The address of a 'QList<uchar>', which no cute class stands for, as a
      number: an int, passed on as it is. None is passed on as no address.
    """
    #  void QCustom3DVolume::textureDataChanged(QList<uchar> *data)
    self.uglySide.call(
        'ritual_ZN15QCustom3DVolume18textureDataChangedEP5QListIhE',
        self._anAddress(data),
    )

  @overload(QImage.Format)
  def textureFormatChanged(self, format: QImage.Format) -> None:
    """
    Calls Qt's 'void QCustom3DVolume::textureFormatChanged(QImage::Format
    format)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcustom3dvolume.html#textureFormatChanged

    Parameters
    ----------

    format : QImage.Format
      Passed on as its number.
    """
    #  void QCustom3DVolume::textureFormatChanged(QImage::Format format)
    self.uglySide.call(
        'ritual_ZN15QCustom3DVolume20textureFormatChangedEN6QImage6FormatE',
        format.value,
    )

  @overload(float)
  def alphaMultiplierChanged(self, mult: float) -> None:
    """
    Calls Qt's 'void QCustom3DVolume::alphaMultiplierChanged(float mult)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcustom3dvolume.html#alphaMultiplierChanged

    Parameters
    ----------

    mult : float
      Passed on as it is.
    """
    #  void QCustom3DVolume::alphaMultiplierChanged(float mult)
    self.uglySide.call(
        'ritual_ZN15QCustom3DVolume22alphaMultiplierChangedEf', mult,
    )

  @overload(bool)
  def preserveOpacityChanged(self, enabled: bool) -> None:
    """
    Calls Qt's 'void QCustom3DVolume::preserveOpacityChanged(bool enabled)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcustom3dvolume.html#preserveOpacityChanged

    Parameters
    ----------

    enabled : bool
      Passed on as it is.
    """
    #  void QCustom3DVolume::preserveOpacityChanged(bool enabled)
    self.uglySide.call(
        'ritual_ZN15QCustom3DVolume22preserveOpacityChangedEb', enabled,
    )

  @overload(bool)
  def useHighDefShaderChanged(self, enabled: bool) -> None:
    """
    Calls Qt's 'void QCustom3DVolume::useHighDefShaderChanged(bool enabled)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcustom3dvolume.html#useHighDefShaderChanged

    Parameters
    ----------

    enabled : bool
      Passed on as it is.
    """
    #  void QCustom3DVolume::useHighDefShaderChanged(bool enabled)
    self.uglySide.call(
        'ritual_ZN15QCustom3DVolume23useHighDefShaderChangedEb', enabled,
    )

  @overload(bool)
  def drawSlicesChanged(self, enabled: bool) -> None:
    """
    Calls Qt's 'void QCustom3DVolume::drawSlicesChanged(bool enabled)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcustom3dvolume.html#drawSlicesChanged

    Parameters
    ----------

    enabled : bool
      Passed on as it is.
    """
    #  void QCustom3DVolume::drawSlicesChanged(bool enabled)
    self.uglySide.call(
        'ritual_ZN15QCustom3DVolume17drawSlicesChangedEb', enabled,
    )

  @overload(bool)
  def drawSliceFramesChanged(self, enabled: bool) -> None:
    """
    Calls Qt's 'void QCustom3DVolume::drawSliceFramesChanged(bool enabled)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcustom3dvolume.html#drawSliceFramesChanged

    Parameters
    ----------

    enabled : bool
      Passed on as it is.
    """
    #  void QCustom3DVolume::drawSliceFramesChanged(bool enabled)
    self.uglySide.call(
        'ritual_ZN15QCustom3DVolume22drawSliceFramesChangedEb', enabled,
    )

  @overload(QColor)
  def sliceFrameColorChanged(self, color: QColor) -> None:
    """
    Calls Qt's 'void QCustom3DVolume::sliceFrameColorChanged(const QColor
    &color)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcustom3dvolume.html#sliceFrameColorChanged

    Parameters
    ----------

    color : QColor
      Passed on as a value: Qt reads the C++ QColor, which stays Python's
      own.
    """
    #  void QCustom3DVolume::sliceFrameColorChanged(const QColor &color)
    self.uglySide.call(
        'ritual_ZN15QCustom3DVolume22sliceFrameColorChangedERK6QColor',
        self._valueOf(color),
    )

  @overload(QVector3D)
  def sliceFrameWidthsChanged(self, values: QVector3D) -> None:
    """
    Calls Qt's 'void QCustom3DVolume::sliceFrameWidthsChanged(const QVector3D
    &values)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcustom3dvolume.html#sliceFrameWidthsChanged

    Parameters
    ----------

    values : QVector3D
      Passed on as a value: Qt reads the C++ QVector3D, which stays Python's
      own.
    """
    #  void QCustom3DVolume::sliceFrameWidthsChanged(const QVector3D &values)
    self.uglySide.call(
        'ritual_ZN15QCustom3DVolume23sliceFrameWidthsChangedERK9QVector3D',
        self._valueOf(values),
    )

  @overload(QVector3D)
  def sliceFrameGapsChanged(self, values: QVector3D) -> None:
    """
    Calls Qt's 'void QCustom3DVolume::sliceFrameGapsChanged(const QVector3D
    &values)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcustom3dvolume.html#sliceFrameGapsChanged

    Parameters
    ----------

    values : QVector3D
      Passed on as a value: Qt reads the C++ QVector3D, which stays Python's
      own.
    """
    #  void QCustom3DVolume::sliceFrameGapsChanged(const QVector3D &values)
    self.uglySide.call(
        'ritual_ZN15QCustom3DVolume21sliceFrameGapsChangedERK9QVector3D',
        self._valueOf(values),
    )

  @overload(QVector3D)
  def sliceFrameThicknessesChanged(self, values: QVector3D) -> None:
    """
    Calls Qt's 'void QCustom3DVolume::sliceFrameThicknessesChanged(const
    QVector3D &values)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcustom3dvolume.html#sliceFrameThicknessesChanged

    Parameters
    ----------

    values : QVector3D
      Passed on as a value: Qt reads the C++ QVector3D, which stays Python's
      own.
    """
    #  void QCustom3DVolume::sliceFrameThicknessesChanged(const QVector3D
    #      &values)
    self.uglySide.call(
        'ritual_ZN15QCustom3DVolume28sliceFrameThicknessesChangedERK9QVecto'
        'r3D',
        self._valueOf(values),
    )
