"""
DeclarativeOpenGLRenderNode binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtChartsQml/6.12.0/QtChartsQml/private/declarativeopenglrendernode_p.h, Qt
#  6.12.0. Changes made here are lost.
#
#  Qt means DeclarativeOpenGLRenderNode to be private: it declares the class
#  in a header it calls private. cutienator does not care. Qt hands objects
#  of the class out all the same, and a class we are handed is a class we
#  have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import WAIT
from ..QtCore import QList, QObject
from ..QtGui import QOpenGLFunctions
from ..QtQuick import QQuickWindow
from . import DeclarativeAbstractRenderNode

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from ..QtCore import QMetaObject, QRectF, QSize
  from ..QtGui import QMouseEvent
  from ..QtCharts import QXYSeries
  from . import MouseEventResponse
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  MouseEventResponse = WAIT['MouseEventResponse']
  QMouseEvent = WAIT['QMouseEvent']
  QRectF = WAIT['QRectF']
  QSize = WAIT['QSize']
  QXYSeries = WAIT['QtCharts:QXYSeries']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class DeclarativeOpenGLRenderNode(QObject, DeclarativeAbstractRenderNode, QOpenGLFunctions):
  """
  The cute side of Qt's DeclarativeOpenGLRenderNode: a plain Python object
  standing in front of one C++ DeclarativeOpenGLRenderNode.

  It is built on the cute 'QObject', as Qt's DeclarativeOpenGLRenderNode is
  built on Qt's QObject, and has everything that class has. It is built on
  the cute 'DeclarativeAbstractRenderNode' as well, as Qt's
  DeclarativeOpenGLRenderNode is built on Qt's DeclarativeAbstractRenderNode
  too, and has everything that class has. It is built on the cute
  'QOpenGLFunctions' as well, as Qt's DeclarativeOpenGLRenderNode is built on
  Qt's QOpenGLFunctions too, and has everything that class has.

  What exists
  -----------

  Every function of Qt's DeclarativeOpenGLRenderNode that has a ritual and
  that Python can call so far, 16 names in all: 'metaObject', 'initGL',
  'textureSize', 'setTextureSize', 'setRect', 'setAntialiasing',
  'addMouseEvents', 'takeMouseEventResponses', 'render', 'renderGL',
  'renderSelection', 'renderVisual', 'recreateFBO', 'cleanXYSeriesResources',
  'handleMouseEvents', 'findSeriesAtEvent'. None can be made from Python: one
  comes out of a function of another class that gives one back. The data
  members of Qt's DeclarativeOpenGLRenderNode that Python can read are
  attributes, 26 in all: 'm_texture', 'm_imageNode', 'm_window',
  'm_textureOptions', 'm_textureSize', 'm_recreateFbo', 'm_fbo',
  'm_resolvedFbo', 'm_selectionFbo', 'm_program', 'm_shaderAttribLoc',
  'm_colorUniformLoc', 'm_minUniformLoc', 'm_deltaUniformLoc',
  'm_pointSizeUniformLoc', 'm_matrixUniformLoc', 'm_renderNeeded', 'm_rect',
  'm_antialiasing', 'm_mouseEvents', 'm_mouseEventResponses',
  'm_selectionRenderNeeded', 'm_mousePressPos', 'm_mousePressed',
  'm_lastPressSeries', 'm_lastHoverSeries'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *DeclarativeOpenGLRenderNode::qt_metacast(const char *a0)':
    one of Qt's own inner workings.
  - Qt's 'int DeclarativeOpenGLRenderNode::qt_metacall(QMetaObject::Call a0,
    int a1, void **a2)': one of Qt's own inner workings.
  - Qt's 'DeclarativeOpenGLRenderNode::~DeclarativeOpenGLRenderNode()': the
    destructor: Python never removes a C++ DeclarativeOpenGLRenderNode.
  - Qt's 'void DeclarativeOpenGLRenderNode::setSeriesData(bool mapDirty,
    const GLXYDataMap &dataMap)': names 'GLXYDataMap', which has no cute
    class yet.

  What has no ritual
  ------------------

  4 of the 24 functions Qt declares: 2 not a gap; 2 leans on
  'DeclarativeOpenGLRenderNode.

  What to expect
  --------------

  - The C++ DeclarativeOpenGLRenderNode is created at the first use, not by
    'DeclarativeOpenGLRenderNode(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ DeclarativeOpenGLRenderNode.
  - Qt tells when it has removed the C++ DeclarativeOpenGLRenderNode. Every
    call on the cute object, and every use of it as an argument, then raises
    'RuntimeError', and nothing reaches C++.
  - Each name of Qt's DeclarativeOpenGLRenderNode that has no cute function
    yet, '__init__', holds a function that raises 'NotImplementedError', and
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
  __qt_class__ = 'DeclarativeOpenGLRenderNode'

  #  Qt's DeclarativeOpenGLRenderNode is built on more than one class. The
  #  part of a C++ DeclarativeOpenGLRenderNode that belongs to a class after
  #  the first begins somewhere inside the object, and the ritual named for
  #  that class gives where; see 'CuteMixin._addressAs'.
  __cast_rituals__ = {
      'DeclarativeAbstractRenderNode':
          'ritual_cast_DeclarativeOpenGLRenderNode_DeclarativeAbstractRenderNode',
      'QOpenGLFunctions':
          'ritual_cast_DeclarativeOpenGLRenderNode_QOpenGLFunctions',
  }

  #  A C++ DeclarativeOpenGLRenderNode Python makes is of a Cute++ class, in
  #  which Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_DeclarativeOpenGLRenderNode'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's DeclarativeOpenGLRenderNode, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  m_texture = Field()
  m_imageNode = Field()
  m_window = Field()
  m_textureOptions = Field()
  m_textureSize = Field()
  m_recreateFbo = Field()
  m_fbo = Field()
  m_resolvedFbo = Field()
  m_selectionFbo = Field()
  m_program = Field()
  m_shaderAttribLoc = Field()
  m_colorUniformLoc = Field()
  m_minUniformLoc = Field()
  m_deltaUniformLoc = Field()
  m_pointSizeUniformLoc = Field()
  m_matrixUniformLoc = Field()
  m_renderNeeded = Field()
  m_rect = Field()
  m_antialiasing = Field()
  m_mouseEvents = Field()
  m_mouseEventResponses = Field()
  m_selectionRenderNeeded = Field()
  m_mousePressPos = Field()
  m_mousePressed = Field()
  m_lastPressSeries = Field()
  m_lastHoverSeries = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_texture.GET
  def _getM_texture(self) -> Optional[QSGTexture]:
    """
    Reads Qt's data member 'QSGTexture *
    DeclarativeOpenGLRenderNode::m_texture'.
    """
    #  reads the data member QSGTexture *
    #      DeclarativeOpenGLRenderNode::m_texture
    address = self.uglySide.call(
        'ritual_get_27DeclarativeOpenGLRenderNode9m_texture',
    )
    from ..QtQuick import QSGTexture
    return QSGTexture._cuteAt(address)

  @m_imageNode.GET
  def _getM_imageNode(self) -> Optional[QSGImageNode]:
    """
    Reads Qt's data member 'QSGImageNode *
    DeclarativeOpenGLRenderNode::m_imageNode'.
    """
    #  reads the data member QSGImageNode *
    #      DeclarativeOpenGLRenderNode::m_imageNode
    address = self.uglySide.call(
        'ritual_get_27DeclarativeOpenGLRenderNode11m_imageNode',
    )
    from ..QtQuick import QSGImageNode
    return QSGImageNode._cuteAt(address)

  @m_window.GET
  def _getM_window(self) -> Optional[QQuickWindow]:
    """
    Reads Qt's data member 'QQuickWindow *
    DeclarativeOpenGLRenderNode::m_window'.
    """
    #  reads the data member QQuickWindow *
    #      DeclarativeOpenGLRenderNode::m_window
    address = self.uglySide.call(
        'ritual_get_27DeclarativeOpenGLRenderNode8m_window',
    )
    return QQuickWindow._cuteAt(address)

  @m_textureOptions.GET
  def _getM_textureOptions(self) -> QQuickWindow.CreateTextureOptions:
    """
    Reads Qt's data member 'QQuickWindow::CreateTextureOptions
    DeclarativeOpenGLRenderNode::m_textureOptions'.
    """
    #  reads the data member QQuickWindow::CreateTextureOptions
    #      DeclarativeOpenGLRenderNode::m_textureOptions
    return QQuickWindow.CreateTextureOptions(self.uglySide.call(
        'ritual_get_27DeclarativeOpenGLRenderNode16m_textureOptions',
    ))

  @m_textureSize.GET
  def _getM_textureSize(self) -> QSize:
    """
    Reads Qt's data member 'QSize DeclarativeOpenGLRenderNode::m_textureSize'
    in place: what it gives stands for the member itself, and a change made
    through it changes this DeclarativeOpenGLRenderNode. It keeps this object
    alive while it is held.
    """
    #  reads the data member QSize DeclarativeOpenGLRenderNode::m_textureSize
    address = self.uglySide.call(
        'ritual_get_27DeclarativeOpenGLRenderNode13m_textureSize',
    )
    from ..QtCore import QSize
    return QSize._cuteInside(address, self)

  @m_recreateFbo.GET
  def _getM_recreateFbo(self) -> bool:
    """
    Reads Qt's data member 'bool DeclarativeOpenGLRenderNode::m_recreateFbo'.
    """
    #  reads the data member bool DeclarativeOpenGLRenderNode::m_recreateFbo
    return self.uglySide.call(
        'ritual_get_27DeclarativeOpenGLRenderNode13m_recreateFbo',
    )

  @m_fbo.GET
  def _getM_fbo(self) -> Optional[QOpenGLFramebufferObject]:
    """
    Reads Qt's data member 'QOpenGLFramebufferObject *
    DeclarativeOpenGLRenderNode::m_fbo'.
    """
    #  reads the data member QOpenGLFramebufferObject *
    #      DeclarativeOpenGLRenderNode::m_fbo
    address = self.uglySide.call(
        'ritual_get_27DeclarativeOpenGLRenderNode5m_fbo',
    )
    from ..QtOpenGL import QOpenGLFramebufferObject
    return QOpenGLFramebufferObject._cuteAt(address)

  @m_resolvedFbo.GET
  def _getM_resolvedFbo(self) -> Optional[QOpenGLFramebufferObject]:
    """
    Reads Qt's data member 'QOpenGLFramebufferObject *
    DeclarativeOpenGLRenderNode::m_resolvedFbo'.
    """
    #  reads the data member QOpenGLFramebufferObject *
    #      DeclarativeOpenGLRenderNode::m_resolvedFbo
    address = self.uglySide.call(
        'ritual_get_27DeclarativeOpenGLRenderNode13m_resolvedFbo',
    )
    from ..QtOpenGL import QOpenGLFramebufferObject
    return QOpenGLFramebufferObject._cuteAt(address)

  @m_selectionFbo.GET
  def _getM_selectionFbo(self) -> Optional[QOpenGLFramebufferObject]:
    """
    Reads Qt's data member 'QOpenGLFramebufferObject *
    DeclarativeOpenGLRenderNode::m_selectionFbo'.
    """
    #  reads the data member QOpenGLFramebufferObject *
    #      DeclarativeOpenGLRenderNode::m_selectionFbo
    address = self.uglySide.call(
        'ritual_get_27DeclarativeOpenGLRenderNode14m_selectionFbo',
    )
    from ..QtOpenGL import QOpenGLFramebufferObject
    return QOpenGLFramebufferObject._cuteAt(address)

  @m_program.GET
  def _getM_program(self) -> Optional[QOpenGLShaderProgram]:
    """
    Reads Qt's data member 'QOpenGLShaderProgram *
    DeclarativeOpenGLRenderNode::m_program'.
    """
    #  reads the data member QOpenGLShaderProgram *
    #      DeclarativeOpenGLRenderNode::m_program
    address = self.uglySide.call(
        'ritual_get_27DeclarativeOpenGLRenderNode9m_program',
    )
    from ..QtOpenGL import QOpenGLShaderProgram
    return QOpenGLShaderProgram._cuteAt(address)

  @m_shaderAttribLoc.GET
  def _getM_shaderAttribLoc(self) -> int:
    """
    Reads Qt's data member 'int
    DeclarativeOpenGLRenderNode::m_shaderAttribLoc'.
    """
    #  reads the data member int
    #      DeclarativeOpenGLRenderNode::m_shaderAttribLoc
    return self.uglySide.call(
        'ritual_get_27DeclarativeOpenGLRenderNode17m_shaderAttribLoc',
    )

  @m_colorUniformLoc.GET
  def _getM_colorUniformLoc(self) -> int:
    """
    Reads Qt's data member 'int
    DeclarativeOpenGLRenderNode::m_colorUniformLoc'.
    """
    #  reads the data member int
    #      DeclarativeOpenGLRenderNode::m_colorUniformLoc
    return self.uglySide.call(
        'ritual_get_27DeclarativeOpenGLRenderNode17m_colorUniformLoc',
    )

  @m_minUniformLoc.GET
  def _getM_minUniformLoc(self) -> int:
    """
    Reads Qt's data member 'int
    DeclarativeOpenGLRenderNode::m_minUniformLoc'.
    """
    #  reads the data member int DeclarativeOpenGLRenderNode::m_minUniformLoc
    return self.uglySide.call(
        'ritual_get_27DeclarativeOpenGLRenderNode15m_minUniformLoc',
    )

  @m_deltaUniformLoc.GET
  def _getM_deltaUniformLoc(self) -> int:
    """
    Reads Qt's data member 'int
    DeclarativeOpenGLRenderNode::m_deltaUniformLoc'.
    """
    #  reads the data member int
    #      DeclarativeOpenGLRenderNode::m_deltaUniformLoc
    return self.uglySide.call(
        'ritual_get_27DeclarativeOpenGLRenderNode17m_deltaUniformLoc',
    )

  @m_pointSizeUniformLoc.GET
  def _getM_pointSizeUniformLoc(self) -> int:
    """
    Reads Qt's data member 'int
    DeclarativeOpenGLRenderNode::m_pointSizeUniformLoc'.
    """
    #  reads the data member int
    #      DeclarativeOpenGLRenderNode::m_pointSizeUniformLoc
    return self.uglySide.call(
        'ritual_get_27DeclarativeOpenGLRenderNode21m_pointSizeUniformLoc',
    )

  @m_matrixUniformLoc.GET
  def _getM_matrixUniformLoc(self) -> int:
    """
    Reads Qt's data member 'int
    DeclarativeOpenGLRenderNode::m_matrixUniformLoc'.
    """
    #  reads the data member int
    #      DeclarativeOpenGLRenderNode::m_matrixUniformLoc
    return self.uglySide.call(
        'ritual_get_27DeclarativeOpenGLRenderNode18m_matrixUniformLoc',
    )

  @m_renderNeeded.GET
  def _getM_renderNeeded(self) -> bool:
    """
    Reads Qt's data member 'bool
    DeclarativeOpenGLRenderNode::m_renderNeeded'.
    """
    #  reads the data member bool DeclarativeOpenGLRenderNode::m_renderNeeded
    return self.uglySide.call(
        'ritual_get_27DeclarativeOpenGLRenderNode14m_renderNeeded',
    )

  @m_rect.GET
  def _getM_rect(self) -> QRectF:
    """
    Reads Qt's data member 'QRectF DeclarativeOpenGLRenderNode::m_rect' in
    place: what it gives stands for the member itself, and a change made
    through it changes this DeclarativeOpenGLRenderNode. It keeps this object
    alive while it is held.
    """
    #  reads the data member QRectF DeclarativeOpenGLRenderNode::m_rect
    address = self.uglySide.call(
        'ritual_get_27DeclarativeOpenGLRenderNode6m_rect',
    )
    from ..QtCore import QRectF
    return QRectF._cuteInside(address, self)

  @m_antialiasing.GET
  def _getM_antialiasing(self) -> bool:
    """
    Reads Qt's data member 'bool
    DeclarativeOpenGLRenderNode::m_antialiasing'.
    """
    #  reads the data member bool DeclarativeOpenGLRenderNode::m_antialiasing
    return self.uglySide.call(
        'ritual_get_27DeclarativeOpenGLRenderNode14m_antialiasing',
    )

  @m_mouseEvents.GET
  def _getM_mouseEvents(self) -> QList[QMouseEvent]:
    """
    Reads Qt's data member 'QList<QMouseEvent *>
    DeclarativeOpenGLRenderNode::m_mouseEvents' in place: what it gives
    stands for the member itself, and a change made through it changes this
    DeclarativeOpenGLRenderNode. It keeps this object alive while it is held.
    """
    #  reads the data member QList<QMouseEvent *>
    #      DeclarativeOpenGLRenderNode::m_mouseEvents
    address = self.uglySide.call(
        'ritual_get_27DeclarativeOpenGLRenderNode13m_mouseEvents',
    )
    from ..QtGui import QMouseEvent
    return QList[QMouseEvent]._cuteInside(address, self)

  @m_mouseEventResponses.GET
  def _getM_mouseEventResponses(self) -> QList[MouseEventResponse]:
    """
    Reads Qt's data member 'QList<MouseEventResponse>
    DeclarativeOpenGLRenderNode::m_mouseEventResponses' in place: what it
    gives stands for the member itself, and a change made through it changes
    this DeclarativeOpenGLRenderNode. It keeps this object alive while it is
    held.
    """
    #  reads the data member QList<MouseEventResponse>
    #      DeclarativeOpenGLRenderNode::m_mouseEventResponses
    address = self.uglySide.call(
        'ritual_get_27DeclarativeOpenGLRenderNode21m_mouseEventResponses',
    )
    from . import MouseEventResponse
    return QList[MouseEventResponse]._cuteInside(address, self)

  @m_selectionRenderNeeded.GET
  def _getM_selectionRenderNeeded(self) -> bool:
    """
    Reads Qt's data member 'bool
    DeclarativeOpenGLRenderNode::m_selectionRenderNeeded'.
    """
    #  reads the data member bool
    #      DeclarativeOpenGLRenderNode::m_selectionRenderNeeded
    return self.uglySide.call(
        'ritual_get_27DeclarativeOpenGLRenderNode23m_selectionRenderNeeded',
    )

  @m_mousePressPos.GET
  def _getM_mousePressPos(self) -> QPoint:
    """
    Reads Qt's data member 'QPoint
    DeclarativeOpenGLRenderNode::m_mousePressPos' in place: what it gives
    stands for the member itself, and a change made through it changes this
    DeclarativeOpenGLRenderNode. It keeps this object alive while it is held.
    """
    #  reads the data member QPoint
    #      DeclarativeOpenGLRenderNode::m_mousePressPos
    address = self.uglySide.call(
        'ritual_get_27DeclarativeOpenGLRenderNode15m_mousePressPos',
    )
    from ..QtCore import QPoint
    return QPoint._cuteInside(address, self)

  @m_mousePressed.GET
  def _getM_mousePressed(self) -> bool:
    """
    Reads Qt's data member 'bool
    DeclarativeOpenGLRenderNode::m_mousePressed'.
    """
    #  reads the data member bool DeclarativeOpenGLRenderNode::m_mousePressed
    return self.uglySide.call(
        'ritual_get_27DeclarativeOpenGLRenderNode14m_mousePressed',
    )

  @m_lastPressSeries.GET
  def _getM_lastPressSeries(self) -> Optional[QXYSeries]:
    """
    Reads Qt's data member 'const QXYSeries *
    DeclarativeOpenGLRenderNode::m_lastPressSeries'.
    """
    #  reads the data member const QXYSeries *
    #      DeclarativeOpenGLRenderNode::m_lastPressSeries
    address = self.uglySide.call(
        'ritual_get_27DeclarativeOpenGLRenderNode17m_lastPressSeries',
    )
    from ..QtCharts import QXYSeries
    return QXYSeries._cuteAt(address)

  @m_lastHoverSeries.GET
  def _getM_lastHoverSeries(self) -> Optional[QXYSeries]:
    """
    Reads Qt's data member 'const QXYSeries *
    DeclarativeOpenGLRenderNode::m_lastHoverSeries'.
    """
    #  reads the data member const QXYSeries *
    #      DeclarativeOpenGLRenderNode::m_lastHoverSeries
    address = self.uglySide.call(
        'ritual_get_27DeclarativeOpenGLRenderNode17m_lastHoverSeries',
    )
    from ..QtCharts import QXYSeries
    return QXYSeries._cuteAt(address)

  def metaObject(self) -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject *DeclarativeOpenGLRenderNode::metaObject()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/declarativeopenglrendernode.html#metaObject

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *DeclarativeOpenGLRenderNode::metaObject() const
    address = self.uglySide.call(
        'ritual_ZNK27DeclarativeOpenGLRenderNode10metaObjectEv',
    )
    from ..QtCore import QMetaObject
    return QMetaObject._cuteAt(address)

  def textureSize(self) -> QSize:
    """
    Calls Qt's 'QSize DeclarativeOpenGLRenderNode::textureSize() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/declarativeopenglrendernode.html#textureSize

    Returns
    -------

    QSize
      A new cute QSize around the copy Qt gave back. Python owns it.
    """
    #  QSize DeclarativeOpenGLRenderNode::textureSize() const
    ritual = 'ritual_ZNK27DeclarativeOpenGLRenderNode11textureSizeEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK27DeclarativeOpenGLRenderNode11textureSizeEv'
    address = self.uglySide.call(ritual)
    from ..QtCore import QSize
    return QSize._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_texture.SET
  def _setM_texture(self, value: QSGTexture) -> None:
    """
    Writes Qt's data member 'QSGTexture *
    DeclarativeOpenGLRenderNode::m_texture'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from ..QtQuick import QSGTexture
    if not isinstance(value, (QSGTexture, NoneType)):
      raise TypeException('m_texture', value, QSGTexture, NoneType)
    #  writes the data member QSGTexture *
    #      DeclarativeOpenGLRenderNode::m_texture
    self.uglySide.call(
        'ritual_set_27DeclarativeOpenGLRenderNode9m_texture',
        self._addressOf(value),
    )

  @m_imageNode.SET
  def _setM_imageNode(self, value: QSGImageNode) -> None:
    """
    Writes Qt's data member 'QSGImageNode *
    DeclarativeOpenGLRenderNode::m_imageNode'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from ..QtQuick import QSGImageNode
    if not isinstance(value, (QSGImageNode, NoneType)):
      raise TypeException('m_imageNode', value, QSGImageNode, NoneType)
    #  writes the data member QSGImageNode *
    #      DeclarativeOpenGLRenderNode::m_imageNode
    self.uglySide.call(
        'ritual_set_27DeclarativeOpenGLRenderNode11m_imageNode',
        self._addressOf(value),
    )

  @m_window.SET
  def _setM_window(self, value: QQuickWindow) -> None:
    """
    Writes Qt's data member 'QQuickWindow *
    DeclarativeOpenGLRenderNode::m_window'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, (QQuickWindow, NoneType)):
      raise TypeException('m_window', value, QQuickWindow, NoneType)
    #  writes the data member QQuickWindow *
    #      DeclarativeOpenGLRenderNode::m_window
    self.uglySide.call(
        'ritual_set_27DeclarativeOpenGLRenderNode8m_window',
        self._addressOf(value),
    )

  @m_textureOptions.SET
  def _setM_textureOptions(
      self,
      value: QQuickWindow.CreateTextureOptions,
  ) -> None:
    """
    Writes Qt's data member 'QQuickWindow::CreateTextureOptions
    DeclarativeOpenGLRenderNode::m_textureOptions'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, QQuickWindow.CreateTextureOptions):
      raise TypeException(
          'm_textureOptions', value, QQuickWindow.CreateTextureOptions)
    #  writes the data member QQuickWindow::CreateTextureOptions
    #      DeclarativeOpenGLRenderNode::m_textureOptions
    self.uglySide.call(
        'ritual_set_27DeclarativeOpenGLRenderNode16m_textureOptions',
        value.value,
    )

  @m_textureSize.SET
  def _setM_textureSize(self, value: QSize) -> None:
    """
    Writes Qt's data member 'QSize
    DeclarativeOpenGLRenderNode::m_textureSize'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from ..QtCore import QSize
    if not isinstance(value, QSize):
      raise TypeException('m_textureSize', value, QSize)
    #  writes the data member QSize
    #      DeclarativeOpenGLRenderNode::m_textureSize
    self.uglySide.call(
        'ritual_set_27DeclarativeOpenGLRenderNode13m_textureSize',
        self._valueOf(value),
    )

  @m_recreateFbo.SET
  def _setM_recreateFbo(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    DeclarativeOpenGLRenderNode::m_recreateFbo'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_recreateFbo', value, bool)
    #  writes the data member bool DeclarativeOpenGLRenderNode::m_recreateFbo
    self.uglySide.call(
        'ritual_set_27DeclarativeOpenGLRenderNode13m_recreateFbo', value,
    )

  @m_fbo.SET
  def _setM_fbo(self, value: QOpenGLFramebufferObject) -> None:
    """
    Writes Qt's data member 'QOpenGLFramebufferObject *
    DeclarativeOpenGLRenderNode::m_fbo'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    from ..QtOpenGL import QOpenGLFramebufferObject
    if not isinstance(value, (QOpenGLFramebufferObject, NoneType)):
      raise TypeException('m_fbo', value, QOpenGLFramebufferObject, NoneType)
    #  writes the data member QOpenGLFramebufferObject *
    #      DeclarativeOpenGLRenderNode::m_fbo
    self.uglySide.call(
        'ritual_set_27DeclarativeOpenGLRenderNode5m_fbo',
        self._addressOf(value),
    )

  @m_resolvedFbo.SET
  def _setM_resolvedFbo(self, value: QOpenGLFramebufferObject) -> None:
    """
    Writes Qt's data member 'QOpenGLFramebufferObject *
    DeclarativeOpenGLRenderNode::m_resolvedFbo'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from ..QtOpenGL import QOpenGLFramebufferObject
    if not isinstance(value, (QOpenGLFramebufferObject, NoneType)):
      raise TypeException(
          'm_resolvedFbo', value, QOpenGLFramebufferObject, NoneType)
    #  writes the data member QOpenGLFramebufferObject *
    #      DeclarativeOpenGLRenderNode::m_resolvedFbo
    self.uglySide.call(
        'ritual_set_27DeclarativeOpenGLRenderNode13m_resolvedFbo',
        self._addressOf(value),
    )

  @m_selectionFbo.SET
  def _setM_selectionFbo(self, value: QOpenGLFramebufferObject) -> None:
    """
    Writes Qt's data member 'QOpenGLFramebufferObject *
    DeclarativeOpenGLRenderNode::m_selectionFbo'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from ..QtOpenGL import QOpenGLFramebufferObject
    if not isinstance(value, (QOpenGLFramebufferObject, NoneType)):
      raise TypeException(
          'm_selectionFbo', value, QOpenGLFramebufferObject, NoneType)
    #  writes the data member QOpenGLFramebufferObject *
    #      DeclarativeOpenGLRenderNode::m_selectionFbo
    self.uglySide.call(
        'ritual_set_27DeclarativeOpenGLRenderNode14m_selectionFbo',
        self._addressOf(value),
    )

  @m_program.SET
  def _setM_program(self, value: QOpenGLShaderProgram) -> None:
    """
    Writes Qt's data member 'QOpenGLShaderProgram *
    DeclarativeOpenGLRenderNode::m_program'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from ..QtOpenGL import QOpenGLShaderProgram
    if not isinstance(value, (QOpenGLShaderProgram, NoneType)):
      raise TypeException('m_program', value, QOpenGLShaderProgram, NoneType)
    #  writes the data member QOpenGLShaderProgram *
    #      DeclarativeOpenGLRenderNode::m_program
    self.uglySide.call(
        'ritual_set_27DeclarativeOpenGLRenderNode9m_program',
        self._addressOf(value),
    )

  @m_shaderAttribLoc.SET
  def _setM_shaderAttribLoc(self, value: int) -> None:
    """
    Writes Qt's data member 'int
    DeclarativeOpenGLRenderNode::m_shaderAttribLoc'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_shaderAttribLoc', value, int)
    #  writes the data member int
    #      DeclarativeOpenGLRenderNode::m_shaderAttribLoc
    self.uglySide.call(
        'ritual_set_27DeclarativeOpenGLRenderNode17m_shaderAttribLoc', value,
    )

  @m_colorUniformLoc.SET
  def _setM_colorUniformLoc(self, value: int) -> None:
    """
    Writes Qt's data member 'int
    DeclarativeOpenGLRenderNode::m_colorUniformLoc'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_colorUniformLoc', value, int)
    #  writes the data member int
    #      DeclarativeOpenGLRenderNode::m_colorUniformLoc
    self.uglySide.call(
        'ritual_set_27DeclarativeOpenGLRenderNode17m_colorUniformLoc', value,
    )

  @m_minUniformLoc.SET
  def _setM_minUniformLoc(self, value: int) -> None:
    """
    Writes Qt's data member 'int
    DeclarativeOpenGLRenderNode::m_minUniformLoc'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_minUniformLoc', value, int)
    #  writes the data member int
    #      DeclarativeOpenGLRenderNode::m_minUniformLoc
    self.uglySide.call(
        'ritual_set_27DeclarativeOpenGLRenderNode15m_minUniformLoc', value,
    )

  @m_deltaUniformLoc.SET
  def _setM_deltaUniformLoc(self, value: int) -> None:
    """
    Writes Qt's data member 'int
    DeclarativeOpenGLRenderNode::m_deltaUniformLoc'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_deltaUniformLoc', value, int)
    #  writes the data member int
    #      DeclarativeOpenGLRenderNode::m_deltaUniformLoc
    self.uglySide.call(
        'ritual_set_27DeclarativeOpenGLRenderNode17m_deltaUniformLoc', value,
    )

  @m_pointSizeUniformLoc.SET
  def _setM_pointSizeUniformLoc(self, value: int) -> None:
    """
    Writes Qt's data member 'int
    DeclarativeOpenGLRenderNode::m_pointSizeUniformLoc'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_pointSizeUniformLoc', value, int)
    #  writes the data member int
    #      DeclarativeOpenGLRenderNode::m_pointSizeUniformLoc
    self.uglySide.call(
        'ritual_set_27DeclarativeOpenGLRenderNode21m_pointSizeUniformLoc',
        value,
    )

  @m_matrixUniformLoc.SET
  def _setM_matrixUniformLoc(self, value: int) -> None:
    """
    Writes Qt's data member 'int
    DeclarativeOpenGLRenderNode::m_matrixUniformLoc'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_matrixUniformLoc', value, int)
    #  writes the data member int
    #      DeclarativeOpenGLRenderNode::m_matrixUniformLoc
    self.uglySide.call(
        'ritual_set_27DeclarativeOpenGLRenderNode18m_matrixUniformLoc',
        value,
    )

  @m_renderNeeded.SET
  def _setM_renderNeeded(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    DeclarativeOpenGLRenderNode::m_renderNeeded'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_renderNeeded', value, bool)
    #  writes the data member bool
    #      DeclarativeOpenGLRenderNode::m_renderNeeded
    self.uglySide.call(
        'ritual_set_27DeclarativeOpenGLRenderNode14m_renderNeeded', value,
    )

  @m_rect.SET
  def _setM_rect(self, value: QRectF) -> None:
    """
    Writes Qt's data member 'QRectF DeclarativeOpenGLRenderNode::m_rect'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QRectF
    if not isinstance(value, QRectF):
      raise TypeException('m_rect', value, QRectF)
    #  writes the data member QRectF DeclarativeOpenGLRenderNode::m_rect
    self.uglySide.call(
        'ritual_set_27DeclarativeOpenGLRenderNode6m_rect',
        self._valueOf(value),
    )

  @m_antialiasing.SET
  def _setM_antialiasing(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    DeclarativeOpenGLRenderNode::m_antialiasing'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_antialiasing', value, bool)
    #  writes the data member bool
    #      DeclarativeOpenGLRenderNode::m_antialiasing
    self.uglySide.call(
        'ritual_set_27DeclarativeOpenGLRenderNode14m_antialiasing', value,
    )

  @m_mouseEvents.SET
  def _setM_mouseEvents(self, value: QList[QMouseEvent]) -> None:
    """
    Writes Qt's data member 'QList<QMouseEvent *>
    DeclarativeOpenGLRenderNode::m_mouseEvents'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from ..QtGui import QMouseEvent
    if isinstance(value, (list, tuple)):
      value = QList[QMouseEvent](value)
    if not isinstance(value, QList[QMouseEvent]):
      raise TypeException('m_mouseEvents', value, QList[QMouseEvent])
    #  writes the data member QList<QMouseEvent *>
    #      DeclarativeOpenGLRenderNode::m_mouseEvents
    self.uglySide.call(
        'ritual_set_27DeclarativeOpenGLRenderNode13m_mouseEvents',
        self._valueOf(value),
    )

  @m_mouseEventResponses.SET
  def _setM_mouseEventResponses(
      self,
      value: QList[MouseEventResponse],
  ) -> None:
    """
    Writes Qt's data member 'QList<MouseEventResponse>
    DeclarativeOpenGLRenderNode::m_mouseEventResponses'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    from . import MouseEventResponse
    if isinstance(value, (list, tuple)):
      value = QList[MouseEventResponse](value)
    if not isinstance(value, QList[MouseEventResponse]):
      raise TypeException(
          'm_mouseEventResponses', value, QList[MouseEventResponse])
    #  writes the data member QList<MouseEventResponse>
    #      DeclarativeOpenGLRenderNode::m_mouseEventResponses
    self.uglySide.call(
        'ritual_set_27DeclarativeOpenGLRenderNode21m_mouseEventResponses',
        self._valueOf(value),
    )

  @m_selectionRenderNeeded.SET
  def _setM_selectionRenderNeeded(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    DeclarativeOpenGLRenderNode::m_selectionRenderNeeded'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_selectionRenderNeeded', value, bool)
    #  writes the data member bool
    #      DeclarativeOpenGLRenderNode::m_selectionRenderNeeded
    self.uglySide.call(
        'ritual_set_27DeclarativeOpenGLRenderNode23m_selectionRenderNeeded',
        value,
    )

  @m_mousePressPos.SET
  def _setM_mousePressPos(self, value: QPoint) -> None:
    """
    Writes Qt's data member 'QPoint
    DeclarativeOpenGLRenderNode::m_mousePressPos'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from ..QtCore import QPoint
    if not isinstance(value, QPoint):
      raise TypeException('m_mousePressPos', value, QPoint)
    #  writes the data member QPoint
    #      DeclarativeOpenGLRenderNode::m_mousePressPos
    self.uglySide.call(
        'ritual_set_27DeclarativeOpenGLRenderNode15m_mousePressPos',
        self._valueOf(value),
    )

  @m_mousePressed.SET
  def _setM_mousePressed(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    DeclarativeOpenGLRenderNode::m_mousePressed'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_mousePressed', value, bool)
    #  writes the data member bool
    #      DeclarativeOpenGLRenderNode::m_mousePressed
    self.uglySide.call(
        'ritual_set_27DeclarativeOpenGLRenderNode14m_mousePressed', value,
    )

  @m_lastPressSeries.SET
  def _setM_lastPressSeries(self, value: QXYSeries) -> None:
    """
    Writes Qt's data member 'const QXYSeries *
    DeclarativeOpenGLRenderNode::m_lastPressSeries'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from ..QtCharts import QXYSeries
    if not isinstance(value, (QXYSeries, NoneType)):
      raise TypeException('m_lastPressSeries', value, QXYSeries, NoneType)
    #  writes the data member const QXYSeries *
    #      DeclarativeOpenGLRenderNode::m_lastPressSeries
    self.uglySide.call(
        'ritual_set_27DeclarativeOpenGLRenderNode17m_lastPressSeries',
        self._addressOf(value),
    )

  @m_lastHoverSeries.SET
  def _setM_lastHoverSeries(self, value: QXYSeries) -> None:
    """
    Writes Qt's data member 'const QXYSeries *
    DeclarativeOpenGLRenderNode::m_lastHoverSeries'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from ..QtCharts import QXYSeries
    if not isinstance(value, (QXYSeries, NoneType)):
      raise TypeException('m_lastHoverSeries', value, QXYSeries, NoneType)
    #  writes the data member const QXYSeries *
    #      DeclarativeOpenGLRenderNode::m_lastHoverSeries
    self.uglySide.call(
        'ritual_set_27DeclarativeOpenGLRenderNode17m_lastHoverSeries',
        self._addressOf(value),
    )

  @overload(QSize)
  def setTextureSize(self, size: QSize) -> None:
    """
    Calls Qt's 'void DeclarativeOpenGLRenderNode::setTextureSize(const QSize
    &size)'.

    Qt's own words:
    https://doc.qt.io/qt-6/declarativeopenglrendernode.html#setTextureSize

    Parameters
    ----------

    size : QSize
      Passed on as a value: Qt reads the C++ QSize, which stays Python's own.
    """
    #  void DeclarativeOpenGLRenderNode::setTextureSize(const QSize &size)
    ritual = (
        'ritual_ZN27DeclarativeOpenGLRenderNode14setTextureSizeERK5QSize')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN27DeclarativeOpenGLRenderNode14setTextureSizeERK5QS'
          'ize')
    self.uglySide.call(ritual, self._valueOf(size))

  @overload(QRectF)
  def setRect(self, rect: QRectF) -> None:
    """
    Calls Qt's 'void DeclarativeOpenGLRenderNode::setRect(const QRectF
    &rect)'.

    Qt's own words:
    https://doc.qt.io/qt-6/declarativeopenglrendernode.html#setRect

    Parameters
    ----------

    rect : QRectF
      Passed on as a value: Qt reads the C++ QRectF, which stays Python's
      own.
    """
    #  void DeclarativeOpenGLRenderNode::setRect(const QRectF &rect)
    ritual = 'ritual_ZN27DeclarativeOpenGLRenderNode7setRectERK6QRectF'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN27DeclarativeOpenGLRenderNode7setRectERK6QRectF'
    self.uglySide.call(ritual, self._valueOf(rect))

  @overload(bool)
  def setAntialiasing(self, enable: bool) -> None:
    """
    Calls Qt's 'void DeclarativeOpenGLRenderNode::setAntialiasing(bool
    enable)'.

    Qt's own words:
    https://doc.qt.io/qt-6/declarativeopenglrendernode.html#setAntialiasing

    Parameters
    ----------

    enable : bool
      Passed on as it is.
    """
    #  void DeclarativeOpenGLRenderNode::setAntialiasing(bool enable)
    ritual = 'ritual_ZN27DeclarativeOpenGLRenderNode15setAntialiasingEb'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN27DeclarativeOpenGLRenderNode15setAntialiasingEb')
    self.uglySide.call(ritual, enable)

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
    Qt's
    'DeclarativeOpenGLRenderNode::DeclarativeOpenGLRenderNode(QQuickWindow
    *window)': leans on
    'DeclarativeOpenGLRenderNode::qt_metacall(QMetaObject::Call, int,
    void**)', which Qt's source does not mark for use from outside Qt and has
    no code for that could be taken.
    """
    raise NotImplementedError(
        "'DeclarativeOpenGLRenderNode.__init__' has no cute function yet. "
        "Qt's "
        "'DeclarativeOpenGLRenderNode::DeclarativeOpenGLRenderNode(QQuickWin"
        "dow *window)': leans on "
        "'DeclarativeOpenGLRenderNode::qt_metacall(QMetaObject::Call, int, "
        "void**)', which Qt's source does not mark for use from outside Qt "
        "and has no code for that could be taken.")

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

  def initGL(self) -> None:
    """
    Calls Qt's 'void DeclarativeOpenGLRenderNode::initGL()'.

    Qt's own words:
    https://doc.qt.io/qt-6/declarativeopenglrendernode.html#initGL
    """
    #  void DeclarativeOpenGLRenderNode::initGL()
    self.uglySide.call('ritual_ZN27DeclarativeOpenGLRenderNode6initGLEv')

  @overload(QList[QMouseEvent])
  def addMouseEvents(self, events: QList[QMouseEvent]) -> None:
    """
    Calls Qt's 'void DeclarativeOpenGLRenderNode::addMouseEvents(const
    QList<QMouseEvent *> &events)'.

    Qt's own words:
    https://doc.qt.io/qt-6/declarativeopenglrendernode.html#addMouseEvents

    Parameters
    ----------

    events : QList[QMouseEvent]
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.
    """
    #  void DeclarativeOpenGLRenderNode::addMouseEvents(const
    #      QList<QMouseEvent *> &events)
    ritual = (
        'ritual_ZN27DeclarativeOpenGLRenderNode14addMouseEventsERK5QListIP1'
        '1QMouseEventE')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN27DeclarativeOpenGLRenderNode14addMouseEventsERK5QL'
          'istIP11QMouseEventE')
    self.uglySide.call(ritual, self._valueOf(events))

  @overload(QList[MouseEventResponse])
  def takeMouseEventResponses(
      self,
      responses: QList[MouseEventResponse],
  ) -> QList[MouseEventResponse]:
    """
    Calls Qt's 'void DeclarativeOpenGLRenderNode::takeMouseEventResponses(
    QList<MouseEventResponse> &responses)'.

    Qt's own words:
    https://doc.qt.io/qt-6/declarativeopenglrendernode.html

    Parameters
    ----------

    responses : QList[MouseEventResponse]
      Passed on as the address of its C++ list, which Qt reads and may
      change: the list as Qt left it is given back after the result.

    Returns
    -------

    QList[MouseEventResponse]
      What Qt left in 'responses', in that order.
    """
    #  void DeclarativeOpenGLRenderNode::takeMouseEventResponses(
    #      QList<MouseEventResponse> &responses)
    ritual = (
        'ritual_ZN27DeclarativeOpenGLRenderNode23takeMouseEventResponsesER5'
        'QListI18MouseEventResponseE')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN27DeclarativeOpenGLRenderNode23takeMouseEventRespon'
          'sesER5QListI18MouseEventResponseE')
    self.uglySide.call(ritual, self._valueOf(responses))
    return responses

  def render(self) -> None:
    """
    Calls Qt's 'void DeclarativeOpenGLRenderNode::render()'.

    Qt's own words:
    https://doc.qt.io/qt-6/declarativeopenglrendernode.html#render
    """
    #  void DeclarativeOpenGLRenderNode::render()
    self.uglySide.call('ritual_ZN27DeclarativeOpenGLRenderNode6renderEv')

  @overload(bool)
  def renderGL(self, selection: bool) -> None:
    """
    Calls Qt's 'void DeclarativeOpenGLRenderNode::renderGL(bool selection)'.

    Qt's own words:
    https://doc.qt.io/qt-6/declarativeopenglrendernode.html#renderGL

    Parameters
    ----------

    selection : bool
      Passed on as it is.
    """
    #  void DeclarativeOpenGLRenderNode::renderGL(bool selection)
    self.uglySide.call(
        'ritual_ZN27DeclarativeOpenGLRenderNode8renderGLEb', selection,
    )

  def renderSelection(self) -> None:
    """
    Calls Qt's 'void DeclarativeOpenGLRenderNode::renderSelection()'.

    Qt's own words:
    https://doc.qt.io/qt-6/declarativeopenglrendernode.html#renderSelection
    """
    #  void DeclarativeOpenGLRenderNode::renderSelection()
    self.uglySide.call(
        'ritual_ZN27DeclarativeOpenGLRenderNode15renderSelectionEv',
    )

  def renderVisual(self) -> None:
    """
    Calls Qt's 'void DeclarativeOpenGLRenderNode::renderVisual()'.

    Qt's own words:
    https://doc.qt.io/qt-6/declarativeopenglrendernode.html#renderVisual
    """
    #  void DeclarativeOpenGLRenderNode::renderVisual()
    self.uglySide.call(
        'ritual_ZN27DeclarativeOpenGLRenderNode12renderVisualEv',
    )

  def recreateFBO(self) -> None:
    """
    Calls Qt's 'void DeclarativeOpenGLRenderNode::recreateFBO()'.

    Qt's own words:
    https://doc.qt.io/qt-6/declarativeopenglrendernode.html#recreateFBO
    """
    #  void DeclarativeOpenGLRenderNode::recreateFBO()
    self.uglySide.call(
        'ritual_ZN27DeclarativeOpenGLRenderNode11recreateFBOEv',
    )

  @overload(QXYSeries)
  @overload(NoneType)
  def cleanXYSeriesResources(self, series: Optional[QXYSeries]) -> None:
    """
    Calls Qt's 'void
    DeclarativeOpenGLRenderNode::cleanXYSeriesResources(const QXYSeries
    *series)'.

    Qt's own words:
    https://doc.qt.io/qt-6/declarativeopenglrendernode.html

    Parameters
    ----------

    series : Optional[QXYSeries]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void DeclarativeOpenGLRenderNode::cleanXYSeriesResources(const
    #      QXYSeries *series)
    self.uglySide.call(
        'ritual_ZN27DeclarativeOpenGLRenderNode22cleanXYSeriesResourcesEPK9'
        'QXYSeries',
        self._addressOf(series),
    )

  def handleMouseEvents(self) -> None:
    """
    Calls Qt's 'void DeclarativeOpenGLRenderNode::handleMouseEvents()'.

    Qt's own words:
    https://doc.qt.io/qt-6/declarativeopenglrendernode.html#handleMouseEvents
    """
    #  void DeclarativeOpenGLRenderNode::handleMouseEvents()
    self.uglySide.call(
        'ritual_ZN27DeclarativeOpenGLRenderNode17handleMouseEventsEv',
    )

  @overload(QMouseEvent)
  @overload(NoneType)
  def findSeriesAtEvent(
      self,
      event: Optional[QMouseEvent],
  ) -> Optional[QXYSeries]:
    """
    Calls Qt's 'const QXYSeries
    *DeclarativeOpenGLRenderNode::findSeriesAtEvent(const QMouseEvent
    *event)'.

    Qt's own words:
    https://doc.qt.io/qt-6/declarativeopenglrendernode.html#findSeriesAtEvent

    Parameters
    ----------

    event : Optional[QMouseEvent]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    Optional[QXYSeries]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QXYSeries *DeclarativeOpenGLRenderNode::findSeriesAtEvent(const
    #      QMouseEvent *event)
    address = self.uglySide.call(
        'ritual_ZN27DeclarativeOpenGLRenderNode17findSeriesAtEventEPK11QMou'
        'seEvent',
        self._addressOf(event),
    )
    from ..QtCharts import QXYSeries
    return QXYSeries._cuteAt(address)
