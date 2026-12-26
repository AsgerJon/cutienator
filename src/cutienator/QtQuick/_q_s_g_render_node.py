"""
QSGRenderNode binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick/qsgrendernode.h, Qt 6.12.0. Changes made here are lost, save
#  'renderTarget', 'commandBuffer', written by hand on 2026-12-14, and
#  'clipList', written by hand on 2026-12-22, and 'matrix',
#  'projectionMatrix', written by hand on 2026-12-22, and
#  '__virtual_functions__', written by hand on 2026-12-26 (the ledger's
#  P360), and kept by hand; see bin/dev_tooling/by_hand.txt.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload

from ..cute import AbstractCute, CuteMixin, CuteFlags, MetaCute
from ..occult import Rituals, SceneUgly
from . import QSGNode

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QRect, QRectF
  from ..QtGui import QMatrix4x4, QRegion
  from ..QtGui import QRhiCommandBuffer, QRhiRenderTarget
  from . import QSGClipNode

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QSGRenderNode(QSGNode):
  """
  The cute side of Qt's QSGRenderNode: a plain Python object standing in
  front of one C++ QSGRenderNode.

  It is built on the cute 'QSGNode', as Qt's QSGRenderNode is built on Qt's
  QSGNode, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QSGRenderNode that has a ritual and that Python can
  call so far, 10 names in all: 'changedStates', 'prepare', 'render',
  'releaseResources', 'flags', 'rect', 'projectionMatrix', 'matrix',
  'clipList', 'inheritedOpacity'. It can be made from Python, in 1 way; see
  '__init__'.

  Written by hand on 2026-12-14, beside those: 'renderTarget' and
  'commandBuffer', which give a QRhiRenderTarget and a QRhiCommandBuffer,
  eldritch classes of Qt's rendering layer.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QSGRenderNode::~QSGRenderNode()': the destructor: Python never
    removes a C++ QSGRenderNode.

  What has no ritual
  ------------------

  None of the 15 functions Qt declares.

  What to expect
  --------------

  - The C++ QSGRenderNode is created at the first use, not by
    'QSGRenderNode(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QSGRenderNode.
  """

  #  The enums Qt writes inside QSGRenderNode, each a class in here as in
  #  C++, and the names Qt has for the combinations of its flags enums.

  class RenderingFlag(CuteFlags):
    """
    The flags enum 'QSGRenderNode::RenderingFlag' of Qt, with the 4 names Qt
    gives in it. Qt names the type of its combinations
    'QSGRenderNode::RenderingFlags'.
    """

    BoundedRectRendering = 0x1
    DepthAwareRendering = 0x2
    OpaqueRendering = 0x4
    NoExternalRendering = 0x8

  RenderingFlags = RenderingFlag

  class StateFlag(CuteFlags):
    """
    The flags enum 'QSGRenderNode::StateFlag' of Qt, with the 8 names Qt
    gives in it. Qt names the type of its combinations
    'QSGRenderNode::StateFlags'.
    """

    DepthState = 0x1
    StencilState = 0x2
    ScissorState = 0x4
    ColorState = 0x8
    BlendState = 0x10
    CullState = 0x20
    ViewportState = 0x40
    RenderTargetState = 0x80

  StateFlags = StateFlag

  #  The classes Qt writes inside QSGRenderNode, each a class in here as in
  #  C++.

  class RenderState(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QSGRenderNode::RenderState: a plain Python object
    standing in front of one C++ QSGRenderNode::RenderState.

    What exists
    -----------

    Every function of Qt's QSGRenderNode::RenderState that has a ritual and
    that Python can call so far, 7 names in all: 'projectionMatrix',
    'scissorRect', 'scissorEnabled', 'stencilValue', 'stencilEnabled',
    'clipRegion', 'get'. It can be made from Python, in 1 way; see
    '__init__'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QSGRenderNode::RenderState::~RenderState()': the destructor:
      Python never removes a C++ QSGRenderNode::RenderState.

    What to expect
    --------------

    - The C++ QSGRenderNode::RenderState is created at the first use, not by
      'QSGRenderNode::RenderState(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - Python never removes the C++ QSGRenderNode::RenderState.
    - A class of a program built on QSGRenderNode::RenderState writes a
      function of '__virtual_functions__' in the shape of the cute function
      of its name. Where Qt hands text as C has it, it is handed a 'str';
      where Qt hands memory, an address as a whole number, bytes as 'bytes',
      or memory to fill as a memoryview for the call alone; a number Qt takes
      back through its address it gives back after its result. See
      'CuteMixin._turnHanded'.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QSGRenderNode::RenderState'

    #  A C++ QSGRenderNode::RenderState Python makes is of a Cute++ class, in
    #  which Python can take functions over. This ritual hands one over; see
    #  'CuteMixin._takeOver'.
    __take_ritual__ = 'ritual_take_QSGRenderNode_RenderState'

    #  The functions Qt calls itself that QSGRenderNode::RenderState is the
    #  first to declare. A class of a program built on it can write one anew,
    #  and Qt then calls that. For each name: the key C++ knows the function
    #  by, what it gives, and what it takes.
    __virtual_functions__ = {
        'projectionMatrix': (
            ('_ZNK13QSGRenderNode11RenderState16projectionMatrixEv',
             ('address', 'address', 'QtGui:QMatrix4x4'),
             ()),
        ),
        'scissorRect': (
            ('_ZNK13QSGRenderNode11RenderState11scissorRectEv',
             ('address', 'value', 'QtCore:QRect'),
             ()),
        ),
        'scissorEnabled': (
            ('_ZNK13QSGRenderNode11RenderState14scissorEnabledEv',
             ('bool', 'number', ''),
             ()),
        ),
        'stencilValue': (
            ('_ZNK13QSGRenderNode11RenderState12stencilValueEv',
             ('int', 'number', ''),
             ()),
        ),
        'stencilEnabled': (
            ('_ZNK13QSGRenderNode11RenderState14stencilEnabledEv',
             ('bool', 'number', ''),
             ()),
        ),
        'clipRegion': (
            ('_ZNK13QSGRenderNode11RenderState10clipRegionEv',
             ('address', 'address', 'QtGui:QRegion'),
             ()),
        ),
        'get': (
            ('_ZNK13QSGRenderNode11RenderState3getEPKc',
             ('address', 'memory', ''),
             (
                 ('address', 'chars', ''),
             )),
        ),
    }

    #  Fallback Variables

    #  Private Variables

    #  Public Variables

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @AbstractCute
    def projectionMatrix(self) -> Optional[QMatrix4x4]:
      """
      Qt's 'const QMatrix4x4 *QSGRenderNode::RenderState::projectionMatrix()
      const', an abstract method: a class built on QSGRenderNode.RenderState
      writes it, and Qt calls what it wrote. No object is made of a class
      that leaves it unwritten; see 'AbstractCute'. Called on an eldritch
      object, one Qt made of a class of its own that writes the method in
      C++, it calls Qt.

      Qt's own words:
      https://doc.qt.io/qt-6/qsgrendernode-renderstate.html#projectionMatrix

      Returns
      -------

      Optional[QMatrix4x4]
        The cute object standing for what Qt gave back. None when Qt gave
        back no object.

      Raises
      ------

      NotImplementedError
        Called on an object of a class of a program built on
        QSGRenderNode.RenderState, as 'super().projectionMatrix()': Qt has no
        'projectionMatrix' of its own to run.
      """
      #  const QMatrix4x4 *QSGRenderNode::RenderState::projectionMatrix()
      #      const
      if self.uglySide.isOurs():
        infoSpec = """Qt's QSGRenderNode::RenderState has no
        'projectionMatrix' of its own: it is an abstract method, which
        '%s' writes itself."""
        info = infoSpec % type(self).__name__
        raise NotImplementedError(' '.join(info.split()))
      address = self.uglySide.call(
          'ritual_ZNK13QSGRenderNode11RenderState16projectionMatrixEv',
      )
      from ..QtGui import QMatrix4x4
      return QMatrix4x4._cuteAt(address)

    @AbstractCute
    def scissorRect(self) -> QRect:
      """
      Qt's 'QRect QSGRenderNode::RenderState::scissorRect() const', an
      abstract method: a class built on QSGRenderNode.RenderState writes it,
      and Qt calls what it wrote. No object is made of a class that leaves it
      unwritten; see 'AbstractCute'. Called on an eldritch object, one Qt
      made of a class of its own that writes the method in C++, it calls Qt.

      Qt's own words:
      https://doc.qt.io/qt-6/qsgrendernode-renderstate.html#scissorRect

      Returns
      -------

      QRect
        A new cute QRect around the copy Qt gave back. Python owns it.

      Raises
      ------

      NotImplementedError
        Called on an object of a class of a program built on
        QSGRenderNode.RenderState, as 'super().scissorRect()': Qt has no
        'scissorRect' of its own to run.
      """
      #  QRect QSGRenderNode::RenderState::scissorRect() const
      if self.uglySide.isOurs():
        infoSpec = """Qt's QSGRenderNode::RenderState has no 'scissorRect'
        of its own: it is an abstract method, which '%s' writes itself."""
        info = infoSpec % type(self).__name__
        raise NotImplementedError(' '.join(info.split()))
      address = self.uglySide.call(
          'ritual_ZNK13QSGRenderNode11RenderState11scissorRectEv',
      )
      from ..QtCore import QRect
      return QRect._cuteOwning(address)

    @AbstractCute
    def scissorEnabled(self) -> bool:
      """
      Qt's 'bool QSGRenderNode::RenderState::scissorEnabled() const', an
      abstract method: a class built on QSGRenderNode.RenderState writes it,
      and Qt calls what it wrote. No object is made of a class that leaves it
      unwritten; see 'AbstractCute'. Called on an eldritch object, one Qt
      made of a class of its own that writes the method in C++, it calls Qt.

      Qt's own words:
      https://doc.qt.io/qt-6/qsgrendernode-renderstate.html#scissorEnabled

      Raises
      ------

      NotImplementedError
        Called on an object of a class of a program built on
        QSGRenderNode.RenderState, as 'super().scissorEnabled()': Qt has no
        'scissorEnabled' of its own to run.
      """
      #  bool QSGRenderNode::RenderState::scissorEnabled() const
      if self.uglySide.isOurs():
        infoSpec = """Qt's QSGRenderNode::RenderState has no
        'scissorEnabled' of its own: it is an abstract method, which '%s'
        writes itself."""
        info = infoSpec % type(self).__name__
        raise NotImplementedError(' '.join(info.split()))
      return self.uglySide.call(
          'ritual_ZNK13QSGRenderNode11RenderState14scissorEnabledEv',
      )

    @AbstractCute
    def stencilValue(self) -> int:
      """
      Qt's 'int QSGRenderNode::RenderState::stencilValue() const', an
      abstract method: a class built on QSGRenderNode.RenderState writes it,
      and Qt calls what it wrote. No object is made of a class that leaves it
      unwritten; see 'AbstractCute'. Called on an eldritch object, one Qt
      made of a class of its own that writes the method in C++, it calls Qt.

      Qt's own words:
      https://doc.qt.io/qt-6/qsgrendernode-renderstate.html#stencilValue

      Raises
      ------

      NotImplementedError
        Called on an object of a class of a program built on
        QSGRenderNode.RenderState, as 'super().stencilValue()': Qt has no
        'stencilValue' of its own to run.
      """
      #  int QSGRenderNode::RenderState::stencilValue() const
      if self.uglySide.isOurs():
        infoSpec = """Qt's QSGRenderNode::RenderState has no
        'stencilValue' of its own: it is an abstract method, which '%s'
        writes itself."""
        info = infoSpec % type(self).__name__
        raise NotImplementedError(' '.join(info.split()))
      return self.uglySide.call(
          'ritual_ZNK13QSGRenderNode11RenderState12stencilValueEv',
      )

    @AbstractCute
    def stencilEnabled(self) -> bool:
      """
      Qt's 'bool QSGRenderNode::RenderState::stencilEnabled() const', an
      abstract method: a class built on QSGRenderNode.RenderState writes it,
      and Qt calls what it wrote. No object is made of a class that leaves it
      unwritten; see 'AbstractCute'. Called on an eldritch object, one Qt
      made of a class of its own that writes the method in C++, it calls Qt.

      Qt's own words:
      https://doc.qt.io/qt-6/qsgrendernode-renderstate.html#stencilEnabled

      Raises
      ------

      NotImplementedError
        Called on an object of a class of a program built on
        QSGRenderNode.RenderState, as 'super().stencilEnabled()': Qt has no
        'stencilEnabled' of its own to run.
      """
      #  bool QSGRenderNode::RenderState::stencilEnabled() const
      if self.uglySide.isOurs():
        infoSpec = """Qt's QSGRenderNode::RenderState has no
        'stencilEnabled' of its own: it is an abstract method, which '%s'
        writes itself."""
        info = infoSpec % type(self).__name__
        raise NotImplementedError(' '.join(info.split()))
      return self.uglySide.call(
          'ritual_ZNK13QSGRenderNode11RenderState14stencilEnabledEv',
      )

    @AbstractCute
    def clipRegion(self) -> Optional[QRegion]:
      """
      Qt's 'const QRegion *QSGRenderNode::RenderState::clipRegion() const',
      an abstract method: a class built on QSGRenderNode.RenderState writes
      it, and Qt calls what it wrote. No object is made of a class that
      leaves it unwritten; see 'AbstractCute'. Called on an eldritch object,
      one Qt made of a class of its own that writes the method in C++, it
      calls Qt.

      Qt's own words:
      https://doc.qt.io/qt-6/qsgrendernode-renderstate.html#clipRegion

      Returns
      -------

      Optional[QRegion]
        The cute object standing for what Qt gave back. None when Qt gave
        back no object.

      Raises
      ------

      NotImplementedError
        Called on an object of a class of a program built on
        QSGRenderNode.RenderState, as 'super().clipRegion()': Qt has no
        'clipRegion' of its own to run.
      """
      #  const QRegion *QSGRenderNode::RenderState::clipRegion() const
      if self.uglySide.isOurs():
        infoSpec = """Qt's QSGRenderNode::RenderState has no 'clipRegion'
        of its own: it is an abstract method, which '%s' writes itself."""
        info = infoSpec % type(self).__name__
        raise NotImplementedError(' '.join(info.split()))
      address = self.uglySide.call(
          'ritual_ZNK13QSGRenderNode11RenderState10clipRegionEv',
      )
      from ..QtGui import QRegion
      return QRegion._cuteAt(address)

    @overload(str)
    @overload(NoneType)
    def get(self, state: Optional[str]) -> Optional[int]:
      """
      Calls Qt's 'void *QSGRenderNode::RenderState::get(const char *state)
      const'.

      Qt's own words:
      https://doc.qt.io/qt-6/qsgrendernode-renderstate.html#get

      Parameters
      ----------

      state : Optional[str]
        Passed on as the bytes of the text. None is passed on as no text.

      Returns
      -------

      Optional[int]
        The address Qt gave back, a 'void *', as a number; None when Qt gave
        back no address.
      """
      #  void *QSGRenderNode::RenderState::get(const char *state) const
      ritual = 'ritual_ZNK13QSGRenderNode11RenderState3getEPKc'
      if self.uglySide.isOurs():
        ritual = 'ritual_own_ZNK13QSGRenderNode11RenderState3getEPKc'
      return self.uglySide.call(ritual, self._bytesOf(state))

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QSGRenderNode::RenderState::RenderState()', which is called at the
      first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qsgrendernode-renderstate.html#RenderState
      """
      #  QSGRenderNode::RenderState::RenderState()
      self._noteCreation(QSGRenderNode.RenderState, lambda: Rituals.callFrom(
          'QtQuick', 'ritual_ZN13QSGRenderNode11RenderStateC1Ev',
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
  __qt_class__ = 'QSGRenderNode'

  #  A C++ QSGRenderNode Python makes is of a Cute++ class, in which Python
  #  can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QSGRenderNode'

  #  The functions Qt calls itself that QSGRenderNode is the first to
  #  declare. A class of a program built on it can write one anew, and Qt
  #  then calls that. For each name: the key C++ knows the function by, what
  #  it gives, and what it takes.
  __virtual_functions__ = {
      'changedStates': (
          ('_ZNK13QSGRenderNode13changedStatesEv',
           ('int', 'flags', 'QtQuick:QSGRenderNode.StateFlag'),
           ()),
      ),
      'prepare': (
          ('_ZN13QSGRenderNode7prepareEv',
           ('nothing', 'nothing', ''),
           ()),
      ),
      'render': (
          ('_ZN13QSGRenderNode6renderEPKNS_11RenderStateE',
           ('nothing', 'nothing', ''),
           (
               ('address', 'address', 'QtQuick:QSGRenderNode.RenderState'),
           )),
      ),
      'releaseResources': (
          ('_ZN13QSGRenderNode16releaseResourcesEv',
           ('nothing', 'nothing', ''),
           ()),
      ),
      'flags': (
          ('_ZNK13QSGRenderNode5flagsEv',
           ('int', 'flags', 'QtQuick:QSGRenderNode.RenderingFlag'),
           ()),
      ),
      'rect': (
          ('_ZNK13QSGRenderNode4rectEv',
           ('address', 'value', 'QtCore:QRectF'),
           ()),
      ),
  }

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def changedStates(self) -> StateFlags:
    """
    Calls Qt's 'StateFlags QSGRenderNode::changedStates() const'.

    Qt's own words: https://doc.qt.io/qt-6/qsgrendernode.html#changedStates

    Returns
    -------

    StateFlags
      The value standing for the combination Qt gave back.
    """
    #  StateFlags QSGRenderNode::changedStates() const
    ritual = 'ritual_ZNK13QSGRenderNode13changedStatesEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK13QSGRenderNode13changedStatesEv'
    return QSGRenderNode.StateFlags(self.uglySide.call(ritual))

  def flags(self) -> RenderingFlags:
    """
    Calls Qt's 'RenderingFlags QSGRenderNode::flags() const'.

    Qt's own words: https://doc.qt.io/qt-6/qsgrendernode.html#flags

    Returns
    -------

    RenderingFlags
      The value standing for the combination Qt gave back.
    """
    #  RenderingFlags QSGRenderNode::flags() const
    ritual = 'ritual_ZNK13QSGRenderNode5flagsEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK13QSGRenderNode5flagsEv'
    return QSGRenderNode.RenderingFlags(self.uglySide.call(ritual))

  def rect(self) -> QRectF:
    """
    Calls Qt's 'QRectF QSGRenderNode::rect() const'.

    Qt's own words: https://doc.qt.io/qt-6/qsgrendernode.html#rect

    Returns
    -------

    QRectF
      A new cute QRectF around the copy Qt gave back. Python owns it.
    """
    #  QRectF QSGRenderNode::rect() const
    ritual = 'ritual_ZNK13QSGRenderNode4rectEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK13QSGRenderNode4rectEv'
    address = self.uglySide.call(ritual)
    from ..QtCore import QRectF
    return QRectF._cuteOwning(address)

  @overload()
  def projectionMatrix(self) -> Optional[QMatrix4x4]:
    """
    Calls Qt's 'const QMatrix4x4 *QSGRenderNode::projectionMatrix() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgrendernode.html#projectionMatrix

    Returns
    -------

    Optional[QMatrix4x4]
      A copy of the numbers it has now, which Python owns. None when Qt gave
      back no object.
    """
    #  const QMatrix4x4 *QSGRenderNode::projectionMatrix() const
    address = self.uglySide.call(
        'ritual_ZNK13QSGRenderNode16projectionMatrixEv',
    )
    from ..QtGui import QMatrix4x4
    return None if address is None else QMatrix4x4(
        QMatrix4x4._cuteAt(address))

  @overload(int)
  def projectionMatrix(self, index: int) -> Optional[QMatrix4x4]:
    """
    Calls Qt's 'const QMatrix4x4 *QSGRenderNode::projectionMatrix(qsizetype
    index) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgrendernode.html#projectionMatrix

    Parameters
    ----------

    index : int
      Which one: 0, or more where Qt draws for more than one eye at once.

    Returns
    -------

    Optional[QMatrix4x4]
      A copy of the numbers it has now, which Python owns. None when Qt gave
      back no object.

    Raises
    ------

    IndexError
      There is no such one, where C++ reads memory that is not its own.
    """
    self._placeAt(index, self.uglySide.call(
        'ritual_cute_sg_render_node_matrix_count'))
    #  const QMatrix4x4 *QSGRenderNode::projectionMatrix(qsizetype index)
    #      const
    address = self.uglySide.call(
        'ritual_ZNK13QSGRenderNode16projectionMatrixEx', index,
    )
    from ..QtGui import QMatrix4x4
    return None if address is None else QMatrix4x4(
        QMatrix4x4._cuteAt(address))

  def matrix(self) -> Optional[QMatrix4x4]:
    """
    Calls Qt's 'const QMatrix4x4 *QSGRenderNode::matrix() const'.

    Qt's own words: https://doc.qt.io/qt-6/qsgrendernode.html#matrix

    Returns
    -------

    Optional[QMatrix4x4]
      A copy of the numbers it has now, which Python owns. None when Qt gave
      back no object.
    """
    #  const QMatrix4x4 *QSGRenderNode::matrix() const
    address = self.uglySide.call('ritual_ZNK13QSGRenderNode6matrixEv')
    from ..QtGui import QMatrix4x4
    return None if address is None else QMatrix4x4(
        QMatrix4x4._cuteAt(address))

  def clipList(self) -> Optional[QSGClipNode]:
    """
    Calls Qt's 'const QSGClipNode *QSGRenderNode::clipList() const'.

    Qt's own words: https://doc.qt.io/qt-6/qsgrendernode.html#clipList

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
    #  const QSGClipNode *QSGRenderNode::clipList() const
    address = self.uglySide.call('ritual_ZNK13QSGRenderNode8clipListEv')
    from . import QSGClipNode
    return SceneUgly.reachedAbove(QSGClipNode, address, self)

  def inheritedOpacity(self) -> float:
    """
    Calls Qt's 'qreal QSGRenderNode::inheritedOpacity() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgrendernode.html#inheritedOpacity
    """
    #  qreal QSGRenderNode::inheritedOpacity() const
    return self.uglySide.call(
        'ritual_ZNK13QSGRenderNode16inheritedOpacityEv',
    )

  def renderTarget(self) -> Optional[QRhiRenderTarget]:
    """
    Calls Qt's 'QRhiRenderTarget *QSGRenderNode::renderTarget() const'.
    Written by hand on 2026-12-14: QRhiRenderTarget is an eldritch class,
    which Qt hands out here.

    Qt's own words: https://doc.qt.io/qt-6/qsgrendernode.html#renderTarget

    Returns
    -------

    Optional[QRhiRenderTarget]
      The cute QRhiRenderTarget standing for what the scene graph draws
      the node into, or None where it has none: Qt has one for 'prepare'
      and 'render'. Qt owns it.
    """
    #  QRhiRenderTarget *QSGRenderNode::renderTarget() const
    address = self.uglySide.call('ritual_cute_sg_render_node_render_target')
    from ..QtGui import QRhiRenderTarget
    return QRhiRenderTarget._cuteAt(address)

  def commandBuffer(self) -> Optional[QRhiCommandBuffer]:
    """
    Calls Qt's 'QRhiCommandBuffer *QSGRenderNode::commandBuffer() const'.
    Written by hand on 2026-12-14: QRhiCommandBuffer is an eldritch class,
    which Qt hands out here.

    Qt's own words: https://doc.qt.io/qt-6/qsgrendernode.html#commandBuffer

    Returns
    -------

    Optional[QRhiCommandBuffer]
      The cute QRhiCommandBuffer standing for the command buffer the
      scene graph draws the node with, or None where it has none: Qt has
      one for 'prepare' and 'render'. Qt owns it.
    """
    #  QRhiCommandBuffer *QSGRenderNode::commandBuffer() const
    address = self.uglySide.call(
        'ritual_cute_sg_render_node_command_buffer')
    from ..QtGui import QRhiCommandBuffer
    return QRhiCommandBuffer._cuteAt(address)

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
    """
    Notes what was given, for Qt's 'QSGRenderNode::QSGRenderNode()', which is
    called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qsgrendernode.html#QSGRenderNode
    """
    #  QSGRenderNode::QSGRenderNode()
    self._noteCreation(QSGRenderNode, lambda: Rituals.callFrom(
        'QtQuick', 'ritual_ZN13QSGRenderNodeC1Ev',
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

  def prepare(self) -> None:
    """
    Calls Qt's 'void QSGRenderNode::prepare()'.

    Qt's own words: https://doc.qt.io/qt-6/qsgrendernode.html#prepare
    """
    #  void QSGRenderNode::prepare()
    ritual = 'ritual_ZN13QSGRenderNode7prepareEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN13QSGRenderNode7prepareEv'
    self.uglySide.call(ritual)

  @overload(RenderState)
  @overload(NoneType)
  @AbstractCute
  def render(self, state: Optional[RenderState]) -> None:
    """
    Qt's 'void QSGRenderNode::render(const RenderState *state)', an abstract
    method: a class built on QSGRenderNode writes it, and Qt calls what it
    wrote. No object is made of a class that leaves it unwritten; see
    'AbstractCute'. Called on an eldritch object, one Qt made of a class of
    its own that writes the method in C++, it calls Qt.

    Qt's own words: https://doc.qt.io/qt-6/qsgrendernode.html#render

    Parameters
    ----------

    state : Optional[RenderState]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program built on QSGRenderNode, as
      'super().render(state)': Qt has no 'render' of its own to run.
    """
    #  void QSGRenderNode::render(const RenderState *state)
    if self.uglySide.isOurs():
      infoSpec = """Qt's QSGRenderNode has no 'render' of its own: it is
      an abstract method, which '%s' writes itself."""
      info = infoSpec % type(self).__name__
      raise NotImplementedError(' '.join(info.split()))
    self.uglySide.call(
        'ritual_ZN13QSGRenderNode6renderEPKNS_11RenderStateE',
        self._addressOf(state),
    )

  def releaseResources(self) -> None:
    """
    Calls Qt's 'void QSGRenderNode::releaseResources()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgrendernode.html#releaseResources
    """
    #  void QSGRenderNode::releaseResources()
    ritual = 'ritual_ZN13QSGRenderNode16releaseResourcesEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN13QSGRenderNode16releaseResourcesEv'
    self.uglySide.call(ritual)
