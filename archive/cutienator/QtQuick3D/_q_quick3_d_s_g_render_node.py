"""
QQuick3DSGRenderNode binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick3D/6.12.0/QtQuick3D/private/qquick3dscenerenderer_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means QQuick3DSGRenderNode to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..QtQuick import QSGRenderNode

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QQuick3DSGRenderNode(QSGRenderNode):
  """
  The cute side of Qt's QQuick3DSGRenderNode: a plain Python object standing
  in front of one C++ QQuick3DSGRenderNode.

  It is built on the cute 'QSGRenderNode', as Qt's QQuick3DSGRenderNode is
  built on Qt's QSGRenderNode, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QQuick3DSGRenderNode that has a ritual and that
  Python can call so far, 3 names in all: 'changedStates',
  'releaseResources', 'flags'. None can be made from Python: one comes out of
  a function of another class that gives one back. The data members of Qt's
  QQuick3DSGRenderNode that Python can read are attributes, 2 in all:
  'window', 'renderer'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QQuick3DSGRenderNode::~QQuick3DSGRenderNode()': the destructor:
    Python never removes a C++ QQuick3DSGRenderNode.

  What has no ritual
  ------------------

  3 of the 7 functions Qt declares: 2 Qt's library has no name for it, and
  its code in Qt's source does not compile apart from its file; 1 leans on
  'QQuick3DSGRenderNode.

  What to expect
  --------------

  - The C++ QQuick3DSGRenderNode is created at the first use, not by
    'QQuick3DSGRenderNode(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QQuick3DSGRenderNode.
  - Each name of Qt's QQuick3DSGRenderNode that has no cute function yet,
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
  __qt_class__ = 'QQuick3DSGRenderNode'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQuick3DSGRenderNode, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  window = Field()
  renderer = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @window.GET
  def _getWindow(self) -> Optional[QQuickWindow]:
    """
    Reads Qt's data member 'QQuickWindow * QQuick3DSGRenderNode::window'.
    """
    #  reads the data member QQuickWindow * QQuick3DSGRenderNode::window
    address = self.uglySide.call('ritual_get_20QQuick3DSGRenderNode6window')
    from ..QtQuick import QQuickWindow
    return QQuickWindow._cuteAt(address)

  @renderer.GET
  def _getRenderer(self) -> Optional[QQuick3DSceneRenderer]:
    """
    Reads Qt's data member 'QQuick3DSceneRenderer *
    QQuick3DSGRenderNode::renderer'.
    """
    #  reads the data member QQuick3DSceneRenderer *
    #      QQuick3DSGRenderNode::renderer
    address = self.uglySide.call(
        'ritual_get_20QQuick3DSGRenderNode8renderer',
    )
    from . import QQuick3DSceneRenderer
    return QQuick3DSceneRenderer._cuteAt(address)

  def changedStates(self) -> QSGRenderNode.StateFlags:
    """
    Calls Qt's 'StateFlags QQuick3DSGRenderNode::changedStates() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dsgrendernode.html#changedStates

    Returns
    -------

    QSGRenderNode.StateFlags
      The value standing for the combination Qt gave back.
    """
    #  StateFlags QQuick3DSGRenderNode::changedStates() const
    return QSGRenderNode.StateFlags(self.uglySide.call(
        'ritual_ZNK20QQuick3DSGRenderNode13changedStatesEv',
    ))

  def flags(self) -> QSGRenderNode.RenderingFlags:
    """
    Calls Qt's 'RenderingFlags QQuick3DSGRenderNode::flags() const'.

    Qt's own words: https://doc.qt.io/qt-6/qquick3dsgrendernode.html#flags

    Returns
    -------

    QSGRenderNode.RenderingFlags
      The value standing for the combination Qt gave back.
    """
    #  RenderingFlags QQuick3DSGRenderNode::flags() const
    return QSGRenderNode.RenderingFlags(self.uglySide.call(
        'ritual_ZNK20QQuick3DSGRenderNode5flagsEv',
    ))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @window.SET
  def _setWindow(self, value: QQuickWindow) -> None:
    """
    Writes Qt's data member 'QQuickWindow * QQuick3DSGRenderNode::window'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtQuick import QQuickWindow
    if not isinstance(value, (QQuickWindow, NoneType)):
      raise TypeException('window', value, QQuickWindow, NoneType)
    #  writes the data member QQuickWindow * QQuick3DSGRenderNode::window
    self.uglySide.call(
        'ritual_set_20QQuick3DSGRenderNode6window', self._addressOf(value),
    )

  @renderer.SET
  def _setRenderer(self, value: QQuick3DSceneRenderer) -> None:
    """
    Writes Qt's data member 'QQuick3DSceneRenderer *
    QQuick3DSGRenderNode::renderer'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from . import QQuick3DSceneRenderer
    if not isinstance(value, (QQuick3DSceneRenderer, NoneType)):
      raise TypeException('renderer', value, QQuick3DSceneRenderer, NoneType)
    #  writes the data member QQuick3DSceneRenderer *
    #      QQuick3DSGRenderNode::renderer
    self.uglySide.call(
        'ritual_set_20QQuick3DSGRenderNode8renderer', self._addressOf(value),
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
    Qt's 'QQuick3DSGRenderNode::QQuick3DSGRenderNode()': leans on
    'QQuick3DSGRenderNode::render(QSGRenderNode::RenderState const*)', which
    Qt's source does not mark for use from outside Qt and has no code for
    that could be taken.
    """
    raise NotImplementedError(
        "'QQuick3DSGRenderNode.__init__' has no cute function yet. Qt's "
        "'QQuick3DSGRenderNode::QQuick3DSGRenderNode()': leans on "
        "'QQuick3DSGRenderNode::render(QSGRenderNode::RenderState const*)', "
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

  def releaseResources(self) -> None:
    """
    Calls Qt's 'void QQuick3DSGRenderNode::releaseResources()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dsgrendernode.html#releaseResources
    """
    #  void QQuick3DSGRenderNode::releaseResources()
    self.uglySide.call('ritual_ZN20QQuick3DSGRenderNode16releaseResourcesEv')
