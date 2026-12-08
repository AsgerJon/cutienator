"""
QRhiBuffer binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtGui/6.12.0/QtGui/rhi/qrhi.h, Qt 6.12.0. Changes made here are lost.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import abstract, overload
from worktoy.desc import Field
from worktoy.keenum import Kee
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, CuteFlags, CuteNum, MetaCute, WAIT
from ..occult import Rituals
from . import QRhiResource

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from . import QRhiImplementation
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QRhiImplementation = WAIT['QRhiImplementation']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QRhiBuffer(QRhiResource):
  """
  The cute side of Qt's QRhiBuffer: a plain Python object standing in front
  of one C++ QRhiBuffer.

  It is built on the cute 'QRhiResource', as Qt's QRhiBuffer is built on Qt's
  QRhiResource, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QRhiBuffer that has a ritual and that Python can
  call so far, 12 names in all: 'resourceType', 'type', 'setType', 'usage',
  'setUsage', 'size', 'setSize', 'create', 'nativeBuffer',
  'beginFullDynamicBufferUpdateForCurrentFrame',
  'endFullDynamicBufferUpdateForCurrentFrame',
  'fullDynamicBufferUpdateForCurrentFrame'. It can be made from Python, in 1
  way; see '__init__'. The data members of Qt's QRhiBuffer that Python can
  read are attributes, 3 in all: 'm_type', 'm_usage', 'm_size'; see the
  section 'NAMESPACE'.

  What to expect
  --------------

  - The C++ QRhiBuffer is created at the first use, not by 'QRhiBuffer(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QRhiBuffer.
  - A class of a program built on QRhiBuffer writes a function of
    '__virtual_functions__' in the shape of the cute function of its name.
    Where Qt hands text as C has it, it is handed a 'str'; where Qt hands
    memory, an address as a whole number, bytes as 'bytes', or memory to fill
    as a memoryview for the call alone; a number Qt takes back through its
    address it gives back after its result. See 'CuteMixin._turnHanded'.
  """

  #  The enums Qt writes inside QRhiBuffer, each a class in here as in C++,
  #  and the names Qt has for the combinations of its flags enums.

  class Type(CuteNum):
    """The enum 'QRhiBuffer::Type' of Qt, with the 3 names Qt gives in it."""

    Immutable = Kee[int](0)
    Static = Kee[int](1)
    Dynamic = Kee[int](2)

  class UsageFlag(CuteFlags):
    """
    The flags enum 'QRhiBuffer::UsageFlag' of Qt, with the 5 names Qt gives
    in it. Qt names the type of its combinations 'QRhiBuffer::UsageFlags'.
    """

    VertexBuffer = 0x1
    IndexBuffer = 0x2
    UniformBuffer = 0x4
    StorageBuffer = 0x8
    IndirectBuffer = 0x10

  UsageFlags = UsageFlag

  #  The classes Qt writes inside QRhiBuffer, each a class in here as in C++.

  class NativeBuffer(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QRhiBuffer::NativeBuffer: a plain Python object
    standing in front of one C++ QRhiBuffer::NativeBuffer.

    C++ hands a QRhiBuffer::NativeBuffer around as a copy, so every C++
    QRhiBuffer::NativeBuffer behind a cute one is Python's own: it is
    removed, by the ritual named in '__delete_ritual__', when the cute object
    goes.

    What exists
    -----------

    No function of Qt's QRhiBuffer::NativeBuffer yet. It can be made from
    Python, in 2 ways; see '__init__'. The data members of Qt's
    QRhiBuffer::NativeBuffer that Python can read are attributes, 1 in all:
    'slotCount'; see the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QRhiBuffer::NativeBuffer::~NativeBuffer()': the destructor:
      Python removes its C++ QRhiBuffer::NativeBuffer by it, and has no other
      use for it.

    What to expect
    --------------

    - The C++ QRhiBuffer::NativeBuffer is created at the first use, not by
      'QRhiBuffer::NativeBuffer(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QRhiBuffer::NativeBuffer back gives a copy the
      ritual made for Python, in a new cute QRhiBuffer::NativeBuffer.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QRhiBuffer::NativeBuffer'

    #  Qt's '~QRhiBuffer::NativeBuffer()'. Naming it makes this a value
    #  class: Python owns every C++ QRhiBuffer::NativeBuffer behind a cute
    #  one, and removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN10QRhiBuffer12NativeBufferD1Ev'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QRhiBuffer::NativeBuffer, each read and
    #  written by rituals of its own. A member that is a value of a class is
    #  read in place: what reading it gives stands for the member itself, so
    #  a change made through it changes this object, as in C++. One that
    #  cannot be changed has no function writing it, and writing it is
    #  refused.
    slotCount = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @slotCount.GET
    def _getSlotCount(self) -> int:
      """
      Reads Qt's data member 'int QRhiBuffer::NativeBuffer::slotCount'.
      """
      #  reads the data member int QRhiBuffer::NativeBuffer::slotCount
      return self.uglySide.call(
          'ritual_get_10QRhiBuffer12NativeBuffer9slotCount',
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @slotCount.SET
    def _setSlotCount(self, value: int) -> None:
      """
      Writes Qt's data member 'int QRhiBuffer::NativeBuffer::slotCount'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('slotCount', value, int)
      #  writes the data member int QRhiBuffer::NativeBuffer::slotCount
      self.uglySide.call(
          'ritual_set_10QRhiBuffer12NativeBuffer9slotCount', value,
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> NativeBuffer:
      """
      Gives a new QRhiBuffer::NativeBuffer made by Qt's copy constructor: a
      C++ QRhiBuffer::NativeBuffer of its own, which Python owns, holding
      what this one holds.
      """
      return QRhiBuffer.NativeBuffer(self)

    def __deepcopy__(self, memo: dict) -> NativeBuffer:
      """As '__copy__': C++ copies a QRhiBuffer::NativeBuffer whole."""
      return QRhiBuffer.NativeBuffer(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QRhiBuffer::NativeBuffer::NativeBuffer()', which is called at the
      first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qrhibuffer-nativebuffer.html#NativeBuffer
      """
      #  QRhiBuffer::NativeBuffer::NativeBuffer()
      self._noteCreation(QRhiBuffer.NativeBuffer, lambda: Rituals.callFrom(
          'QtGui', 'ritual_ZN10QRhiBuffer12NativeBufferC1Ev',
      ))

    @overload(THIS)
    def __init__(self, other: QRhiBuffer.NativeBuffer) -> None:
      """
      Notes what was given, for Qt's
      'QRhiBuffer::NativeBuffer::NativeBuffer(const QRhiBuffer::NativeBuffer
      &other)', which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qrhibuffer-nativebuffer.html#NativeBuffer

      Parameters
      ----------

      other : QRhiBuffer.NativeBuffer
        Passed on as a value: Qt reads the C++ QRhiBuffer::NativeBuffer,
        which stays Python's own.
      """
      #  QRhiBuffer::NativeBuffer::NativeBuffer(const
      #      QRhiBuffer::NativeBuffer &other)
      self._noteCreation(QRhiBuffer.NativeBuffer, lambda: Rituals.callFrom(
          'QtGui', 'ritual_ZN10QRhiBuffer12NativeBufferC1ERKS0_',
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
  __qt_class__ = 'QRhiBuffer'

  #  A C++ QRhiBuffer Python makes is of a Cute++ class, in which Python can
  #  take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QRhiBuffer'

  #  The functions Qt calls itself that QRhiBuffer is the first to declare. A
  #  class of a program built on it can write one anew, and Qt then calls
  #  that. For each name: the key C++ knows the function by, what it gives,
  #  and what it takes.
  __virtual_functions__ = {
      'create': (
          ('_ZN10QRhiBuffer6createEv',
           ('bool', 'number', ''),
           ()),
      ),
      'nativeBuffer': (
          ('_ZN10QRhiBuffer12nativeBufferEv',
           ('address', 'value', 'QtGui:QRhiBuffer.NativeBuffer'),
           ()),
      ),
      'beginFullDynamicBufferUpdateForCurrentFrame': (
          ('_ZN10QRhiBuffer43beginFullDynamicBufferUpdateForCurrentFrameEv',
           ('address', 'memory', ''),
           ()),
      ),
      'endFullDynamicBufferUpdateForCurrentFrame': (
          ('_ZN10QRhiBuffer41endFullDynamicBufferUpdateForCurrentFrameEv',
           ('nothing', 'nothing', ''),
           ()),
      ),
      'fullDynamicBufferUpdateForCurrentFrame': (
          ('_ZN10QRhiBuffer38fullDynamicBufferUpdateForCurrentFrameEPKvj',
           ('nothing', 'nothing', ''),
           (
               ('address', 'bytes', '1'),
               ('unsigned int', 'number', ''),
           )),
      ),
  }

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QRhiBuffer, each read and written by rituals of
  #  its own. A member that is a value of a class is read in place: what
  #  reading it gives stands for the member itself, so a change made through
  #  it changes this object, as in C++. One that cannot be changed has no
  #  function writing it, and writing it is refused.
  m_type = Field()
  m_usage = Field()
  m_size = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_type.GET
  def _getM_type(self) -> Type:
    """
    Reads Qt's data member 'QRhiBuffer::Type QRhiBuffer::m_type'.
    """
    #  reads the data member Type QRhiBuffer::m_type
    return QRhiBuffer.Type(self.uglySide.call(
        'ritual_get_10QRhiBuffer6m_type',
    ))

  @m_usage.GET
  def _getM_usage(self) -> UsageFlags:
    """
    Reads Qt's data member 'QRhiBuffer::UsageFlags QRhiBuffer::m_usage'.
    """
    #  reads the data member UsageFlags QRhiBuffer::m_usage
    return QRhiBuffer.UsageFlags(self.uglySide.call(
        'ritual_get_10QRhiBuffer7m_usage',
    ))

  @m_size.GET
  def _getM_size(self) -> int:
    """
    Reads Qt's data member 'quint32 QRhiBuffer::m_size'.
    """
    #  reads the data member quint32 QRhiBuffer::m_size
    return self.uglySide.call('ritual_get_10QRhiBuffer6m_size')

  def resourceType(self) -> QRhiResource.Type:
    """
    Calls Qt's 'QRhiResource::Type QRhiBuffer::resourceType() const'.

    Qt's own words: https://doc.qt.io/qt-6/qrhibuffer.html#resourceType

    Returns
    -------

    QRhiResource.Type
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that
      'QRhiResource.Type(number)' gives.
    """
    #  QRhiResource::Type QRhiBuffer::resourceType() const
    ritual = 'ritual_ZNK10QRhiBuffer12resourceTypeEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK10QRhiBuffer12resourceTypeEv'
    return QRhiResource.Type(self.uglySide.call(ritual))

  def type(self) -> Type:
    """
    Calls Qt's 'Type QRhiBuffer::type() const'.

    Qt's own words: https://doc.qt.io/qt-6/qrhibuffer.html#type

    Returns
    -------

    Type
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that 'Type(number)' gives.
    """
    #  Type QRhiBuffer::type() const
    return QRhiBuffer.Type(self.uglySide.call(
        'ritual_ZNK10QRhiBuffer4typeEv',
    ))

  def usage(self) -> UsageFlags:
    """
    Calls Qt's 'UsageFlags QRhiBuffer::usage() const'.

    Qt's own words: https://doc.qt.io/qt-6/qrhibuffer.html#usage

    Returns
    -------

    UsageFlags
      The value standing for the combination Qt gave back.
    """
    #  UsageFlags QRhiBuffer::usage() const
    return QRhiBuffer.UsageFlags(self.uglySide.call(
        'ritual_ZNK10QRhiBuffer5usageEv',
    ))

  def size(self) -> int:
    """
    Calls Qt's 'quint32 QRhiBuffer::size() const'.

    Qt's own words: https://doc.qt.io/qt-6/qrhibuffer.html#size
    """
    #  quint32 QRhiBuffer::size() const
    return self.uglySide.call('ritual_ZNK10QRhiBuffer4sizeEv')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_type.SET
  def _setM_type(self, value: Type) -> None:
    """
    Writes Qt's data member 'QRhiBuffer::Type QRhiBuffer::m_type'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, QRhiBuffer.Type):
      raise TypeException('m_type', value, QRhiBuffer.Type)
    #  writes the data member Type QRhiBuffer::m_type
    self.uglySide.call('ritual_set_10QRhiBuffer6m_type', value.value)

  @m_usage.SET
  def _setM_usage(self, value: UsageFlags) -> None:
    """
    Writes Qt's data member 'QRhiBuffer::UsageFlags QRhiBuffer::m_usage'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, QRhiBuffer.UsageFlags):
      raise TypeException('m_usage', value, QRhiBuffer.UsageFlags)
    #  writes the data member UsageFlags QRhiBuffer::m_usage
    self.uglySide.call('ritual_set_10QRhiBuffer7m_usage', value.value)

  @m_size.SET
  def _setM_size(self, value: int) -> None:
    """
    Writes Qt's data member 'quint32 QRhiBuffer::m_size'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_size', value, int)
    #  writes the data member quint32 QRhiBuffer::m_size
    self.uglySide.call('ritual_set_10QRhiBuffer6m_size', value)

  @overload(Type)
  def setType(self, t: Type) -> None:
    """
    Calls Qt's 'void QRhiBuffer::setType(Type t)'.

    Qt's own words: https://doc.qt.io/qt-6/qrhibuffer.html#setType

    Parameters
    ----------

    t : Type
      Passed on as its number.
    """
    #  void QRhiBuffer::setType(Type t)
    self.uglySide.call('ritual_ZN10QRhiBuffer7setTypeENS_4TypeE', t.value)

  @overload(UsageFlags)
  def setUsage(self, u: UsageFlags) -> None:
    """
    Calls Qt's 'void QRhiBuffer::setUsage(UsageFlags u)'.

    Qt's own words: https://doc.qt.io/qt-6/qrhibuffer.html#setUsage

    Parameters
    ----------

    u : UsageFlags
      Passed on as its number.
    """
    #  void QRhiBuffer::setUsage(UsageFlags u)
    self.uglySide.call(
        'ritual_ZN10QRhiBuffer8setUsageE6QFlagsINS_9UsageFlagEE', u.value,
    )

  @overload(int)
  def setSize(self, sz: int) -> None:
    """
    Calls Qt's 'void QRhiBuffer::setSize(quint32 sz)'.

    Qt's own words: https://doc.qt.io/qt-6/qrhibuffer.html#setSize

    Parameters
    ----------

    sz : int
      Passed on as it is.
    """
    #  void QRhiBuffer::setSize(quint32 sz)
    self.uglySide.call('ritual_ZN10QRhiBuffer7setSizeEj', sz)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(QRhiImplementation, Type, UsageFlags, int)
  @overload(NoneType, Type, UsageFlags, int)
  def __init__(
      self,
      rhi: Optional[QRhiImplementation],
      type_: Type,
      usage_: UsageFlags,
      size_: int,
  ) -> None:
    """
    Notes what was given, for Qt's 'QRhiBuffer::QRhiBuffer(QRhiImplementation
    *rhi, Type type_, UsageFlags usage_, quint32 size_)', which is called at
    the first use.

    Qt's own words: https://doc.qt.io/qt-6/qrhibuffer.html#QRhiBuffer

    Parameters
    ----------

    rhi : Optional[QRhiImplementation]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    type_ : Type
      Passed on as its number.

    usage_ : UsageFlags
      Passed on as its number.

    size_ : int
      Passed on as it is.
    """
    #  QRhiBuffer::QRhiBuffer(QRhiImplementation *rhi, Type type_, UsageFlags
    #      usage_, quint32 size_)
    self._noteCreation(QRhiBuffer, lambda: Rituals.callFrom(
        'QtGui',
        'ritual_ZN10QRhiBufferC1EP18QRhiImplementationNS_4TypeE6QFlagsINS_9'
        'UsageFlagEEj',
        self._addressOf(rhi), type_.value, usage_.value, size_,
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

  @abstract
  def create(self) -> bool:
    """
    Qt's 'bool QRhiBuffer::create()', an abstract method: a class built on
    QRhiBuffer writes it, and Qt calls what it wrote. worktoy's '@abstract'
    makes no object of a class that leaves it unwritten.

    Qt's own words: https://doc.qt.io/qt-6/qrhibuffer.html#create
    """

  def nativeBuffer(self) -> NativeBuffer:
    """
    Calls Qt's 'NativeBuffer QRhiBuffer::nativeBuffer()'.

    Qt's own words: https://doc.qt.io/qt-6/qrhibuffer.html#nativeBuffer

    Returns
    -------

    NativeBuffer
      A new cute QRhiBuffer::NativeBuffer around the copy Qt gave back.
      Python owns it.
    """
    #  NativeBuffer QRhiBuffer::nativeBuffer()
    ritual = 'ritual_ZN10QRhiBuffer12nativeBufferEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN10QRhiBuffer12nativeBufferEv'
    address = self.uglySide.call(ritual)
    return QRhiBuffer.NativeBuffer._cuteOwning(address)

  def beginFullDynamicBufferUpdateForCurrentFrame(self) -> Optional[int]:
    """
    Calls Qt's 'char
    *QRhiBuffer::beginFullDynamicBufferUpdateForCurrentFrame()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qrhibuffer.html

    Returns
    -------

    Optional[int]
      The address Qt gave back, a 'char *', as a number; None when Qt gave
      back no address.
    """
    #  char *QRhiBuffer::beginFullDynamicBufferUpdateForCurrentFrame()
    ritual = (
        'ritual_ZN10QRhiBuffer43beginFullDynamicBufferUpdateForCurrentFrame'
        'Ev')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN10QRhiBuffer43beginFullDynamicBufferUpdateForCurren'
          'tFrameEv')
    return self.uglySide.call(ritual)

  def endFullDynamicBufferUpdateForCurrentFrame(self) -> None:
    """
    Calls Qt's 'void
    QRhiBuffer::endFullDynamicBufferUpdateForCurrentFrame()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qrhibuffer.html
    """
    #  void QRhiBuffer::endFullDynamicBufferUpdateForCurrentFrame()
    ritual = (
        'ritual_ZN10QRhiBuffer41endFullDynamicBufferUpdateForCurrentFrameEv')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN10QRhiBuffer41endFullDynamicBufferUpdateForCurrentF'
          'rameEv')
    self.uglySide.call(ritual)

  @overload(object)
  @overload(object, int)
  def fullDynamicBufferUpdateForCurrentFrame(
      self,
      data: object,
      size: int = 0,
  ) -> None:
    """
    Calls Qt's 'void QRhiBuffer::fullDynamicBufferUpdateForCurrentFrame(const
    void *data, quint32 size)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qrhibuffer.html

    Parameters
    ----------

    data : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. An int is taken as an address
      and passed on as it is, and None as no address.

    size : int
      Passed on as it is. May be left out, as in Qt: it is then 0.
    """
    #  void QRhiBuffer::fullDynamicBufferUpdateForCurrentFrame(const void
    #      *data, quint32 size)
    data = self._memoryOf(data, None, False)
    ritual = (
        'ritual_ZN10QRhiBuffer38fullDynamicBufferUpdateForCurrentFrameEPKvj')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN10QRhiBuffer38fullDynamicBufferUpdateForCurrentFram'
          'eEPKvj')
    self.uglySide.call(ritual, data[0], size)
