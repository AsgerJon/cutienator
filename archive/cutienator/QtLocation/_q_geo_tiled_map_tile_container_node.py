"""
QGeoTiledMapTileContainerNode binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtLocation/6.12.0/QtLocation/private/qgeotiledmapscene_p_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means QGeoTiledMapTileContainerNode to be private: it declares the
#  class in a header it calls private. cutienator does not care. Qt hands
#  objects of the class out all the same, and a class we are handed is a
#  class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import WAIT
from ..occult import Rituals
from ..QtCore import QHash
from ..QtQuick import QSGTransformNode

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtQuick import QSGImageNode
  from . import QGeoTileSpec
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QGeoTileSpec = WAIT['QGeoTileSpec']
  QSGImageNode = WAIT['QSGImageNode']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QGeoTiledMapTileContainerNode(QSGTransformNode):
  """
  The cute side of Qt's QGeoTiledMapTileContainerNode: a plain Python object
  standing in front of one C++ QGeoTiledMapTileContainerNode.

  It is built on the cute 'QSGTransformNode', as Qt's
  QGeoTiledMapTileContainerNode is built on Qt's QSGTransformNode, and has
  everything that class has.

  What exists
  -----------

  Every function of Qt's QGeoTiledMapTileContainerNode that has a ritual and
  that Python can call so far, 1 name in all: 'addChild'. It can be made from
  Python, in 1 way; see '__init__'. The data members of Qt's
  QGeoTiledMapTileContainerNode that Python can read are attributes, 1 in
  all: 'tiles'; see the section 'NAMESPACE'.

  What to expect
  --------------

  - The C++ QGeoTiledMapTileContainerNode is created at the first use, not by
    'QGeoTiledMapTileContainerNode(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QGeoTiledMapTileContainerNode.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QGeoTiledMapTileContainerNode'

  #  A C++ QGeoTiledMapTileContainerNode Python makes is of a Cute++ class,
  #  in which Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QGeoTiledMapTileContainerNode'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QGeoTiledMapTileContainerNode, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  tiles = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @tiles.GET
  def _getTiles(self) -> QHash[QGeoTileSpec, QSGImageNode]:
    """
    Reads Qt's data member 'QHash<QGeoTileSpec, QSGImageNode *>
    QGeoTiledMapTileContainerNode::tiles' in place: what it gives stands for
    the member itself, and a change made through it changes this
    QGeoTiledMapTileContainerNode. It keeps this object alive while it is
    held.
    """
    #  reads the data member QHash<QGeoTileSpec, QSGImageNode *>
    #      QGeoTiledMapTileContainerNode::tiles
    address = self.uglySide.call(
        'ritual_get_29QGeoTiledMapTileContainerNode5tiles',
    )
    from ..QtQuick import QSGImageNode
    return QHash[QGeoTileSpec, QSGImageNode]._cuteInside(address, self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @tiles.SET
  def _setTiles(self, value: QHash[QGeoTileSpec, QSGImageNode]) -> None:
    """
    Writes Qt's data member 'QHash<QGeoTileSpec, QSGImageNode *>
    QGeoTiledMapTileContainerNode::tiles'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    from ..QtQuick import QSGImageNode
    if isinstance(value, (list, tuple)):
      value = QHash[QGeoTileSpec, QSGImageNode](value)
    if not isinstance(value, QHash[QGeoTileSpec, QSGImageNode]):
      raise TypeException('tiles', value, QHash[QGeoTileSpec, QSGImageNode])
    #  writes the data member QHash<QGeoTileSpec, QSGImageNode *>
    #      QGeoTiledMapTileContainerNode::tiles
    self.uglySide.call(
        'ritual_set_29QGeoTiledMapTileContainerNode5tiles',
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
    'QGeoTiledMapTileContainerNode::QGeoTiledMapTileContainerNode()', which
    is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qgeotiledmaptilecontainernode.html
    """
    #  QGeoTiledMapTileContainerNode::QGeoTiledMapTileContainerNode()
    self._noteCreation(
        QGeoTiledMapTileContainerNode, lambda: Rituals.callFrom(
            'QtLocation', 'ritual_ZN29QGeoTiledMapTileContainerNodeC1Ev',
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

  @overload(QGeoTileSpec, QSGImageNode)
  @overload(QGeoTileSpec, NoneType)
  def addChild(
      self,
      spec: QGeoTileSpec,
      node: Optional[QSGImageNode],
  ) -> None:
    """
    Calls Qt's 'void QGeoTiledMapTileContainerNode::addChild(const
    QGeoTileSpec &spec, QSGImageNode *node)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgeotiledmaptilecontainernode.html#addChild

    Parameters
    ----------

    spec : QGeoTileSpec
      Passed on as a value: Qt reads the C++ QGeoTileSpec, which stays
      Python's own.

    node : Optional[QSGImageNode]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QGeoTiledMapTileContainerNode::addChild(const QGeoTileSpec &spec,
    #      QSGImageNode *node)
    self.uglySide.call(
        'ritual_ZN29QGeoTiledMapTileContainerNode8addChildERK12QGeoTileSpec'
        'P12QSGImageNode',
        self._valueOf(spec), self._addressOf(node),
    )
