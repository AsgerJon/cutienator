"""
GLWidget binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCharts/6.12.0/QtCharts/private/glwidget_p.h, Qt 6.12.0. Changes made
#  here are lost.
#
#  Qt means GLWidget to be private: it declares the class in a header it
#  calls private. cutienator does not care. Qt hands objects of the class out
#  all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import WAIT
from ..QtGui import QOpenGLFunctions

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from ..QtCore import QMetaObject
  from ..QtGui import QMouseEvent
  from . import QXYSeries
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QMouseEvent = WAIT['QMouseEvent']
  QXYSeries = WAIT['QtCharts:QXYSeries']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class GLWidget(QOpenGLFunctions):
  """
  The cute side of Qt's GLWidget: a plain Python object standing in front of
  one C++ GLWidget.

  What exists
  -----------

  Every function of Qt's GLWidget that has a ritual and that Python can call
  so far, 15 names in all: 'metaObject', 'needsReset', 'cleanup',
  'cleanXYSeriesResources', 'initializeGL', 'paintGL', 'resizeGL',
  'mouseDoubleClickEvent', 'mouseMoveEvent', 'mousePressEvent',
  'mouseReleaseEvent', 'findSeriesAtEvent', 'render', 'recreateSelectionFbo',
  'chartSeries'. None can be made from Python: one comes out of a function of
  another class that gives one back. The data members of Qt's GLWidget that
  Python can read are attributes, 19 in all: 'm_program',
  'm_shaderAttribLoc', 'm_colorUniformLoc', 'm_minUniformLoc',
  'm_deltaUniformLoc', 'm_pointSizeUniformLoc', 'm_matrixUniformLoc',
  'm_xyDataManager', 'm_antiAlias', 'm_view', 'm_selectionFbo', 'm_fboSize',
  'm_chart', 'm_recreateSelectionFbo', 'm_selectionRenderNeeded',
  'm_mousePressPos', 'm_mousePressed', 'm_lastPressSeries',
  'm_lastHoverSeries'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *GLWidget::qt_metacast(const char *a0)': one of Qt's own inner
    workings.
  - Qt's 'int GLWidget::qt_metacall(QMetaObject::Call a0, int a1, void
    **a2)': one of Qt's own inner workings.
  - Qt's 'GLWidget::~GLWidget()': the destructor: Python never removes a C++
    GLWidget.

  What has no ritual
  ------------------

  4 of the 22 functions Qt declares: 2 not a gap; 2 leans on 'GLWidget.

  What to expect
  --------------

  - The C++ GLWidget is created at the first use, not by 'GLWidget(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ GLWidget.
  - Qt tells when it has removed the C++ GLWidget. Every call on the cute
    object, and every use of it as an argument, then raises 'RuntimeError',
    and nothing reaches C++.
  - Each name of Qt's GLWidget that has no cute function yet, '__init__',
    holds a function that raises 'NotImplementedError', and its docstring
    says why.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'GLWidget'

  #  Qt's GLWidget is built on more than one class. The part of a C++
  #  GLWidget that belongs to a class after the first begins somewhere inside
  #  the object, and the ritual named for that class gives where; see
  #  'CuteMixin._addressAs'.
  __cast_rituals__ = {
      'QOpenGLFunctions': 'ritual_cast_GLWidget_QOpenGLFunctions',
  }

  #  A C++ GLWidget Python makes is of a C++ class of ours, in which Python
  #  can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_GLWidget'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's GLWidget, each read and written by rituals of
  #  its own. A member that is a value of a class is read in place: what
  #  reading it gives stands for the member itself, so a change made through
  #  it changes this object, as in C++. One that cannot be changed has no
  #  function writing it, and writing it is refused.
  m_program = Field()
  m_shaderAttribLoc = Field()
  m_colorUniformLoc = Field()
  m_minUniformLoc = Field()
  m_deltaUniformLoc = Field()
  m_pointSizeUniformLoc = Field()
  m_matrixUniformLoc = Field()
  m_xyDataManager = Field()
  m_antiAlias = Field()
  m_view = Field()
  m_selectionFbo = Field()
  m_fboSize = Field()
  m_chart = Field()
  m_recreateSelectionFbo = Field()
  m_selectionRenderNeeded = Field()
  m_mousePressPos = Field()
  m_mousePressed = Field()
  m_lastPressSeries = Field()
  m_lastHoverSeries = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_program.GET
  def _getM_program(self) -> Optional[QOpenGLShaderProgram]:
    """
    Reads Qt's data member 'QOpenGLShaderProgram * GLWidget::m_program'.
    """
    #  reads the data member QOpenGLShaderProgram * GLWidget::m_program
    address = self.uglySide.call('ritual_get_8GLWidget9m_program')
    from ..QtOpenGL import QOpenGLShaderProgram
    return QOpenGLShaderProgram._cuteAt(address)

  @m_shaderAttribLoc.GET
  def _getM_shaderAttribLoc(self) -> int:
    """
    Reads Qt's data member 'int GLWidget::m_shaderAttribLoc'.
    """
    #  reads the data member int GLWidget::m_shaderAttribLoc
    return self.uglySide.call('ritual_get_8GLWidget17m_shaderAttribLoc')

  @m_colorUniformLoc.GET
  def _getM_colorUniformLoc(self) -> int:
    """
    Reads Qt's data member 'int GLWidget::m_colorUniformLoc'.
    """
    #  reads the data member int GLWidget::m_colorUniformLoc
    return self.uglySide.call('ritual_get_8GLWidget17m_colorUniformLoc')

  @m_minUniformLoc.GET
  def _getM_minUniformLoc(self) -> int:
    """
    Reads Qt's data member 'int GLWidget::m_minUniformLoc'.
    """
    #  reads the data member int GLWidget::m_minUniformLoc
    return self.uglySide.call('ritual_get_8GLWidget15m_minUniformLoc')

  @m_deltaUniformLoc.GET
  def _getM_deltaUniformLoc(self) -> int:
    """
    Reads Qt's data member 'int GLWidget::m_deltaUniformLoc'.
    """
    #  reads the data member int GLWidget::m_deltaUniformLoc
    return self.uglySide.call('ritual_get_8GLWidget17m_deltaUniformLoc')

  @m_pointSizeUniformLoc.GET
  def _getM_pointSizeUniformLoc(self) -> int:
    """
    Reads Qt's data member 'int GLWidget::m_pointSizeUniformLoc'.
    """
    #  reads the data member int GLWidget::m_pointSizeUniformLoc
    return self.uglySide.call('ritual_get_8GLWidget21m_pointSizeUniformLoc')

  @m_matrixUniformLoc.GET
  def _getM_matrixUniformLoc(self) -> int:
    """
    Reads Qt's data member 'int GLWidget::m_matrixUniformLoc'.
    """
    #  reads the data member int GLWidget::m_matrixUniformLoc
    return self.uglySide.call('ritual_get_8GLWidget18m_matrixUniformLoc')

  @m_xyDataManager.GET
  def _getM_xyDataManager(self) -> Optional[GLXYSeriesDataManager]:
    """
    Reads Qt's data member 'GLXYSeriesDataManager *
    GLWidget::m_xyDataManager'.
    """
    #  reads the data member GLXYSeriesDataManager *
    #      GLWidget::m_xyDataManager
    address = self.uglySide.call('ritual_get_8GLWidget15m_xyDataManager')
    from . import GLXYSeriesDataManager
    return GLXYSeriesDataManager._cuteAt(address)

  @m_antiAlias.GET
  def _getM_antiAlias(self) -> bool:
    """
    Reads Qt's data member 'bool GLWidget::m_antiAlias'.
    """
    #  reads the data member bool GLWidget::m_antiAlias
    return self.uglySide.call('ritual_get_8GLWidget11m_antiAlias')

  @m_view.GET
  def _getM_view(self) -> Optional[QGraphicsView]:
    """
    Reads Qt's data member 'QGraphicsView * GLWidget::m_view'.
    """
    #  reads the data member QGraphicsView * GLWidget::m_view
    address = self.uglySide.call('ritual_get_8GLWidget6m_view')
    from ..QtWidgets import QGraphicsView
    return QGraphicsView._cuteAt(address)

  @m_selectionFbo.GET
  def _getM_selectionFbo(self) -> Optional[QOpenGLFramebufferObject]:
    """
    Reads Qt's data member 'QOpenGLFramebufferObject *
    GLWidget::m_selectionFbo'.
    """
    #  reads the data member QOpenGLFramebufferObject *
    #      GLWidget::m_selectionFbo
    address = self.uglySide.call('ritual_get_8GLWidget14m_selectionFbo')
    from ..QtOpenGL import QOpenGLFramebufferObject
    return QOpenGLFramebufferObject._cuteAt(address)

  @m_fboSize.GET
  def _getM_fboSize(self) -> QSize:
    """
    Reads Qt's data member 'QSize GLWidget::m_fboSize' in place: what it
    gives stands for the member itself, and a change made through it changes
    this GLWidget. It keeps this object alive while it is held.
    """
    #  reads the data member QSize GLWidget::m_fboSize
    address = self.uglySide.call('ritual_get_8GLWidget9m_fboSize')
    from ..QtCore import QSize
    return QSize._cuteInside(address, self)

  @m_chart.GET
  def _getM_chart(self) -> Optional[QChart]:
    """
    Reads Qt's data member 'QChart * GLWidget::m_chart'.
    """
    #  reads the data member QChart * GLWidget::m_chart
    address = self.uglySide.call('ritual_get_8GLWidget7m_chart')
    from . import QChart
    return QChart._cuteAt(address)

  @m_recreateSelectionFbo.GET
  def _getM_recreateSelectionFbo(self) -> bool:
    """
    Reads Qt's data member 'bool GLWidget::m_recreateSelectionFbo'.
    """
    #  reads the data member bool GLWidget::m_recreateSelectionFbo
    return self.uglySide.call('ritual_get_8GLWidget22m_recreateSelectionFbo')

  @m_selectionRenderNeeded.GET
  def _getM_selectionRenderNeeded(self) -> bool:
    """
    Reads Qt's data member 'bool GLWidget::m_selectionRenderNeeded'.
    """
    #  reads the data member bool GLWidget::m_selectionRenderNeeded
    return self.uglySide.call(
        'ritual_get_8GLWidget23m_selectionRenderNeeded',
    )

  @m_mousePressPos.GET
  def _getM_mousePressPos(self) -> QPoint:
    """
    Reads Qt's data member 'QPoint GLWidget::m_mousePressPos' in place: what
    it gives stands for the member itself, and a change made through it
    changes this GLWidget. It keeps this object alive while it is held.
    """
    #  reads the data member QPoint GLWidget::m_mousePressPos
    address = self.uglySide.call('ritual_get_8GLWidget15m_mousePressPos')
    from ..QtCore import QPoint
    return QPoint._cuteInside(address, self)

  @m_mousePressed.GET
  def _getM_mousePressed(self) -> bool:
    """
    Reads Qt's data member 'bool GLWidget::m_mousePressed'.
    """
    #  reads the data member bool GLWidget::m_mousePressed
    return self.uglySide.call('ritual_get_8GLWidget14m_mousePressed')

  @m_lastPressSeries.GET
  def _getM_lastPressSeries(self) -> Optional[QXYSeries]:
    """
    Reads Qt's data member 'QXYSeries * GLWidget::m_lastPressSeries'.
    """
    #  reads the data member QXYSeries * GLWidget::m_lastPressSeries
    address = self.uglySide.call('ritual_get_8GLWidget17m_lastPressSeries')
    from . import QXYSeries
    return QXYSeries._cuteAt(address)

  @m_lastHoverSeries.GET
  def _getM_lastHoverSeries(self) -> Optional[QXYSeries]:
    """
    Reads Qt's data member 'QXYSeries * GLWidget::m_lastHoverSeries'.
    """
    #  reads the data member QXYSeries * GLWidget::m_lastHoverSeries
    address = self.uglySide.call('ritual_get_8GLWidget17m_lastHoverSeries')
    from . import QXYSeries
    return QXYSeries._cuteAt(address)

  def metaObject(self) -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject *GLWidget::metaObject() const'.

    Qt's own words: https://doc.qt.io/qt-6/glwidget.html#metaObject

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *GLWidget::metaObject() const
    address = self.uglySide.call('ritual_ZNK8GLWidget10metaObjectEv')
    from ..QtCore import QMetaObject
    return QMetaObject._cuteAt(address)

  def needsReset(self) -> bool:
    """
    Calls Qt's 'bool GLWidget::needsReset() const'.

    Qt's own words: https://doc.qt.io/qt-6/glwidget.html#needsReset
    """
    #  bool GLWidget::needsReset() const
    return self.uglySide.call('ritual_ZNK8GLWidget10needsResetEv')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_program.SET
  def _setM_program(self, value: QOpenGLShaderProgram) -> None:
    """
    Writes Qt's data member 'QOpenGLShaderProgram * GLWidget::m_program'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtOpenGL import QOpenGLShaderProgram
    if not isinstance(value, (QOpenGLShaderProgram, NoneType)):
      raise TypeException('m_program', value, QOpenGLShaderProgram, NoneType)
    #  writes the data member QOpenGLShaderProgram * GLWidget::m_program
    self.uglySide.call(
        'ritual_set_8GLWidget9m_program', self._addressOf(value),
    )

  @m_shaderAttribLoc.SET
  def _setM_shaderAttribLoc(self, value: int) -> None:
    """
    Writes Qt's data member 'int GLWidget::m_shaderAttribLoc'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_shaderAttribLoc', value, int)
    #  writes the data member int GLWidget::m_shaderAttribLoc
    self.uglySide.call('ritual_set_8GLWidget17m_shaderAttribLoc', value)

  @m_colorUniformLoc.SET
  def _setM_colorUniformLoc(self, value: int) -> None:
    """
    Writes Qt's data member 'int GLWidget::m_colorUniformLoc'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_colorUniformLoc', value, int)
    #  writes the data member int GLWidget::m_colorUniformLoc
    self.uglySide.call('ritual_set_8GLWidget17m_colorUniformLoc', value)

  @m_minUniformLoc.SET
  def _setM_minUniformLoc(self, value: int) -> None:
    """
    Writes Qt's data member 'int GLWidget::m_minUniformLoc'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_minUniformLoc', value, int)
    #  writes the data member int GLWidget::m_minUniformLoc
    self.uglySide.call('ritual_set_8GLWidget15m_minUniformLoc', value)

  @m_deltaUniformLoc.SET
  def _setM_deltaUniformLoc(self, value: int) -> None:
    """
    Writes Qt's data member 'int GLWidget::m_deltaUniformLoc'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_deltaUniformLoc', value, int)
    #  writes the data member int GLWidget::m_deltaUniformLoc
    self.uglySide.call('ritual_set_8GLWidget17m_deltaUniformLoc', value)

  @m_pointSizeUniformLoc.SET
  def _setM_pointSizeUniformLoc(self, value: int) -> None:
    """
    Writes Qt's data member 'int GLWidget::m_pointSizeUniformLoc'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_pointSizeUniformLoc', value, int)
    #  writes the data member int GLWidget::m_pointSizeUniformLoc
    self.uglySide.call('ritual_set_8GLWidget21m_pointSizeUniformLoc', value)

  @m_matrixUniformLoc.SET
  def _setM_matrixUniformLoc(self, value: int) -> None:
    """
    Writes Qt's data member 'int GLWidget::m_matrixUniformLoc'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_matrixUniformLoc', value, int)
    #  writes the data member int GLWidget::m_matrixUniformLoc
    self.uglySide.call('ritual_set_8GLWidget18m_matrixUniformLoc', value)

  @m_xyDataManager.SET
  def _setM_xyDataManager(self, value: GLXYSeriesDataManager) -> None:
    """
    Writes Qt's data member 'GLXYSeriesDataManager *
    GLWidget::m_xyDataManager'. Anything but what the member holds is refused
    with 'TypeException'.
    """
    from . import GLXYSeriesDataManager
    if not isinstance(value, (GLXYSeriesDataManager, NoneType)):
      raise TypeException(
          'm_xyDataManager', value, GLXYSeriesDataManager, NoneType)
    #  writes the data member GLXYSeriesDataManager *
    #      GLWidget::m_xyDataManager
    self.uglySide.call(
        'ritual_set_8GLWidget15m_xyDataManager', self._addressOf(value),
    )

  @m_antiAlias.SET
  def _setM_antiAlias(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool GLWidget::m_antiAlias'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_antiAlias', value, bool)
    #  writes the data member bool GLWidget::m_antiAlias
    self.uglySide.call('ritual_set_8GLWidget11m_antiAlias', value)

  @m_view.SET
  def _setM_view(self, value: QGraphicsView) -> None:
    """
    Writes Qt's data member 'QGraphicsView * GLWidget::m_view'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    from ..QtWidgets import QGraphicsView
    if not isinstance(value, (QGraphicsView, NoneType)):
      raise TypeException('m_view', value, QGraphicsView, NoneType)
    #  writes the data member QGraphicsView * GLWidget::m_view
    self.uglySide.call('ritual_set_8GLWidget6m_view', self._addressOf(value))

  @m_selectionFbo.SET
  def _setM_selectionFbo(self, value: QOpenGLFramebufferObject) -> None:
    """
    Writes Qt's data member 'QOpenGLFramebufferObject *
    GLWidget::m_selectionFbo'. Anything but what the member holds is refused
    with 'TypeException'.
    """
    from ..QtOpenGL import QOpenGLFramebufferObject
    if not isinstance(value, (QOpenGLFramebufferObject, NoneType)):
      raise TypeException(
          'm_selectionFbo', value, QOpenGLFramebufferObject, NoneType)
    #  writes the data member QOpenGLFramebufferObject *
    #      GLWidget::m_selectionFbo
    self.uglySide.call(
        'ritual_set_8GLWidget14m_selectionFbo', self._addressOf(value),
    )

  @m_fboSize.SET
  def _setM_fboSize(self, value: QSize) -> None:
    """
    Writes Qt's data member 'QSize GLWidget::m_fboSize'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QSize
    if not isinstance(value, QSize):
      raise TypeException('m_fboSize', value, QSize)
    #  writes the data member QSize GLWidget::m_fboSize
    self.uglySide.call(
        'ritual_set_8GLWidget9m_fboSize', self._valueOf(value),
    )

  @m_chart.SET
  def _setM_chart(self, value: QChart) -> None:
    """
    Writes Qt's data member 'QChart * GLWidget::m_chart'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    from . import QChart
    if not isinstance(value, (QChart, NoneType)):
      raise TypeException('m_chart', value, QChart, NoneType)
    #  writes the data member QChart * GLWidget::m_chart
    self.uglySide.call(
        'ritual_set_8GLWidget7m_chart', self._addressOf(value),
    )

  @m_recreateSelectionFbo.SET
  def _setM_recreateSelectionFbo(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool GLWidget::m_recreateSelectionFbo'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_recreateSelectionFbo', value, bool)
    #  writes the data member bool GLWidget::m_recreateSelectionFbo
    self.uglySide.call('ritual_set_8GLWidget22m_recreateSelectionFbo', value)

  @m_selectionRenderNeeded.SET
  def _setM_selectionRenderNeeded(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool GLWidget::m_selectionRenderNeeded'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_selectionRenderNeeded', value, bool)
    #  writes the data member bool GLWidget::m_selectionRenderNeeded
    self.uglySide.call(
        'ritual_set_8GLWidget23m_selectionRenderNeeded', value,
    )

  @m_mousePressPos.SET
  def _setM_mousePressPos(self, value: QPoint) -> None:
    """
    Writes Qt's data member 'QPoint GLWidget::m_mousePressPos'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QPoint
    if not isinstance(value, QPoint):
      raise TypeException('m_mousePressPos', value, QPoint)
    #  writes the data member QPoint GLWidget::m_mousePressPos
    self.uglySide.call(
        'ritual_set_8GLWidget15m_mousePressPos', self._valueOf(value),
    )

  @m_mousePressed.SET
  def _setM_mousePressed(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool GLWidget::m_mousePressed'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_mousePressed', value, bool)
    #  writes the data member bool GLWidget::m_mousePressed
    self.uglySide.call('ritual_set_8GLWidget14m_mousePressed', value)

  @m_lastPressSeries.SET
  def _setM_lastPressSeries(self, value: QXYSeries) -> None:
    """
    Writes Qt's data member 'QXYSeries * GLWidget::m_lastPressSeries'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from . import QXYSeries
    if not isinstance(value, (QXYSeries, NoneType)):
      raise TypeException('m_lastPressSeries', value, QXYSeries, NoneType)
    #  writes the data member QXYSeries * GLWidget::m_lastPressSeries
    self.uglySide.call(
        'ritual_set_8GLWidget17m_lastPressSeries', self._addressOf(value),
    )

  @m_lastHoverSeries.SET
  def _setM_lastHoverSeries(self, value: QXYSeries) -> None:
    """
    Writes Qt's data member 'QXYSeries * GLWidget::m_lastHoverSeries'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from . import QXYSeries
    if not isinstance(value, (QXYSeries, NoneType)):
      raise TypeException('m_lastHoverSeries', value, QXYSeries, NoneType)
    #  writes the data member QXYSeries * GLWidget::m_lastHoverSeries
    self.uglySide.call(
        'ritual_set_8GLWidget17m_lastHoverSeries', self._addressOf(value),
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
    Qt's 'GLWidget::GLWidget(GLXYSeriesDataManager *xyDataManager, QChart
    *chart, QGraphicsView *parent)': leans on
    'GLWidget::qt_metacall(QMetaObject::Call, int, void**)', which Qt's
    source does not mark for use from outside Qt and has no code for that
    could be taken.
    """
    raise NotImplementedError(
        "'GLWidget.__init__' has no cute function yet. Qt's "
        "'GLWidget::GLWidget(GLXYSeriesDataManager *xyDataManager, QChart "
        "*chart, QGraphicsView *parent)': leans on "
        "'GLWidget::qt_metacall(QMetaObject::Call, int, void**)', which "
        "Qt's source does not mark for use from outside Qt and has no code "
        "for that could be taken.")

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

  def cleanup(self) -> None:
    """
    Calls Qt's 'void GLWidget::cleanup()'.

    Qt's own words: https://doc.qt.io/qt-6/glwidget.html#cleanup
    """
    #  void GLWidget::cleanup()
    self.uglySide.call('ritual_ZN8GLWidget7cleanupEv')

  @overload(QXYSeries)
  @overload(NoneType)
  def cleanXYSeriesResources(self, series: Optional[QXYSeries]) -> None:
    """
    Calls Qt's 'void GLWidget::cleanXYSeriesResources(const QXYSeries
    *series)'.

    Qt's own words:
    https://doc.qt.io/qt-6/glwidget.html#cleanXYSeriesResources

    Parameters
    ----------

    series : Optional[QXYSeries]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void GLWidget::cleanXYSeriesResources(const QXYSeries *series)
    self.uglySide.call(
        'ritual_ZN8GLWidget22cleanXYSeriesResourcesEPK9QXYSeries',
        self._addressOf(series),
    )

  def initializeGL(self) -> None:
    """
    Calls Qt's 'void GLWidget::initializeGL()'.

    Qt's own words: https://doc.qt.io/qt-6/glwidget.html#initializeGL
    """
    #  void GLWidget::initializeGL()
    ritual = 'ritual_ZN8GLWidget12initializeGLEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN8GLWidget12initializeGLEv'
    self.uglySide.call(ritual)

  def paintGL(self) -> None:
    """
    Calls Qt's 'void GLWidget::paintGL()'.

    Qt's own words: https://doc.qt.io/qt-6/glwidget.html#paintGL
    """
    #  void GLWidget::paintGL()
    ritual = 'ritual_ZN8GLWidget7paintGLEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN8GLWidget7paintGLEv'
    self.uglySide.call(ritual)

  @overload(int, int)
  def resizeGL(self, width: int, height: int) -> None:
    """
    Calls Qt's 'void GLWidget::resizeGL(int width, int height)'.

    Qt's own words: https://doc.qt.io/qt-6/glwidget.html#resizeGL

    Parameters
    ----------

    width : int
      Passed on as it is.

    height : int
      Passed on as it is.
    """
    #  void GLWidget::resizeGL(int width, int height)
    ritual = 'ritual_ZN8GLWidget8resizeGLEii'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN8GLWidget8resizeGLEii'
    self.uglySide.call(ritual, width, height)

  @overload(QMouseEvent)
  @overload(NoneType)
  def mouseDoubleClickEvent(self, event: Optional[QMouseEvent]) -> None:
    """
    Calls Qt's 'void GLWidget::mouseDoubleClickEvent(QMouseEvent *event)'.

    Qt's own words:
    https://doc.qt.io/qt-6/glwidget.html#mouseDoubleClickEvent

    Parameters
    ----------

    event : Optional[QMouseEvent]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void GLWidget::mouseDoubleClickEvent(QMouseEvent *event)
    ritual = 'ritual_ZN8GLWidget21mouseDoubleClickEventEP11QMouseEvent'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN8GLWidget21mouseDoubleClickEventEP11QMouseEvent'
    self.uglySide.call(ritual, self._addressOf(event))

  @overload(QMouseEvent)
  @overload(NoneType)
  def mouseMoveEvent(self, event: Optional[QMouseEvent]) -> None:
    """
    Calls Qt's 'void GLWidget::mouseMoveEvent(QMouseEvent *event)'.

    Qt's own words: https://doc.qt.io/qt-6/glwidget.html#mouseMoveEvent

    Parameters
    ----------

    event : Optional[QMouseEvent]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void GLWidget::mouseMoveEvent(QMouseEvent *event)
    ritual = 'ritual_ZN8GLWidget14mouseMoveEventEP11QMouseEvent'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN8GLWidget14mouseMoveEventEP11QMouseEvent'
    self.uglySide.call(ritual, self._addressOf(event))

  @overload(QMouseEvent)
  @overload(NoneType)
  def mousePressEvent(self, event: Optional[QMouseEvent]) -> None:
    """
    Calls Qt's 'void GLWidget::mousePressEvent(QMouseEvent *event)'.

    Qt's own words: https://doc.qt.io/qt-6/glwidget.html#mousePressEvent

    Parameters
    ----------

    event : Optional[QMouseEvent]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void GLWidget::mousePressEvent(QMouseEvent *event)
    ritual = 'ritual_ZN8GLWidget15mousePressEventEP11QMouseEvent'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN8GLWidget15mousePressEventEP11QMouseEvent'
    self.uglySide.call(ritual, self._addressOf(event))

  @overload(QMouseEvent)
  @overload(NoneType)
  def mouseReleaseEvent(self, event: Optional[QMouseEvent]) -> None:
    """
    Calls Qt's 'void GLWidget::mouseReleaseEvent(QMouseEvent *event)'.

    Qt's own words: https://doc.qt.io/qt-6/glwidget.html#mouseReleaseEvent

    Parameters
    ----------

    event : Optional[QMouseEvent]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void GLWidget::mouseReleaseEvent(QMouseEvent *event)
    ritual = 'ritual_ZN8GLWidget17mouseReleaseEventEP11QMouseEvent'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN8GLWidget17mouseReleaseEventEP11QMouseEvent'
    self.uglySide.call(ritual, self._addressOf(event))

  @overload(QMouseEvent)
  @overload(NoneType)
  def findSeriesAtEvent(
      self,
      event: Optional[QMouseEvent],
  ) -> Optional[QXYSeries]:
    """
    Calls Qt's 'QXYSeries *GLWidget::findSeriesAtEvent(QMouseEvent *event)'.

    Qt's own words: https://doc.qt.io/qt-6/glwidget.html#findSeriesAtEvent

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
    #  QXYSeries *GLWidget::findSeriesAtEvent(QMouseEvent *event)
    address = self.uglySide.call(
        'ritual_ZN8GLWidget17findSeriesAtEventEP11QMouseEvent',
        self._addressOf(event),
    )
    from . import QXYSeries
    return QXYSeries._cuteAt(address)

  @overload(bool)
  def render(self, selection: bool) -> None:
    """
    Calls Qt's 'void GLWidget::render(bool selection)'.

    Qt's own words: https://doc.qt.io/qt-6/glwidget.html#render

    Parameters
    ----------

    selection : bool
      Passed on as it is.
    """
    #  void GLWidget::render(bool selection)
    self.uglySide.call('ritual_ZN8GLWidget6renderEb', selection)

  def recreateSelectionFbo(self) -> None:
    """
    Calls Qt's 'void GLWidget::recreateSelectionFbo()'.

    Qt's own words: https://doc.qt.io/qt-6/glwidget.html#recreateSelectionFbo
    """
    #  void GLWidget::recreateSelectionFbo()
    self.uglySide.call('ritual_ZN8GLWidget20recreateSelectionFboEv')

  @overload(QXYSeries)
  @overload(NoneType)
  def chartSeries(self, cSeries: Optional[QXYSeries]) -> Optional[QXYSeries]:
    """
    Calls Qt's 'QXYSeries *GLWidget::chartSeries(const QXYSeries *cSeries)'.

    Qt's own words: https://doc.qt.io/qt-6/glwidget.html#chartSeries

    Parameters
    ----------

    cSeries : Optional[QXYSeries]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    Optional[QXYSeries]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QXYSeries *GLWidget::chartSeries(const QXYSeries *cSeries)
    address = self.uglySide.call(
        'ritual_ZN8GLWidget11chartSeriesEPK9QXYSeries',
        self._addressOf(cSeries),
    )
    from . import QXYSeries
    return QXYSeries._cuteAt(address)
