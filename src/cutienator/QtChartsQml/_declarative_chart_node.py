"""
DeclarativeChartNode binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtChartsQml/6.12.0/QtChartsQml/private/declarativechartnode_p.h, Qt
#  6.12.0. Changes made here are lost.
#
#  Qt means DeclarativeChartNode to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import WAIT
from ..QtQuick import QSGRootNode

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from ..QtCore import QRectF
  from ..QtGui import QImage
  from . import DeclarativeAbstractRenderNode
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QImage = WAIT['QImage']
  QRectF = WAIT['QRectF']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class DeclarativeChartNode(QSGRootNode):
  """
  The cute side of Qt's DeclarativeChartNode: a plain Python object standing
  in front of one C++ DeclarativeChartNode.

  It is built on the cute 'QSGRootNode', as Qt's DeclarativeChartNode is
  built on Qt's QSGRootNode, and has everything that class has.

  What exists
  -----------

  Every function of Qt's DeclarativeChartNode that has a ritual and that
  Python can call so far, 3 names in all: 'createTextureFromImage',
  'renderNode', 'setRect'. None can be made from Python: one comes out of a
  function of another class that gives one back. The data members of Qt's
  DeclarativeChartNode that Python can read are attributes, 4 in all:
  'm_rect', 'm_window', 'm_renderNode', 'm_imageNode'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'DeclarativeChartNode::~DeclarativeChartNode()': the destructor:
    Python never removes a C++ DeclarativeChartNode.

  What has no ritual
  ------------------

  1 of the 5 functions Qt declares: 1 leans on 'vtable for
  DeclarativeOpenGLRenderNode', which Qt's source does not mark for use from
  outside Qt and has no code for that could be taken.

  What to expect
  --------------

  - The C++ DeclarativeChartNode is created at the first use, not by
    'DeclarativeChartNode(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ DeclarativeChartNode.
  - Each name of Qt's DeclarativeChartNode that has no cute function yet,
    '__init__', holds a function that raises 'NotImplementedError', and its
    docstring says why.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'DeclarativeChartNode'

  #  A C++ DeclarativeChartNode Python makes is of a C++ class of ours, in
  #  which Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_DeclarativeChartNode'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's DeclarativeChartNode, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  m_rect = Field()
  m_window = Field()
  m_renderNode = Field()
  m_imageNode = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_rect.GET
  def _getM_rect(self) -> QRectF:
    """
    Reads Qt's data member 'QRectF DeclarativeChartNode::m_rect' in place:
    what it gives stands for the member itself, and a change made through it
    changes this DeclarativeChartNode. It keeps this object alive while it is
    held.
    """
    #  reads the data member QRectF DeclarativeChartNode::m_rect
    address = self.uglySide.call('ritual_get_20DeclarativeChartNode6m_rect')
    from ..QtCore import QRectF
    return QRectF._cuteInside(address, self)

  @m_window.GET
  def _getM_window(self) -> Optional[QQuickWindow]:
    """
    Reads Qt's data member 'QQuickWindow * DeclarativeChartNode::m_window'.
    """
    #  reads the data member QQuickWindow * DeclarativeChartNode::m_window
    address = self.uglySide.call(
        'ritual_get_20DeclarativeChartNode8m_window',
    )
    from ..QtQuick import QQuickWindow
    return QQuickWindow._cuteAt(address)

  @m_renderNode.GET
  def _getM_renderNode(self) -> Optional[DeclarativeAbstractRenderNode]:
    """
    Reads Qt's data member 'DeclarativeAbstractRenderNode *
    DeclarativeChartNode::m_renderNode'.
    """
    #  reads the data member DeclarativeAbstractRenderNode *
    #      DeclarativeChartNode::m_renderNode
    address = self.uglySide.call(
        'ritual_get_20DeclarativeChartNode12m_renderNode',
    )
    from . import DeclarativeAbstractRenderNode
    return DeclarativeAbstractRenderNode._cuteAt(address)

  @m_imageNode.GET
  def _getM_imageNode(self) -> Optional[QSGImageNode]:
    """
    Reads Qt's data member 'QSGImageNode *
    DeclarativeChartNode::m_imageNode'.
    """
    #  reads the data member QSGImageNode * DeclarativeChartNode::m_imageNode
    address = self.uglySide.call(
        'ritual_get_20DeclarativeChartNode11m_imageNode',
    )
    from ..QtQuick import QSGImageNode
    return QSGImageNode._cuteAt(address)

  def renderNode(self) -> Optional[DeclarativeAbstractRenderNode]:
    """
    Calls Qt's 'DeclarativeAbstractRenderNode
    *DeclarativeChartNode::renderNode() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/declarativechartnode.html#renderNode

    Returns
    -------

    Optional[DeclarativeAbstractRenderNode]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  DeclarativeAbstractRenderNode *DeclarativeChartNode::renderNode()
    #      const
    address = self.uglySide.call(
        'ritual_ZNK20DeclarativeChartNode10renderNodeEv',
    )
    from . import DeclarativeAbstractRenderNode
    return DeclarativeAbstractRenderNode._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_rect.SET
  def _setM_rect(self, value: QRectF) -> None:
    """
    Writes Qt's data member 'QRectF DeclarativeChartNode::m_rect'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QRectF
    if not isinstance(value, QRectF):
      raise TypeException('m_rect', value, QRectF)
    #  writes the data member QRectF DeclarativeChartNode::m_rect
    self.uglySide.call(
        'ritual_set_20DeclarativeChartNode6m_rect', self._valueOf(value),
    )

  @m_window.SET
  def _setM_window(self, value: QQuickWindow) -> None:
    """
    Writes Qt's data member 'QQuickWindow * DeclarativeChartNode::m_window'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtQuick import QQuickWindow
    if not isinstance(value, (QQuickWindow, NoneType)):
      raise TypeException('m_window', value, QQuickWindow, NoneType)
    #  writes the data member QQuickWindow * DeclarativeChartNode::m_window
    self.uglySide.call(
        'ritual_set_20DeclarativeChartNode8m_window', self._addressOf(value),
    )

  @m_renderNode.SET
  def _setM_renderNode(self, value: DeclarativeAbstractRenderNode) -> None:
    """
    Writes Qt's data member 'DeclarativeAbstractRenderNode *
    DeclarativeChartNode::m_renderNode'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    from . import DeclarativeAbstractRenderNode
    if not isinstance(value, (DeclarativeAbstractRenderNode, NoneType)):
      raise TypeException(
          'm_renderNode', value, DeclarativeAbstractRenderNode, NoneType)
    #  writes the data member DeclarativeAbstractRenderNode *
    #      DeclarativeChartNode::m_renderNode
    self.uglySide.call(
        'ritual_set_20DeclarativeChartNode12m_renderNode',
        self._addressOf(value, 'DeclarativeAbstractRenderNode'),
    )

  @m_imageNode.SET
  def _setM_imageNode(self, value: QSGImageNode) -> None:
    """
    Writes Qt's data member 'QSGImageNode *
    DeclarativeChartNode::m_imageNode'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from ..QtQuick import QSGImageNode
    if not isinstance(value, (QSGImageNode, NoneType)):
      raise TypeException('m_imageNode', value, QSGImageNode, NoneType)
    #  writes the data member QSGImageNode *
    #      DeclarativeChartNode::m_imageNode
    self.uglySide.call(
        'ritual_set_20DeclarativeChartNode11m_imageNode',
        self._addressOf(value),
    )

  @overload(QRectF)
  def setRect(self, rect: QRectF) -> None:
    """
    Calls Qt's 'void DeclarativeChartNode::setRect(const QRectF &rect)'.

    Qt's own words: https://doc.qt.io/qt-6/declarativechartnode.html#setRect

    Parameters
    ----------

    rect : QRectF
      Passed on as a value: Qt reads the C++ QRectF, which stays Python's
      own.
    """
    #  void DeclarativeChartNode::setRect(const QRectF &rect)
    self.uglySide.call(
        'ritual_ZN20DeclarativeChartNode7setRectERK6QRectF',
        self._valueOf(rect),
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
    Qt's 'DeclarativeChartNode::DeclarativeChartNode(QQuickWindow *window)':
    leans on 'vtable for DeclarativeOpenGLRenderNode', which Qt's source does
    not mark for use from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'DeclarativeChartNode.__init__' has no cute function yet. Qt's "
        "'DeclarativeChartNode::DeclarativeChartNode(QQuickWindow "
        "*window)': leans on 'vtable for DeclarativeOpenGLRenderNode', "
        "which Qt's source does not mark for use from outside Qt and has no "
        "code for that could be taken.")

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

  @overload(QImage)
  def createTextureFromImage(self, chartImage: QImage) -> None:
    """
    Calls Qt's 'void DeclarativeChartNode::createTextureFromImage(const
    QImage &chartImage)'.

    Qt's own words:
    https://doc.qt.io/qt-6/declarativechartnode.html#createTextureFromImage

    Parameters
    ----------

    chartImage : QImage
      Passed on as a value: Qt reads the C++ QImage, which stays Python's
      own.
    """
    #  void DeclarativeChartNode::createTextureFromImage(const QImage
    #      &chartImage)
    self.uglySide.call(
        'ritual_ZN20DeclarativeChartNode22createTextureFromImageERK6QImage',
        self._valueOf(chartImage),
    )
