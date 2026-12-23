"""
SceneUgly is the Ugly of an object of the scene graph of Qt Quick: it knows
when Qt has removed that object.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by hand on 2026-12-22, whole, and kept by hand; see
#  bin/dev_tooling/by_hand.txt. No class of Qt.
from __future__ import annotations

import atexit
import ctypes
import threading
import weakref
from typing import TYPE_CHECKING

from . import Rituals, SoughtUgly, Ugly

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, Dict, Optional, Set, Tuple


class SceneUgly(SoughtUgly):
  """
  Stands for one C++ object of the scene graph of Qt Quick: a QSGNode, a
  QSGGeometry, a QSGMaterial or a QSGMaterialShader.

  None of these is a QObject, so Qt watches none. Qt removes a node together
  with its parent, with the item it draws or with the window, a geometry and
  a material together with their node, and a shader with what drew by it.
  What the program holds of one stands for freed memory then. Here is how
  each is known to be gone:

  - One Python makes is of a Cute++ class, whose destructor tells
    '_noteEnd'.
  - A node Qt makes for the program, as 'QQuickWindow.createImageNode' does,
    or 'super().updatePaintNode', is given a child that tells as Qt removes
    it with the node; see 'marked'. No program sees that child.
  - Any other object of Qt is looked for, before each use, from the one the
    program found it by, as the parent of a node, or the geometry of one; see
    'reached' and 'SoughtUgly'.
  - One Qt hands a function of the program that is none of these is known
    for that call alone, and so is a shader of Qt's own that a
    'createShader' of the program gives back; see 'isLoose'.

  The cute object of one that tells of its end is held here from where Qt is
  handed it, in a node or by an item, until it tells: so 'old' of
  'updatePaintNode', 'firstChild()' and 'material()' give the very object the
  program made, with all it holds; see 'disown'. One a node lets go of, by
  'removeChildNode', is the program's to hold again; see 'letGo'.

  A use of an object that is gone raises 'RuntimeError' before anything
  reaches C++. What was read of a geometry, as a vertex or a 'memoryview',
  ends with it; see 'QSGGeometry._endLoan'.

  A cute class says in '__ugly_class__' that its objects are stood for by
  one of these; see 'CuteMixin._createUgly'.

  Written by hand on 2026-12-22 (the ledger's P215).
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  def _startTelling() -> None:
    """Hands C++ the function to tell of the end of an object, once. It is
    taken back as Python ends; see 'endTelling'."""
    if SceneUgly.__end_call__ is not None:
      return
    #  Windows make their nodes on threads of their own.
    with SceneUgly.__telling_lock__:
      if SceneUgly.__end_call__ is not None:
        return
      call = ctypes.CFUNCTYPE(
          ctypes.c_bool, ctypes.c_void_p, ctypes.c_void_p)(
              SceneUgly._noteEnd)
      Rituals.noteFinalizer(SceneUgly._noteEnd)
      Rituals.callFrom(
          'QtQuick', SceneUgly.__tell_ritual__,
          ctypes.cast(call, ctypes.c_void_p).value)
      from ..cute import CuteMixin
      if not CuteMixin.__finish_noted__:
        #  The first QObject has it run by 'Ugly.endTaken' otherwise.
        atexit.register(SceneUgly.endTelling)
      SceneUgly.__end_call__ = call

  @staticmethod
  def endTelling() -> None:
    """Python ends: takes the function to tell back from C++, where it was
    handed one. 'Ugly.endTaken' calls this after 'CuteMixin._finishDeletes',
    which removes windows with their nodes; what Qt removes later ends
    untold."""
    if SceneUgly.__end_call__ is not None:
      Rituals.callFrom('QtQuick', SceneUgly.__tell_ritual__, None)
      SceneUgly.__held_sides__.clear()

  @staticmethod
  def _noteEnd(address: int, geometry: Optional[int]) -> bool:
    """
    Ends the use of the object at an address as Qt removes it: called by its
    C++ destructor, or by that of the child it was given, on the thread that
    runs it.

    Parameters
    ----------

    address : int
      The address of the object.

    geometry : Optional[int]
      The address of the geometry a node is about to remove with itself, or
      None. It is there until this returns.

    Returns
    -------

    bool
      Whether that geometry goes on, as something the program made of a
      'memoryview' of it reads its memory: Python removes it then, as the
      last of that goes. See 'QSGGeometry._cuteTakeBack'.
    """
    kept, uglies = False, []
    #  Let go of at the end, once its use has ended.
    held = SceneUgly.__held_sides__.pop(address, None)
    SceneUgly.__owned_by__.pop(address, None)
    try:
      if geometry is not None:
        side = Ugly.sideAt(geometry)
        kept = False if side is None else side._cuteTakeBack()
      texture = SceneUgly.__told_of__.pop(address, None)
      SceneUgly.__textures_had__.discard(id(texture))
      uglies.extend(SceneUgly.__several_at__.pop(address, ()))
      uglies.append(Ugly.__by_address__.get(address, None))
    except BaseException as exception:
      Rituals.keepException(exception)
    for ugly in uglies:
      try:
        if isinstance(ugly, SceneUgly) and not ugly.isEmptied():
          ugly._endSide('Qt has removed it, as it does with what it is in, '
                        'or belongs to')
      except BaseException as exception:
        #  The others end all the same, and Qt is told what Python has.
        Rituals.keepException(exception)
    del held
    return kept

  @staticmethod
  def letGo(address: Optional[int]) -> None:
    """Holds the cute object of a node at an address no more, as no other
    node has it now: the program alone does, where it names it."""
    SceneUgly.__held_sides__.pop(address, None)

  @staticmethod
  def noteOwner(node: Any, part: Optional[int], role: str) -> None:
    """
    Notes that Qt removes the geometry or the material at an address together
    with a node, as 'OwnsGeometry' says.

    Parameters
    ----------

    node : Any
      The cute node.

    part : Optional[int]
      The address of the geometry or the material, or None for none. The
      address 1 is none as well; see 'reached'.

    role : str
      What it is of the node, as 'geometry', for the words of the error.

    Raises
    ------

    ValueError
      Qt would remove twice what is there once: a part of a node of Qt, as
      the geometry of a QSGSimpleRectNode, which is no object of its own; or
      one that goes with another node already, or with this one as something
      else.
    """
    if part is None or part == 1:
      return
    if part not in SceneUgly.__told_of__:
      infoSpec = """The %s of this %s is a part of the node, which Qt made
      and removes with it: only one the program made can be owned."""
      info = infoSpec % (role, type(node).__name__)
      raise ValueError(' '.join(info.split()))
    owner = node.uglySide.getAddress(), role
    before = SceneUgly.__owned_by__.setdefault(part, owner)
    if before != owner:
      infoSpec = """This %s is owned as the %s of a node already, which
      removes it as it goes, and would be removed a second time."""
      raise ValueError(' '.join((infoSpec % (role, before[1])).split()))

  @staticmethod
  def noteFreed(node: Any, part: Optional[int], role: str) -> None:
    """Notes that a node does not own a geometry or a material any more; see
    'noteOwner'."""
    owner = node.uglySide.getAddress(), role
    if SceneUgly.__owned_by__.get(part, None) == owner:
      del SceneUgly.__owned_by__[part]

  @staticmethod
  def marked(cuteClass: Any, address: Optional[int]) -> Optional[Any]:
    """
    Gives the cute object standing for a node Qt has made for the program,
    and has the node tell of its end from here on. For a node whose children
    are the program's alone: Qt moves those of its own items about.

    Parameters
    ----------

    cuteClass : Any
      The cute class of the node.

    address : Optional[int]
      What the ritual gave back: its address, or None for no node.
    """
    if address is not None and address not in SceneUgly.__told_of__:
      SceneUgly._startTelling()
      Rituals.callFrom('QtQuick', SceneUgly.__mark_ritual__, address)
      SceneUgly.__told_of__[address] = None
    return SceneUgly._sideOf(cuteClass, address)

  @staticmethod
  def reached(
      cuteClass: Any,
      address: Optional[int],
      through: Any,
      way: str,
  ) -> Optional[Any]:
    """
    Gives the cute object standing for an object of the scene graph that a
    function of another one gave. Where nothing tells of its end it is looked
    for from that one before each use from here on.

    Parameters
    ----------

    cuteClass : Any
      The cute class of what was given.

    address : Optional[int]
      What the ritual gave back: its address, or None for no object. Qt's
      renderer in software has the address 1 stand for a geometry or a
      material a node has none of, and that is None as well.

    through : Any
      The cute object it was found by, which it holds.

    way : str
      Where it is from there: 'above', as the parent, or the parent of that;
      'child', 'geometry', 'material', or 'vertex', inside a geometry.
    """
    if address is None or address == 1:
      return None
    found = SceneUgly._sideOf(cuteClass, address)
    found.uglySide.reachThrough(through, way)
    return found

  @staticmethod
  def lent(cuteClass: Any, address: int) -> Any:
    """Gives the cute object standing for an object at an address that Qt
    lends for the call it is in, as the 'transformNode' of the data of
    'updatePaintNode'. Who gives it ends its use after the call, where it is
    known by nothing else then; see 'isLoose'."""
    return SceneUgly._sideOf(cuteClass, address)

  @staticmethod
  def reachedAbove(cuteClass: Any, address: Optional[int], node: Any) -> Any:
    """
    As 'reached', for a node Qt noted in another one as it last drew that,
    and which is above it, as the QSGClipNode of 'clipList'.

    Raises
    ------

    RuntimeError
      The one noted is no more above the node, and may be gone.
    """
    if address is None:
      return None
    if address not in SceneUgly.__told_of__ and not SoughtUgly.isThere(
        node.uglySide.getAddress(), address, 'above'):
      infoSpec = """The %s Qt noted in this %s as it last drew it is no more
      above it, and Qt does not tell whether it is still there."""
      info = infoSpec % (cuteClass.__name__, type(node).__name__)
      raise RuntimeError(' '.join(info.split()))
    return SceneUgly.reached(cuteClass, address, node, 'above')

  @staticmethod
  def isTextureHad(texture: Optional[Any]) -> bool:
    """Says whether a node of Qt that is there has a texture already, by
    'noteTexture', and so removes it as it goes."""
    return texture is not None and id(texture) in SceneUgly.__textures_had__

  @staticmethod
  def _sideOf(cuteClass: Any, address: Optional[int]) -> Optional[Any]:
    """Gives the cute object standing for an object at an address: one of
    the class asked for, where the one there is of a class it is built on, as
    a QSGNode that 'parent' gave for a QSGTransformNode."""
    found = cuteClass._cuteAt(address)
    if found is None or isinstance(found, cuteClass):
      return found
    return cuteClass._cuteAnew(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  Two rituals written by hand: the one taking the function to tell, and
  #  the one giving a node the child that tells of its end.
  __tell_ritual__ = 'ritual_cute_scene_tell'
  __mark_ritual__ = 'ritual_cute_scene_mark'
  #  The function of C that C++ tells; see '_startTelling'.
  __end_call__ = None  # type: Optional[Any]
  #  Each object there now that tells of its end, by its address, also where
  #  no cute object stands for it. For a QSGNinePatchNode of Qt with the
  #  texture the program gave it, else with None; see 'noteTexture'.
  __told_of__ = dict()  # type: Dict[int, Optional[Any]]
  #  The 'id' of each texture noted there, which Qt removes with its node.
  __textures_had__ = set()  # type: Set[int]
  #  The SceneUglies of an address where there is more than one, weakly, as
  #  the last alone is found by it; see '_sideOf'.
  __several_at__ = dict()  # type: Dict[int, Any]
  #  The cute object of each that Qt was handed and that tells of its end, by
  #  its address; see 'disown'.
  __held_sides__ = dict()  # type: Dict[int, Any]
  #  For each geometry and material a node owns, by its address: the address
  #  of that node, and what it is of it; see 'noteOwner'.
  __owned_by__ = dict()  # type: Dict[int, Tuple[int, str]]
  #  Held as '_startTelling' hands C++ the function.
  __telling_lock__ = threading.Lock()

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def isTold(self) -> bool:
    """Says whether C++ tells of the end of the C++ object."""
    return self.__cpp_address__ in SceneUgly.__told_of__

  def isLoose(self) -> bool:
    """Says whether nothing tells of the end of the C++ object, nor where to
    look for it, so that it is known for the length of a call alone."""
    return not self.isSought() and not self.isTold()

  def isSettled(self) -> bool:
    """Says whether the C++ geometry gets other memory only where Python is
    told: one Python made, and that of a node Qt made for the program. Qt
    gives that of a node of its own items other memory as it draws them."""
    through = self.__reached_through__
    if through is None or self.__reached_way__ != 'geometry':
      return self.isTold()
    return through.uglySide.isTold()

  def getTexture(self) -> Optional[Any]:
    """Gives the texture 'noteTexture' noted, or None for none."""
    return SceneUgly.__told_of__.get(self.__cpp_address__, None)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def setAddress(self, address: int) -> None:
    """Tells where the C++ object is, as 'Ugly.setAddress' does. Another
    SceneUgly standing for the same object is noted beside this one, so that
    both are told of its end."""
    before = Ugly.__by_address__.get(address, None)
    Ugly.setAddress(self, address)
    if isinstance(before, SceneUgly) and not before.isEmptied():
      several = SceneUgly.__several_at__.setdefault(
          address, weakref.WeakSet())
      several.add(before)
      several.add(self)

  def setOurs(self) -> None:
    """Tells that the C++ object is of a Cute++ class, as 'Ugly.setOurs'
    does, and so tells of its end."""
    Ugly.setOurs(self)
    self.noteTold()

  def disown(self) -> None:
    """
    Tells that Python does not own the C++ object, as 'Ugly.disown' does: Qt
    was handed it, by a function that keeps its address or as what a function
    of the program gave. Where it tells of its end, its cute object is held
    until then. Qt hands it back later, and calls what a class of the program
    wrote on it: both reach the object the program made, also where that
    names it no more.
    """
    SoughtUgly.disown(self)
    side = self._liveSide()
    if side is not None and self.isTold():
      SceneUgly.__held_sides__[self.__cpp_address__] = side

  def takeBack(self, ritualName: str) -> None:
    """Tells that Python owns the C++ object again, as 'Ugly.takeBack' does:
    whoever names the cute object holds it from here on."""
    SoughtUgly.takeBack(self, ritualName)
    SceneUgly.letGo(self.__cpp_address__)

  def noteTold(self) -> None:
    """Notes that the C++ object, which Python made of a Cute++ class, tells
    of its end by its destructor."""
    SceneUgly._startTelling()
    SceneUgly.__told_of__.setdefault(self.getAddress(), None)

  def noteTexture(self, texture: Optional[Any]) -> None:
    """Notes the texture the program gave a node of Qt, which reads it
    without a look, and removes it; see 'QSGNinePatchNode.setTexture'."""
    address = self.getAddress()
    if address in SceneUgly.__told_of__:
      before = SceneUgly.__told_of__[address]
      SceneUgly.__textures_had__.discard(id(before))
      SceneUgly.__told_of__[address] = texture
      if texture is not None:
        SceneUgly.__textures_had__.add(id(texture))

  def reachThrough(self, through: Any, way: str) -> None:
    """Notes the cute object this one was found by, as
    'SoughtUgly.reachThrough' does, where nothing tells of the end of the
    C++ object; see 'reached'."""
    if not self.isTold():
      SoughtUgly.reachThrough(self, through, way)
