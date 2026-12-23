"""
QQuick3DExtensionHelpers binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by hand on 2026-12-22, whole, and kept by hand; see
#  bin/dev_tooling/by_hand.txt. Qt declares QQuick3DExtensionHelpers in
#  'ssg/qquick3dextensionhelpers.h', a folder of headers ClassGenerator
#  writes no class file for.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, CuteNum, MetaCute
from ..occult import Rituals
from ..QtQuick3DRuntimeRender import QSSGRenderGraphObject
from ..QtQuick3DUtils import QSSGCameraId, QSSGExtensionId, QSSGNodeId
from ..QtQuick3DUtils import QSSGResourceId
from . import QQuick3DObject

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any


class QQuick3DExtensionHelpers(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QQuick3DExtensionHelpers: gives the ids an extension
  of Qt Quick 3D names the objects of a scene by.

  What exists
  -----------

  Every function Qt declares, each called on the class: 'getNodeId',
  'getResourceId', 'getCameraId', 'getExtensionId', 'getNodeIdType' and
  'isNull'. It can be made from Python, in 1 way, as in C++, and nothing
  needs one.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  def _meetLayer() -> None:
    """Has the two sides that know of ids know of each other, once: the
    objects of the program, whose rituals are in the target file of
    QtQuick3D, and the layer Qt is drawing, in that of
    QtQuick3DRuntimeRender."""
    if QQuick3DExtensionHelpers.__layer_met__:
      return
    Rituals.callFrom(
        'QtQuick3DRuntimeRender', 'ritual_cute_render_ask_fronts',
        Rituals.callFrom('QtQuick3D', 'ritual_cute_front_look'))
    Rituals.callFrom(
        'QtQuick3D', 'ritual_cute_front_ask_layer',
        Rituals.callFrom(
            'QtQuick3DRuntimeRender', 'ritual_cute_render_id_type_call'))
    type.__setattr__(QQuick3DExtensionHelpers, '__layer_met__', True)

  @staticmethod
  def _askFor(ritualName: str, item: QQuick3DObject, wanted: type) -> Any:
    """Gives the id of an object by one of the four rituals, each of which
    notes whose id it gave."""
    QQuick3DExtensionHelpers._meetLayer()
    return wanted(Rituals.callFrom(
        'QtQuick3D', ritualName, CuteMixin._valueOf(item, 'QQuick3DObject')))

  @staticmethod
  @overload(QQuick3DObject)
  def getNodeId(node: QQuick3DObject) -> QSSGNodeId:
    """
    Calls Qt's 'QSSGNodeId
    QQuick3DExtensionHelpers::getNodeId(const QQuick3DObject
    &node)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dextensionhelpers.html#getNodeId

    Parameters
    ----------

    node : QQuick3DObject
      An object with a place in the scene, as a model or a light.

    Returns
    -------

    QSSGNodeId
      The id of what Qt draws for it, or 'Invalid' where Qt draws nothing for
      it, or it is of another sort. It is good until Qt draws the object
      anew, so ask for it in each call.
    """
    #  static QSSGNodeId
    #      QQuick3DExtensionHelpers::getNodeId(const QQuick3DObject
    #      &node)
    return QQuick3DExtensionHelpers._askFor(
        'ritual_cute_extension_helpers_node_id',
        node, QSSGNodeId)

  @staticmethod
  @overload(QQuick3DObject)
  def getResourceId(resource: QQuick3DObject) -> QSSGResourceId:
    """
    Calls Qt's 'QSSGResourceId
    QQuick3DExtensionHelpers::getResourceId(const QQuick3DObject
    &resource)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dextensionhelpers.html#getResourceId

    Parameters
    ----------

    resource : QQuick3DObject
      An object others are drawn with, as a material.

    Returns
    -------

    QSSGResourceId
      The id of what Qt draws for it, or 'Invalid' where Qt draws nothing for
      it, or it is of another sort. It is good until Qt draws the object
      anew, so ask for it in each call.
    """
    #  static QSSGResourceId
    #      QQuick3DExtensionHelpers::getResourceId(const QQuick3DObject
    #      &resource)
    return QQuick3DExtensionHelpers._askFor(
        'ritual_cute_extension_helpers_resource_id',
        resource, QSSGResourceId)

  @staticmethod
  @overload(QQuick3DObject)
  def getCameraId(camera: QQuick3DObject) -> QSSGCameraId:
    """
    Calls Qt's 'QSSGCameraId
    QQuick3DExtensionHelpers::getCameraId(const QQuick3DObject
    &camera)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dextensionhelpers.html#getCameraId

    Parameters
    ----------

    camera : QQuick3DObject
      A camera.

    Returns
    -------

    QSSGCameraId
      The id of what Qt draws for it, or 'Invalid' where Qt draws nothing for
      it, or it is of another sort. It is good until Qt draws the object
      anew, so ask for it in each call.
    """
    #  static QSSGCameraId
    #      QQuick3DExtensionHelpers::getCameraId(const QQuick3DObject
    #      &camera)
    return QQuick3DExtensionHelpers._askFor(
        'ritual_cute_extension_helpers_camera_id',
        camera, QSSGCameraId)

  @staticmethod
  @overload(QQuick3DObject)
  def getExtensionId(extension: QQuick3DObject) -> QSSGExtensionId:
    """
    Calls Qt's 'QSSGExtensionId
    QQuick3DExtensionHelpers::getExtensionId(const QQuick3DObject
    &extension)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dextensionhelpers.html#getExtensionId

    Parameters
    ----------

    extension : QQuick3DObject
      An extension, a QQuick3DRenderExtension.

    Returns
    -------

    QSSGExtensionId
      The id of what Qt draws for it, or 'Invalid' where Qt draws nothing for
      it, or it is of another sort. It is good until Qt draws the object
      anew, so ask for it in each call.
    """
    #  static QSSGExtensionId
    #      QQuick3DExtensionHelpers::getExtensionId(const QQuick3DObject
    #      &extension)
    return QQuick3DExtensionHelpers._askFor(
        'ritual_cute_extension_helpers_extension_id',
        extension, QSSGExtensionId)

  @staticmethod
  @overload(QSSGNodeId)
  def getNodeIdType(nodeId: QSSGNodeId) -> QSSGRenderGraphObject.Type:
    """
    Calls Qt's 'QSSGRenderGraphObject::Type
    QQuick3DExtensionHelpers::getNodeIdType(QSSGNodeId nodeId)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dextensionhelpers.html#getNodeIdType

    Returns
    -------

    QSSGRenderGraphObject.Type
      What the node is, as 'Type.Model'. 'Type.Unknown' for 'Invalid', as in
      C++.

    Raises
    ------

    ValueError
      The id is not known to be that of a node there is, where C++ reads
      whatever is at that address. One of 'getNodeId' is known for as long as
      its object gives it, and one of the frame data, as 'getLayerNodes'
      gives, in the call of the extension alone: Qt tells of no end of a
      node.
    """
    #  static QSSGRenderGraphObject::Type
    #      QQuick3DExtensionHelpers::getNodeIdType(QSSGNodeId nodeId)
    QQuick3DExtensionHelpers._meetLayer()
    found = Rituals.callFrom(
        'QtQuick3D', 'ritual_cute_extension_helpers_node_id_type',
        nodeId.value)
    if nodeId.value and not found:
      infoSpec = """'getNodeIdType' was handed a QSSGNodeId that is not known
      to be that of a node there is. One of 'getNodeId' is good for as long
      as its object gives it, and one of a QSSGFrameData in the call of the
      extension alone."""
      raise ValueError(' '.join(infoSpec.split()))
    return QSSGRenderGraphObject.Type(found)

  @staticmethod
  @overload(CuteNum)
  def isNull(id: CuteNum) -> bool:
    """
    Qt's 'template<typename QSSGTypeId> bool
    QQuick3DExtensionHelpers::isNull(QSSGTypeId id)': whether an id of Qt
    Quick 3D is 'Invalid', and stands for nothing.

    Raises
    ------

    TypeException
      What is given is a member of an enum that has no 'Invalid'.
    """
    try:
      return True if id is type(id).Invalid else False
    except AttributeError as attributeError:
      raise TypeException(
          'id', id, QSSGNodeId, QSSGResourceId, QSSGCameraId,
          QSSGExtensionId) from attributeError

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQuick3DExtensionHelpers'

  #  The destructor the compiler writes for the class.
  __delete_ritual__ = 'ritual_cute_extension_helpers_drop'

  #  Fallback Variables

  #  Private Variables
  #  Whether '_meetLayer' has run.
  __layer_met__ = False

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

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

  @overload()
  def __init__(self) -> None:
    """Notes the making of one, for Qt's
    'QQuick3DExtensionHelpers::QQuick3DExtensionHelpers()'."""
    #  QQuick3DExtensionHelpers::QQuick3DExtensionHelpers()
    self._noteCreation(QQuick3DExtensionHelpers, lambda: Rituals.callFrom(
        'QtQuick3D', 'ritual_cute_extension_helpers_make'))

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
