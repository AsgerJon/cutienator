"""
QRhiRenderBuffer binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by hand on 2026-12-15, whole, and kept by hand; see
#  bin/dev_tooling/by_hand.txt. Qt declares QRhiRenderBuffer in
#  'rhi/qrhi.h', a folder of headers ClassGenerator writes no class file
#  for.
from __future__ import annotations

from worktoy.core.sentinels import THIS
from worktoy.desc import Field
from worktoy.dispatch import overload
from worktoy.keenum import Kee
from worktoy.waitaminute import TypeException

from ..cute import CuteFlags, CuteMixin, CuteNum, MetaCute
from ..occult import Rituals
from ..QtCore import QSize
from . import QRhiResource, QRhiTexture


class QRhiRenderBuffer(QRhiResource):
  """
  The cute side of Qt's QRhiRenderBuffer: a picture on the graphics card
  that a pass draws into and no shader reads: the depth and the stencil
  of what is drawn, or its colors while each point has several samples,
  which Qt brings down to one in a texture as the pass ends.

  It is built on the cute 'QRhiResource', as Qt's QRhiRenderBuffer is
  built on Qt's QRhiResource, and has everything that class has.

  An eldritch class: a program cannot make one by calling the class. Qt
  makes them, by 'QRhi.newRenderBuffer(type, pixelSize)', and hands them
  out, as 'QRhiWidget.depthStencilBuffer()'. Python never removes the
  C++ object by itself; see 'QRhiResource'.

  What exists
  -----------

  'type', 'setType', 'pixelSize', 'setPixelSize', 'sampleCount',
  'setSampleCount', 'flags', 'setFlags', 'create', 'createFrom' and
  'backingFormat'; the enumerating classes 'Type' and 'Flag'; and the
  struct Qt writes inside the class, 'NativeRenderBuffer', a class in
  here with Qt's data member as an attribute. Every function Qt's
  QRhiRenderBuffer has is here.

  What to expect
  --------------

  - A render buffer has nothing on the graphics card until its
    'create()', and a new type, size or number of samples counts from the
    next 'create()' on. A QRhiTextureRenderTarget that draws into it
    takes the new one by itself.
  - What is drawn into it is never read back. A program that goes on with
    the colors sets 'QRhiColorAttachment.setResolveTexture'.
  """

  class Type(CuteNum):
    """
    The enum 'QRhiRenderBuffer::Type' of Qt, with the 2 names Qt gives in
    it.
    """

    DepthStencil = Kee[int](0)
    Color = Kee[int](1)

  class Flag(CuteFlags, number='unsigned int'):
    """
    The flags enum 'QRhiRenderBuffer::Flag' of Qt, with the 1 name Qt
    gives in it. Qt names the type of its combinations
    'QRhiRenderBuffer::Flags'.
    """

    UsedWithSwapChainOnly = 0x1

  Flags = Flag

  #  The struct Qt writes inside QRhiRenderBuffer, a class in here as in
  #  C++.

  class NativeRenderBuffer(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QRhiRenderBuffer::NativeRenderBuffer: what a render
    buffer another library made is to OpenGL: the number OpenGL knows it by.
    'QRhiRenderBuffer.createFrom' takes one.

    A struct of C++ with one data member, which a program makes,
    'QRhiRenderBuffer.NativeRenderBuffer()', and whose attribute it then
    sets. C++ hands one around as a copy, so every C++ object behind a cute
    one is Python's own: it is removed, by the ritual named in
    '__delete_ritual__', when the cute object goes.

    What exists
    -----------

    The data member of Qt's struct is an attribute, named here with what it
    holds in one just made: 'object' (0); see the section 'NAMESPACE'. It can
    be made from Python, in 2 ways; see '__init__'.

    What to expect
    --------------

    - The attribute is read and written in the C++ object at once. Anything
      but a whole number is refused with 'TypeException', and never reaches
      C++; a whole number it cannot hold, as one below 0, is refused with
      'OverflowError'.
    - 'object' is the name of the render buffer with OpenGL (a 'GLuint'), in
      a whole number from 0 to 2**64 - 1. Qt has no use for one with the
      other graphics APIs.
    - Qt writes no '==' for the struct: two cute objects are equal where they
      are one object, as Python has it.
    - The render buffer the number names stays whose it was: neither Qt nor
      Python removes it when the NativeRenderBuffer goes.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QRhiRenderBuffer::NativeRenderBuffer'

    #  The destructor the compiler writes for the struct. Naming it makes
    #  this a value class: Python owns every C++ object behind a cute one,
    #  and removes it by this ritual.
    __delete_ritual__ = 'ritual_cute_rhi_native_render_buffer_drop'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data member of Qt's QRhiRenderBuffer::NativeRenderBuffer, read and
    #  written by rituals of its own.
    object = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @object.GET
    def _getObject(self) -> int:
      """
      Reads Qt's data member 'quint64
      QRhiRenderBuffer::NativeRenderBuffer::object'.
      """
      #  reads the data member quint64
      #      QRhiRenderBuffer::NativeRenderBuffer::object
      return self.uglySide.call(
          'ritual_cute_rhi_native_render_buffer_object',
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @object.SET
    def _setObject(self, value: int) -> None:
      """
      Writes Qt's data member 'quint64
      QRhiRenderBuffer::NativeRenderBuffer::object'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('object', value, int)
      #  writes the data member quint64
      #      QRhiRenderBuffer::NativeRenderBuffer::object
      self.uglySide.call(
          'ritual_cute_rhi_native_render_buffer_set_object', value,
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> NativeRenderBuffer:
      """
      Gives a new NativeRenderBuffer made by C++'s copy constructor: a C++
      object of its own, which Python owns, holding what this one holds.
      """
      return QRhiRenderBuffer.NativeRenderBuffer(self)

    def __deepcopy__(self, memo: dict) -> NativeRenderBuffer:
      """As '__copy__': C++ copies a NativeRenderBuffer whole."""
      return QRhiRenderBuffer.NativeRenderBuffer(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QRhiRenderBuffer::NativeRenderBuffer::NativeRenderBuffer()', which is
      called at the first use: the data member is zero then, as the docstring
      of the class has it.
      """
      #  QRhiRenderBuffer::NativeRenderBuffer::NativeRenderBuffer()
      self._noteCreation(
          QRhiRenderBuffer.NativeRenderBuffer, lambda: Rituals.callFrom(
              'QtGui', 'ritual_cute_rhi_native_render_buffer_new',
          ))

    @overload(THIS)
    def __init__(self, other: NativeRenderBuffer) -> None:
      """
      Calls Qt's
      'QRhiRenderBuffer::NativeRenderBuffer::NativeRenderBuffer(const
      QRhiRenderBuffer::NativeRenderBuffer &other)' at once, as C++ does: Qt
      reads what it is handed as it is now.

      Parameters
      ----------

      other : NativeRenderBuffer
        Passed on as a value: Qt reads the C++ object, which stays Python's
        own.
      """
      #  QRhiRenderBuffer::NativeRenderBuffer::NativeRenderBuffer(const
      #      QRhiRenderBuffer::NativeRenderBuffer &other)
      self._noteCreation(
          QRhiRenderBuffer.NativeRenderBuffer, lambda: Rituals.callFrom(
              'QtGui', 'ritual_cute_rhi_native_render_buffer_copy',
              self._valueOf(other),
          ))
      self._getUglySide()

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
  __qt_class__ = 'QRhiRenderBuffer'

  #  A program may use a QRhiRenderBuffer and may not make one: Qt's QRhi
  #  alone makes them. So calling the class raises 'EldritchError'; see
  #  'MetaCute.isEldritch'.
  __eldritch_class__ = True

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def type(self) -> Type:
    """Calls Qt's 'Type QRhiRenderBuffer::type() const'."""
    #  Type QRhiRenderBuffer::type() const
    return QRhiRenderBuffer.Type(self.uglySide.call(
        'ritual_cute_rhi_render_buffer_type',
    ))

  def pixelSize(self) -> QSize:
    """
    Calls Qt's 'QSize QRhiRenderBuffer::pixelSize() const'.

    Returns
    -------

    QSize
      A new cute QSize around the copy Qt gave back. Python owns it.
    """
    #  QSize QRhiRenderBuffer::pixelSize() const
    address = self.uglySide.call(
        'ritual_cute_rhi_render_buffer_pixel_size')
    return QSize._cuteOwning(address)

  def sampleCount(self) -> int:
    """Calls Qt's 'int QRhiRenderBuffer::sampleCount() const': how many
    samples each point has; 1 is the plain case."""
    #  int QRhiRenderBuffer::sampleCount() const
    return self.uglySide.call('ritual_cute_rhi_render_buffer_sample_count')

  def flags(self) -> Flags:
    """
    Calls Qt's 'Flags QRhiRenderBuffer::flags() const'.

    Returns
    -------

    Flags
      The value standing for the combination Qt gave back.
    """
    #  Flags QRhiRenderBuffer::flags() const
    return QRhiRenderBuffer.Flags(self.uglySide.call(
        'ritual_cute_rhi_render_buffer_flags',
    ))

  def backingFormat(self) -> QRhiTexture.Format:
    """Calls Qt's 'QRhiTexture::Format QRhiRenderBuffer::backingFormat()
    const': the format the colors have on the graphics card;
    'QRhiTexture.Format.UnknownFormat' for one that holds depth."""
    #  QRhiTexture::Format QRhiRenderBuffer::backingFormat() const
    return QRhiTexture.Format(self.uglySide.call(
        'ritual_cute_rhi_render_buffer_backing_format',
    ))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(Type)
  def setType(self, t: Type) -> None:
    """Calls Qt's 'void QRhiRenderBuffer::setType(Type t)'."""
    #  void QRhiRenderBuffer::setType(Type t)
    self.uglySide.call(
        'ritual_cute_rhi_render_buffer_set_type', self._namedNumber('t', t))

  @overload(QSize)
  def setPixelSize(self, sz: QSize) -> None:
    """
    Calls Qt's 'void QRhiRenderBuffer::setPixelSize(const QSize &sz)'.

    Parameters
    ----------

    sz : QSize
      Passed on as a value: Qt reads the C++ QSize, which stays Python's
      own.
    """
    #  void QRhiRenderBuffer::setPixelSize(const QSize &sz)
    self.uglySide.call(
        'ritual_cute_rhi_render_buffer_set_pixel_size', self._valueOf(sz))

  @overload(int)
  def setSampleCount(self, s: int) -> None:
    """Calls Qt's 'void QRhiRenderBuffer::setSampleCount(int s)'.
    'QRhi.supportedSampleCounts()' says which numbers there are."""
    #  void QRhiRenderBuffer::setSampleCount(int s)
    self.uglySide.call('ritual_cute_rhi_render_buffer_set_sample_count', s)

  @overload(Flags)
  def setFlags(self, f: Flags) -> None:
    """Calls Qt's 'void QRhiRenderBuffer::setFlags(Flags f)'."""
    #  void QRhiRenderBuffer::setFlags(Flags f)
    self.uglySide.call(
        'ritual_cute_rhi_render_buffer_set_flags', self._namedNumber('f', f))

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

  def create(self) -> bool:
    """
    Calls Qt's 'bool QRhiRenderBuffer::create()': makes what the render
    buffer has on the graphics card, of the type, size and number of
    samples it has now.

    Returns
    -------

    bool
      Whether Qt made it.
    """
    #  bool QRhiRenderBuffer::create()
    return self._noteMade(self.uglySide.call(
        'ritual_cute_rhi_render_buffer_create'))

  @overload(NativeRenderBuffer)
  def createFrom(self, src: NativeRenderBuffer) -> bool:
    """
    Calls Qt's 'bool QRhiRenderBuffer::createFrom(NativeRenderBuffer
    src)': as 'create()', save that Qt makes nothing on the graphics card
    and uses the render buffer 'src' names, which another library made
    with OpenGL in a context that shares with Qt's. The size, the number
    of samples and the flags of this QRhiRenderBuffer must be those of
    that one: Qt does not read them from it.

    Parameters
    ----------

    src : NativeRenderBuffer
      Passed on as a value: Qt reads the C++ object, which stays Python's
      own. The render buffer it names stays whose it was: Qt does not
      remove it with the QRhiRenderBuffer. Qt does not check that the
      number names a render buffer.

    Returns
    -------

    bool
      Whether Qt took the render buffer: False wherever
      'QRhi.isFeatureSupported(QRhi.Feature.RenderBufferImport)' does not
      hold, as with every graphics API but OpenGL.
    """
    #  bool QRhiRenderBuffer::createFrom(NativeRenderBuffer src)
    return self._noteMade(self.uglySide.call(
        'ritual_cute_rhi_render_buffer_create_from', self._valueOf(src)))
