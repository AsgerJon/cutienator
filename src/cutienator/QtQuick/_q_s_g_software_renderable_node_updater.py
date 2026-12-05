"""
QSGSoftwareRenderableNodeUpdater binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick/6.12.0/QtQuick/private/qsgsoftwarerenderablenodeupdater_p.h, Qt
#  6.12.0. Changes made here are lost.
#
#  Qt means QSGSoftwareRenderableNodeUpdater to be private: it declares the
#  class in a header it calls private. cutienator does not care. Qt hands
#  objects of the class out all the same, and a class we are handed is a
#  class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals
from . import QSGNodeVisitorEx

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from . import QSGAbstractSoftwareRenderer, QSGClipNode, QSGGeometryNode
  from . import QSGGlyphNode, QSGInternalImageNode, QSGInternalRectangleNode
  from . import QSGNode, QSGOpacityNode, QSGPainterNode, QSGRenderNode
  from . import QSGRootNode, QSGSpriteNode, QSGTransformNode
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QSGAbstractSoftwareRenderer = WAIT['QSGAbstractSoftwareRenderer']
  QSGClipNode = WAIT['QSGClipNode']
  QSGGeometryNode = WAIT['QSGGeometryNode']
  QSGGlyphNode = WAIT['QSGGlyphNode']
  QSGInternalImageNode = WAIT['QSGInternalImageNode']
  QSGInternalRectangleNode = WAIT['QSGInternalRectangleNode']
  QSGNode = WAIT['QSGNode']
  QSGOpacityNode = WAIT['QSGOpacityNode']
  QSGPainterNode = WAIT['QSGPainterNode']
  QSGRenderNode = WAIT['QSGRenderNode']
  QSGRootNode = WAIT['QSGRootNode']
  QSGSpriteNode = WAIT['QSGSpriteNode']
  QSGTransformNode = WAIT['QSGTransformNode']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QSGSoftwareRenderableNodeUpdater(QSGNodeVisitorEx):
  """
  The cute side of Qt's QSGSoftwareRenderableNodeUpdater: a plain Python
  object standing in front of one C++ QSGSoftwareRenderableNodeUpdater.

  It is built on the cute 'QSGNodeVisitorEx', as Qt's
  QSGSoftwareRenderableNodeUpdater is built on Qt's QSGNodeVisitorEx, and has
  everything that class has.

  C++ hands a QSGSoftwareRenderableNodeUpdater around as a copy, so every C++
  QSGSoftwareRenderableNodeUpdater behind a cute one is Python's own: it is
  removed, by the ritual named in '__delete_ritual__', when the cute object
  goes.

  What exists
  -----------

  Every function of Qt's QSGSoftwareRenderableNodeUpdater that has a ritual
  and that Python can call so far, 4 names in all: 'visit', 'endVisit',
  'updateNodes', 'currentState'. It can be made from Python, in 2 ways; see
  '__init__'. The data members of Qt's QSGSoftwareRenderableNodeUpdater that
  Python can read are attributes, 2 in all: 'm_renderer', 'm_hasClip'; see
  the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's
    'QSGSoftwareRenderableNodeUpdater::~QSGSoftwareRenderableNodeUpdater()':
    the destructor: Python removes its C++ QSGSoftwareRenderableNodeUpdater
    by it, and has no other use for it.

  What has no ritual
  ------------------

  1 of the 28 functions Qt declares: 1 a template.

  What to expect
  --------------

  - The C++ QSGSoftwareRenderableNodeUpdater is created at the first use, not
    by 'QSGSoftwareRenderableNodeUpdater(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QSGSoftwareRenderableNodeUpdater back gives a copy
    the ritual made for Python, in a new cute
    QSGSoftwareRenderableNodeUpdater.
  - Each name of Qt's QSGSoftwareRenderableNodeUpdater that has no cute
    function yet, 'updateRenderableNode', holds a function that raises
    'NotImplementedError', and its docstring says why.
  """

  #  The classes Qt writes inside QSGSoftwareRenderableNodeUpdater, each a
  #  class in here as in C++.

  class NodeState(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QSGSoftwareRenderableNodeUpdater::NodeState: a
    plain Python object standing in front of one C++
    QSGSoftwareRenderableNodeUpdater::NodeState.

    C++ hands a QSGSoftwareRenderableNodeUpdater::NodeState around as a copy,
    so every C++ QSGSoftwareRenderableNodeUpdater::NodeState behind a cute
    one is Python's own: it is removed, by the ritual named in
    '__delete_ritual__', when the cute object goes.

    What exists
    -----------

    No function of Qt's QSGSoftwareRenderableNodeUpdater::NodeState yet. It
    can be made from Python, in 2 ways; see '__init__'. The data members of
    Qt's QSGSoftwareRenderableNodeUpdater::NodeState that Python can read are
    attributes, 5 in all: 'opacity', 'clip', 'hasClip', 'transform',
    'parent'; see the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QSGSoftwareRenderableNodeUpdater::NodeState::~NodeState()': the
      destructor: Python removes its C++
      QSGSoftwareRenderableNodeUpdater::NodeState by it, and has no other use
      for it.

    What to expect
    --------------

    - The C++ QSGSoftwareRenderableNodeUpdater::NodeState is created at the
      first use, not by 'QSGSoftwareRenderableNodeUpdater::NodeState(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QSGSoftwareRenderableNodeUpdater::NodeState back
      gives a copy the ritual made for Python, in a new cute
      QSGSoftwareRenderableNodeUpdater::NodeState.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QSGSoftwareRenderableNodeUpdater::NodeState'

    #  Qt's '~QSGSoftwareRenderableNodeUpdater::NodeState()'. Naming it makes
    #  this a value class: Python owns every C++
    #  QSGSoftwareRenderableNodeUpdater::NodeState behind a cute one, and
    #  removes it by this ritual.
    __delete_ritual__ = (
        'ritual_ZN32QSGSoftwareRenderableNodeUpdater9NodeStateD1Ev')

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QSGSoftwareRenderableNodeUpdater::NodeState,
    #  each read and written by rituals of its own. A member that is a value
    #  of a class is read in place: what reading it gives stands for the
    #  member itself, so a change made through it changes this object, as in
    #  C++. One that cannot be changed has no function writing it, and
    #  writing it is refused.
    opacity = Field()
    clip = Field()
    hasClip = Field()
    transform = Field()
    parent = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @opacity.GET
    def _getOpacity(self) -> float:
      """
      Reads Qt's data member 'float
      QSGSoftwareRenderableNodeUpdater::NodeState::opacity'.
      """
      #  reads the data member float
      #      QSGSoftwareRenderableNodeUpdater::NodeState::opacity
      return self.uglySide.call(
          'ritual_get_32QSGSoftwareRenderableNodeUpdater9NodeState7opacity',
      )

    @clip.GET
    def _getClip(self) -> QRegion:
      """
      Reads Qt's data member 'QRegion
      QSGSoftwareRenderableNodeUpdater::NodeState::clip' in place: what it
      gives stands for the member itself, and a change made through it
      changes this QSGSoftwareRenderableNodeUpdater::NodeState. It keeps this
      object alive while it is held.
      """
      #  reads the data member QRegion
      #      QSGSoftwareRenderableNodeUpdater::NodeState::clip
      address = self.uglySide.call(
          'ritual_get_32QSGSoftwareRenderableNodeUpdater9NodeState4clip',
      )
      from ..QtGui import QRegion
      return QRegion._cuteInside(address, self)

    @hasClip.GET
    def _getHasClip(self) -> bool:
      """
      Reads Qt's data member 'bool
      QSGSoftwareRenderableNodeUpdater::NodeState::hasClip'.
      """
      #  reads the data member bool
      #      QSGSoftwareRenderableNodeUpdater::NodeState::hasClip
      return self.uglySide.call(
          'ritual_get_32QSGSoftwareRenderableNodeUpdater9NodeState7hasClip',
      )

    @transform.GET
    def _getTransform(self) -> QTransform:
      """
      Reads Qt's data member 'QTransform
      QSGSoftwareRenderableNodeUpdater::NodeState::transform' in place: what
      it gives stands for the member itself, and a change made through it
      changes this QSGSoftwareRenderableNodeUpdater::NodeState. It keeps this
      object alive while it is held.
      """
      #  reads the data member QTransform
      #      QSGSoftwareRenderableNodeUpdater::NodeState::transform
      address = self.uglySide.call(
          'ritual_get_32QSGSoftwareRenderableNodeUpdater9NodeState9transfor'
          'm',
      )
      from ..QtGui import QTransform
      return QTransform._cuteInside(address, self)

    @parent.GET
    def _getParent(self) -> Optional[QSGNode]:
      """
      Reads Qt's data member 'QSGNode *
      QSGSoftwareRenderableNodeUpdater::NodeState::parent'.
      """
      #  reads the data member QSGNode *
      #      QSGSoftwareRenderableNodeUpdater::NodeState::parent
      address = self.uglySide.call(
          'ritual_get_32QSGSoftwareRenderableNodeUpdater9NodeState6parent',
      )
      from . import QSGNode
      return QSGNode._cuteAt(address)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @opacity.SET
    def _setOpacity(self, value: float) -> None:
      """
      Writes Qt's data member 'float
      QSGSoftwareRenderableNodeUpdater::NodeState::opacity'. Anything but
      what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, (int, float)):
        raise TypeException('opacity', value, int, float)
      #  writes the data member float
      #      QSGSoftwareRenderableNodeUpdater::NodeState::opacity
      self.uglySide.call(
          'ritual_set_32QSGSoftwareRenderableNodeUpdater9NodeState7opacity',
          value,
      )

    @clip.SET
    def _setClip(self, value: QRegion) -> None:
      """
      Writes Qt's data member 'QRegion
      QSGSoftwareRenderableNodeUpdater::NodeState::clip'. Anything but what
      the member holds is refused with 'TypeException'.
      """
      from ..QtGui import QRegion
      if not isinstance(value, QRegion):
        raise TypeException('clip', value, QRegion)
      #  writes the data member QRegion
      #      QSGSoftwareRenderableNodeUpdater::NodeState::clip
      self.uglySide.call(
          'ritual_set_32QSGSoftwareRenderableNodeUpdater9NodeState4clip',
          self._valueOf(value),
      )

    @hasClip.SET
    def _setHasClip(self, value: bool) -> None:
      """
      Writes Qt's data member 'bool
      QSGSoftwareRenderableNodeUpdater::NodeState::hasClip'. Anything but
      what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, bool):
        raise TypeException('hasClip', value, bool)
      #  writes the data member bool
      #      QSGSoftwareRenderableNodeUpdater::NodeState::hasClip
      self.uglySide.call(
          'ritual_set_32QSGSoftwareRenderableNodeUpdater9NodeState7hasClip',
          value,
      )

    @transform.SET
    def _setTransform(self, value: QTransform) -> None:
      """
      Writes Qt's data member 'QTransform
      QSGSoftwareRenderableNodeUpdater::NodeState::transform'. Anything but
      what the member holds is refused with 'TypeException'.
      """
      from ..QtGui import QTransform
      if not isinstance(value, QTransform):
        raise TypeException('transform', value, QTransform)
      #  writes the data member QTransform
      #      QSGSoftwareRenderableNodeUpdater::NodeState::transform
      self.uglySide.call(
          'ritual_set_32QSGSoftwareRenderableNodeUpdater9NodeState9transfor'
          'm',
          self._valueOf(value),
      )

    @parent.SET
    def _setParent(self, value: QSGNode) -> None:
      """
      Writes Qt's data member 'QSGNode *
      QSGSoftwareRenderableNodeUpdater::NodeState::parent'. Anything but what
      the member holds is refused with 'TypeException'.
      """
      from . import QSGNode
      if not isinstance(value, (QSGNode, NoneType)):
        raise TypeException('parent', value, QSGNode, NoneType)
      #  writes the data member QSGNode *
      #      QSGSoftwareRenderableNodeUpdater::NodeState::parent
      self.uglySide.call(
          'ritual_set_32QSGSoftwareRenderableNodeUpdater9NodeState6parent',
          self._addressOf(value, 'QSGNode'),
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> NodeState:
      """
      Gives a new QSGSoftwareRenderableNodeUpdater::NodeState made by Qt's
      copy constructor: a C++ QSGSoftwareRenderableNodeUpdater::NodeState of
      its own, which Python owns, holding what this one holds.
      """
      return QSGSoftwareRenderableNodeUpdater.NodeState(self)

    def __deepcopy__(self, memo: dict) -> NodeState:
      """As '__copy__': C++ copies a QSGSoftwareRenderableNodeUpdater::NodeState whole."""
      return QSGSoftwareRenderableNodeUpdater.NodeState(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QSGSoftwareRenderableNodeUpdater::NodeState::NodeState()', which is
      called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qsgsoftwarerenderablenodeupdater-nodestate.html
      """
      #  QSGSoftwareRenderableNodeUpdater::NodeState::NodeState()
      self._noteCreation(
          QSGSoftwareRenderableNodeUpdater.NodeState,
          lambda: Rituals.callFrom(
              'QtQuick',
              'ritual_ZN32QSGSoftwareRenderableNodeUpdater9NodeStateC1Ev',
          ))

    @overload(THIS)
    def __init__(
        self,
        other: QSGSoftwareRenderableNodeUpdater.NodeState,
    ) -> None:
      """
      Notes what was given, for Qt's
      'QSGSoftwareRenderableNodeUpdater::NodeState::NodeState(const
      QSGSoftwareRenderableNodeUpdater::NodeState &other)', which is called
      at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qsgsoftwarerenderablenodeupdater-nodestate.html

      Parameters
      ----------

      other : QSGSoftwareRenderableNodeUpdater.NodeState
        Passed on as a value: Qt reads the C++
        QSGSoftwareRenderableNodeUpdater::NodeState, which stays Python's
        own.
      """
      #  QSGSoftwareRenderableNodeUpdater::NodeState::NodeState(const
      #      QSGSoftwareRenderableNodeUpdater::NodeState &other)
      self._noteCreation(
          QSGSoftwareRenderableNodeUpdater.NodeState,
          lambda: Rituals.callFrom(
              'QtQuick',
              'ritual_ZN32QSGSoftwareRenderableNodeUpdater9NodeStateC1ERKS0'
              '_',
              self._valueOf(other),
          ))

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  DOMAIN SPECIFIC  # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  OPTIONAL METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  REQUIRED METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  PARENT METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  PUBLIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QSGSoftwareRenderableNodeUpdater'

  #  What C++ makes a QSGSoftwareRenderableNodeUpdater of, unasked, where a
  #  QSGSoftwareRenderableNodeUpdater is taken: the one argument of each
  #  constructor Qt does not declare 'explicit'. A call given one of these
  #  where a QSGSoftwareRenderableNodeUpdater is taken makes one of it; see
  #  'CuteSpace'.
  __implicit_from__ = ('QSGAbstractSoftwareRenderer',)

  #  A C++ QSGSoftwareRenderableNodeUpdater Python makes is of a Cute++
  #  class, in which Python can take functions over. This ritual hands one
  #  over; see 'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QSGSoftwareRenderableNodeUpdater'

  #  Qt's '~QSGSoftwareRenderableNodeUpdater()'. Naming it makes this a value
  #  class: Python owns every C++ QSGSoftwareRenderableNodeUpdater behind a
  #  cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN32QSGSoftwareRenderableNodeUpdaterD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QSGSoftwareRenderableNodeUpdater, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  m_renderer = Field()
  m_hasClip = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_renderer.GET
  def _getM_renderer(self) -> Optional[QSGAbstractSoftwareRenderer]:
    """
    Reads Qt's data member 'QSGAbstractSoftwareRenderer *
    QSGSoftwareRenderableNodeUpdater::m_renderer'.
    """
    #  reads the data member QSGAbstractSoftwareRenderer *
    #      QSGSoftwareRenderableNodeUpdater::m_renderer
    address = self.uglySide.call(
        'ritual_get_32QSGSoftwareRenderableNodeUpdater10m_renderer',
    )
    from . import QSGAbstractSoftwareRenderer
    return QSGAbstractSoftwareRenderer._cuteAt(address)

  @m_hasClip.GET
  def _getM_hasClip(self) -> bool:
    """
    Reads Qt's data member 'bool
    QSGSoftwareRenderableNodeUpdater::m_hasClip'.
    """
    #  reads the data member bool QSGSoftwareRenderableNodeUpdater::m_hasClip
    return self.uglySide.call(
        'ritual_get_32QSGSoftwareRenderableNodeUpdater9m_hasClip',
    )

  @overload(QSGNode)
  @overload(NoneType)
  def currentState(self, node: Optional[QSGNode]) -> NodeState:
    """
    Calls Qt's 'NodeState
    QSGSoftwareRenderableNodeUpdater::currentState(QSGNode *node) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgsoftwarerenderablenodeupdater.html#currentState

    Parameters
    ----------

    node : Optional[QSGNode]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    NodeState
      A new cute QSGSoftwareRenderableNodeUpdater::NodeState around the copy
      Qt gave back. Python owns it.
    """
    #  NodeState QSGSoftwareRenderableNodeUpdater::currentState(QSGNode
    #      *node) const
    address = self.uglySide.call(
        'ritual_ZNK32QSGSoftwareRenderableNodeUpdater12currentStateEP7QSGNo'
        'de',
        self._addressOf(node, 'QSGNode'),
    )
    return QSGSoftwareRenderableNodeUpdater.NodeState._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_renderer.SET
  def _setM_renderer(self, value: QSGAbstractSoftwareRenderer) -> None:
    """
    Writes Qt's data member 'QSGAbstractSoftwareRenderer *
    QSGSoftwareRenderableNodeUpdater::m_renderer'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from . import QSGAbstractSoftwareRenderer
    if not isinstance(value, (QSGAbstractSoftwareRenderer, NoneType)):
      raise TypeException(
          'm_renderer', value, QSGAbstractSoftwareRenderer, NoneType)
    #  writes the data member QSGAbstractSoftwareRenderer *
    #      QSGSoftwareRenderableNodeUpdater::m_renderer
    self.uglySide.call(
        'ritual_set_32QSGSoftwareRenderableNodeUpdater10m_renderer',
        self._addressOf(value),
    )

  @m_hasClip.SET
  def _setM_hasClip(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QSGSoftwareRenderableNodeUpdater::m_hasClip'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_hasClip', value, bool)
    #  writes the data member bool
    #      QSGSoftwareRenderableNodeUpdater::m_hasClip
    self.uglySide.call(
        'ritual_set_32QSGSoftwareRenderableNodeUpdater9m_hasClip', value,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QSGSoftwareRenderableNodeUpdater:
    """
    Gives a new QSGSoftwareRenderableNodeUpdater made by Qt's copy
    constructor: a C++ QSGSoftwareRenderableNodeUpdater of its own, which
    Python owns, holding what this one holds.
    """
    return QSGSoftwareRenderableNodeUpdater(self)

  def __deepcopy__(self, memo: dict) -> QSGSoftwareRenderableNodeUpdater:
    """As '__copy__': C++ copies a QSGSoftwareRenderableNodeUpdater whole."""
    return QSGSoftwareRenderableNodeUpdater(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(QSGAbstractSoftwareRenderer)
  @overload(NoneType)
  def __init__(
      self,
      renderer: Optional[QSGAbstractSoftwareRenderer],
  ) -> None:
    """
    Notes what was given, for Qt's
    'QSGSoftwareRenderableNodeUpdater::QSGSoftwareRenderableNodeUpdater(
    QSGAbstractSoftwareRenderer *renderer)', which is called at the first
    use.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgsoftwarerenderablenodeupdater.html

    Parameters
    ----------

    renderer : Optional[QSGAbstractSoftwareRenderer]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  QSGSoftwareRenderableNodeUpdater::
    #      QSGSoftwareRenderableNodeUpdater(QSGAbstractSoftwareRenderer
    #      *renderer)
    self._noteCreation(
        QSGSoftwareRenderableNodeUpdater, lambda: Rituals.callFrom(
            'QtQuick',
            'ritual_ZN32QSGSoftwareRenderableNodeUpdaterC1EP27QSGAbstractSo'
            'ftwareRenderer',
            self._addressOf(renderer),
        ))

  @overload(THIS)
  def __init__(self, other: QSGSoftwareRenderableNodeUpdater) -> None:
    """
    Notes what was given, for Qt's
    'QSGSoftwareRenderableNodeUpdater::QSGSoftwareRenderableNodeUpdater(const
    QSGSoftwareRenderableNodeUpdater &other)', which is called at the first
    use.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgsoftwarerenderablenodeupdater.html

    Parameters
    ----------

    other : QSGSoftwareRenderableNodeUpdater
      Passed on as a value: Qt reads the C++
      QSGSoftwareRenderableNodeUpdater, which stays Python's own.
    """
    #  QSGSoftwareRenderableNodeUpdater::
    #      QSGSoftwareRenderableNodeUpdater(const
    #      QSGSoftwareRenderableNodeUpdater &other)
    self._noteCreation(
        QSGSoftwareRenderableNodeUpdater, lambda: Rituals.callFrom(
            'QtQuick', 'ritual_ZN32QSGSoftwareRenderableNodeUpdaterC1ERKS_',
            self._valueOf(other),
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

  @overload(QSGTransformNode)
  @overload(NoneType)
  def visit(self, node: Optional[QSGTransformNode]) -> bool:
    """
    Calls Qt's 'bool QSGSoftwareRenderableNodeUpdater::visit(QSGTransformNode
    *a0)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgsoftwarerenderablenodeupdater.html#visit

    Parameters
    ----------

    node : Optional[QSGTransformNode]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  bool QSGSoftwareRenderableNodeUpdater::visit(QSGTransformNode *a0)
    ritual = (
        'ritual_ZN32QSGSoftwareRenderableNodeUpdater5visitEP16QSGTransformN'
        'ode')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN32QSGSoftwareRenderableNodeUpdater5visitEP16QSGTran'
          'sformNode')
    return self.uglySide.call(
        ritual, self._addressOf(node, 'QSGTransformNode'),
    )

  @overload(QSGClipNode)
  def visit(self, node: Optional[QSGClipNode]) -> bool:
    """
    Calls Qt's 'bool QSGSoftwareRenderableNodeUpdater::visit(QSGClipNode
    *a0)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgsoftwarerenderablenodeupdater.html#visit

    Parameters
    ----------

    node : Optional[QSGClipNode]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  bool QSGSoftwareRenderableNodeUpdater::visit(QSGClipNode *a0)
    ritual = (
        'ritual_ZN32QSGSoftwareRenderableNodeUpdater5visitEP11QSGClipNode')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN32QSGSoftwareRenderableNodeUpdater5visitEP11QSGClip'
          'Node')
    return self.uglySide.call(ritual, self._addressOf(node))

  @overload(QSGInternalImageNode)
  def visit(self, node: Optional[QSGInternalImageNode]) -> bool:
    """
    Calls Qt's 'bool
    QSGSoftwareRenderableNodeUpdater::visit(QSGInternalImageNode *a0)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgsoftwarerenderablenodeupdater.html#visit

    Parameters
    ----------

    node : Optional[QSGInternalImageNode]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  bool QSGSoftwareRenderableNodeUpdater::visit(QSGInternalImageNode *a0)
    ritual = (
        'ritual_ZN32QSGSoftwareRenderableNodeUpdater5visitEP20QSGInternalIm'
        'ageNode')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN32QSGSoftwareRenderableNodeUpdater5visitEP20QSGInte'
          'rnalImageNode')
    return self.uglySide.call(ritual, self._addressOf(node))

  @overload(QSGPainterNode)
  def visit(self, node: Optional[QSGPainterNode]) -> bool:
    """
    Calls Qt's 'bool QSGSoftwareRenderableNodeUpdater::visit(QSGPainterNode
    *a0)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgsoftwarerenderablenodeupdater.html#visit

    Parameters
    ----------

    node : Optional[QSGPainterNode]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  bool QSGSoftwareRenderableNodeUpdater::visit(QSGPainterNode *a0)
    ritual = (
        'ritual_ZN32QSGSoftwareRenderableNodeUpdater5visitEP14QSGPainterNod'
        'e')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN32QSGSoftwareRenderableNodeUpdater5visitEP14QSGPain'
          'terNode')
    return self.uglySide.call(ritual, self._addressOf(node))

  @overload(QSGInternalRectangleNode)
  def visit(self, node: Optional[QSGInternalRectangleNode]) -> bool:
    """
    Calls Qt's 'bool
    QSGSoftwareRenderableNodeUpdater::visit(QSGInternalRectangleNode *a0)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgsoftwarerenderablenodeupdater.html#visit

    Parameters
    ----------

    node : Optional[QSGInternalRectangleNode]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  bool QSGSoftwareRenderableNodeUpdater::visit(QSGInternalRectangleNode
    #      *a0)
    ritual = (
        'ritual_ZN32QSGSoftwareRenderableNodeUpdater5visitEP24QSGInternalRe'
        'ctangleNode')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN32QSGSoftwareRenderableNodeUpdater5visitEP24QSGInte'
          'rnalRectangleNode')
    return self.uglySide.call(ritual, self._addressOf(node))

  @overload(QSGGlyphNode)
  def visit(self, node: Optional[QSGGlyphNode]) -> bool:
    """
    Calls Qt's 'bool QSGSoftwareRenderableNodeUpdater::visit(QSGGlyphNode
    *a0)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgsoftwarerenderablenodeupdater.html#visit

    Parameters
    ----------

    node : Optional[QSGGlyphNode]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  bool QSGSoftwareRenderableNodeUpdater::visit(QSGGlyphNode *a0)
    ritual = (
        'ritual_ZN32QSGSoftwareRenderableNodeUpdater5visitEP12QSGGlyphNode')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN32QSGSoftwareRenderableNodeUpdater5visitEP12QSGGlyp'
          'hNode')
    return self.uglySide.call(ritual, self._addressOf(node))

  @overload(QSGSpriteNode)
  def visit(self, node: Optional[QSGSpriteNode]) -> bool:
    """
    Calls Qt's 'bool QSGSoftwareRenderableNodeUpdater::visit(QSGSpriteNode
    *a0)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgsoftwarerenderablenodeupdater.html#visit

    Parameters
    ----------

    node : Optional[QSGSpriteNode]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  bool QSGSoftwareRenderableNodeUpdater::visit(QSGSpriteNode *a0)
    ritual = (
        'ritual_ZN32QSGSoftwareRenderableNodeUpdater5visitEP13QSGSpriteNode')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN32QSGSoftwareRenderableNodeUpdater5visitEP13QSGSpri'
          'teNode')
    return self.uglySide.call(ritual, self._addressOf(node))

  @overload(QSGGeometryNode)
  def visit(self, node: Optional[QSGGeometryNode]) -> bool:
    """
    Calls Qt's 'bool QSGSoftwareRenderableNodeUpdater::visit(QSGGeometryNode
    *a0)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgsoftwarerenderablenodeupdater.html#visit

    Parameters
    ----------

    node : Optional[QSGGeometryNode]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  bool QSGSoftwareRenderableNodeUpdater::visit(QSGGeometryNode *a0)
    ritual = (
        'ritual_ZN32QSGSoftwareRenderableNodeUpdater5visitEP15QSGGeometryNo'
        'de')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN32QSGSoftwareRenderableNodeUpdater5visitEP15QSGGeom'
          'etryNode')
    return self.uglySide.call(
        ritual, self._addressOf(node, 'QSGGeometryNode'),
    )

  @overload(QSGOpacityNode)
  def visit(self, node: Optional[QSGOpacityNode]) -> bool:
    """
    Calls Qt's 'bool QSGSoftwareRenderableNodeUpdater::visit(QSGOpacityNode
    *a0)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgsoftwarerenderablenodeupdater.html#visit

    Parameters
    ----------

    node : Optional[QSGOpacityNode]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  bool QSGSoftwareRenderableNodeUpdater::visit(QSGOpacityNode *a0)
    ritual = (
        'ritual_ZN32QSGSoftwareRenderableNodeUpdater5visitEP14QSGOpacityNod'
        'e')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN32QSGSoftwareRenderableNodeUpdater5visitEP14QSGOpac'
          'ityNode')
    return self.uglySide.call(ritual, self._addressOf(node))

  @overload(QSGRootNode)
  def visit(self, node: Optional[QSGRootNode]) -> bool:
    """
    Calls Qt's 'bool QSGSoftwareRenderableNodeUpdater::visit(QSGRootNode
    *a0)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgsoftwarerenderablenodeupdater.html#visit

    Parameters
    ----------

    node : Optional[QSGRootNode]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  bool QSGSoftwareRenderableNodeUpdater::visit(QSGRootNode *a0)
    ritual = (
        'ritual_ZN32QSGSoftwareRenderableNodeUpdater5visitEP11QSGRootNode')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN32QSGSoftwareRenderableNodeUpdater5visitEP11QSGRoot'
          'Node')
    return self.uglySide.call(ritual, self._addressOf(node, 'QSGRootNode'))

  @overload(QSGRenderNode)
  def visit(self, node: Optional[QSGRenderNode]) -> bool:
    """
    Calls Qt's 'bool QSGSoftwareRenderableNodeUpdater::visit(QSGRenderNode
    *a0)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgsoftwarerenderablenodeupdater.html#visit

    Parameters
    ----------

    node : Optional[QSGRenderNode]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  bool QSGSoftwareRenderableNodeUpdater::visit(QSGRenderNode *a0)
    ritual = (
        'ritual_ZN32QSGSoftwareRenderableNodeUpdater5visitEP13QSGRenderNode')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN32QSGSoftwareRenderableNodeUpdater5visitEP13QSGRend'
          'erNode')
    return self.uglySide.call(ritual, self._addressOf(node))

  @overload(QSGTransformNode)
  @overload(NoneType)
  def endVisit(self, a0: Optional[QSGTransformNode]) -> None:
    """
    Calls Qt's 'void
    QSGSoftwareRenderableNodeUpdater::endVisit(QSGTransformNode *a0)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgsoftwarerenderablenodeupdater.html#endVisit

    Parameters
    ----------

    a0 : Optional[QSGTransformNode]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QSGSoftwareRenderableNodeUpdater::endVisit(QSGTransformNode *a0)
    ritual = (
        'ritual_ZN32QSGSoftwareRenderableNodeUpdater8endVisitEP16QSGTransfo'
        'rmNode')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN32QSGSoftwareRenderableNodeUpdater8endVisitEP16QSGT'
          'ransformNode')
    self.uglySide.call(ritual, self._addressOf(a0, 'QSGTransformNode'))

  @overload(QSGClipNode)
  def endVisit(self, a0: Optional[QSGClipNode]) -> None:
    """
    Calls Qt's 'void QSGSoftwareRenderableNodeUpdater::endVisit(QSGClipNode
    *a0)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgsoftwarerenderablenodeupdater.html#endVisit

    Parameters
    ----------

    a0 : Optional[QSGClipNode]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QSGSoftwareRenderableNodeUpdater::endVisit(QSGClipNode *a0)
    ritual = (
        'ritual_ZN32QSGSoftwareRenderableNodeUpdater8endVisitEP11QSGClipNod'
        'e')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN32QSGSoftwareRenderableNodeUpdater8endVisitEP11QSGC'
          'lipNode')
    self.uglySide.call(ritual, self._addressOf(a0))

  @overload(QSGInternalImageNode)
  def endVisit(self, a0: Optional[QSGInternalImageNode]) -> None:
    """
    Calls Qt's 'void
    QSGSoftwareRenderableNodeUpdater::endVisit(QSGInternalImageNode *a0)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgsoftwarerenderablenodeupdater.html#endVisit

    Parameters
    ----------

    a0 : Optional[QSGInternalImageNode]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QSGSoftwareRenderableNodeUpdater::endVisit(QSGInternalImageNode
    #      *a0)
    ritual = (
        'ritual_ZN32QSGSoftwareRenderableNodeUpdater8endVisitEP20QSGInterna'
        'lImageNode')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN32QSGSoftwareRenderableNodeUpdater8endVisitEP20QSGI'
          'nternalImageNode')
    self.uglySide.call(ritual, self._addressOf(a0))

  @overload(QSGPainterNode)
  def endVisit(self, a0: Optional[QSGPainterNode]) -> None:
    """
    Calls Qt's 'void
    QSGSoftwareRenderableNodeUpdater::endVisit(QSGPainterNode *a0)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgsoftwarerenderablenodeupdater.html#endVisit

    Parameters
    ----------

    a0 : Optional[QSGPainterNode]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QSGSoftwareRenderableNodeUpdater::endVisit(QSGPainterNode *a0)
    ritual = (
        'ritual_ZN32QSGSoftwareRenderableNodeUpdater8endVisitEP14QSGPainter'
        'Node')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN32QSGSoftwareRenderableNodeUpdater8endVisitEP14QSGP'
          'ainterNode')
    self.uglySide.call(ritual, self._addressOf(a0))

  @overload(QSGInternalRectangleNode)
  def endVisit(self, a0: Optional[QSGInternalRectangleNode]) -> None:
    """
    Calls Qt's 'void
    QSGSoftwareRenderableNodeUpdater::endVisit(QSGInternalRectangleNode
    *a0)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgsoftwarerenderablenodeupdater.html#endVisit

    Parameters
    ----------

    a0 : Optional[QSGInternalRectangleNode]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QSGSoftwareRenderableNodeUpdater::endVisit(
    #      QSGInternalRectangleNode *a0)
    ritual = (
        'ritual_ZN32QSGSoftwareRenderableNodeUpdater8endVisitEP24QSGInterna'
        'lRectangleNode')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN32QSGSoftwareRenderableNodeUpdater8endVisitEP24QSGI'
          'nternalRectangleNode')
    self.uglySide.call(ritual, self._addressOf(a0))

  @overload(QSGGlyphNode)
  def endVisit(self, a0: Optional[QSGGlyphNode]) -> None:
    """
    Calls Qt's 'void QSGSoftwareRenderableNodeUpdater::endVisit(QSGGlyphNode
    *a0)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgsoftwarerenderablenodeupdater.html#endVisit

    Parameters
    ----------

    a0 : Optional[QSGGlyphNode]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QSGSoftwareRenderableNodeUpdater::endVisit(QSGGlyphNode *a0)
    ritual = (
        'ritual_ZN32QSGSoftwareRenderableNodeUpdater8endVisitEP12QSGGlyphNo'
        'de')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN32QSGSoftwareRenderableNodeUpdater8endVisitEP12QSGG'
          'lyphNode')
    self.uglySide.call(ritual, self._addressOf(a0))

  @overload(QSGSpriteNode)
  def endVisit(self, a0: Optional[QSGSpriteNode]) -> None:
    """
    Calls Qt's 'void QSGSoftwareRenderableNodeUpdater::endVisit(QSGSpriteNode
    *a0)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgsoftwarerenderablenodeupdater.html#endVisit

    Parameters
    ----------

    a0 : Optional[QSGSpriteNode]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QSGSoftwareRenderableNodeUpdater::endVisit(QSGSpriteNode *a0)
    ritual = (
        'ritual_ZN32QSGSoftwareRenderableNodeUpdater8endVisitEP13QSGSpriteN'
        'ode')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN32QSGSoftwareRenderableNodeUpdater8endVisitEP13QSGS'
          'priteNode')
    self.uglySide.call(ritual, self._addressOf(a0))

  @overload(QSGGeometryNode)
  def endVisit(self, a0: Optional[QSGGeometryNode]) -> None:
    """
    Calls Qt's 'void
    QSGSoftwareRenderableNodeUpdater::endVisit(QSGGeometryNode *a0)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgsoftwarerenderablenodeupdater.html#endVisit

    Parameters
    ----------

    a0 : Optional[QSGGeometryNode]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QSGSoftwareRenderableNodeUpdater::endVisit(QSGGeometryNode *a0)
    ritual = (
        'ritual_ZN32QSGSoftwareRenderableNodeUpdater8endVisitEP15QSGGeometr'
        'yNode')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN32QSGSoftwareRenderableNodeUpdater8endVisitEP15QSGG'
          'eometryNode')
    self.uglySide.call(ritual, self._addressOf(a0, 'QSGGeometryNode'))

  @overload(QSGOpacityNode)
  def endVisit(self, a0: Optional[QSGOpacityNode]) -> None:
    """
    Calls Qt's 'void
    QSGSoftwareRenderableNodeUpdater::endVisit(QSGOpacityNode *a0)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgsoftwarerenderablenodeupdater.html#endVisit

    Parameters
    ----------

    a0 : Optional[QSGOpacityNode]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QSGSoftwareRenderableNodeUpdater::endVisit(QSGOpacityNode *a0)
    ritual = (
        'ritual_ZN32QSGSoftwareRenderableNodeUpdater8endVisitEP14QSGOpacity'
        'Node')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN32QSGSoftwareRenderableNodeUpdater8endVisitEP14QSGO'
          'pacityNode')
    self.uglySide.call(ritual, self._addressOf(a0))

  @overload(QSGRootNode)
  def endVisit(self, a0: Optional[QSGRootNode]) -> None:
    """
    Calls Qt's 'void QSGSoftwareRenderableNodeUpdater::endVisit(QSGRootNode
    *a0)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgsoftwarerenderablenodeupdater.html#endVisit

    Parameters
    ----------

    a0 : Optional[QSGRootNode]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QSGSoftwareRenderableNodeUpdater::endVisit(QSGRootNode *a0)
    ritual = (
        'ritual_ZN32QSGSoftwareRenderableNodeUpdater8endVisitEP11QSGRootNod'
        'e')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN32QSGSoftwareRenderableNodeUpdater8endVisitEP11QSGR'
          'ootNode')
    self.uglySide.call(ritual, self._addressOf(a0, 'QSGRootNode'))

  @overload(QSGRenderNode)
  def endVisit(self, a0: Optional[QSGRenderNode]) -> None:
    """
    Calls Qt's 'void QSGSoftwareRenderableNodeUpdater::endVisit(QSGRenderNode
    *a0)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgsoftwarerenderablenodeupdater.html#endVisit

    Parameters
    ----------

    a0 : Optional[QSGRenderNode]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QSGSoftwareRenderableNodeUpdater::endVisit(QSGRenderNode *a0)
    ritual = (
        'ritual_ZN32QSGSoftwareRenderableNodeUpdater8endVisitEP13QSGRenderN'
        'ode')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN32QSGSoftwareRenderableNodeUpdater8endVisitEP13QSGR'
          'enderNode')
    self.uglySide.call(ritual, self._addressOf(a0))

  @overload(QSGNode)
  @overload(NoneType)
  @overload(QSGNode, bool)
  @overload(NoneType, bool)
  def updateNodes(
      self,
      node: Optional[QSGNode],
      isNodeRemoved: bool = False,
  ) -> None:
    """
    Calls Qt's 'void QSGSoftwareRenderableNodeUpdater::updateNodes(QSGNode
    *node, bool isNodeRemoved)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgsoftwarerenderablenodeupdater.html#updateNodes

    Parameters
    ----------

    node : Optional[QSGNode]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    isNodeRemoved : bool
      Passed on as it is. May be left out, as in Qt: it is then False.
    """
    #  void QSGSoftwareRenderableNodeUpdater::updateNodes(QSGNode *node, bool
    #      isNodeRemoved)
    self.uglySide.call(
        'ritual_ZN32QSGSoftwareRenderableNodeUpdater11updateNodesEP7QSGNode'
        'b',
        self._addressOf(node, 'QSGNode'), isNodeRemoved,
    )

  @staticmethod
  def updateRenderableNode(*__, **_) -> Never:
    """
    Qt's 'QSGSoftwareRenderableNodeUpdater::updateRenderableNode': a
    template: a pattern and no single function.
    """
    raise NotImplementedError(
        "'QSGSoftwareRenderableNodeUpdater.updateRenderableNode' has no "
        "cute function yet. Qt's "
        "'QSGSoftwareRenderableNodeUpdater::updateRenderableNode': a "
        "template: a pattern and no single function.")
