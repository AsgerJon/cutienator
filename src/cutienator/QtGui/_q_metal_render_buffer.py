"""
QMetalRenderBuffer binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtGui/6.12.0/QtGui/private/qrhimetal_p.h, Qt 6.12.0. Changes made here are
#  lost.
#
#  Qt means QMetalRenderBuffer to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from . import QRhiRenderBuffer, QRhiTexture

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional


class QMetalRenderBuffer(QRhiRenderBuffer):
  """
  The cute side of Qt's QMetalRenderBuffer: a plain Python object standing in
  front of one C++ QMetalRenderBuffer.

  It is built on the cute 'QRhiRenderBuffer', as Qt's QMetalRenderBuffer is
  built on Qt's QRhiRenderBuffer, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QMetalRenderBuffer that has a ritual and that Python
  can call so far, 3 names in all: 'destroy', 'create', 'backingFormat'. None
  can be made from Python: one comes out of a function of another class that
  gives one back. The data members of Qt's QMetalRenderBuffer that Python can
  read are attributes, 4 in all: 'd', 'samples', 'generation',
  'lastActiveFrameSlot'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'writes the data member QMetalRenderBufferData *
    QMetalRenderBuffer::d': a data member of a type Python has no way to hand
    over yet.

  What has no ritual
  ------------------

  2 of the 5 functions Qt declares: 2 cannot be called and cannot be called
  through the meta-object and cannot be copied.

  What to expect
  --------------

  - The C++ QMetalRenderBuffer is created at the first use, not by
    'QMetalRenderBuffer(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QMetalRenderBuffer.
  - Each name of Qt's QMetalRenderBuffer that has no cute function yet,
    '__init__', holds a function that raises 'NotImplementedError', and its
    docstring says why.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QMetalRenderBuffer'

  #  A C++ QMetalRenderBuffer Python makes is of a C++ class of ours, in
  #  which Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QMetalRenderBuffer'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QMetalRenderBuffer, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  d = Field()
  samples = Field()
  generation = Field()
  lastActiveFrameSlot = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @d.GET
  def _getD(self) -> Optional[int]:
    """
    Reads Qt's data member 'QMetalRenderBufferData * QMetalRenderBuffer::d'.
    """
    #  reads the data member QMetalRenderBufferData * QMetalRenderBuffer::d
    return self.uglySide.call('ritual_get_18QMetalRenderBuffer1d')

  @samples.GET
  def _getSamples(self) -> int:
    """
    Reads Qt's data member 'int QMetalRenderBuffer::samples'.
    """
    #  reads the data member int QMetalRenderBuffer::samples
    return self.uglySide.call('ritual_get_18QMetalRenderBuffer7samples')

  @generation.GET
  def _getGeneration(self) -> int:
    """
    Reads Qt's data member 'uint QMetalRenderBuffer::generation'.
    """
    #  reads the data member uint QMetalRenderBuffer::generation
    return self.uglySide.call('ritual_get_18QMetalRenderBuffer10generation')

  @lastActiveFrameSlot.GET
  def _getLastActiveFrameSlot(self) -> int:
    """
    Reads Qt's data member 'int QMetalRenderBuffer::lastActiveFrameSlot'.
    """
    #  reads the data member int QMetalRenderBuffer::lastActiveFrameSlot
    return self.uglySide.call(
        'ritual_get_18QMetalRenderBuffer19lastActiveFrameSlot',
    )

  def backingFormat(self) -> QRhiTexture.Format:
    """
    Calls Qt's 'QRhiTexture::Format QMetalRenderBuffer::backingFormat()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qmetalrenderbuffer.html#backingFormat

    Returns
    -------

    QRhiTexture.Format
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that
      'QRhiTexture.Format(number)' gives.
    """
    #  QRhiTexture::Format QMetalRenderBuffer::backingFormat() const
    return QRhiTexture.Format(self.uglySide.call(
        'ritual_ZNK18QMetalRenderBuffer13backingFormatEv',
    ))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @samples.SET
  def _setSamples(self, value: int) -> None:
    """
    Writes Qt's data member 'int QMetalRenderBuffer::samples'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('samples', value, int)
    #  writes the data member int QMetalRenderBuffer::samples
    self.uglySide.call('ritual_set_18QMetalRenderBuffer7samples', value)

  @generation.SET
  def _setGeneration(self, value: int) -> None:
    """
    Writes Qt's data member 'uint QMetalRenderBuffer::generation'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('generation', value, int)
    #  writes the data member uint QMetalRenderBuffer::generation
    self.uglySide.call('ritual_set_18QMetalRenderBuffer10generation', value)

  @lastActiveFrameSlot.SET
  def _setLastActiveFrameSlot(self, value: int) -> None:
    """
    Writes Qt's data member 'int QMetalRenderBuffer::lastActiveFrameSlot'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('lastActiveFrameSlot', value, int)
    #  writes the data member int QMetalRenderBuffer::lastActiveFrameSlot
    self.uglySide.call(
        'ritual_set_18QMetalRenderBuffer19lastActiveFrameSlot', value,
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
    Qt's 'QMetalRenderBuffer::QMetalRenderBuffer(QRhiImplementation *rhi,
    Type type, const QSize &pixelSize, int sampleCount,
    QRhiRenderBuffer::Flags flags, QRhiTexture::Format backingFormatHint)':
    cannot be called and cannot be called through the meta-object and cannot
    be copied: no header file has its code, Qt's source does not mark it or
    its class for use from outside Qt or writes it 'inline' or nowhere, and
    it is no signal, slot or invokable function giving back nothing, of a
    class built on QObject, and Qt's source has no code for it that could be
    told from the rest.
    """
    raise NotImplementedError(
        "'QMetalRenderBuffer.__init__' has no cute function yet. Qt's "
        "'QMetalRenderBuffer::QMetalRenderBuffer(QRhiImplementation *rhi, "
        "Type type, const QSize &pixelSize, int sampleCount, "
        "QRhiRenderBuffer::Flags flags, QRhiTexture::Format "
        "backingFormatHint)': cannot be called and cannot be called through "
        "the meta-object and cannot be copied: no header file has its code, "
        "Qt's source does not mark it or its class for use from outside Qt "
        "or writes it 'inline' or nowhere, and it is no signal, slot or "
        "invokable function giving back nothing, of a class built on "
        "QObject, and Qt's source has no code for it that could be told "
        "from the rest.")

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
    Calls Qt's 'void QMetalRenderBuffer::destroy()'.

    Qt's own words: https://doc.qt.io/qt-6/qmetalrenderbuffer.html#destroy
    """
    #  void QMetalRenderBuffer::destroy()
    self.uglySide.call('ritual_ZN18QMetalRenderBuffer7destroyEv')

  def create(self) -> bool:
    """
    Calls Qt's 'bool QMetalRenderBuffer::create()'.

    Qt's own words: https://doc.qt.io/qt-6/qmetalrenderbuffer.html#create
    """
    #  bool QMetalRenderBuffer::create()
    return self.uglySide.call('ritual_ZN18QMetalRenderBuffer6createEv')
