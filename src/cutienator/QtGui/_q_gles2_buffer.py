"""
QGles2Buffer binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtGui/6.12.0/QtGui/private/qrhigles2_p.h, Qt 6.12.0. Changes made here are
#  lost.
#
#  Qt means QGles2Buffer to be private: it declares the class in a header it
#  calls private. cutienator does not care. Qt hands objects of the class out
#  all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.keenum import Kee
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, CuteNum, MetaCute, WAIT
from ..occult import Rituals
from . import QRhiBuffer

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


class QGles2Buffer(QRhiBuffer):
  """
  The cute side of Qt's QGles2Buffer: a plain Python object standing in front
  of one C++ QGles2Buffer.

  It is built on the cute 'QRhiBuffer', as Qt's QGles2Buffer is built on Qt's
  QRhiBuffer, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QGles2Buffer that has a ritual and that Python can
  call so far, 6 names in all: 'destroy', 'create', 'nativeBuffer',
  'beginFullDynamicBufferUpdateForCurrentFrame',
  'endFullDynamicBufferUpdateForCurrentFrame',
  'fullDynamicBufferUpdateForCurrentFrame'. It can be made from Python, in 1
  way; see '__init__'. The data members of Qt's QGles2Buffer that Python can
  read are attributes, 5 in all: 'nonZeroSize', 'buffer', 'targetForDataOps',
  'data', 'usageState'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QGles2Buffer::~QGles2Buffer()': the destructor: Python never
    removes a C++ QGles2Buffer.

  What to expect
  --------------

  - The C++ QGles2Buffer is created at the first use, not by
    'QGles2Buffer(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QGles2Buffer.
  """

  #  The enums Qt writes inside QGles2Buffer, each a class in here as in C++,
  #  and the names Qt has for the combinations of its flags enums.

  class Access(CuteNum):
    """
    The enum 'QGles2Buffer::Access' of Qt, with the 9 names Qt gives in it.
    """

    AccessNone = Kee[int](0)
    AccessVertex = Kee[int](1)
    AccessIndex = Kee[int](2)
    AccessUniform = Kee[int](3)
    AccessStorageRead = Kee[int](4)
    AccessStorageWrite = Kee[int](5)
    AccessStorageReadWrite = Kee[int](6)
    AccessUpdate = Kee[int](7)
    AccessIndirectDraw = Kee[int](8)

  #  The classes Qt writes inside QGles2Buffer, each a class in here as in
  #  C++.

  class UsageState(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QGles2Buffer::UsageState: a plain Python object
    standing in front of one C++ QGles2Buffer::UsageState.

    C++ hands a QGles2Buffer::UsageState around as a copy, so every C++
    QGles2Buffer::UsageState behind a cute one is Python's own: it is
    removed, by the ritual named in '__delete_ritual__', when the cute object
    goes.

    What exists
    -----------

    No function of Qt's QGles2Buffer::UsageState yet. It can be made from
    Python, in 2 ways; see '__init__'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QGles2Buffer::UsageState::~UsageState()': the destructor: Python
      removes its C++ QGles2Buffer::UsageState by it, and has no other use
      for it.
    - Qt's 'reads the data member Access QGles2Buffer::UsageState::access':
      gives the enum 'QGles2Buffer::Access', whose class cannot be named
      here.

    What to expect
    --------------

    - The C++ QGles2Buffer::UsageState is created at the first use, not by
      'QGles2Buffer::UsageState(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QGles2Buffer::UsageState back gives a copy the
      ritual made for Python, in a new cute QGles2Buffer::UsageState.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QGles2Buffer::UsageState'

    #  Qt's '~QGles2Buffer::UsageState()'. Naming it makes this a value
    #  class: Python owns every C++ QGles2Buffer::UsageState behind a cute
    #  one, and removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN12QGles2Buffer10UsageStateD1Ev'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> UsageState:
      """
      Gives a new QGles2Buffer::UsageState made by Qt's copy constructor: a
      C++ QGles2Buffer::UsageState of its own, which Python owns, holding
      what this one holds.
      """
      return QGles2Buffer.UsageState(self)

    def __deepcopy__(self, memo: dict) -> UsageState:
      """As '__copy__': C++ copies a QGles2Buffer::UsageState whole."""
      return QGles2Buffer.UsageState(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QGles2Buffer::UsageState::UsageState()', which is called at the first
      use.

      Qt's own words:
      https://doc.qt.io/qt-6/qgles2buffer-usagestate.html#UsageState
      """
      #  QGles2Buffer::UsageState::UsageState()
      self._noteCreation(QGles2Buffer.UsageState, lambda: Rituals.callFrom(
          'QtGui', 'ritual_ZN12QGles2Buffer10UsageStateC1Ev',
      ))

    @overload(THIS)
    def __init__(self, other: QGles2Buffer.UsageState) -> None:
      """
      Notes what was given, for Qt's
      'QGles2Buffer::UsageState::UsageState(const QGles2Buffer::UsageState
      &other)', which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qgles2buffer-usagestate.html#UsageState

      Parameters
      ----------

      other : QGles2Buffer.UsageState
        Passed on as a value: Qt reads the C++ QGles2Buffer::UsageState,
        which stays Python's own.
      """
      #  QGles2Buffer::UsageState::UsageState(const QGles2Buffer::UsageState
      #      &other)
      self._noteCreation(QGles2Buffer.UsageState, lambda: Rituals.callFrom(
          'QtGui', 'ritual_ZN12QGles2Buffer10UsageStateC1ERKS0_',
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
  __qt_class__ = 'QGles2Buffer'

  #  A C++ QGles2Buffer Python makes is of a Cute++ class, in which Python
  #  can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QGles2Buffer'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QGles2Buffer, each read and written by rituals
  #  of its own. A member that is a value of a class is read in place: what
  #  reading it gives stands for the member itself, so a change made through
  #  it changes this object, as in C++. One that cannot be changed has no
  #  function writing it, and writing it is refused.
  nonZeroSize = Field()
  buffer = Field()
  targetForDataOps = Field()
  data = Field()
  usageState = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @nonZeroSize.GET
  def _getNonZeroSize(self) -> int:
    """
    Reads Qt's data member 'quint32 QGles2Buffer::nonZeroSize'.
    """
    #  reads the data member quint32 QGles2Buffer::nonZeroSize
    return self.uglySide.call('ritual_get_12QGles2Buffer11nonZeroSize')

  @buffer.GET
  def _getBuffer(self) -> int:
    """
    Reads Qt's data member 'GLuint QGles2Buffer::buffer'.
    """
    #  reads the data member GLuint QGles2Buffer::buffer
    return self.uglySide.call('ritual_get_12QGles2Buffer6buffer')

  @targetForDataOps.GET
  def _getTargetForDataOps(self) -> int:
    """
    Reads Qt's data member 'GLenum QGles2Buffer::targetForDataOps'.
    """
    #  reads the data member GLenum QGles2Buffer::targetForDataOps
    return self.uglySide.call('ritual_get_12QGles2Buffer16targetForDataOps')

  @data.GET
  def _getData(self) -> QByteArray:
    """
    Reads Qt's data member 'QByteArray QGles2Buffer::data' in place: what it
    gives stands for the member itself, and a change made through it changes
    this QGles2Buffer. It keeps this object alive while it is held.
    """
    #  reads the data member QByteArray QGles2Buffer::data
    address = self.uglySide.call('ritual_get_12QGles2Buffer4data')
    from ..QtCore import QByteArray
    return QByteArray._cuteInside(address, self)

  @usageState.GET
  def _getUsageState(self) -> UsageState:
    """
    Reads Qt's data member 'QGles2Buffer::UsageState
    QGles2Buffer::usageState' in place: what it gives stands for the member
    itself, and a change made through it changes this QGles2Buffer. It keeps
    this object alive while it is held.
    """
    #  reads the data member UsageState QGles2Buffer::usageState
    address = self.uglySide.call('ritual_get_12QGles2Buffer10usageState')
    return QGles2Buffer.UsageState._cuteInside(address, self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @nonZeroSize.SET
  def _setNonZeroSize(self, value: int) -> None:
    """
    Writes Qt's data member 'quint32 QGles2Buffer::nonZeroSize'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('nonZeroSize', value, int)
    #  writes the data member quint32 QGles2Buffer::nonZeroSize
    self.uglySide.call('ritual_set_12QGles2Buffer11nonZeroSize', value)

  @buffer.SET
  def _setBuffer(self, value: int) -> None:
    """
    Writes Qt's data member 'GLuint QGles2Buffer::buffer'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('buffer', value, int)
    #  writes the data member GLuint QGles2Buffer::buffer
    self.uglySide.call('ritual_set_12QGles2Buffer6buffer', value)

  @targetForDataOps.SET
  def _setTargetForDataOps(self, value: int) -> None:
    """
    Writes Qt's data member 'GLenum QGles2Buffer::targetForDataOps'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('targetForDataOps', value, int)
    #  writes the data member GLenum QGles2Buffer::targetForDataOps
    self.uglySide.call('ritual_set_12QGles2Buffer16targetForDataOps', value)

  @data.SET
  def _setData(self, value: QByteArray) -> None:
    """
    Writes Qt's data member 'QByteArray QGles2Buffer::data'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QByteArray
    if not isinstance(value, QByteArray):
      raise TypeException('data', value, QByteArray)
    #  writes the data member QByteArray QGles2Buffer::data
    self.uglySide.call(
        'ritual_set_12QGles2Buffer4data', self._valueOf(value),
    )

  @usageState.SET
  def _setUsageState(self, value: UsageState) -> None:
    """
    Writes Qt's data member 'QGles2Buffer::UsageState
    QGles2Buffer::usageState'. Anything but what the member holds is refused
    with 'TypeException'.
    """
    if not isinstance(value, QGles2Buffer.UsageState):
      raise TypeException('usageState', value, QGles2Buffer.UsageState)
    #  writes the data member UsageState QGles2Buffer::usageState
    self.uglySide.call(
        'ritual_set_12QGles2Buffer10usageState', self._valueOf(value),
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

  @overload(QRhiImplementation, QRhiBuffer.Type, QRhiBuffer.UsageFlags, int)
  @overload(NoneType, QRhiBuffer.Type, QRhiBuffer.UsageFlags, int)
  def __init__(
      self,
      rhi: Optional[QRhiImplementation],
      type: QRhiBuffer.Type,
      usage: QRhiBuffer.UsageFlags,
      size: int,
  ) -> None:
    """
    Notes what was given, for Qt's
    'QGles2Buffer::QGles2Buffer(QRhiImplementation *rhi, Type type,
    UsageFlags usage, quint32 size)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qgles2buffer.html#QGles2Buffer

    Parameters
    ----------

    rhi : Optional[QRhiImplementation]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    type : QRhiBuffer.Type
      Passed on as its number.

    usage : QRhiBuffer.UsageFlags
      Passed on as its number.

    size : int
      Passed on as it is.
    """
    #  QGles2Buffer::QGles2Buffer(QRhiImplementation *rhi, Type type,
    #      UsageFlags usage, quint32 size)
    self._noteCreation(QGles2Buffer, lambda: Rituals.callFrom(
        'QtGui',
        'ritual_ZN12QGles2BufferC1EP18QRhiImplementationN10QRhiBuffer4TypeE'
        '6QFlagsINS2_9UsageFlagEEj',
        self._addressOf(rhi), type.value, usage.value, size,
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

  def destroy(self) -> None:
    """
    Calls Qt's 'void QGles2Buffer::destroy()'.

    Qt's own words: https://doc.qt.io/qt-6/qgles2buffer.html#destroy
    """
    #  void QGles2Buffer::destroy()
    ritual = 'ritual_ZN12QGles2Buffer7destroyEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN12QGles2Buffer7destroyEv'
    self.uglySide.call(ritual)

  def create(self) -> bool:
    """
    Calls Qt's 'bool QGles2Buffer::create()'.

    Qt's own words: https://doc.qt.io/qt-6/qgles2buffer.html#create
    """
    #  bool QGles2Buffer::create()
    ritual = 'ritual_ZN12QGles2Buffer6createEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN12QGles2Buffer6createEv'
    return self.uglySide.call(ritual)

  def nativeBuffer(self) -> QRhiBuffer.NativeBuffer:
    """
    Calls Qt's 'QRhiBuffer::NativeBuffer QGles2Buffer::nativeBuffer()'.

    Qt's own words: https://doc.qt.io/qt-6/qgles2buffer.html#nativeBuffer

    Returns
    -------

    QRhiBuffer.NativeBuffer
      A new cute QRhiBuffer::NativeBuffer around the copy Qt gave back.
      Python owns it.
    """
    #  QRhiBuffer::NativeBuffer QGles2Buffer::nativeBuffer()
    ritual = 'ritual_ZN12QGles2Buffer12nativeBufferEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN12QGles2Buffer12nativeBufferEv'
    address = self.uglySide.call(ritual)
    return QRhiBuffer.NativeBuffer._cuteOwning(address)

  def beginFullDynamicBufferUpdateForCurrentFrame(self) -> Optional[int]:
    """
    Calls Qt's 'char
    *QGles2Buffer::beginFullDynamicBufferUpdateForCurrentFrame()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgles2buffer.html

    Returns
    -------

    Optional[int]
      The address Qt gave back, a 'char *', as a number; None when Qt gave
      back no address.
    """
    #  char *QGles2Buffer::beginFullDynamicBufferUpdateForCurrentFrame()
    ritual = (
        'ritual_ZN12QGles2Buffer43beginFullDynamicBufferUpdateForCurrentFra'
        'meEv')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN12QGles2Buffer43beginFullDynamicBufferUpdateForCurr'
          'entFrameEv')
    return self.uglySide.call(ritual)

  def endFullDynamicBufferUpdateForCurrentFrame(self) -> None:
    """
    Calls Qt's 'void
    QGles2Buffer::endFullDynamicBufferUpdateForCurrentFrame()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgles2buffer.html
    """
    #  void QGles2Buffer::endFullDynamicBufferUpdateForCurrentFrame()
    ritual = (
        'ritual_ZN12QGles2Buffer41endFullDynamicBufferUpdateForCurrentFrame'
        'Ev')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN12QGles2Buffer41endFullDynamicBufferUpdateForCurren'
          'tFrameEv')
    self.uglySide.call(ritual)

  @overload(object, int)
  def fullDynamicBufferUpdateForCurrentFrame(
      self,
      data: object,
      size: int,
  ) -> None:
    """
    Calls Qt's 'void
    QGles2Buffer::fullDynamicBufferUpdateForCurrentFrame(const void *data,
    quint32 size)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgles2buffer.html

    Parameters
    ----------

    data : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. An int is taken as an address
      and passed on as it is, and None as no address.

    size : int
      Passed on as it is.
    """
    #  void QGles2Buffer::fullDynamicBufferUpdateForCurrentFrame(const void
    #      *data, quint32 size)
    data = self._memoryOf(data, None, False)
    ritual = (
        'ritual_ZN12QGles2Buffer38fullDynamicBufferUpdateForCurrentFrameEPK'
        'vj')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN12QGles2Buffer38fullDynamicBufferUpdateForCurrentFr'
          'ameEPKvj')
    self.uglySide.call(ritual, data[0], size)
