"""
QSSGRenderExtension binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by hand on 2026-12-22, whole, and kept by hand; see
#  bin/dev_tooling/by_hand.txt. Qt declares QSSGRenderExtension in
#  'ssg/qssgrenderextensions.h', a folder of headers ClassGenerator writes no
#  class file for.
from __future__ import annotations

import atexit
import ctypes
import sys
import weakref
from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.keenum import Kee

from ..cute import AbstractCute, CuteJoin, CuteNum
from ..occult import Rituals
from . import QSSGFrameData, QSSGRenderGraphObject

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, Dict, Optional, Union


class QSSGRenderExtension(QSSGRenderGraphObject):
  """
  The cute side of Qt's QSSGRenderExtension: a program's own drawing in a 3D
  scene of Qt Quick 3D, by Qt's rendering layer, QRhi. It is built on the
  cute 'QSSGRenderGraphObject'.

  A class of a program is built on this one, and another on
  'QQuick3DRenderExtension', which makes the first and goes into the list
  'extensions' of a 'View3D':

    class Drawing(QSSGRenderExtension):
      def prepareData(self, data):
        return True           # there is something to draw
      def prepareRender(self, data):
        ...                   # make buffers, a pipeline
      def render(self, data):
        cb = data.contextInterface().rhiContext().commandBuffer()
        ...                   # draw
      def resetForFrame(self):
        pass
      def mode(self):
        return QSSGRenderExtension.RenderMode.Main
      def stage(self):
        return QSSGRenderExtension.RenderStage.PostColor

    class Item(QQuick3DRenderExtension):
      def updateSpatialNode(self, node):
        return node or Drawing()

  What to expect
  --------------

  - Qt calls all six functions on the thread it draws on.
  - Once 'updateSpatialNode' has given an extension to Qt, Qt owns it. The
    program need not keep it: the Python object is held for as long as Qt has
    the C++ one, by the object that gave it, and let go of as Qt removes
    that, on the thread Qt draws on. Every use of it afterwards raises
    'RuntimeError'. An extension may name its window or its object: Python
    takes them all once the program names none of them.
  - Remove what an extension draws with by 'deleteLater()' of each, on the
    thread Qt draws on. 'weakref.finalize' on the extension does so where the
    program names it nowhere, and it is in no circle: it runs as the Python
    object goes, which is then as Qt removes the C++ one. An extension that
    keeps a function of its own, as 'self.draw = self.drawRed', is in a
    circle, and goes when Python's collector runs, later and on any thread;
    so does one that names its window, as the program lets go of that. Keep
    a 'weakref.WeakMethod' or 'weakref.ref' in the place of these.
  - An extension is given to one object, once. One that was replaced is lost,
    as Qt removes it.
  - An extension never given to Qt is Python's own.
  """

  class RenderMode(CuteNum, scoped=True):
    """
    The enum 'QSSGRenderExtension::RenderMode' of Qt, with the 2 names Qt
    gives in it: 'Standalone' for an extension that draws a pass of its own
    before the scene is drawn, 'Main' for one that draws within the pass of
    the scene.
    """

    Standalone = Kee[int](0)
    Main = Kee[int](1)

  class RenderStage(CuteNum, scoped=True):
    """
    The enum 'QSSGRenderExtension::RenderStage' of Qt, with the 2 names Qt
    gives in it: whether an extension of the mode 'Main' draws before the
    scene, under it, or after it, over it.
    """

    PreColor = Kee[int](0)
    PostColor = Kee[int](1)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  def _getEndCall() -> int:
    """
    Gives the address of the function every C++ extension tells of its end,
    making it at the first call. From then on the C++ side is told as Python
    ends, after which no extension runs Python.
    """
    if QSSGRenderExtension.__end_call__ is None:
      call = ctypes.CFUNCTYPE(None, ctypes.c_void_p)(
          QSSGRenderExtension._noteEnd)
      type.__setattr__(QSSGRenderExtension, '__end_call__', call)
      Rituals.noteFinalizer(QSSGRenderExtension._noteEnd)
      Rituals.noteFinalizer(QSSGRenderExtension._itemGone)
      atexit.register(
          Rituals.callFrom, 'QtQuick3DRuntimeRender',
          'ritual_cute_render_extensions_over')
    call = QSSGRenderExtension.__end_call__
    return ctypes.cast(call, ctypes.c_void_p).value

  @staticmethod
  def _noteEnd(address: int) -> None:
    """Lets go of the extension of an address as Qt removes it: called by
    its C++ destructor, on the thread that runs it."""
    try:
      QSSGRenderExtension.__kept_for_qt__.pop(address, None)
      held = QSSGRenderExtension.__held_by_qt__.pop(address, None)
      if held is None:
        return
      #  Of an object of the program with several halves, that of Qt here.
      held = held._halfOn(QSSGRenderExtension)
      held.__item_watch__.detach()
      item = held.__scene_item__()
      if item is not None:
        vars(item)['__held_extensions__'].pop(address, None)
      if not held.uglySide.isEmptied():
        held.uglySide.endLoan(
            'Qt has removed it, as the scene draws it no more')
    except BaseException as exception:
      Rituals.keepException(exception)

  @staticmethod
  def _itemGone(address: int, ugly: Any) -> None:
    """
    The object of the scene that held an extension Qt has went. The
    extension is held here from now on, until Qt removes it, as it does soon.
    Where the extension went too, in a circle Python's collector took, C++
    lets go of the functions the program wrote, and Qt's own run until then,
    which draw nothing.
    """
    if sys.is_finalizing() or ugly.isEmptied():
      return
    held = QSSGRenderExtension.__held_by_qt__.get(address, None)
    if held is None:
      ugly._dropTaken()
    else:
      QSSGRenderExtension.__kept_for_qt__[address] = held

  @staticmethod
  def _typeNumber(inType: Any) -> int:
    """
    Gives the number of the type of an extension of a program, with the bit
    Qt adds.

    Raises
    ------

    ValueError
      The type is not one of an extension: Qt goes by the type of an object
      when it reads what is in it.
    """
    number = inType if isinstance(inType, int) else inType.value
    if 0 <= number <= 0xffffffff:
      whole = number | 0x80000
      if whole & ~0xfff in (0x80000, 0x80080000):
        return whole
    infoSpec = """The type of an extension of a program is
    'QSSGRenderGraphObject.BaseType.User' and a number from 0 to 4095, as
    0x80000001, and Qt adds 'BaseType.Extension'. It cannot be %s: Qt would
    take the extension for another sort of object."""
    given = hex(number) if number >= 0 else number
    raise ValueError(' '.join((infoSpec % given).split()))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QSSGRenderExtension'

  #  A program builds on this class, unlike the one it is built on.
  __eldritch_class__ = False

  #  Removes the C++ extension of one Qt was never given; see
  #  '_giveToScene'.
  __delete_ritual__ = 'ritual_cute_render_graph_object_drop'

  #  A C++ QSSGRenderExtension Python makes is of a Cute++ class, in which
  #  Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QSSGRenderExtension'

  #  The functions Qt calls itself that QSSGRenderExtension is the first to
  #  declare. A class of a program built on it writes them, and Qt then calls
  #  those. For each name: the key C++ knows the function by, what it gives,
  #  and what it takes.
  __virtual_functions__ = {
      'prepareData': (
          ('_ZN19QSSGRenderExtension11prepareDataER13QSSGFrameData',
           ('bool', 'number', ''),
           (
               ('address', 'address',
                'QtQuick3DRuntimeRender:QSSGFrameData'),
           )),
      ),
      'prepareRender': (
          ('_ZN19QSSGRenderExtension13prepareRenderER13QSSGFrameData',
           ('nothing', 'nothing', ''),
           (
               ('address', 'address',
                'QtQuick3DRuntimeRender:QSSGFrameData'),
           )),
      ),
      'render': (
          ('_ZN19QSSGRenderExtension6renderER13QSSGFrameData',
           ('nothing', 'nothing', ''),
           (
               ('address', 'address',
                'QtQuick3DRuntimeRender:QSSGFrameData'),
           )),
      ),
      'resetForFrame': (
          ('_ZN19QSSGRenderExtension13resetForFrameEv',
           ('nothing', 'nothing', ''),
           ()),
      ),
      'mode': (
          ('_ZNK19QSSGRenderExtension4modeEv',
           ('int', 'enum',
            'QtQuick3DRuntimeRender:QSSGRenderExtension.RenderMode'),
           ()),
      ),
      'stage': (
          ('_ZNK19QSSGRenderExtension5stageEv',
           ('int', 'enum',
            'QtQuick3DRuntimeRender:QSSGRenderExtension.RenderStage'),
           ()),
      ),
  }

  #  What Qt calls in the place of a function a class of a program writes:
  #  each runs that, and ends the use of the frame data after it, or looks
  #  whether Qt has a name for the member it gave.
  __virtual_turns__ = {
      'prepareData': '_handPrepareData',
      'prepareRender': '_handPrepareRender',
      'render': '_handRender',
      'mode': '_handMode',
      'stage': '_handStage',
  }

  #  Fallback Variables

  #  Private Variables
  #  The extensions Qt owns, by the addresses of their C++ objects. The
  #  object of the scene each was given for holds it, so that Python's
  #  collector sees a circle the program makes through it; see
  #  '_giveToScene'.
  __held_by_qt__: Any = weakref.WeakValueDictionary()

  #  Those of them whose object of the scene is gone, held here until Qt
  #  removes the C++ one; see '_itemGone'.
  __kept_for_qt__: Dict[int, Any] = dict()

  #  The function of C the C++ extensions tell of their end; see
  #  '_getEndCall'.
  __end_call__: Optional[Any] = None

  #  The object of the scene this was given to Qt for, by a weak reference.
  #  None until then, and never None again.
  __scene_item__: Optional[Any] = None

  #  What tells of the end of that object; see '_itemGone'.
  __item_watch__: Optional[Any] = None

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @AbstractCute
  def mode(self) -> RenderMode:
    """
    Qt's 'RenderMode QSSGRenderExtension::mode() const', an abstract method:
    a class built on QSSGRenderExtension writes it, and Qt calls what it
    wrote. 'super().mode()' runs Qt's own, which gives 'RenderMode.Main'.

    Qt's own words: https://doc.qt.io/qt-6/qssgrenderextension.html#mode
    """
    #  RenderMode QSSGRenderExtension::mode() const
    return QSSGRenderExtension.RenderMode(
        self.uglySide.call('ritual_cute_render_extension_mode'))

  @AbstractCute
  def stage(self) -> RenderStage:
    """
    Qt's 'RenderStage QSSGRenderExtension::stage() const', an abstract
    method: a class built on QSSGRenderExtension writes it, and Qt calls what
    it wrote. 'super().stage()' runs Qt's own, which gives
    'RenderStage.PostColor'.

    Qt's own words: https://doc.qt.io/qt-6/qssgrenderextension.html#stage
    """
    #  RenderStage QSSGRenderExtension::stage() const
    return QSSGRenderExtension.RenderStage(
        self.uglySide.call('ritual_cute_render_extension_stage'))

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
    Notes the making of an extension, for Qt's
    'QSSGRenderExtension::QSSGRenderExtension()', which is called at the
    first use. Its type is 'Type.RenderExtension', and Qt removes it on the
    thread it draws on.
    """
    #  QSSGRenderExtension::QSSGRenderExtension()
    self._noteCreation(QSSGRenderExtension, lambda: Rituals.callFrom(
        'QtQuick3DRuntimeRender', 'ritual_cute_render_extension_make',
        QSSGRenderExtension._getEndCall()))

  @overload(QSSGRenderGraphObject.Type, QSSGRenderGraphObject.Flags)
  @overload(QSSGRenderGraphObject.BaseType, QSSGRenderGraphObject.Flags)
  @overload(CuteJoin, QSSGRenderGraphObject.Flags)
  @overload(int, QSSGRenderGraphObject.Flags)
  def __init__(
      self,
      inType: Union[QSSGRenderGraphObject.Type, int],
      inFlags: QSSGRenderGraphObject.Flags,
  ) -> None:
    """
    Notes the making of an extension of a type of the program, for Qt's
    'QSSGRenderExtension::QSSGRenderExtension(Type inType, FlagT inFlags)',
    which is called at the first use.

    Parameters
    ----------

    inType : Union[QSSGRenderGraphObject.Type, int]
      'BaseType.User' and a number from 0 to 4095, as '0x80000001'. Qt adds
      'BaseType.Extension'.

    inFlags : QSSGRenderGraphObject.Flags
      'Flags.HasGraphicsResources' for an extension that has anything of
      QRhi, as every extension that draws has: Qt then removes it on the
      thread it draws on.

    Raises
    ------

    ValueError
      The type is one of another sort of object, or the flags have some of
      'Flags.InternallyReserved'.
    """
    number = self._typeNumber(inType)
    if inFlags.value & 0xffff0000:
      infoSpec = """The flags of an extension of a program cannot be %s:
      'InternallyReserved' names flags Qt keeps to itself."""
      raise ValueError(' '.join((infoSpec % inFlags).split()))
    #  QSSGRenderExtension::QSSGRenderExtension(Type inType, FlagT inFlags)
    self._noteCreation(QSSGRenderExtension, lambda: Rituals.callFrom(
        'QtQuick3DRuntimeRender', 'ritual_cute_render_extension_make_of',
        QSSGRenderExtension._getEndCall(), number, inFlags.value))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  DOMAIN SPECIFIC  # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def _runInFrame(self, name: str, data: QSSGFrameData) -> Any:
    """
    Runs a function the class of a program writes with the frame data Qt
    hands over, and ends the use of the frame data after it, and of all it
    gave that is Qt's own: Qt draws on, and none of it is good any more.
    """
    data.__members_read__ = []
    try:
      return getattr(self._frontSide(), name)(data)
    finally:
      data._endLoan("Qt lent it to '%s' for that call alone" % name)

  def _handPrepareData(self, data: QSSGFrameData) -> bool:
    """What Qt calls for 'prepareData'; see '_runInFrame'."""
    return self._runInFrame('prepareData', data)

  def _handPrepareRender(self, data: QSSGFrameData) -> None:
    """What Qt calls for 'prepareRender'; see '_runInFrame'."""
    self._runInFrame('prepareRender', data)

  def _handRender(self, data: QSSGFrameData) -> None:
    """What Qt calls for 'render'; see '_runInFrame'."""
    self._runInFrame('render', data)

  def _runNamed(self, name: str, kind: type) -> Any:
    """
    Runs 'mode' or 'stage' as the class of a program writes it, and gives
    what it gave once Qt has a name for it.

    Raises
    ------

    ValueError
      The member has no name: Qt would leave the extension out without a
      word, or go on with a place in a list that is not there.
    """
    front = self._frontSide()
    given = getattr(front, name)()
    if isinstance(given, kind) and kind.isNameless(given):
      infoSpec = """'%s' of '%s' gave %s, and Qt has no such member. It gives
      one of these: %s."""
      names = ', '.join(
          "'%s.%s'" % (kind.__name__, one.name) for one in kind)
      info = infoSpec % (name, type(front).__name__, given, names)
      raise ValueError(' '.join(info.split()))
    return given

  def _handMode(self) -> RenderMode:
    """What Qt calls for 'mode'; see '_runNamed'."""
    return self._runNamed('mode', QSSGRenderExtension.RenderMode)

  def _handStage(self) -> RenderStage:
    """What Qt calls for 'stage'; see '_runNamed'."""
    return self._runNamed('stage', QSSGRenderExtension.RenderStage)

  def _giveToScene(self, item: Any) -> int:
    """
    Gives the extension to Qt, which owns it from here on, and has the
    object of the scene hold the Python object until Qt removes the C++ one.
    'updateSpatialNode' of an object of a scene does so with what the
    program gave back. The object itself is held by its parent, where it has
    one by now, as one QML made has.

    Returns
    -------

    int
      The address of the C++ extension.

    Raises
    ------

    ValueError
      Qt was given it before: it has it for another object, or removes it.
    """
    if self.__scene_item__ is not None:
      infoSpec = """'updateSpatialNode' gave Qt a '%s' that Qt was given
      before. Qt has it for another object, or removes it since another took
      its place, and would remove it twice. Give back the one Qt handed over,
      or a new one."""
      info = infoSpec % type(self).__name__
      raise ValueError(' '.join(info.split()))
    ugly = self.uglySide
    address = ugly.getAddress()
    self.__scene_item__ = weakref.ref(item)
    ugly.call('ritual_cute_render_extension_given')
    front = self._frontSide()
    QSSGRenderExtension.__held_by_qt__[address] = front
    vars(item).setdefault('__held_extensions__', dict())[address] = front
    self.__item_watch__ = weakref.finalize(
        item, QSSGRenderExtension._itemGone, address, ugly)
    self.__item_watch__.atexit = False
    ugly.disown()
    if item.uglySide.hasParent():
      item.uglySide._keepWhereHeld()
    return address

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  OPTIONAL METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  REQUIRED METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(QSSGFrameData)
  @AbstractCute
  def prepareData(self, data: QSSGFrameData) -> bool:
    """
    Qt's 'bool QSSGRenderExtension::prepareData(QSSGFrameData &data)', an
    abstract method: a class built on QSSGRenderExtension writes it, and Qt
    calls what it wrote, in every frame, before anything is drawn.
    'super().prepareData(data)' runs Qt's own, which gives False.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgrenderextension.html#prepareData

    Parameters
    ----------

    data : QSSGFrameData
      What the frame is drawn with, good for this call.

    Returns
    -------

    bool
      Whether there is anything to draw in this frame. After False Qt calls
      neither 'prepareRender' nor 'render'.
    """
    #  bool QSSGRenderExtension::prepareData(QSSGFrameData &data)
    return self.uglySide.call(
        'ritual_cute_render_extension_prepare_data', self._valueOf(data))

  @overload(QSSGFrameData)
  @AbstractCute
  def prepareRender(self, data: QSSGFrameData) -> None:
    """
    Qt's 'void QSSGRenderExtension::prepareRender(QSSGFrameData &data)', an
    abstract method: a class built on QSSGRenderExtension writes it, and Qt
    calls what it wrote, after 'prepareData' gave True and before the pass of
    the scene begins: the place to make and fill what 'render' draws with.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgrenderextension.html#prepareRender
    """
    #  void QSSGRenderExtension::prepareRender(QSSGFrameData &data)
    self.uglySide.call(
        'ritual_cute_render_extension_prepare_render', self._valueOf(data))

  @overload(QSSGFrameData)
  @AbstractCute
  def render(self, data: QSSGFrameData) -> None:
    """
    Qt's 'void QSSGRenderExtension::render(QSSGFrameData &data)', an abstract
    method: a class built on QSSGRenderExtension writes it, and Qt calls what
    it wrote, to draw. With the mode 'Main' the pass of the scene has begun
    already; with 'Standalone' the extension begins and ends one of its own.

    Qt's own words: https://doc.qt.io/qt-6/qssgrenderextension.html#render
    """
    #  void QSSGRenderExtension::render(QSSGFrameData &data)
    self.uglySide.call(
        'ritual_cute_render_extension_render', self._valueOf(data))

  @AbstractCute
  def resetForFrame(self) -> None:
    """
    Qt's 'void QSSGRenderExtension::resetForFrame()', an abstract method: a
    class built on QSSGRenderExtension writes it, and Qt calls what it wrote
    as a new frame begins, after one the extension has drawn in.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgrenderextension.html#resetForFrame
    """
    #  void QSSGRenderExtension::resetForFrame()
    self.uglySide.call('ritual_cute_render_extension_reset_for_frame')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  PARENT METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  PUBLIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
