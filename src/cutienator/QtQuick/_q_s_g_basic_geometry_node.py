"""
QSGBasicGeometryNode binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick/qsgnode.h, Qt 6.12.0. Changes made here are lost, save
#  'setGeometry', written by hand on 2026-12-22, and 'geometry', 'clipList',
#  written by hand on 2026-12-22, and 'setGeometry', '__geometry_held__',
#  '_partsOwned', '_noteOwning', '_noteGiven', '_endLoan', written by hand on
#  2026-12-22, and 'matrix', written by hand on 2026-12-22, and kept by hand;
#  see bin/dev_tooling/by_hand.txt.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload

from ..cute import WAIT
from ..occult import Rituals, SceneUgly, Ugly
from . import QSGNode

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, Optional, Tuple

  from ..QtGui import QMatrix4x4
  from . import QSGClipNode, QSGGeometry
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QMatrix4x4 = WAIT['QMatrix4x4']
  QSGClipNode = WAIT['QSGClipNode']
  QSGGeometry = WAIT['QSGGeometry']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QSGBasicGeometryNode(QSGNode):
  """
  The cute side of Qt's QSGBasicGeometryNode: a plain Python object standing
  in front of one C++ QSGBasicGeometryNode.

  It is built on the cute 'QSGNode', as Qt's QSGBasicGeometryNode is built on
  Qt's QSGNode, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QSGBasicGeometryNode that has a ritual and that
  Python can call so far, 6 names in all: 'setGeometry', 'geometry',
  'matrix', 'clipList', 'setRendererMatrix', 'setRendererClipList'. It can be
  made from Python, in 1 way; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QSGBasicGeometryNode::~QSGBasicGeometryNode()': the destructor:
    Python never removes a C++ QSGBasicGeometryNode.
  - Qt's 'QSGGeometry *QSGBasicGeometryNode::geometry()': takes in Python
    what 'const QSGGeometry *QSGBasicGeometryNode::geometry() const' takes.

  What has no ritual
  ------------------

  1 of the 10 functions Qt declares: 1 not a gap.

  What to expect
  --------------

  - The C++ QSGBasicGeometryNode is created at the first use, not by
    'QSGBasicGeometryNode(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QSGBasicGeometryNode.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QSGBasicGeometryNode'

  #  What C++ makes a QSGBasicGeometryNode of, unasked, where a
  #  QSGBasicGeometryNode is taken: the one argument of each constructor Qt
  #  does not declare 'explicit'. A call given one of these where a
  #  QSGBasicGeometryNode is taken makes one of it; see 'CuteSpace'.
  __implicit_from__ = ('QSGNode.NodeType',)

  #  A C++ QSGBasicGeometryNode Python makes is of a Cute++ class, in which
  #  Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QSGBasicGeometryNode'

  #  Fallback Variables

  #  Private Variables
  #  The geometry the program gave the node, held as long as this is: Qt goes
  #  on reading it.
  __geometry_held__ = None  # type: Optional[QSGGeometry]

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def geometry(self) -> Optional[QSGGeometry]:
    """
    Calls Qt's 'const QSGGeometry *QSGBasicGeometryNode::geometry() const'.

    Qt's own words: https://doc.qt.io/qt-6/qsgbasicgeometrynode.html#geometry

    Returns
    -------

    Optional[QSGGeometry]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object, and for a node of Qt's renderer in software, which has no
      geometry.
    """
    #  const QSGGeometry *QSGBasicGeometryNode::geometry() const
    address = self.uglySide.call(
        'ritual_ZNK20QSGBasicGeometryNode8geometryEv',
    )
    from . import QSGGeometry
    return SceneUgly.reached(QSGGeometry, address, self, 'geometry')

  def matrix(self) -> Optional[QMatrix4x4]:
    """
    Calls Qt's 'const QMatrix4x4 *QSGBasicGeometryNode::matrix() const'.

    Qt's own words: https://doc.qt.io/qt-6/qsgbasicgeometrynode.html#matrix

    Returns
    -------

    Optional[QMatrix4x4]
      A copy of the numbers it has now, which Python owns. None when Qt gave
      back no object.
    """
    #  const QMatrix4x4 *QSGBasicGeometryNode::matrix() const
    address = self.uglySide.call('ritual_ZNK20QSGBasicGeometryNode6matrixEv')
    from ..QtGui import QMatrix4x4
    return None if address is None else QMatrix4x4(
        QMatrix4x4._cuteAt(address))

  def clipList(self) -> Optional[QSGClipNode]:
    """
    Calls Qt's 'const QSGClipNode *QSGBasicGeometryNode::clipList() const'.

    Qt's own words: https://doc.qt.io/qt-6/qsgbasicgeometrynode.html#clipList

    Returns
    -------

    Optional[QSGClipNode]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.

    Raises
    ------

    RuntimeError
      What Qt noted here as it last drew the node is no more above it.
    """
    #  const QSGClipNode *QSGBasicGeometryNode::clipList() const
    address = self.uglySide.call(
        'ritual_ZNK20QSGBasicGeometryNode8clipListEv',
    )
    from . import QSGClipNode
    return SceneUgly.reachedAbove(QSGClipNode, address, self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(QSGGeometry)
  @overload(NoneType)
  def setGeometry(self, geometry: Optional[QSGGeometry]) -> None:
    """
    Calls Qt's 'void QSGBasicGeometryNode::setGeometry(QSGGeometry
    *geometry)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgbasicgeometrynode.html#setGeometry

    Parameters
    ----------

    geometry : Optional[QSGGeometry]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Raises
    ------

    ValueError
      Qt's renderer has no format for the attributes or the indexes of the
      geometry; see 'QSGGeometry._cuteLookBeforeDrawing'. Or the node owns
      its geometry, as 'OwnsGeometry' says, and this one is owned already, or
      a part of a node Qt made; see 'SceneUgly.noteOwner'.

    BufferError
      Qt removes the geometry the node had, as 'OwnsGeometry' says, and an
      array of numpy, or the like, still uses its memory; see
      'QSGGeometry._cuteMoves'.
    """
    if geometry is not None:
      geometry._cuteLookBeforeDrawing()
    #  A program may keep its geometry under the name 'geometry'.
    removed = None
    if QSGNode.flags(self).value & QSGNode.Flag.OwnsGeometry.value:
      removed = QSGBasicGeometryNode.geometry(self)
    if removed is geometry:
      removed = None
    if removed is not None:
      removed._cuteMoves('QSGBasicGeometryNode::setGeometry')
    #  Qt removes it with the node, or never: Python goes on owning it then,
    #  and the node holds it.
    owned = self._noteGiven(geometry, QSGNode.Flag.OwnsGeometry, 'geometry')
    address = self._addressOf if owned else self._lentAddressOf
    #  void QSGBasicGeometryNode::setGeometry(QSGGeometry *geometry)
    self.uglySide.call(
        'ritual_ZN20QSGBasicGeometryNode11setGeometryEP11QSGGeometry',
        address(geometry),
    )
    self.__geometry_held__ = geometry
    if removed is not None:
      removed._endLoan('its node owned it, and was given another')

  @overload(QMatrix4x4)
  @overload(NoneType)
  def setRendererMatrix(self, m: Optional[QMatrix4x4]) -> None:
    """
    Calls Qt's 'void QSGBasicGeometryNode::setRendererMatrix(const QMatrix4x4
    *m)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgbasicgeometrynode.html#setRendererMatrix

    Parameters
    ----------

    m : Optional[QMatrix4x4]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QSGBasicGeometryNode::setRendererMatrix(const QMatrix4x4 *m)
    self.uglySide.call(
        'ritual_ZN20QSGBasicGeometryNode17setRendererMatrixEPK10QMatrix4x4',
        self._addressOf(m),
    )

  @overload(QSGClipNode)
  @overload(NoneType)
  def setRendererClipList(self, c: Optional[QSGClipNode]) -> None:
    """
    Calls Qt's 'void QSGBasicGeometryNode::setRendererClipList(const
    QSGClipNode *c)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgbasicgeometrynode.html#setRendererClipList

    Parameters
    ----------

    c : Optional[QSGClipNode]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QSGBasicGeometryNode::setRendererClipList(const QSGClipNode *c)
    self.uglySide.call(
        'ritual_ZN20QSGBasicGeometryNode19setRendererClipListEPK11QSGClipNo'
        'de',
        self._addressOf(c),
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

  @overload(QSGNode.NodeType)
  def __init__(self, type: QSGNode.NodeType) -> None:
    """
    Notes what was given, for Qt's
    'QSGBasicGeometryNode::QSGBasicGeometryNode(NodeType type)', which is
    called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgbasicgeometrynode.html#QSGBasicGeometryNode

    Parameters
    ----------

    type : QSGNode.NodeType
      Passed on as its number.
    """
    #  QSGBasicGeometryNode::QSGBasicGeometryNode(NodeType type)
    self._noteCreation(QSGBasicGeometryNode, lambda: Rituals.callFrom(
        'QtQuick', 'ritual_ZN20QSGBasicGeometryNodeC1EN7QSGNode8NodeTypeE',
        type.value,
    ))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  DOMAIN SPECIFIC  # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def _partsOwned(self) -> Tuple[Tuple[Any, Optional[int], str], ...]:
    """Gives what the node removes with itself where a flag says so: the
    flag, the address of what it has there now, and what that is. Written by
    hand on 2026-12-22 (the ledger's P215)."""
    return ((
        QSGNode.Flag.OwnsGeometry,
        self.uglySide.call('ritual_ZNK20QSGBasicGeometryNode8geometryEv'),
        'geometry'),)

  def _noteOwning(self, flags: int, enabled: bool) -> None:
    """
    Notes that the node removes a part with itself from here on, or does so
    no more; see 'SceneUgly.noteOwner'. Written by hand on 2026-12-22 (the
    ledger's P215).

    Raises
    ------

    ValueError
      Qt would remove twice what is there once.
    """
    for flag, address, role in self._partsOwned():
      if not flags & flag.value:
        continue
      if enabled:
        SceneUgly.noteOwner(self, address, role)
      else:
        SceneUgly.noteFreed(self, address, role)
      #  A geometry is Python's to remove where no node owns it.
      side = Ugly.sideAt(address) if role == 'geometry' else None
      if side is None or not side.uglySide.isTold():
        continue
      if enabled:
        side.uglySide.disown()
      elif address not in SceneUgly.__owned_by__:
        side.uglySide.takeBack(type(side).__delete_ritual__)

  def _endLoan(self, reason: str) -> None:
    """As in every cute object. The geometry the program gave the node is
    held no more."""
    super()._endLoan(reason)
    self.__geometry_held__ = None

  def _noteGiven(
      self, part: Optional[Any], flag: QSGNode.Flag, role: str) -> bool:
    """As '_noteOwning', for a part the node is given, before Qt has it:
    says whether it is one Qt removes with the node, as the flag was set
    before. Written by hand on 2026-12-22 (the ledger's P215)."""
    if part is None or not QSGNode.flags(self).value & flag.value:
      return False
    SceneUgly.noteOwner(self, part.uglySide.getAddress(), role)
    return True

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
