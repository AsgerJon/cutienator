"""
QRhiResource binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by hand on 2026-12-14, whole, and kept by hand; see
#  bin/dev_tooling/by_hand.txt. Qt declares QRhiResource in 'rhi/qrhi.h',
#  a folder of headers ClassGenerator writes no class file for.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.keenum import Kee

from ..cute import CuteMixin, CuteNum, MetaCute
from ..occult import Rituals, Ugly
from ..QtCore import QByteArray

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, Dict, Optional, Set, Tuple

  from . import QRhi


class QRhiResource(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QRhiResource: what every resource of Qt's
  rendering layer is built on, as a texture, 'QRhiTexture'.

  An eldritch class: a program cannot make one. Qt makes them, as
  'QRhi.newTexture(...)', and hands them out, as 'QSGTexture.rhiTexture()'.
  Python never removes the C++ object by itself: as in C++, the program
  says when a resource it had made goes, with 'deleteLater()', and before
  its QRhi goes. One that belongs to what gave it, as the command buffer of
  a scene or a texture of a QSSGRhiContext, is refused there. A resource ends
  with its QRhi: every use of it raises 'RuntimeError' once Qt has removed
  that, but for 'deleteLater()' of one the program had made, which lets go of
  what is left of it, as in C++.

  What exists
  -----------

  Every function of Qt's QRhiResource: 'resourceType', 'destroy',
  'deleteLater', 'name', 'setName', 'globalResourceId', 'rhi'.
  """

  class Type(CuteNum):
    """
    The enum 'QRhiResource::Type' of Qt, with the 13 names Qt gives in it.
    """

    Buffer = Kee[int](0)
    Texture = Kee[int](1)
    Sampler = Kee[int](2)
    RenderBuffer = Kee[int](3)
    RenderPassDescriptor = Kee[int](4)
    SwapChainRenderTarget = Kee[int](5)
    TextureRenderTarget = Kee[int](6)
    ShaderResourceBindings = Kee[int](7)
    GraphicsPipeline = Kee[int](8)
    SwapChain = Kee[int](9)
    ComputePipeline = Kee[int](10)
    CommandBuffer = Kee[int](11)
    ShadingRateMap = Kee[int](12)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QRhiResource'

  #  A program may use a QRhiResource and may not make one: Qt's QRhi
  #  alone makes them. So calling the class raises 'EldritchError'; see
  #  'MetaCute.isEldritch'.
  __eldritch_class__ = True

  #  Fallback Variables

  #  Private Variables
  #  What is called before a resource is removed or emptied, by its address:
  #  for one Qt was told to go on reading, as the texture an extension of Qt
  #  Quick 3D registers; see 'QSSGRenderExtensionHelpers'.
  __removal_calls__: Dict[int, Any] = dict()

  #  The cute QRhi of the resource, held for as long as this one lives.
  __kept_rhi__: Optional[Any] = None
  #  Whether the program had it made and says when it goes.
  __of_program__: bool = False
  #  What it was made by, once it has something on the graphics card, as
  #  after 'create()', and None before; see '_getMeasures'.
  __made_by__: Optional[Tuple[Any, ...]] = None
  #  The addresses of what Qt removes together with a QObject, by the
  #  address of that; see '_handOver'.
  __given_away__: Dict[int, Set[int]] = dict()
  #  Where the C++ object of one of the program is that its QRhi went before.
  __left_over__: Optional[int] = None

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def resourceType(self) -> Type:
    """Calls Qt's 'Type QRhiResource::resourceType() const'."""
    #  Type QRhiResource::resourceType() const
    return QRhiResource.Type(self.uglySide.call(
        'ritual_cute_rhi_resource_resource_type',
    ))

  def name(self) -> QByteArray:
    """
    Calls Qt's 'QByteArray QRhiResource::name() const'.

    Returns
    -------

    QByteArray
      A new cute QByteArray around the copy Qt gave back. Python owns it.
    """
    #  QByteArray QRhiResource::name() const
    address = self.uglySide.call('ritual_cute_rhi_resource_name')
    return QByteArray._cuteOwning(address)

  def globalResourceId(self) -> int:
    """Calls Qt's 'quint64 QRhiResource::globalResourceId() const'."""
    #  quint64 QRhiResource::globalResourceId() const
    return self.uglySide.call(
        'ritual_cute_rhi_resource_global_resource_id')

  def rhi(self) -> Optional[QRhi]:
    """
    Calls Qt's 'QRhi *QRhiResource::rhi() const'.

    Returns
    -------

    Optional[QRhi]
      The cute QRhi standing for the one the resource belongs to, or
      None.
    """
    #  QRhi *QRhiResource::rhi() const
    address = self.uglySide.call('ritual_cute_rhi_resource_rhi')
    from . import QRhi
    return QRhi._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def _startStanding(self) -> None:
    """
    Has this resource end with its QRhi, and what it gives, as the command
    buffer of a swap chain, end with it. Qt tells of the end of a QRhi, and
    of that of no resource. Written by hand on 2026-12-22 (the ledger's
    P214).
    """
    self.__members_read__ = []
    rhi = self.rhi()
    if rhi is not None:
      rhi._watch()
      rhi._noteMember(self)
      self.__kept_rhi__ = rhi

  def _endLoan(self, reason: str) -> None:
    """As in every cute object. The C++ object of a resource the program had
    made is still there where its QRhi has gone, for 'deleteLater()' to
    remove: Qt lets go of the QRhi in one that has something on the graphics
    card, and in no other."""
    if self.__of_program__ and self.__made_by__ is not None:
      if not self.uglySide.isEmptied():
        self.__left_over__ = self.uglySide.getAddress()
    super()._endLoan(reason)

  def _handOver(self, owner: Any) -> None:
    """
    Notes that Qt removes the C++ object, and not the program, together with
    that of a QObject: a texture given to a QSGTexture by
    'QQuickWindow.createTextureFromRhiTexture', or one a QSGTexture gives. It
    ends with that one, which Qt is asked to tell of once.
    """
    self.__of_program__ = False
    self.__held_inside__ = owner
    place, given = owner.uglySide.getAddress(), QRhiResource.__given_away__
    if place not in given:
      given[place] = set()
      owner._tellEnd(QRhiResource._endGiven, place)
    given[place].add(self.uglySide.getAddress())

  @staticmethod
  def _endGiven(place: int) -> None:
    """Ends the use of each cute resource that was noted for the QObject at
    an address, as Qt removes that and them. One that stands at such an
    address for something else since is left alone."""
    for address in QRhiResource.__given_away__.pop(place, ()):
      side = Ugly.sideAt(address)
      owner = None if side is None else side.__held_inside__
      if owner is not None and owner.uglySide.__cpp_address__ == place:
        side._endLoan('Qt removed it with the object it was given to')

  def _noteMade(self, made: bool) -> bool:
    """Notes what a 'create()' of Qt answered, and gives it."""
    self.__made_by__ = self._getMeasures() if made else None
    return made

  def _getMeasures(self) -> Tuple[Any, ...]:
    """Gives what the size of this resource on the graphics card follows
    from, as a texture and a buffer write it anew: nothing here."""
    return ()

  def _checkMade(self) -> None:
    """
    Looks whether a resource the program had made has something on the
    graphics card, of the size it says, before Qt writes or reads there: a
    setter counts from the next 'create()' on, and Qt, which does not look,
    goes by what was set.

    Raises
    ------

    ValueError
      Its 'create()' was not called, or did not answer True, or a setter was
      called since.
    """
    if self.__made_by__ is None:
      if not self.__of_program__:
        return
      infoSpec = """This %s has nothing on the graphics card: its 'create()'
      has to answer True before anything is written there or read."""
    elif self.__made_by__ != self._getMeasures():
      infoSpec = """This %s was changed since its 'create()': what a setter
      takes counts from the next 'create()' on, and nothing is written there
      or read before that."""
    else:
      return
    raise ValueError(' '.join((infoSpec % type(self).__name__).split()))

  @staticmethod
  def _endReading(address: int) -> None:
    """
    Has whoever was told to read the resource at an address let go of it,
    before it is removed or emptied; see '__removal_calls__'. Written by hand
    on 2026-12-22.
    """
    calls = QRhiResource.__removal_calls__
    if calls:
      call = calls.pop(address, None)
      if call is not None:
        call()

  def _refuseLent(self, name: str) -> None:
    """
    Raises for a resource the program did not have made, or has given away,
    as the sampler 'QSSGRhiContext.sampler' gives, or the texture of a
    QSGTexture: Qt goes on using it, and removes it itself. Written by hand
    on 2026-12-22.

    Raises
    ------

    RuntimeError
      It is such a one, or its use has ended.
    """
    self.uglySide.getAddress()
    if not self.__of_program__:
      infoSpec = """'%s' was called for a %s that is not of the program: what
      gave it, or was given it, goes on using it and removes it itself, and
      the program never removes it."""
      info = infoSpec % (name, type(self).__name__)
      raise RuntimeError(' '.join(info.split()))

  @overload(QByteArray)
  def setName(self, name: QByteArray) -> None:
    """
    Calls Qt's 'void QRhiResource::setName(const QByteArray &name)'.

    Parameters
    ----------

    name : QByteArray
      Passed on as a value: Qt reads the C++ QByteArray, which stays
      Python's own.
    """
    #  void QRhiResource::setName(const QByteArray &name)
    self.uglySide.call(
        'ritual_cute_rhi_resource_set_name', self._valueOf(name))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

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

  def destroy(self) -> None:
    """
    Calls Qt's 'void QRhiResource::destroy()': what the resource has on
    the graphics card goes, and the C++ object stays and can be made
    anew, as by 'QRhiTexture.create()'. Refused with 'RuntimeError' for one
    that is not of the program, as by 'deleteLater'. Nothing is left to do
    for one whose QRhi has gone, and with it what it had there.
    """
    if self.__left_over__ is not None:
      return
    self._refuseLent('destroy')
    self._endReading(self.uglySide.getAddress())
    #  void QRhiResource::destroy()
    self.uglySide.call('ritual_cute_rhi_resource_destroy')
    self.__made_by__ = None

  def deleteLater(self) -> None:
    """
    Calls Qt's 'void QRhiResource::deleteLater()': Qt removes the C++
    object, at once or when the frame being recorded is done. The cute
    object holds nothing from then on, and refuses every call, and so does
    what it gave. One that is not of the program is refused with
    'RuntimeError', as the texture 'QSSGRhiContext.dummyTexture' gives: what
    gave it would give it again, and remove it once more. One of the program
    whose QRhi has gone before it is removed at once, as in C++.
    """
    left, self.__left_over__ = self.__left_over__, None
    if left is not None:
      self._endReading(left)
      Rituals.callFrom(
          'QtGui', 'ritual_cute_rhi_resource_delete_later', left)
      return
    self._refuseLent('deleteLater')
    self._endReading(self.uglySide.getAddress())
    #  void QRhiResource::deleteLater()
    self.uglySide.call('ritual_cute_rhi_resource_delete_later')
    self.__of_program__ = False
    self._endLoan("Qt removes it: 'deleteLater()' was called")
