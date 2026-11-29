"""
QSSGSceneDesc::Scene binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick3DAssetUtils/6.12.0/QtQuick3DAssetUtils/private/qssgscenedesc_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means QSSGSceneDesc::Scene to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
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

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class Scene(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QSSGSceneDesc::Scene: a plain Python object standing
  in front of one C++ QSSGSceneDesc::Scene.

  C++ hands a QSSGSceneDesc::Scene around as a copy, so every C++
  QSSGSceneDesc::Scene behind a cute one is Python's own: it is removed, by
  the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QSSGSceneDesc::Scene that has a ritual and that
  Python can call so far, 2 names in all: 'reset', 'cleanup'. It can be made
  from Python, in 2 ways; see '__init__'. The data members of Qt's
  QSSGSceneDesc::Scene that Python can read are attributes, 6 in all: 'root',
  'id', 'meshStorage', 'animations', 'sourceDir', 'nodeId'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QSSGSceneDesc::Scene::~Scene()': the destructor: Python removes its
    C++ QSSGSceneDesc::Scene by it, and has no other use for it.

  What to expect
  --------------

  - The C++ QSSGSceneDesc::Scene is created at the first use, not by
    'QSSGSceneDesc::Scene(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QSSGSceneDesc::Scene back gives a copy the ritual
    made for Python, in a new cute QSSGSceneDesc::Scene.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QSSGSceneDesc::Scene'

  #  Qt's '~QSSGSceneDesc::Scene()'. Naming it makes this a value class:
  #  Python owns every C++ QSSGSceneDesc::Scene behind a cute one, and
  #  removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN13QSSGSceneDesc5SceneD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QSSGSceneDesc::Scene, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  root = Field()
  id = Field()
  meshStorage = Field()
  animations = Field()
  sourceDir = Field()
  nodeId = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @root.GET
  def _getRoot(self) -> Optional[QSSGSceneDesc.Node]:
    """
    Reads Qt's data member 'QSSGSceneDesc::Node *
    QSSGSceneDesc::Scene::root'.
    """
    #  reads the data member Node * QSSGSceneDesc::Scene::root
    address = self.uglySide.call('ritual_get_13QSSGSceneDesc5Scene4root')
    return QSSGSceneDesc.Node._cuteAt(address)

  @id.GET
  def _getId(self) -> str:
    """
    Reads Qt's data member 'QString QSSGSceneDesc::Scene::id'.
    """
    #  reads the data member QString QSSGSceneDesc::Scene::id
    return self.uglySide.call('ritual_get_13QSSGSceneDesc5Scene2id')

  @meshStorage.GET
  def _getMeshStorage(self) -> QList[QSSGMesh.Mesh]:
    """
    Reads Qt's data member 'QSSGSceneDesc::Scene::MeshStorage
    QSSGSceneDesc::Scene::meshStorage' in place: what it gives stands for the
    member itself, and a change made through it changes this
    QSSGSceneDesc::Scene. It keeps this object alive while it is held.
    """
    #  reads the data member MeshStorage QSSGSceneDesc::Scene::meshStorage
    address = self.uglySide.call(
        'ritual_get_13QSSGSceneDesc5Scene11meshStorage',
    )
    return QList[QSSGMesh.Mesh]._cuteInside(address, self)

  @animations.GET
  def _getAnimations(self) -> QList[QSSGSceneDesc.Animation]:
    """
    Reads Qt's data member 'QSSGSceneDesc::Scene::Animations
    QSSGSceneDesc::Scene::animations' in place: what it gives stands for the
    member itself, and a change made through it changes this
    QSSGSceneDesc::Scene. It keeps this object alive while it is held.
    """
    #  reads the data member Animations QSSGSceneDesc::Scene::animations
    address = self.uglySide.call(
        'ritual_get_13QSSGSceneDesc5Scene10animations',
    )
    return QList[QSSGSceneDesc.Animation]._cuteInside(address, self)

  @sourceDir.GET
  def _getSourceDir(self) -> str:
    """
    Reads Qt's data member 'QString QSSGSceneDesc::Scene::sourceDir'.
    """
    #  reads the data member QString QSSGSceneDesc::Scene::sourceDir
    return self.uglySide.call('ritual_get_13QSSGSceneDesc5Scene9sourceDir')

  @nodeId.GET
  def _getNodeId(self) -> int:
    """
    Reads Qt's data member 'quint16 QSSGSceneDesc::Scene::nodeId'.
    """
    #  reads the data member quint16 QSSGSceneDesc::Scene::nodeId
    return self.uglySide.call('ritual_get_13QSSGSceneDesc5Scene6nodeId')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @root.SET
  def _setRoot(self, value: QSSGSceneDesc.Node) -> None:
    """
    Writes Qt's data member 'QSSGSceneDesc::Node *
    QSSGSceneDesc::Scene::root'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, (QSSGSceneDesc.Node, NoneType)):
      raise TypeException('root', value, QSSGSceneDesc.Node, NoneType)
    #  writes the data member Node * QSSGSceneDesc::Scene::root
    self.uglySide.call(
        'ritual_set_13QSSGSceneDesc5Scene4root', self._addressOf(value),
    )

  @id.SET
  def _setId(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QSSGSceneDesc::Scene::id'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('id', value, str)
    #  writes the data member QString QSSGSceneDesc::Scene::id
    self.uglySide.call('ritual_set_13QSSGSceneDesc5Scene2id', value)

  @meshStorage.SET
  def _setMeshStorage(self, value: QList[QSSGMesh.Mesh]) -> None:
    """
    Writes Qt's data member 'QSSGSceneDesc::Scene::MeshStorage
    QSSGSceneDesc::Scene::meshStorage'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList[QSSGMesh.Mesh](value)
    if not isinstance(value, QList[QSSGMesh.Mesh]):
      raise TypeException('meshStorage', value, QList[QSSGMesh.Mesh])
    #  writes the data member MeshStorage QSSGSceneDesc::Scene::meshStorage
    self.uglySide.call(
        'ritual_set_13QSSGSceneDesc5Scene11meshStorage',
        self._valueOf(value),
    )

  @animations.SET
  def _setAnimations(self, value: QList[QSSGSceneDesc.Animation]) -> None:
    """
    Writes Qt's data member 'QSSGSceneDesc::Scene::Animations
    QSSGSceneDesc::Scene::animations'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList[QSSGSceneDesc.Animation](value)
    if not isinstance(value, QList[QSSGSceneDesc.Animation]):
      raise TypeException(
          'animations', value, QList[QSSGSceneDesc.Animation])
    #  writes the data member Animations QSSGSceneDesc::Scene::animations
    self.uglySide.call(
        'ritual_set_13QSSGSceneDesc5Scene10animations', self._valueOf(value),
    )

  @sourceDir.SET
  def _setSourceDir(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QSSGSceneDesc::Scene::sourceDir'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('sourceDir', value, str)
    #  writes the data member QString QSSGSceneDesc::Scene::sourceDir
    self.uglySide.call('ritual_set_13QSSGSceneDesc5Scene9sourceDir', value)

  @nodeId.SET
  def _setNodeId(self, value: int) -> None:
    """
    Writes Qt's data member 'quint16 QSSGSceneDesc::Scene::nodeId'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('nodeId', value, int)
    #  writes the data member quint16 QSSGSceneDesc::Scene::nodeId
    self.uglySide.call('ritual_set_13QSSGSceneDesc5Scene6nodeId', value)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> Scene:
    """
    Gives a new QSSGSceneDesc::Scene made by Qt's copy constructor: a C++
    QSSGSceneDesc::Scene of its own, which Python owns, holding what this one
    holds.
    """
    return Scene(self)

  def __deepcopy__(self, memo: dict) -> Scene:
    """As '__copy__': C++ copies a QSSGSceneDesc::Scene whole."""
    return Scene(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'QSSGSceneDesc::Scene::Scene()', which is
    called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qssgscenedesc-scene.html#Scene
    """
    #  QSSGSceneDesc::Scene::Scene()
    self._noteCreation(Scene, lambda: Rituals.call(
        'ritual_ZN13QSSGSceneDesc5SceneC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: Scene) -> None:
    """
    Notes what was given, for Qt's 'QSSGSceneDesc::Scene::Scene(const
    QSSGSceneDesc::Scene &other)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qssgscenedesc-scene.html#Scene

    Parameters
    ----------

    other : Scene
      Passed on as a value: Qt reads the C++ QSSGSceneDesc::Scene, which
      stays Python's own.
    """
    #  QSSGSceneDesc::Scene::Scene(const QSSGSceneDesc::Scene &other)
    self._noteCreation(Scene, lambda: Rituals.call(
        'ritual_ZN13QSSGSceneDesc5SceneC1ERKS0_', self._valueOf(other),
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

  def reset(self) -> None:
    """
    Calls Qt's 'void QSSGSceneDesc::Scene::reset()'.

    Qt's own words: https://doc.qt.io/qt-6/qssgscenedesc-scene.html#reset
    """
    #  void QSSGSceneDesc::Scene::reset()
    self.uglySide.call('ritual_ZN13QSSGSceneDesc5Scene5resetEv')

  def cleanup(self) -> None:
    """
    Calls Qt's 'void QSSGSceneDesc::Scene::cleanup()'.

    Qt's own words: https://doc.qt.io/qt-6/qssgscenedesc-scene.html#cleanup
    """
    #  void QSSGSceneDesc::Scene::cleanup()
    self.uglySide.call('ritual_ZN13QSSGSceneDesc5Scene7cleanupEv')
