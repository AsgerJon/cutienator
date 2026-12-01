"""
QSGVideoNode binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtMultimediaQuick/6.12.0/QtMultimediaQuick/private/qsgvideonode_p.h, Qt
#  6.12.0. Changes made here are lost.
#
#  Qt means QSGVideoNode to be private: it declares the class in a header it
#  calls private. cutienator does not care. Qt hands objects of the class out
#  all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..QtMultimedia import QVideoFrameFormat
from ..QtQuick import QSGGeometryNode

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QSGVideoNode(QSGGeometryNode):
  """
  The cute side of Qt's QSGVideoNode: a plain Python object standing in front
  of one C++ QSGVideoNode.

  It is built on the cute 'QSGGeometryNode', as Qt's QSGVideoNode is built on
  Qt's QSGGeometryNode, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QSGVideoNode that has a ritual and that Python can
  call so far, 1 name in all: 'pixelFormat'. None can be made from Python:
  one comes out of a function of another class that gives one back. The data
  members of Qt's QSGVideoNode that Python can read are attributes, 8 in all:
  'm_parent', 'm_rect', 'm_textureRect', 'm_videoOutputTransformation',
  'm_frameTransformation', 'm_videoFormat', 'm_material',
  'm_subtitleTextNode'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QSGVideoNode::~QSGVideoNode()': the destructor: Python never
    removes a C++ QSGVideoNode.
  - Qt's 'writes the data member QSGVideoMaterial *
    QSGVideoNode::m_material': a data member of a type Python has no way to
    hand over yet.

  What has no ritual
  ------------------

  8 of the 10 functions Qt declares: 4 Qt's library has no name for it, and
  its code in Qt's source does not compile apart from its file; 4 leans on
  'QSGVideoNode.

  What to expect
  --------------

  - The C++ QSGVideoNode is created at the first use, not by
    'QSGVideoNode(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QSGVideoNode.
  - Each name of Qt's QSGVideoNode that has no cute function yet, '__init__',
    'setCurrentFrame', 'setHdrInfo', 'setSubtitleGeometry',
    'setSurfaceFormat', 'setTexturedRectGeometry', 'texturePool',
    'updateSubtitle', holds a function that raises 'NotImplementedError', and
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
  __qt_class__ = 'QSGVideoNode'

  #  A C++ QSGVideoNode Python makes is of a C++ class of ours, in which
  #  Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QSGVideoNode'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QSGVideoNode, each read and written by rituals
  #  of its own. A member that is a value of a class is read in place: what
  #  reading it gives stands for the member itself, so a change made through
  #  it changes this object, as in C++. One that cannot be changed has no
  #  function writing it, and writing it is refused.
  m_parent = Field()
  m_rect = Field()
  m_textureRect = Field()
  m_videoOutputTransformation = Field()
  m_frameTransformation = Field()
  m_videoFormat = Field()
  m_material = Field()
  m_subtitleTextNode = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_parent.GET
  def _getM_parent(self) -> Optional[QQuickVideoOutput]:
    """
    Reads Qt's data member 'QQuickVideoOutput * QSGVideoNode::m_parent'.
    """
    #  reads the data member QQuickVideoOutput * QSGVideoNode::m_parent
    address = self.uglySide.call('ritual_get_12QSGVideoNode8m_parent')
    from . import QQuickVideoOutput
    return QQuickVideoOutput._cuteAt(address)

  @m_rect.GET
  def _getM_rect(self) -> QRectF:
    """
    Reads Qt's data member 'QRectF QSGVideoNode::m_rect' in place: what it
    gives stands for the member itself, and a change made through it changes
    this QSGVideoNode. It keeps this object alive while it is held.
    """
    #  reads the data member QRectF QSGVideoNode::m_rect
    address = self.uglySide.call('ritual_get_12QSGVideoNode6m_rect')
    from ..QtCore import QRectF
    return QRectF._cuteInside(address, self)

  @m_textureRect.GET
  def _getM_textureRect(self) -> QRectF:
    """
    Reads Qt's data member 'QRectF QSGVideoNode::m_textureRect' in place:
    what it gives stands for the member itself, and a change made through it
    changes this QSGVideoNode. It keeps this object alive while it is held.
    """
    #  reads the data member QRectF QSGVideoNode::m_textureRect
    address = self.uglySide.call('ritual_get_12QSGVideoNode13m_textureRect')
    from ..QtCore import QRectF
    return QRectF._cuteInside(address, self)

  @m_videoOutputTransformation.GET
  def _getM_videoOutputTransformation(self) -> VideoTransformation:
    """
    Reads Qt's data member 'VideoTransformation
    QSGVideoNode::m_videoOutputTransformation' in place: what it gives stands
    for the member itself, and a change made through it changes this
    QSGVideoNode. It keeps this object alive while it is held.
    """
    #  reads the data member VideoTransformation
    #      QSGVideoNode::m_videoOutputTransformation
    address = self.uglySide.call(
        'ritual_get_12QSGVideoNode27m_videoOutputTransformation',
    )
    from ..QtMultimedia import VideoTransformation
    return VideoTransformation._cuteInside(address, self)

  @m_frameTransformation.GET
  def _getM_frameTransformation(self) -> VideoTransformation:
    """
    Reads Qt's data member 'VideoTransformation
    QSGVideoNode::m_frameTransformation' in place: what it gives stands for
    the member itself, and a change made through it changes this
    QSGVideoNode. It keeps this object alive while it is held.
    """
    #  reads the data member VideoTransformation
    #      QSGVideoNode::m_frameTransformation
    address = self.uglySide.call(
        'ritual_get_12QSGVideoNode21m_frameTransformation',
    )
    from ..QtMultimedia import VideoTransformation
    return VideoTransformation._cuteInside(address, self)

  @m_videoFormat.GET
  def _getM_videoFormat(self) -> QVideoFrameFormat:
    """
    Reads Qt's data member 'QVideoFrameFormat QSGVideoNode::m_videoFormat' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QSGVideoNode. It keeps this object alive while it
    is held.
    """
    #  reads the data member QVideoFrameFormat QSGVideoNode::m_videoFormat
    address = self.uglySide.call('ritual_get_12QSGVideoNode13m_videoFormat')
    return QVideoFrameFormat._cuteInside(address, self)

  @m_material.GET
  def _getM_material(self) -> Optional[int]:
    """
    Reads Qt's data member 'QSGVideoMaterial * QSGVideoNode::m_material'.
    """
    #  reads the data member QSGVideoMaterial * QSGVideoNode::m_material
    return self.uglySide.call('ritual_get_12QSGVideoNode10m_material')

  @m_subtitleTextNode.GET
  def _getM_subtitleTextNode(self) -> Optional[QSGInternalTextNode]:
    """
    Reads Qt's data member 'QSGInternalTextNode *
    QSGVideoNode::m_subtitleTextNode'.
    """
    #  reads the data member QSGInternalTextNode *
    #      QSGVideoNode::m_subtitleTextNode
    address = self.uglySide.call(
        'ritual_get_12QSGVideoNode18m_subtitleTextNode',
    )
    from ..QtQuick import QSGInternalTextNode
    return QSGInternalTextNode._cuteAt(address)

  def pixelFormat(self) -> QVideoFrameFormat.PixelFormat:
    """
    Calls Qt's 'QVideoFrameFormat::PixelFormat QSGVideoNode::pixelFormat()
    const'.

    Qt's own words: https://doc.qt.io/qt-6/qsgvideonode.html#pixelFormat

    Returns
    -------

    QVideoFrameFormat.PixelFormat
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that
      'QVideoFrameFormat.PixelFormat(number)' gives.
    """
    #  QVideoFrameFormat::PixelFormat QSGVideoNode::pixelFormat() const
    return QVideoFrameFormat.PixelFormat(self.uglySide.call(
        'ritual_ZNK12QSGVideoNode11pixelFormatEv',
    ))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_parent.SET
  def _setM_parent(self, value: QQuickVideoOutput) -> None:
    """
    Writes Qt's data member 'QQuickVideoOutput * QSGVideoNode::m_parent'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from . import QQuickVideoOutput
    if not isinstance(value, (QQuickVideoOutput, NoneType)):
      raise TypeException('m_parent', value, QQuickVideoOutput, NoneType)
    #  writes the data member QQuickVideoOutput * QSGVideoNode::m_parent
    self.uglySide.call(
        'ritual_set_12QSGVideoNode8m_parent', self._addressOf(value),
    )

  @m_rect.SET
  def _setM_rect(self, value: QRectF) -> None:
    """
    Writes Qt's data member 'QRectF QSGVideoNode::m_rect'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QRectF
    if not isinstance(value, QRectF):
      raise TypeException('m_rect', value, QRectF)
    #  writes the data member QRectF QSGVideoNode::m_rect
    self.uglySide.call(
        'ritual_set_12QSGVideoNode6m_rect', self._valueOf(value),
    )

  @m_textureRect.SET
  def _setM_textureRect(self, value: QRectF) -> None:
    """
    Writes Qt's data member 'QRectF QSGVideoNode::m_textureRect'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QRectF
    if not isinstance(value, QRectF):
      raise TypeException('m_textureRect', value, QRectF)
    #  writes the data member QRectF QSGVideoNode::m_textureRect
    self.uglySide.call(
        'ritual_set_12QSGVideoNode13m_textureRect', self._valueOf(value),
    )

  @m_videoOutputTransformation.SET
  def _setM_videoOutputTransformation(
      self,
      value: VideoTransformation,
  ) -> None:
    """
    Writes Qt's data member 'VideoTransformation
    QSGVideoNode::m_videoOutputTransformation'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from ..QtMultimedia import VideoTransformation
    if not isinstance(value, VideoTransformation):
      raise TypeException(
          'm_videoOutputTransformation', value, VideoTransformation)
    #  writes the data member VideoTransformation
    #      QSGVideoNode::m_videoOutputTransformation
    self.uglySide.call(
        'ritual_set_12QSGVideoNode27m_videoOutputTransformation',
        self._valueOf(value),
    )

  @m_frameTransformation.SET
  def _setM_frameTransformation(self, value: VideoTransformation) -> None:
    """
    Writes Qt's data member 'VideoTransformation
    QSGVideoNode::m_frameTransformation'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    from ..QtMultimedia import VideoTransformation
    if not isinstance(value, VideoTransformation):
      raise TypeException(
          'm_frameTransformation', value, VideoTransformation)
    #  writes the data member VideoTransformation
    #      QSGVideoNode::m_frameTransformation
    self.uglySide.call(
        'ritual_set_12QSGVideoNode21m_frameTransformation',
        self._valueOf(value),
    )

  @m_videoFormat.SET
  def _setM_videoFormat(self, value: QVideoFrameFormat) -> None:
    """
    Writes Qt's data member 'QVideoFrameFormat QSGVideoNode::m_videoFormat'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, QVideoFrameFormat):
      raise TypeException('m_videoFormat', value, QVideoFrameFormat)
    #  writes the data member QVideoFrameFormat QSGVideoNode::m_videoFormat
    self.uglySide.call(
        'ritual_set_12QSGVideoNode13m_videoFormat', self._valueOf(value),
    )

  @m_subtitleTextNode.SET
  def _setM_subtitleTextNode(self, value: QSGInternalTextNode) -> None:
    """
    Writes Qt's data member 'QSGInternalTextNode *
    QSGVideoNode::m_subtitleTextNode'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from ..QtQuick import QSGInternalTextNode
    if not isinstance(value, (QSGInternalTextNode, NoneType)):
      raise TypeException(
          'm_subtitleTextNode', value, QSGInternalTextNode, NoneType)
    #  writes the data member QSGInternalTextNode *
    #      QSGVideoNode::m_subtitleTextNode
    self.uglySide.call(
        'ritual_set_12QSGVideoNode18m_subtitleTextNode',
        self._addressOf(value),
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

  @staticmethod
  def __init__(*__, **_) -> Never:
    """
    Qt's 'QSGVideoNode::QSGVideoNode(QQuickVideoOutput *parent, const
    QVideoFrameFormat &videoFormat, QRhi *rhi)': Qt's library has no name for
    it, and its code in Qt's source does not compile apart from its file:
    allocation of incomplete type 'QSGVideoMaterial'.
    """
    raise NotImplementedError(
        "'QSGVideoNode.__init__' has no cute function yet. Qt's "
        "'QSGVideoNode::QSGVideoNode(QQuickVideoOutput *parent, const "
        "QVideoFrameFormat &videoFormat, QRhi *rhi)': Qt's library has no "
        "name for it, and its code in Qt's source does not compile apart "
        "from its file: allocation of incomplete type 'QSGVideoMaterial'.")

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

  @staticmethod
  def setCurrentFrame(*__, **_) -> Never:
    """
    Qt's 'void QSGVideoNode::setCurrentFrame(const QVideoFrame &frame)':
    leans on 'QSGVideoNode::texturePool() const', which Qt's source does not
    mark for use from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QSGVideoNode.setCurrentFrame' has no cute function yet. Qt's "
        "'void QSGVideoNode::setCurrentFrame(const QVideoFrame &frame)': "
        "leans on 'QSGVideoNode::texturePool() const', which Qt's source "
        "does not mark for use from outside Qt and has no code for that "
        "could be taken.")

  @staticmethod
  def setHdrInfo(*__, **_) -> Never:
    """
    Qt's 'void QSGVideoNode::setHdrInfo(const QRhiSwapChainHdrInfo
    &hdrInfo)': Qt's library has no name for it, and its code in Qt's source
    does not compile apart from its file: member access into incomplete type
    'QSGVideoMaterial'.
    """
    raise NotImplementedError(
        "'QSGVideoNode.setHdrInfo' has no cute function yet. Qt's 'void "
        "QSGVideoNode::setHdrInfo(const QRhiSwapChainHdrInfo &hdrInfo)': "
        "Qt's library has no name for it, and its code in Qt's source does "
        "not compile apart from its file: member access into incomplete "
        "type 'QSGVideoMaterial'.")

  @staticmethod
  def setSubtitleGeometry(*__, **_) -> Never:
    """
    Qt's 'void QSGVideoNode::setSubtitleGeometry()': leans on
    'QSGVideoNode::texturePool() const', which Qt's source does not mark for
    use from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QSGVideoNode.setSubtitleGeometry' has no cute function yet. Qt's "
        "'void QSGVideoNode::setSubtitleGeometry()': leans on "
        "'QSGVideoNode::texturePool() const', which Qt's source does not "
        "mark for use from outside Qt and has no code for that could be "
        "taken.")

  @staticmethod
  def setSurfaceFormat(*__, **_) -> Never:
    """
    Qt's 'void QSGVideoNode::setSurfaceFormat(const QRhiSwapChain::Format
    surfaceFormat)': Qt's library has no name for it, and its code in Qt's
    source does not compile apart from its file: member access into
    incomplete type 'QSGVideoMaterial'.
    """
    raise NotImplementedError(
        "'QSGVideoNode.setSurfaceFormat' has no cute function yet. Qt's "
        "'void QSGVideoNode::setSurfaceFormat(const QRhiSwapChain::Format "
        "surfaceFormat)': Qt's library has no name for it, and its code in "
        "Qt's source does not compile apart from its file: member access "
        "into incomplete type 'QSGVideoMaterial'.")

  @staticmethod
  def setTexturedRectGeometry(*__, **_) -> Never:
    """
    Qt's 'void QSGVideoNode::setTexturedRectGeometry(const QRectF
    &boundingRect, const QRectF &textureRect, VideoTransformation
    videoOutputTransformation)': leans on 'QSGVideoNode::texturePool()
    const', which Qt's source does not mark for use from outside Qt and has
    no code for that could be taken.
    """
    raise NotImplementedError(
        "'QSGVideoNode.setTexturedRectGeometry' has no cute function yet. "
        "Qt's 'void QSGVideoNode::setTexturedRectGeometry(const QRectF "
        "&boundingRect, const QRectF &textureRect, VideoTransformation "
        "videoOutputTransformation)': leans on 'QSGVideoNode::texturePool() "
        "const', which Qt's source does not mark for use from outside Qt "
        "and has no code for that could be taken.")

  @staticmethod
  def texturePool(*__, **_) -> Never:
    """
    Qt's 'const QVideoFrameTexturePoolPtr &QSGVideoNode::texturePool()
    const': Qt's library has no name for it, and its code in Qt's source does
    not compile apart from its file: member access into incomplete type
    'QSGVideoMaterial'.
    """
    raise NotImplementedError(
        "'QSGVideoNode.texturePool' has no cute function yet. Qt's 'const "
        "QVideoFrameTexturePoolPtr &QSGVideoNode::texturePool() const': "
        "Qt's library has no name for it, and its code in Qt's source does "
        "not compile apart from its file: member access into incomplete "
        "type 'QSGVideoMaterial'.")

  @staticmethod
  def updateSubtitle(*__, **_) -> Never:
    """
    Qt's 'void QSGVideoNode::updateSubtitle(const QVideoFrame &frame)': leans
    on 'QSGVideoNode::texturePool() const', which Qt's source does not mark
    for use from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QSGVideoNode.updateSubtitle' has no cute function yet. Qt's 'void "
        "QSGVideoNode::updateSubtitle(const QVideoFrame &frame)': leans on "
        "'QSGVideoNode::texturePool() const', which Qt's source does not "
        "mark for use from outside Qt and has no code for that could be "
        "taken.")
