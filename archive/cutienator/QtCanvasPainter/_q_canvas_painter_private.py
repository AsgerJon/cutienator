"""
QCanvasPainterPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCanvasPainter/6.12.0/QtCanvasPainter/private/qcanvaspainter_p.h, Qt
#  6.12.0. Changes made here are lost.
#
#  Qt means QCanvasPainterPrivate to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

import ctypes
from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals
from ..QtCore import QHash, QList, QSet
from . import QCanvasPainter

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QRectF
  from ..QtGui import QFixedPoint, QFont, QFontEngine, QImage, QRhiTexture
  from ..QtGui import QTransform, QVectorPath
  from . import QCPainterEngine, QCanvasBoxShadow, QCanvasImage
  from . import QCanvasOffscreenCanvas
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QCanvasBoxShadow = WAIT['QCanvasBoxShadow']
  QCanvasOffscreenCanvas = WAIT['QCanvasOffscreenCanvas']
  QFixedPoint = WAIT['QFixedPoint']
  QFont = WAIT['QFont']
  QFontEngine = WAIT['QFontEngine']
  QImage = WAIT['QImage']
  QRectF = WAIT['QRectF']
  QRhiTexture = WAIT['QRhiTexture']
  QTransform = WAIT['QTransform']
  QVectorPath = WAIT['QVectorPath']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QCanvasPainterPrivate(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QCanvasPainterPrivate: a plain Python object standing
  in front of one C++ QCanvasPainterPrivate.

  What exists
  -----------

  Every function of Qt's QCanvasPainterPrivate that has a ritual and that
  Python can call so far, 15 names in all: 'engine', 'get',
  'generateImageKey', 'getQCanvasImage', 'handleCleanupTextures',
  'clearTextureCache', 'markTextureIdUsed', 'setStencilClip',
  'setBrushTransform', 'setFont', 'fillText', 'fillShapedText',
  'textBoundingBox', 'drawBoxShadow', 'setAntialiasingEnabled'. It can be
  made from Python, in 1 way; see '__init__'. The data members of Qt's
  QCanvasPainterPrivate that Python can read are attributes, 6 in all:
  'm_imageTracker', 'm_nativeTextureCache', 'm_pendingNativeTextureDelete',
  'm_renderer', 'm_maxTextures', 'm_trackingDisabled'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QCanvasPainterPrivate::~QCanvasPainterPrivate()': the destructor:
    Python never removes a C++ QCanvasPainterPrivate.
  - Qt's 'const QCanvasPainterPrivate *QCanvasPainterPrivate::get(const
    QCanvasPainter *painter)': takes in Python what 'QCanvasPainterPrivate
    *QCanvasPainterPrivate::get(QCanvasPainter *painter)' takes.

  What to expect
  --------------

  - The C++ QCanvasPainterPrivate is created at the first use, not by
    'QCanvasPainterPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QCanvasPainterPrivate.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(QCanvasPainter)
  @overload(NoneType)
  def get(
      painter: Optional[QCanvasPainter],
  ) -> Optional[QCanvasPainterPrivate]:
    """
    Calls Qt's 'QCanvasPainterPrivate
    *QCanvasPainterPrivate::get(QCanvasPainter *painter)'.

    Qt's own words: https://doc.qt.io/qt-6/qcanvaspainterprivate.html#get

    Parameters
    ----------

    painter : Optional[QCanvasPainter]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    Optional[QCanvasPainterPrivate]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QCanvasPainterPrivate *QCanvasPainterPrivate::get(QCanvasPainter
    #      *painter)
    address = Rituals.callFrom(
        'QtCanvasPainter',
        'ritual_ZN21QCanvasPainterPrivate3getEP14QCanvasPainter',
        CuteMixin._addressOf(painter),
    )
    return QCanvasPainterPrivate._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QCanvasPainterPrivate'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QCanvasPainterPrivate, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  m_imageTracker = Field()
  m_nativeTextureCache = Field()
  m_pendingNativeTextureDelete = Field()
  m_renderer = Field()
  m_maxTextures = Field()
  m_trackingDisabled = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_imageTracker.GET
  def _getM_imageTracker(self) -> QCanvasImageTracker:
    """
    Reads Qt's data member 'QCanvasImageTracker
    QCanvasPainterPrivate::m_imageTracker' in place: what it gives stands for
    the member itself, and a change made through it changes this
    QCanvasPainterPrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QCanvasImageTracker
    #      QCanvasPainterPrivate::m_imageTracker
    address = self.uglySide.call(
        'ritual_get_21QCanvasPainterPrivate14m_imageTracker',
    )
    from . import QCanvasImageTracker
    return QCanvasImageTracker._cuteInside(address, self)

  @m_nativeTextureCache.GET
  def _getM_nativeTextureCache(self) -> QHash['quint64', QCanvasImage]:
    """
    Reads Qt's data member 'QHash<quint64, QCanvasImage>
    QCanvasPainterPrivate::m_nativeTextureCache' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QCanvasPainterPrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QHash<quint64, QCanvasImage>
    #      QCanvasPainterPrivate::m_nativeTextureCache
    address = self.uglySide.call(
        'ritual_get_21QCanvasPainterPrivate20m_nativeTextureCache',
    )
    from . import QCanvasImage
    return QHash['quint64', QCanvasImage]._cuteInside(address, self)

  @m_pendingNativeTextureDelete.GET
  def _getM_pendingNativeTextureDelete(self) -> QSet[int]:
    """
    Reads Qt's data member 'QSet<int>
    QCanvasPainterPrivate::m_pendingNativeTextureDelete' in place: what it
    gives stands for the member itself, and a change made through it changes
    this QCanvasPainterPrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QSet<int>
    #      QCanvasPainterPrivate::m_pendingNativeTextureDelete
    address = self.uglySide.call(
        'ritual_get_21QCanvasPainterPrivate28m_pendingNativeTextureDelete',
    )
    return QSet[int]._cuteInside(address, self)

  @m_renderer.GET
  def _getM_renderer(self) -> Optional[QCPainterRhiRenderer]:
    """
    Reads Qt's data member 'QCPainterRhiRenderer *
    QCanvasPainterPrivate::m_renderer'.
    """
    #  reads the data member QCPainterRhiRenderer *
    #      QCanvasPainterPrivate::m_renderer
    address = self.uglySide.call(
        'ritual_get_21QCanvasPainterPrivate10m_renderer',
    )
    from . import QCPainterRhiRenderer
    return QCPainterRhiRenderer._cuteAt(address)

  @m_maxTextures.GET
  def _getM_maxTextures(self) -> int:
    """
    Reads Qt's data member 'int QCanvasPainterPrivate::m_maxTextures'.
    """
    #  reads the data member int QCanvasPainterPrivate::m_maxTextures
    return self.uglySide.call(
        'ritual_get_21QCanvasPainterPrivate13m_maxTextures',
    )

  @m_trackingDisabled.GET
  def _getM_trackingDisabled(self) -> bool:
    """
    Reads Qt's data member 'bool QCanvasPainterPrivate::m_trackingDisabled'.
    """
    #  reads the data member bool QCanvasPainterPrivate::m_trackingDisabled
    return self.uglySide.call(
        'ritual_get_21QCanvasPainterPrivate18m_trackingDisabled',
    )

  def engine(self) -> Optional[QCPainterEngine]:
    """
    Calls Qt's 'QCPainterEngine *QCanvasPainterPrivate::engine() const'.

    Qt's own words: https://doc.qt.io/qt-6/qcanvaspainterprivate.html#engine

    Returns
    -------

    Optional[QCPainterEngine]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QCPainterEngine *QCanvasPainterPrivate::engine() const
    address = self.uglySide.call(
        'ritual_ZNK21QCanvasPainterPrivate6engineEv',
    )
    from . import QCPainterEngine
    return QCPainterEngine._cuteAt(address)

  @overload(QImage, QCanvasPainter.ImageFlags)
  def generateImageKey(
      self,
      image: QImage,
      flags: QCanvasPainter.ImageFlags,
  ) -> int:
    """
    Calls Qt's 'qint64 QCanvasPainterPrivate::generateImageKey(const QImage
    &image, QCanvasPainter::ImageFlags flags) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcanvaspainterprivate.html#generateImageKey

    Parameters
    ----------

    image : QImage
      Passed on as a value: Qt reads the C++ QImage, which stays Python's
      own.

    flags : QCanvasPainter.ImageFlags
      Passed on as its number.
    """
    #  qint64 QCanvasPainterPrivate::generateImageKey(const QImage &image,
    #      QCanvasPainter::ImageFlags flags) const
    return self.uglySide.call(
        'ritual_ZNK21QCanvasPainterPrivate16generateImageKeyERK6QImage6QFla'
        'gsIN14QCanvasPainter9ImageFlagEE',
        self._valueOf(image), flags.value,
    )

  @overload(str, float, float)
  @overload(str, float, float, float)
  def textBoundingBox(
      self,
      text: str,
      x: float,
      y: float,
      maxWidth: float = -1.0,
  ) -> QRectF:
    """
    Calls Qt's 'QRectF QCanvasPainterPrivate::textBoundingBox(const QString
    &text, qreal x, qreal y, qreal maxWidth) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcanvaspainterprivate.html#textBoundingBox

    Parameters
    ----------

    text : str
      Passed on as it is: a QString is made of it for the call.

    x : float
      Passed on as it is.

    y : float
      Passed on as it is.

    maxWidth : float
      Passed on as it is. May be left out, as in Qt: it is then -1.0.

    Returns
    -------

    QRectF
      A new cute QRectF around the copy Qt gave back. Python owns it.
    """
    #  QRectF QCanvasPainterPrivate::textBoundingBox(const QString &text,
    #      qreal x, qreal y, qreal maxWidth) const
    address = self.uglySide.call(
        'ritual_ZNK21QCanvasPainterPrivate15textBoundingBoxERK7QStringddd',
        text, x, y, maxWidth,
    )
    from ..QtCore import QRectF
    return QRectF._cuteOwning(address)

  @overload(str, QRectF)
  def textBoundingBox(self, text: str, rect: QRectF) -> QRectF:
    """
    Calls Qt's 'QRectF QCanvasPainterPrivate::textBoundingBox(const QString
    &text, const QRectF &rect) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcanvaspainterprivate.html#textBoundingBox

    Parameters
    ----------

    text : str
      Passed on as it is: a QString is made of it for the call.

    rect : QRectF
      Passed on as a value: Qt reads the C++ QRectF, which stays Python's
      own.

    Returns
    -------

    QRectF
      A new cute QRectF around the copy Qt gave back. Python owns it.
    """
    #  QRectF QCanvasPainterPrivate::textBoundingBox(const QString &text,
    #      const QRectF &rect) const
    address = self.uglySide.call(
        'ritual_ZNK21QCanvasPainterPrivate15textBoundingBoxERK7QStringRK6QR'
        'ectF',
        text, self._valueOf(rect),
    )
    from ..QtCore import QRectF
    return QRectF._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_imageTracker.SET
  def _setM_imageTracker(self, value: QCanvasImageTracker) -> None:
    """
    Writes Qt's data member 'QCanvasImageTracker
    QCanvasPainterPrivate::m_imageTracker'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from . import QCanvasImageTracker
    if not isinstance(value, QCanvasImageTracker):
      raise TypeException('m_imageTracker', value, QCanvasImageTracker)
    #  writes the data member QCanvasImageTracker
    #      QCanvasPainterPrivate::m_imageTracker
    self.uglySide.call(
        'ritual_set_21QCanvasPainterPrivate14m_imageTracker',
        self._valueOf(value),
    )

  @m_nativeTextureCache.SET
  def _setM_nativeTextureCache(
      self,
      value: QHash['quint64', QCanvasImage],
  ) -> None:
    """
    Writes Qt's data member 'QHash<quint64, QCanvasImage>
    QCanvasPainterPrivate::m_nativeTextureCache'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from . import QCanvasImage
    if isinstance(value, (list, tuple)):
      value = QHash['quint64', QCanvasImage](value)
    if not isinstance(value, QHash['quint64', QCanvasImage]):
      raise TypeException(
          'm_nativeTextureCache', value, QHash['quint64', QCanvasImage])
    #  writes the data member QHash<quint64, QCanvasImage>
    #      QCanvasPainterPrivate::m_nativeTextureCache
    self.uglySide.call(
        'ritual_set_21QCanvasPainterPrivate20m_nativeTextureCache',
        self._valueOf(value),
    )

  @m_pendingNativeTextureDelete.SET
  def _setM_pendingNativeTextureDelete(self, value: QSet[int]) -> None:
    """
    Writes Qt's data member 'QSet<int>
    QCanvasPainterPrivate::m_pendingNativeTextureDelete'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QSet[int](value)
    if not isinstance(value, QSet[int]):
      raise TypeException('m_pendingNativeTextureDelete', value, QSet[int])
    #  writes the data member QSet<int>
    #      QCanvasPainterPrivate::m_pendingNativeTextureDelete
    self.uglySide.call(
        'ritual_set_21QCanvasPainterPrivate28m_pendingNativeTextureDelete',
        self._valueOf(value),
    )

  @m_renderer.SET
  def _setM_renderer(self, value: QCPainterRhiRenderer) -> None:
    """
    Writes Qt's data member 'QCPainterRhiRenderer *
    QCanvasPainterPrivate::m_renderer'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from . import QCPainterRhiRenderer
    if not isinstance(value, (QCPainterRhiRenderer, NoneType)):
      raise TypeException(
          'm_renderer', value, QCPainterRhiRenderer, NoneType)
    #  writes the data member QCPainterRhiRenderer *
    #      QCanvasPainterPrivate::m_renderer
    self.uglySide.call(
        'ritual_set_21QCanvasPainterPrivate10m_renderer',
        self._addressOf(value),
    )

  @m_maxTextures.SET
  def _setM_maxTextures(self, value: int) -> None:
    """
    Writes Qt's data member 'int QCanvasPainterPrivate::m_maxTextures'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_maxTextures', value, int)
    #  writes the data member int QCanvasPainterPrivate::m_maxTextures
    self.uglySide.call(
        'ritual_set_21QCanvasPainterPrivate13m_maxTextures', value,
    )

  @m_trackingDisabled.SET
  def _setM_trackingDisabled(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QCanvasPainterPrivate::m_trackingDisabled'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_trackingDisabled', value, bool)
    #  writes the data member bool QCanvasPainterPrivate::m_trackingDisabled
    self.uglySide.call(
        'ritual_set_21QCanvasPainterPrivate18m_trackingDisabled', value,
    )

  @overload(QList[QRectF])
  def setStencilClip(self, rects: QList[QRectF]) -> None:
    """
    Calls Qt's 'void QCanvasPainterPrivate::setStencilClip(const
    QList<QRectF> &rects)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcanvaspainterprivate.html#setStencilClip

    Parameters
    ----------

    rects : QList[QRectF]
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.
    """
    #  void QCanvasPainterPrivate::setStencilClip(const QList<QRectF> &rects)
    self.uglySide.call(
        'ritual_ZN21QCanvasPainterPrivate14setStencilClipERK5QListI6QRectFE',
        self._valueOf(rects),
    )

  @overload(QVectorPath)
  def setStencilClip(self, clipPath: QVectorPath) -> None:
    """
    Calls Qt's 'void QCanvasPainterPrivate::setStencilClip(const QVectorPath
    &clipPath)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcanvaspainterprivate.html#setStencilClip

    Parameters
    ----------

    clipPath : QVectorPath
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.
    """
    #  void QCanvasPainterPrivate::setStencilClip(const QVectorPath
    #      &clipPath)
    self.uglySide.call(
        'ritual_ZN21QCanvasPainterPrivate14setStencilClipERK11QVectorPath',
        self._addressOf(clipPath),
    )

  @overload(QTransform)
  def setBrushTransform(self, transform: QTransform) -> None:
    """
    Calls Qt's 'void QCanvasPainterPrivate::setBrushTransform(const
    QTransform &transform)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcanvaspainterprivate.html#setBrushTransform

    Parameters
    ----------

    transform : QTransform
      Passed on as a value: Qt reads the C++ QTransform, which stays Python's
      own.
    """
    #  void QCanvasPainterPrivate::setBrushTransform(const QTransform
    #      &transform)
    self.uglySide.call(
        'ritual_ZN21QCanvasPainterPrivate17setBrushTransformERK10QTransform',
        self._valueOf(transform),
    )

  @overload(QFont)
  def setFont(self, font: QFont) -> None:
    """
    Calls Qt's 'void QCanvasPainterPrivate::setFont(const QFont &font)'.

    Qt's own words: https://doc.qt.io/qt-6/qcanvaspainterprivate.html#setFont

    Parameters
    ----------

    font : QFont
      Passed on as a value: Qt reads the C++ QFont, which stays Python's own.
    """
    #  void QCanvasPainterPrivate::setFont(const QFont &font)
    self.uglySide.call(
        'ritual_ZN21QCanvasPainterPrivate7setFontERK5QFont',
        self._valueOf(font),
    )

  @overload(bool)
  def setAntialiasingEnabled(self, enabled: bool) -> None:
    """
    Calls Qt's 'void QCanvasPainterPrivate::setAntialiasingEnabled(bool
    enabled)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcanvaspainterprivate.html#setAntialiasingEnabled

    Parameters
    ----------

    enabled : bool
      Passed on as it is.
    """
    #  void QCanvasPainterPrivate::setAntialiasingEnabled(bool enabled)
    self.uglySide.call(
        'ritual_ZN21QCanvasPainterPrivate22setAntialiasingEnabledEb',
        enabled,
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
    'QCanvasPainterPrivate::QCanvasPainterPrivate()', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qcanvaspainterprivate.html#QCanvasPainterPrivate
    """
    #  QCanvasPainterPrivate::QCanvasPainterPrivate()
    self._noteCreation(QCanvasPainterPrivate, lambda: Rituals.callFrom(
        'QtCanvasPainter', 'ritual_ZN21QCanvasPainterPrivateC1Ev',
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

  @overload(QImage, QCanvasPainter.ImageFlags)
  @overload(QImage, QCanvasPainter.ImageFlags, int)
  def getQCanvasImage(
      self,
      image: QImage,
      flags: QCanvasPainter.ImageFlags,
      imageKey: int = 0,
  ) -> QCanvasImage:
    """
    Calls Qt's 'QCanvasImage QCanvasPainterPrivate::getQCanvasImage(const
    QImage &image, QCanvasPainter::ImageFlags flags, qint64 imageKey)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcanvaspainterprivate.html#getQCanvasImage

    Parameters
    ----------

    image : QImage
      Passed on as a value: Qt reads the C++ QImage, which stays Python's
      own.

    flags : QCanvasPainter.ImageFlags
      Passed on as its number.

    imageKey : int
      Passed on as it is. May be left out, as in Qt: it is then 0.

    Returns
    -------

    QCanvasImage
      A new cute QCanvasImage around the copy Qt gave back. Python owns it.
    """
    #  QCanvasImage QCanvasPainterPrivate::getQCanvasImage(const QImage
    #      &image, QCanvasPainter::ImageFlags flags, qint64 imageKey)
    address = self.uglySide.call(
        'ritual_ZN21QCanvasPainterPrivate15getQCanvasImageERK6QImage6QFlags'
        'IN14QCanvasPainter9ImageFlagEEx',
        self._valueOf(image), flags.value, imageKey,
    )
    from . import QCanvasImage
    return QCanvasImage._cuteOwning(address)

  @overload(QRhiTexture, QCanvasPainter.ImageFlags)
  @overload(NoneType, QCanvasPainter.ImageFlags)
  def getQCanvasImage(
      self,
      texture: Optional[QRhiTexture],
      flags: QCanvasPainter.ImageFlags,
  ) -> QCanvasImage:
    """
    Calls Qt's 'QCanvasImage
    QCanvasPainterPrivate::getQCanvasImage(QRhiTexture *texture,
    QCanvasPainter::ImageFlags flags)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcanvaspainterprivate.html#getQCanvasImage

    Parameters
    ----------

    texture : Optional[QRhiTexture]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    flags : QCanvasPainter.ImageFlags
      Passed on as its number.

    Returns
    -------

    QCanvasImage
      A new cute QCanvasImage around the copy Qt gave back. Python owns it.
    """
    #  QCanvasImage QCanvasPainterPrivate::getQCanvasImage(QRhiTexture
    #      *texture, QCanvasPainter::ImageFlags flags)
    address = self.uglySide.call(
        'ritual_ZN21QCanvasPainterPrivate15getQCanvasImageEP11QRhiTexture6Q'
        'FlagsIN14QCanvasPainter9ImageFlagEE',
        self._addressOf(texture), flags.value,
    )
    from . import QCanvasImage
    return QCanvasImage._cuteOwning(address)

  @overload(QCanvasOffscreenCanvas, QCanvasPainter.ImageFlags)
  def getQCanvasImage(
      self,
      canvas: QCanvasOffscreenCanvas,
      flags: QCanvasPainter.ImageFlags,
  ) -> QCanvasImage:
    """
    Calls Qt's 'QCanvasImage QCanvasPainterPrivate::getQCanvasImage(const
    QCanvasOffscreenCanvas &canvas, QCanvasPainter::ImageFlags flags)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcanvaspainterprivate.html#getQCanvasImage

    Parameters
    ----------

    canvas : QCanvasOffscreenCanvas
      Passed on as a value: Qt reads the C++ QCanvasOffscreenCanvas, which
      stays Python's own.

    flags : QCanvasPainter.ImageFlags
      Passed on as its number.

    Returns
    -------

    QCanvasImage
      A new cute QCanvasImage around the copy Qt gave back. Python owns it.
    """
    #  QCanvasImage QCanvasPainterPrivate::getQCanvasImage(const
    #      QCanvasOffscreenCanvas &canvas, QCanvasPainter::ImageFlags flags)
    address = self.uglySide.call(
        'ritual_ZN21QCanvasPainterPrivate15getQCanvasImageERK22QCanvasOffsc'
        'reenCanvas6QFlagsIN14QCanvasPainter9ImageFlagEE',
        self._valueOf(canvas), flags.value,
    )
    from . import QCanvasImage
    return QCanvasImage._cuteOwning(address)

  def handleCleanupTextures(self) -> None:
    """
    Calls Qt's 'void QCanvasPainterPrivate::handleCleanupTextures()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcanvaspainterprivate.html#handleCleanupTextures
    """
    #  void QCanvasPainterPrivate::handleCleanupTextures()
    self.uglySide.call(
        'ritual_ZN21QCanvasPainterPrivate21handleCleanupTexturesEv',
    )

  def clearTextureCache(self) -> None:
    """
    Calls Qt's 'void QCanvasPainterPrivate::clearTextureCache()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcanvaspainterprivate.html#clearTextureCache
    """
    #  void QCanvasPainterPrivate::clearTextureCache()
    self.uglySide.call(
        'ritual_ZN21QCanvasPainterPrivate17clearTextureCacheEv',
    )

  @overload(int)
  def markTextureIdUsed(self, imageId: int) -> None:
    """
    Calls Qt's 'void QCanvasPainterPrivate::markTextureIdUsed(int imageId)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcanvaspainterprivate.html#markTextureIdUsed

    Parameters
    ----------

    imageId : int
      Passed on as it is.
    """
    #  void QCanvasPainterPrivate::markTextureIdUsed(int imageId)
    self.uglySide.call(
        'ritual_ZN21QCanvasPainterPrivate17markTextureIdUsedEi', imageId,
    )

  @overload(str, float, float)
  @overload(str, float, float, float)
  def fillText(
      self,
      text: str,
      x: float,
      y: float,
      maxWidth: float = -1.0,
  ) -> None:
    """
    Calls Qt's 'void QCanvasPainterPrivate::fillText(const QString &text,
    qreal x, qreal y, qreal maxWidth)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcanvaspainterprivate.html#fillText

    Parameters
    ----------

    text : str
      Passed on as it is: a QString is made of it for the call.

    x : float
      Passed on as it is.

    y : float
      Passed on as it is.

    maxWidth : float
      Passed on as it is. May be left out, as in Qt: it is then -1.0.
    """
    #  void QCanvasPainterPrivate::fillText(const QString &text, qreal x,
    #      qreal y, qreal maxWidth)
    self.uglySide.call(
        'ritual_ZN21QCanvasPainterPrivate8fillTextERK7QStringddd',
        text, x, y, maxWidth,
    )

  @overload(str, QRectF)
  def fillText(self, text: str, rect: QRectF) -> None:
    """
    Calls Qt's 'void QCanvasPainterPrivate::fillText(const QString &text,
    const QRectF &rect)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcanvaspainterprivate.html#fillText

    Parameters
    ----------

    text : str
      Passed on as it is: a QString is made of it for the call.

    rect : QRectF
      Passed on as a value: Qt reads the C++ QRectF, which stays Python's
      own.
    """
    #  void QCanvasPainterPrivate::fillText(const QString &text, const QRectF
    #      &rect)
    self.uglySide.call(
        'ritual_ZN21QCanvasPainterPrivate8fillTextERK7QStringRK6QRectF',
        text, self._valueOf(rect),
    )

  @overload(QFontEngine, object, QList[QFixedPoint])
  @overload(NoneType, object, QList[QFixedPoint])
  def fillShapedText(
      self,
      fontEngine: Optional[QFontEngine],
      glyphIndexes: object,
      glyphPositions: QList[QFixedPoint],
  ) -> None:
    """
    Calls Qt's 'void QCanvasPainterPrivate::fillShapedText(QFontEngine
    *fontEngine, const quint32 *glyphIndexes, const QList<QFixedPoint>
    &glyphPositions)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcanvaspainterprivate.html#fillShapedText

    Parameters
    ----------

    fontEngine : Optional[QFontEngine]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    glyphIndexes : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, and None as no address.

    glyphPositions : QList[QFixedPoint]
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.
    """
    #  void QCanvasPainterPrivate::fillShapedText(QFontEngine *fontEngine,
    #      const quint32 *glyphIndexes, const QList<QFixedPoint>
    #      &glyphPositions)
    glyphIndexes = self._memoryOf(glyphIndexes, ctypes.c_uint, False)
    self.uglySide.call(
        'ritual_listed_ZN21QCanvasPainterPrivate14fillShapedTextEP11QFontEn'
        'ginePKjPK11QFixedPointi',
        self._addressOf(fontEngine), glyphIndexes[0],
        self._valueOf(glyphPositions),
    )

  @overload(QCanvasPainter, QCanvasBoxShadow)
  @overload(NoneType, QCanvasBoxShadow)
  def drawBoxShadow(
      self,
      painter: Optional[QCanvasPainter],
      shadow: QCanvasBoxShadow,
  ) -> None:
    """
    Calls Qt's 'void QCanvasPainterPrivate::drawBoxShadow(QCanvasPainter
    *painter, const QCanvasBoxShadow &shadow)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcanvaspainterprivate.html#drawBoxShadow

    Parameters
    ----------

    painter : Optional[QCanvasPainter]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    shadow : QCanvasBoxShadow
      Passed on as a value: Qt reads the C++ QCanvasBoxShadow, which stays
      Python's own.
    """
    #  void QCanvasPainterPrivate::drawBoxShadow(QCanvasPainter *painter,
    #      const QCanvasBoxShadow &shadow)
    self.uglySide.call(
        'ritual_ZN21QCanvasPainterPrivate13drawBoxShadowEP14QCanvasPainterR'
        'K16QCanvasBoxShadow',
        self._addressOf(painter), self._valueOf(shadow),
    )
