"""
QMetalBuffer binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtGui/6.12.0/QtGui/private/qrhimetal_p.h, Qt 6.12.0. Changes made here are
#  lost.
#
#  Qt means QMetalBuffer to be private: it declares the class in a header it
#  calls private. cutienator does not care. Qt hands objects of the class out
#  all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from . import QRhiBuffer

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional


class QMetalBuffer(QRhiBuffer):
  """
  The cute side of Qt's QMetalBuffer: a plain Python object standing in front
  of one C++ QMetalBuffer.

  It is built on the cute 'QRhiBuffer', as Qt's QMetalBuffer is built on Qt's
  QRhiBuffer, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QMetalBuffer that has a ritual and that Python can
  call so far, 5 names in all: 'destroy', 'create', 'nativeBuffer',
  'beginFullDynamicBufferUpdateForCurrentFrame',
  'endFullDynamicBufferUpdateForCurrentFrame'. None can be made from Python:
  one comes out of a function of another class that gives one back. The data
  members of Qt's QMetalBuffer that Python can read are attributes, 3 in all:
  'd', 'generation', 'lastActiveFrameSlot'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'writes the data member QMetalBufferData * QMetalBuffer::d': a data
    member of a type Python has no way to hand over yet.

  What has no ritual
  ------------------

  2 of the 7 functions Qt declares: 2 cannot be called and cannot be called
  through the meta-object and cannot be copied.

  What to expect
  --------------

  - The C++ QMetalBuffer is created at the first use, not by
    'QMetalBuffer(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QMetalBuffer.
  - Each name of Qt's QMetalBuffer that has no cute function yet, '__init__',
    holds a function that raises 'NotImplementedError', and its docstring
    says why.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QMetalBuffer'

  #  A C++ QMetalBuffer Python makes is of a C++ class of ours, in which
  #  Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QMetalBuffer'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QMetalBuffer, each read and written by rituals
  #  of its own. A member that is a value of a class is read in place: what
  #  reading it gives stands for the member itself, so a change made through
  #  it changes this object, as in C++. One that cannot be changed has no
  #  function writing it, and writing it is refused.
  d = Field()
  generation = Field()
  lastActiveFrameSlot = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @d.GET
  def _getD(self) -> Optional[int]:
    """
    Reads Qt's data member 'QMetalBufferData * QMetalBuffer::d'.
    """
    #  reads the data member QMetalBufferData * QMetalBuffer::d
    return self.uglySide.call('ritual_get_12QMetalBuffer1d')

  @generation.GET
  def _getGeneration(self) -> int:
    """
    Reads Qt's data member 'uint QMetalBuffer::generation'.
    """
    #  reads the data member uint QMetalBuffer::generation
    return self.uglySide.call('ritual_get_12QMetalBuffer10generation')

  @lastActiveFrameSlot.GET
  def _getLastActiveFrameSlot(self) -> int:
    """
    Reads Qt's data member 'int QMetalBuffer::lastActiveFrameSlot'.
    """
    #  reads the data member int QMetalBuffer::lastActiveFrameSlot
    return self.uglySide.call(
        'ritual_get_12QMetalBuffer19lastActiveFrameSlot',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @generation.SET
  def _setGeneration(self, value: int) -> None:
    """
    Writes Qt's data member 'uint QMetalBuffer::generation'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('generation', value, int)
    #  writes the data member uint QMetalBuffer::generation
    self.uglySide.call('ritual_set_12QMetalBuffer10generation', value)

  @lastActiveFrameSlot.SET
  def _setLastActiveFrameSlot(self, value: int) -> None:
    """
    Writes Qt's data member 'int QMetalBuffer::lastActiveFrameSlot'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('lastActiveFrameSlot', value, int)
    #  writes the data member int QMetalBuffer::lastActiveFrameSlot
    self.uglySide.call(
        'ritual_set_12QMetalBuffer19lastActiveFrameSlot', value,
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

  @staticmethod
  def __init__(*__, **_) -> Never:
    """
    Qt's 'QMetalBuffer::QMetalBuffer(QRhiImplementation *rhi, Type type,
    UsageFlags usage, quint32 size)': cannot be called and cannot be called
    through the meta-object and cannot be copied: no header file has its
    code, Qt's source does not mark it or its class for use from outside Qt
    or writes it 'inline' or nowhere, and it is no signal, slot or invokable
    function giving back nothing, of a class built on QObject, and Qt's
    source has no code for it that could be told from the rest.
    """
    raise NotImplementedError(
        "'QMetalBuffer.__init__' has no cute function yet. Qt's "
        "'QMetalBuffer::QMetalBuffer(QRhiImplementation *rhi, Type type, "
        "UsageFlags usage, quint32 size)': cannot be called and cannot be "
        "called through the meta-object and cannot be copied: no header "
        "file has its code, Qt's source does not mark it or its class for "
        "use from outside Qt or writes it 'inline' or nowhere, and it is no "
        "signal, slot or invokable function giving back nothing, of a class "
        "built on QObject, and Qt's source has no code for it that could be "
        "told from the rest.")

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
    Calls Qt's 'void QMetalBuffer::destroy()'.

    Qt's own words: https://doc.qt.io/qt-6/qmetalbuffer.html#destroy
    """
    #  void QMetalBuffer::destroy()
    self.uglySide.call('ritual_ZN12QMetalBuffer7destroyEv')

  def create(self) -> bool:
    """
    Calls Qt's 'bool QMetalBuffer::create()'.

    Qt's own words: https://doc.qt.io/qt-6/qmetalbuffer.html#create
    """
    #  bool QMetalBuffer::create()
    return self.uglySide.call('ritual_ZN12QMetalBuffer6createEv')

  def nativeBuffer(self) -> QRhiBuffer.NativeBuffer:
    """
    Calls Qt's 'QRhiBuffer::NativeBuffer QMetalBuffer::nativeBuffer()'.

    Qt's own words: https://doc.qt.io/qt-6/qmetalbuffer.html#nativeBuffer

    Returns
    -------

    QRhiBuffer.NativeBuffer
      A new cute QRhiBuffer::NativeBuffer around the copy Qt gave back.
      Python owns it.
    """
    #  QRhiBuffer::NativeBuffer QMetalBuffer::nativeBuffer()
    address = self.uglySide.call('ritual_ZN12QMetalBuffer12nativeBufferEv')
    return QRhiBuffer.NativeBuffer._cuteOwning(address)

  def beginFullDynamicBufferUpdateForCurrentFrame(self) -> Optional[int]:
    """
    Calls Qt's 'char
    *QMetalBuffer::beginFullDynamicBufferUpdateForCurrentFrame()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qmetalbuffer.html

    Returns
    -------

    Optional[int]
      The address Qt gave back, a 'char *', as a number; None when Qt gave
      back no address.
    """
    #  char *QMetalBuffer::beginFullDynamicBufferUpdateForCurrentFrame()
    return self.uglySide.call(
        'ritual_ZN12QMetalBuffer43beginFullDynamicBufferUpdateForCurrentFra'
        'meEv',
    )

  def endFullDynamicBufferUpdateForCurrentFrame(self) -> None:
    """
    Calls Qt's 'void
    QMetalBuffer::endFullDynamicBufferUpdateForCurrentFrame()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qmetalbuffer.html
    """
    #  void QMetalBuffer::endFullDynamicBufferUpdateForCurrentFrame()
    self.uglySide.call(
        'ritual_ZN12QMetalBuffer41endFullDynamicBufferUpdateForCurrentFrame'
        'Ev',
    )
