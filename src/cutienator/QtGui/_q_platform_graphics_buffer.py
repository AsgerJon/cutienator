"""
QPlatformGraphicsBuffer binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by hand on 2026-12-15, whole, and kept by hand; see
#  bin/dev_tooling/by_hand.txt. Qt declares QPlatformGraphicsBuffer in
#  'qpa/qplatformgraphicsbuffer.h', a folder of headers ClassGenerator
#  writes no class file for.
from __future__ import annotations

import ctypes
from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.keenum import Kee

from ..cute import CuteFlags, CuteMixin, CuteNum, WAIT
from ..occult import Rituals
from ..QtCore import QObject

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QMetaObject, QRect, QSize
  from . import QPixelFormat
else:
  #  The cute class the signatures below name, brought in by the program that
  #  uses it; see 'WAIT'.
  QRect = WAIT['QRect']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QPlatformGraphicsBuffer(QObject):
  """
  The cute side of Qt's QPlatformGraphicsBuffer: the memory the picture of a
  window is painted in, as the platform of Qt (the part of it that talks to
  X11, Wayland, macOS or Windows) has it. It is locked before it is read:

    buffer = store.handle().graphicsBuffer()
    if buffer.lock(buffer.AccessType.SWReadAccess):
      pixels = bytes(buffer.data())
      buffer.unlock()

  It is built on the cute 'QObject', as Qt's QPlatformGraphicsBuffer is built
  on Qt's QObject, and has everything that class has.

  An eldritch class: a program cannot make one, and Qt hands them out, by
  'QPlatformBackingStore.graphicsBuffer()', on X11 and on macOS alone. Python
  never removes the C++ QPlatformGraphicsBuffer: it is Qt's own.

  What exists
  -----------

  Every function Qt's QPlatformGraphicsBuffer offers a program, 13 names in
  all: 'metaObject', 'tr', 'isLocked', 'lock', 'unlock', 'bindToTexture',
  'data', 'bytesPerLine', 'byteCount', 'origin', 'size', 'format' and the
  signal 'unlocked'. The flags class 'AccessType' and the enumerating class
  'Origin'.

  What to expect
  --------------

  - 'data' gives the memory itself, from 'lock' to 'unlock' alone. The next
    'resize' of the picture removes it: copy what is to be kept, as by
    'bytes'.
  - Qt tells when it has removed the C++ QPlatformGraphicsBuffer. Every call
    on the cute object, and every use of it as an argument, then raises
    'RuntimeError', and nothing reaches C++. A program does not remove it:
    'deleteLater' raises 'RuntimeError'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  """

  class AccessType(CuteFlags, number='unsigned int'):
    """
    Qt's 'QPlatformGraphicsBuffer::AccessType', with the 5 names Qt gives in
    it: what the memory is locked for. 'SW' is the processor, reading or
    writing. The one Qt names 'None', which is a word of Python, is 'NULL'.
    Qt names the type of its combinations
    'QPlatformGraphicsBuffer::AccessTypes'.
    """

    SWReadAccess = 0x1
    SWWriteAccess = 0x2
    TextureAccess = 0x4
    HWCompositor = 0x8

  AccessTypes = AccessType

  class Origin(CuteNum):
    """
    Qt's 'QPlatformGraphicsBuffer::Origin', with the 2 names Qt gives in it:
    which line of the picture comes first in the memory.
    """

    OriginBottomLeft = Kee[int](0)
    OriginTopLeft = Kee[int](1)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(str)
  @overload(NoneType)
  @overload(str, str)
  @overload(str, NoneType)
  @overload(NoneType, str)
  @overload(NoneType, NoneType)
  @overload(str, str, int)
  @overload(str, NoneType, int)
  @overload(NoneType, str, int)
  @overload(NoneType, NoneType, int)
  def tr(s: Optional[str], c: Optional[str] = None, n: int = -1) -> str:
    """
    Calls Qt's 'static QString QPlatformGraphicsBuffer::tr(const char *s,
    const char *c, int n)'.

    Parameters
    ----------

    s : Optional[str]
      Passed on as the bytes of the text. None is passed on as no text.

    c : Optional[str]
      Passed on as the bytes of the text. None is passed on as no text. May
      be left out, as in Qt: it is then None.

    n : int
      Passed on as it is. May be left out, as in Qt: it is then -1.

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  static QString QPlatformGraphicsBuffer::tr(const char *s, const char
    #      *c, int n)
    return Rituals.callFrom(
        'QtGui', 'ritual_cute_platform_graphics_buffer_tr',
        CuteMixin._bytesOf(s), CuteMixin._bytesOf(c), n,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QPlatformGraphicsBuffer'
  #  The signals Qt declares in QPlatformGraphicsBuffer, by name; 'MetaCute'
  #  makes each a 'Signal'.
  __qt_signals__ = ('unlocked',)

  #  A program may use a QPlatformGraphicsBuffer and may not make one: Qt's
  #  platform plugin alone makes them. So calling the class raises
  #  'EldritchError'; see 'MetaCute.isEldritch'.
  __eldritch_class__ = True

  #  Qt goes on using the C++ object and removes it itself: 'deleteLater'
  #  is refused. See 'CuteMixin.__removed_with__'.
  __removed_with__ = 'the picture of its window'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def metaObject(self) -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject *QPlatformGraphicsBuffer::metaObject()
    const'.

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *QPlatformGraphicsBuffer::metaObject() const
    address = self.uglySide.call(
        'ritual_cute_platform_graphics_buffer_meta_object')
    from ..QtCore import QMetaObject
    return QMetaObject._cuteAt(address)

  def isLocked(self) -> AccessTypes:
    """
    Calls Qt's 'AccessTypes QPlatformGraphicsBuffer::isLocked() const': what
    the memory is locked for now.

    Returns
    -------

    AccessTypes
      The flags standing for the number Qt gave back, none of them where the
      memory is not locked.
    """
    #  AccessTypes QPlatformGraphicsBuffer::isLocked() const
    return QPlatformGraphicsBuffer.AccessTypes(self.uglySide.call(
        'ritual_cute_platform_graphics_buffer_is_locked',
    ))

  def data(self) -> memoryview:
    """
    Calls Qt's 'uchar *QPlatformGraphicsBuffer::data()', and gives the memory
    it points at: 'byteCount()' bytes, 'size().height()' lines of
    'bytesPerLine()' bytes, each pixel as 'format()' says.

    Returns
    -------

    memoryview
      The memory itself, of the format 'B', not a copy. It can be written
      where 'isLocked()' holds 'AccessType.SWWriteAccess'. It is there until
      'unlock', and reading it later may end the program, as in C++. Empty
      where Qt gave no address.

    Raises
    ------

    RuntimeError
      The memory is not locked for the processor: it may not be there.
    """
    access = QPlatformGraphicsBuffer.AccessType
    held = QPlatformGraphicsBuffer.isLocked(self)
    if not held & (access.SWReadAccess | access.SWWriteAccess):
      info = """The memory is not locked for the processor:
      'lock(AccessType.SWReadAccess)' does that, and 'unlock()' ends it."""
      raise RuntimeError(' '.join(info.split()))
    #  uchar *QPlatformGraphicsBuffer::data()
    address = self.uglySide.call('ritual_cute_platform_graphics_buffer_data')
    size = QPlatformGraphicsBuffer.byteCount(self)
    if not address or size <= 0:
      return memoryview(bytearray())
    pixels = (ctypes.c_ubyte * size).from_address(address)
    #  The array over the memory holds this object, and the view the array.
    pixels.buffer = self
    view = memoryview(pixels).cast('B')
    return view if access.SWWriteAccess in held else view.toreadonly()

  def bytesPerLine(self) -> int:
    """
    Calls Qt's 'int QPlatformGraphicsBuffer::bytesPerLine() const': how many
    bytes one line of the picture takes, what is left unused at its end among
    them.
    """
    #  int QPlatformGraphicsBuffer::bytesPerLine() const
    return self.uglySide.call(
        'ritual_cute_platform_graphics_buffer_bytes_per_line')

  def byteCount(self) -> int:
    """
    Calls Qt's 'int QPlatformGraphicsBuffer::byteCount() const': the height
    times 'bytesPerLine()'.
    """
    #  int QPlatformGraphicsBuffer::byteCount() const
    return self.uglySide.call(
        'ritual_cute_platform_graphics_buffer_byte_count')

  def origin(self) -> Origin:
    """
    Calls Qt's 'Origin QPlatformGraphicsBuffer::origin() const': whether the
    first line in the memory is the one on top or the one at the bottom.

    Returns
    -------

    Origin
      The member standing for the number Qt gave back.
    """
    #  Origin QPlatformGraphicsBuffer::origin() const
    return QPlatformGraphicsBuffer.Origin(self.uglySide.call(
        'ritual_cute_platform_graphics_buffer_origin',
    ))

  def size(self) -> QSize:
    """
    Calls Qt's 'QSize QPlatformGraphicsBuffer::size() const': how large the
    picture is, in pixels.

    Returns
    -------

    QSize
      A new cute QSize around the copy Qt gave back. Python owns it.
    """
    #  QSize QPlatformGraphicsBuffer::size() const
    address = self.uglySide.call('ritual_cute_platform_graphics_buffer_size')
    from ..QtCore import QSize
    return QSize._cuteOwning(address)

  def format(self) -> QPixelFormat:
    """
    Calls Qt's 'QPixelFormat QPlatformGraphicsBuffer::format() const': how
    the bytes of one pixel are to be read. 'QImage.toImageFormat' gives the
    format of a QImage for it.

    Returns
    -------

    QPixelFormat
      A new cute QPixelFormat around the copy Qt gave back. Python owns it.
    """
    #  QPixelFormat QPlatformGraphicsBuffer::format() const
    address = self.uglySide.call(
        'ritual_cute_platform_graphics_buffer_format')
    from . import QPixelFormat
    return QPixelFormat._cuteOwning(address)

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

  @overload(AccessTypes)
  @overload(AccessTypes, QRect)
  def lock(self, access: AccessTypes, rect: Optional[QRect] = None) -> bool:
    """
    Calls Qt's 'bool QPlatformGraphicsBuffer::lock(AccessTypes access, const
    QRect &rect)': asks for the memory, until 'unlock'.

    Parameters
    ----------

    access : AccessTypes
      Passed on as its number: what the memory is wanted for.

    rect : Optional[QRect]
      Passed on as a value: the part that is wanted. The platform may lock
      more. May be left out, as in Qt: a new 'QRect()' is then passed on,
      which stands for the whole picture.

    Returns
    -------

    bool
      Whether the memory is locked for everything 'access' names. Nothing is
      locked by this call where it is False.
    """
    if rect is None:
      from ..QtCore import QRect
      rect = QRect()
    #  bool QPlatformGraphicsBuffer::lock(AccessTypes access, const QRect
    #      &rect)
    return self.uglySide.call(
        'ritual_cute_platform_graphics_buffer_lock', access.value,
        self._valueOf(rect),
    )

  def unlock(self) -> None:
    """
    Calls Qt's 'void QPlatformGraphicsBuffer::unlock()': gives the memory
    back, whatever it was locked for. The signal 'unlocked' tells of it.
    Nothing happens where it is not locked.
    """
    #  void QPlatformGraphicsBuffer::unlock()
    self.uglySide.call('ritual_cute_platform_graphics_buffer_unlock')

  @overload()
  @overload(QRect)
  def bindToTexture(self, rect: Optional[QRect] = None) -> bool:
    """
    Calls Qt's 'bool QPlatformGraphicsBuffer::bindToTexture(const QRect
    &rect) const': makes the memory the pixels of the texture bound to
    'GL_TEXTURE_2D' in the current OpenGL context, with no copy made. The
    memory is locked with 'AccessType.TextureAccess' before.

    Parameters
    ----------

    rect : Optional[QRect]
      Passed on as a value: the part that is wanted. May be left out, as in
      Qt: a new 'QRect()' is then passed on, which stands for the whole
      picture.

    Returns
    -------

    bool
      Whether the platform did it.
    """
    if rect is None:
      from ..QtCore import QRect
      rect = QRect()
    #  bool QPlatformGraphicsBuffer::bindToTexture(const QRect &rect) const
    return self.uglySide.call(
        'ritual_cute_platform_graphics_buffer_bind_to_texture',
        self._valueOf(rect),
    )

  @overload(AccessTypes)
  def unlocked(self, previousAccessTypes: AccessTypes) -> None:
    """
    Calls Qt's 'void QPlatformGraphicsBuffer::unlocked(AccessTypes
    previousAccessTypes)', the signal 'unlock' emits.

    Parameters
    ----------

    previousAccessTypes : AccessTypes
      Passed on as its number: what the memory was locked for.
    """
    #  void QPlatformGraphicsBuffer::unlocked(AccessTypes
    #      previousAccessTypes)
    self.uglySide.call(
        'ritual_cute_platform_graphics_buffer_unlocked',
        previousAccessTypes.value,
    )
