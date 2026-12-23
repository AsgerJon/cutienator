"""
QPlatformTextureList binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by hand on 2026-12-15, whole, and kept by hand; see
#  bin/dev_tooling/by_hand.txt. Qt declares QPlatformTextureList in
#  'qpa/qplatformbackingstore.h', a folder of headers ClassGenerator writes
#  no class file for.
from __future__ import annotations

import ctypes
from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.waitaminute import TypeException

from ..cute import CuteFlags, CuteMixin, WAIT
from ..occult import Rituals
from ..QtCore import QObject

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, Optional, Tuple

  from ..QtCore import QMetaObject, QRect
  from . import QRhiTexture
else:
  #  The cute classes the signatures below name, each brought in by the
  #  program that uses it; see 'WAIT'.
  QRect = WAIT['QRect']
  QRhiTexture = WAIT['QRhiTexture']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QPlatformTextureList(QObject):
  """
  The cute side of Qt's QPlatformTextureList: the textures that
  'QPlatformBackingStore.rhiFlush' draws into a window together with the
  picture of the window, each with its place:

    textures = QPlatformTextureList()
    textures.appendTexture(None, texture, QRect(10, 10, 64, 64),
                           QRect(0, 0, 64, 64))
    store.rhiFlush(window, 1.0, region, QPoint(), textures, False)

  It is built on the cute 'QObject', as Qt's QPlatformTextureList is built on
  Qt's QObject, and has everything that class has.

  What exists
  -----------

  Every function Qt's QPlatformTextureList offers a program, 15 names in all:
  'metaObject', 'tr', 'count', 'isEmpty', 'texture', 'textureExtra',
  'geometry', 'clipRect', 'source', 'flags', 'lock', 'isLocked',
  'appendTexture', 'clear' and the signal 'locked'. The flags class 'Flag'.
  It can be made from Python, in 1 way; see '__init__'.

  What to expect
  --------------

  - The C++ QPlatformTextureList is created by 'QPlatformTextureList(...)' at
    once, as Qt watches it from then on.
  - A texture of which 'clipRect' is empty is not drawn, and that is what it
    is when it is left out of 'appendTexture'. It counts from the upper left
    corner of 'geometry'.
  - The list holds addresses: as in C++, it keeps no texture alive. A program
    removes a texture, with 'deleteLater()', after what draws it.
  - An index the list has nothing at is refused with 'IndexError'. Qt reads
    it without looking.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - Qt tells when it has removed the C++ QPlatformTextureList. Every call on
    the cute object, and every use of it as an argument, then raises
    'RuntimeError', and nothing reaches C++.
  """

  class Flag(CuteFlags, number='unsigned int'):
    """
    Qt's 'QPlatformTextureList::Flag', with the 4 names Qt gives in it: how a
    texture is drawn, 'StacksOnTop' over the picture of the window and not
    under it. Qt names the type of its combinations
    'QPlatformTextureList::Flags'.
    """

    StacksOnTop = 0x1
    TextureIsSrgb = 0x2
    NeedsPremultipliedAlphaBlending = 0x4
    MirrorVertically = 0x8

  Flags = Flag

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
    Calls Qt's 'static QString QPlatformTextureList::tr(const char *s, const
    char *c, int n)'.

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
    #  static QString QPlatformTextureList::tr(const char *s, const char *c,
    #      int n)
    return Rituals.callFrom(
        'QtGui', 'ritual_cute_platform_texture_list_tr',
        CuteMixin._bytesOf(s), CuteMixin._bytesOf(c), n,
    )

  @staticmethod
  def _sourceOf(source: Any) -> int:
    """
    Gives the address to hand Qt for what 'appendTexture' was handed as the
    source, 0 for None.

    Raises
    ------

    OverflowError
      A number that is no address.

    TypeException
      Neither a cute object nor a whole number nor None.
    """
    if source is None:
      return 0
    if isinstance(source, CuteMixin):
      return CuteMixin._lentAddressOf(source)
    if isinstance(source, bool) or not isinstance(source, int):
      raise TypeException('source', source, CuteMixin, int, NoneType)
    if not 0 <= source < 2 ** (8 * ctypes.sizeof(ctypes.c_void_p)):
      infoSpec = "%d is no address."
      raise OverflowError(infoSpec % source)
    return source

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QPlatformTextureList'
  #  The signals Qt declares in QPlatformTextureList, by name; 'MetaCute'
  #  makes each a 'Signal'.
  __qt_signals__ = ('locked',)

  #  A C++ QPlatformTextureList Python makes is of a Cute++ class, in which
  #  Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QPlatformTextureList'

  #  Fallback Variables

  #  Private Variables
  #  The cute textures 'appendTexture' was handed, None among them, until
  #  'clear'. The list of C++ holds addresses alone, which do not tell that
  #  a texture is gone; see 'QPlatformBackingStore._checkTextures'.
  __kept_textures__: Tuple[Any, ...] = ()

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def metaObject(self) -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject *QPlatformTextureList::metaObject() const'.

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *QPlatformTextureList::metaObject() const
    address = self.uglySide.call(
        'ritual_cute_platform_texture_list_meta_object')
    from ..QtCore import QMetaObject
    return QMetaObject._cuteAt(address)

  def count(self) -> int:
    """
    Calls Qt's 'int QPlatformTextureList::count() const': how many textures
    are in the list.
    """
    #  int QPlatformTextureList::count() const
    return self.uglySide.call('ritual_cute_platform_texture_list_count')

  def isEmpty(self) -> bool:
    """
    Calls Qt's 'bool QPlatformTextureList::isEmpty() const'.
    """
    #  bool QPlatformTextureList::isEmpty() const
    return self.uglySide.call('ritual_cute_platform_texture_list_is_empty')

  @overload(int)
  def texture(self, index: int) -> Optional[QRhiTexture]:
    """
    Calls Qt's 'QRhiTexture *QPlatformTextureList::texture(int index) const':
    the texture at a place, or the one for the left eye.

    Parameters
    ----------

    index : int
      Passed on as it is, from 0 on.

    Returns
    -------

    Optional[QRhiTexture]
      The very cute object that was handed over, or None where none was.

    Raises
    ------

    IndexError
      The list has nothing at 'index'.
    """
    self._checkIndex(index)
    #  QRhiTexture *QPlatformTextureList::texture(int index) const
    address = self.uglySide.call(
        'ritual_cute_platform_texture_list_texture', index)
    from . import QRhiTexture
    return self._giveHanded('texture %d' % index, QRhiTexture, address)

  @overload(int)
  def textureExtra(self, index: int) -> Optional[QRhiTexture]:
    """
    Calls Qt's 'QRhiTexture *QPlatformTextureList::textureExtra(int index)
    const': the texture for the right eye, in a window that shows each eye a
    picture of its own.

    Parameters
    ----------

    index : int
      Passed on as it is, from 0 on.

    Returns
    -------

    Optional[QRhiTexture]
      The very cute object that was handed over, or None where one texture
      alone was.

    Raises
    ------

    IndexError
      The list has nothing at 'index'.
    """
    self._checkIndex(index)
    #  QRhiTexture *QPlatformTextureList::textureExtra(int index) const
    address = self.uglySide.call(
        'ritual_cute_platform_texture_list_texture_extra', index)
    from . import QRhiTexture
    return self._giveHanded('extra %d' % index, QRhiTexture, address)

  @overload(int)
  def geometry(self, index: int) -> QRect:
    """
    Calls Qt's 'QRect QPlatformTextureList::geometry(int index) const': where
    in the window the texture is drawn, and how large.

    Parameters
    ----------

    index : int
      Passed on as it is, from 0 on.

    Returns
    -------

    QRect
      A new cute QRect around the copy Qt gave back. Python owns it.

    Raises
    ------

    IndexError
      The list has nothing at 'index'.
    """
    self._checkIndex(index)
    #  QRect QPlatformTextureList::geometry(int index) const
    address = self.uglySide.call(
        'ritual_cute_platform_texture_list_geometry', index)
    from ..QtCore import QRect
    return QRect._cuteOwning(address)

  @overload(int)
  def clipRect(self, index: int) -> QRect:
    """
    Calls Qt's 'QRect QPlatformTextureList::clipRect(int index) const': the
    part of the texture that is drawn, counted from the upper left corner of
    'geometry(index)'. Nothing is drawn where it is empty.

    Parameters
    ----------

    index : int
      Passed on as it is, from 0 on.

    Returns
    -------

    QRect
      A new cute QRect around the copy Qt gave back. Python owns it.

    Raises
    ------

    IndexError
      The list has nothing at 'index'.
    """
    self._checkIndex(index)
    #  QRect QPlatformTextureList::clipRect(int index) const
    address = self.uglySide.call(
        'ritual_cute_platform_texture_list_clip_rect', index)
    from ..QtCore import QRect
    return QRect._cuteOwning(address)

  @overload(int)
  def source(self, index: int) -> Optional[int]:
    """
    Calls Qt's 'void *QPlatformTextureList::source(int index)': what the
    texture is of, as the program told it. Qt reads nothing there.

    Parameters
    ----------

    index : int
      Passed on as it is, from 0 on.

    Returns
    -------

    Optional[int]
      The address, as a number: for a cute object that of its C++ object.
      None where None was handed over.

    Raises
    ------

    IndexError
      The list has nothing at 'index'.
    """
    self._checkIndex(index)
    #  void *QPlatformTextureList::source(int index)
    return self.uglySide.call(
        'ritual_cute_platform_texture_list_source', index)

  @overload(int)
  def flags(self, index: int) -> Flags:
    """
    Calls Qt's 'Flags QPlatformTextureList::flags(int index) const'.

    Parameters
    ----------

    index : int
      Passed on as it is, from 0 on.

    Returns
    -------

    Flags
      The flags standing for the number Qt gave back.

    Raises
    ------

    IndexError
      The list has nothing at 'index'.
    """
    self._checkIndex(index)
    #  Flags QPlatformTextureList::flags(int index) const
    return QPlatformTextureList.Flags(self.uglySide.call(
        'ritual_cute_platform_texture_list_flags', index,
    ))

  def isLocked(self) -> bool:
    """
    Calls Qt's 'bool QPlatformTextureList::isLocked() const': what 'lock' was
    told last, False at first.
    """
    #  bool QPlatformTextureList::isLocked() const
    return self.uglySide.call('ritual_cute_platform_texture_list_is_locked')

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
  @overload(QObject)
  @overload(NoneType)
  def __init__(self, parent: Optional[QObject] = None) -> None:
    """
    Calls Qt's 'QPlatformTextureList::QPlatformTextureList(QObject *parent)'
    at once: a list with no texture. Qt watches the object from then on.

    Parameters
    ----------

    parent : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.
    """
    #  QPlatformTextureList::QPlatformTextureList(QObject *parent)
    self._noteCreation(QPlatformTextureList, lambda: Rituals.callFrom(
        'QtGui', 'ritual_cute_platform_texture_list_new',
        self._addressOf(parent),
    ))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  DOMAIN SPECIFIC  # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def _checkIndex(self, index: int) -> None:
    """
    Refuses a place the list has nothing at, which Qt reads without looking.

    Raises
    ------

    IndexError
      'index' is below 0, or not below 'count()'.
    """
    count = QPlatformTextureList.count(self)
    if not 0 <= index < count:
      infoSpec = """There is no texture %d: the list has %d, counted from
      0."""
      raise IndexError(' '.join((infoSpec % (index, count)).split()))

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

  @overload(object, QRhiTexture, QRect)
  @overload(object, NoneType, QRect)
  @overload(object, QRhiTexture, QRect, QRect)
  @overload(object, NoneType, QRect, QRect)
  @overload(object, QRhiTexture, QRect, QRect, Flags)
  @overload(object, NoneType, QRect, QRect, Flags)
  def appendTexture(
      self,
      source: Any,
      texture: Optional[QRhiTexture],
      geometry: QRect,
      clipRect: Optional[QRect] = None,
      flags: Flags = Flags(),
  ) -> None:
    """
    Calls Qt's 'void QPlatformTextureList::appendTexture(void *source,
    QRhiTexture *texture, const QRect &geometry, const QRect &clipRect, Flags
    flags)': adds one texture at the end.

    Parameters
    ----------

    source : Any
      What the texture is of, as the widget that draws into it: a cute
      object, whose C++ object's address is passed on, the address itself as
      a number, or None. Qt reads nothing there, and 'source' gives it back.

    texture : Optional[QRhiTexture]
      Passed on as the address of the C++ object, which the list does not
      keep alive. None is passed on as no object: nothing is drawn there.

    geometry : QRect
      Passed on as a value: where in the window the texture is drawn, and how
      large.

    clipRect : Optional[QRect]
      Passed on as a value: the part that is drawn, counted from the upper
      left corner of 'geometry'. May be left out, as in Qt: a new 'QRect()'
      is then passed on, which is empty, so nothing is drawn.

    flags : Flags
      Passed on as its number. May be left out, as in Qt: none is set then.

    Raises
    ------

    OverflowError
      'source' is a number that is no address.

    TypeException
      'source' is none of the three.
    """
    self._append(source, (texture,), geometry, clipRect, flags)

  @overload(object, QRhiTexture, QRhiTexture, QRect)
  @overload(object, QRhiTexture, NoneType, QRect)
  @overload(object, NoneType, QRhiTexture, QRect)
  @overload(object, NoneType, NoneType, QRect)
  @overload(object, QRhiTexture, QRhiTexture, QRect, QRect)
  @overload(object, QRhiTexture, NoneType, QRect, QRect)
  @overload(object, NoneType, QRhiTexture, QRect, QRect)
  @overload(object, NoneType, NoneType, QRect, QRect)
  @overload(object, QRhiTexture, QRhiTexture, QRect, QRect, Flags)
  @overload(object, QRhiTexture, NoneType, QRect, QRect, Flags)
  @overload(object, NoneType, QRhiTexture, QRect, QRect, Flags)
  @overload(object, NoneType, NoneType, QRect, QRect, Flags)
  def appendTexture(
      self,
      source: Any,
      textureLeft: Optional[QRhiTexture],
      textureRight: Optional[QRhiTexture],
      geometry: QRect,
      clipRect: Optional[QRect] = None,
      flags: Flags = Flags(),
  ) -> None:
    """
    Calls Qt's 'void QPlatformTextureList::appendTexture(void *source,
    QRhiTexture *textureLeft, QRhiTexture *textureRight, const QRect
    &geometry, const QRect &clipRect, Flags flags)': adds at the end one
    texture for each eye, for a window that shows each eye a picture of its
    own. Any other window is drawn with 'textureLeft'.

    Parameters
    ----------

    source : Any
      As in the form for one texture.

    textureLeft : Optional[QRhiTexture]
      Passed on as the address of the C++ object, which the list does not
      keep alive. None is passed on as no object: nothing is drawn there.

    textureRight : Optional[QRhiTexture]
      Passed on as the address of the C++ object, which the list does not
      keep alive. None is passed on as no object: 'textureLeft' is then for
      both eyes.

    geometry : QRect
      As in the form for one texture.

    clipRect : Optional[QRect]
      As in the form for one texture.

    flags : Flags
      As in the form for one texture.

    Raises
    ------

    OverflowError
      'source' is a number that is no address.

    TypeException
      'source' is no cute object, no whole number and not None.
    """
    textures = (textureLeft, textureRight)
    self._append(source, textures, geometry, clipRect, flags)

  def _append(
      self,
      source: Any,
      textures: Tuple[Optional[QRhiTexture], ...],
      geometry: QRect,
      clipRect: Optional[QRect],
      flags: Flags,
  ) -> None:
    """What both forms of 'appendTexture' do: 'textures' holds one or two."""
    if clipRect is None:
      from ..QtCore import QRect
      clipRect = QRect()
    #  void QPlatformTextureList::appendTexture(void *source, QRhiTexture
    #      *texture, const QRect &geometry, const QRect &clipRect, Flags
    #      flags)
    ritual = 'ritual_cute_platform_texture_list_append_texture'
    if len(textures) == 2:
      #  void QPlatformTextureList::appendTexture(void *source, QRhiTexture
      #      *textureLeft, QRhiTexture *textureRight, const QRect
      #      &geometry, const QRect &clipRect, Flags flags)
      ritual = 'ritual_cute_platform_texture_list_append_textures'
    index = QPlatformTextureList.count(self)
    self.uglySide.call(
        ritual, self._sourceOf(source),
        *(self._lentAddressOf(texture) for texture in textures),
        self._valueOf(geometry), self._valueOf(clipRect), flags.value,
    )
    self.__kept_textures__ = (*self.__kept_textures__, *textures)
    self._noteHanded(**{
        '%s %d' % (name, index): texture
        for name, texture in zip(('texture', 'extra'), textures)})

  def clear(self) -> None:
    """
    Calls Qt's 'void QPlatformTextureList::clear()': takes every texture out
    of the list. The textures stay.
    """
    #  void QPlatformTextureList::clear()
    self.uglySide.call('ritual_cute_platform_texture_list_clear')
    self.__kept_textures__ = ()
    self.__handed_in__ = None

  @overload(bool)
  def lock(self, on: bool) -> None:
    """
    Calls Qt's 'void QPlatformTextureList::lock(bool on)': notes whether the
    textures are being drawn just now, so that who draws into them waits. The
    signal 'locked' tells of a change. Nothing else keeps a texture from
    being drawn into.

    Parameters
    ----------

    on : bool
      Passed on as it is.
    """
    #  void QPlatformTextureList::lock(bool on)
    self.uglySide.call('ritual_cute_platform_texture_list_lock', on)

  @overload(bool)
  def locked(self, on: bool) -> None:
    """
    Calls Qt's 'void QPlatformTextureList::locked(bool)', the signal 'lock'
    emits when it changes something.

    Parameters
    ----------

    on : bool
      Passed on as it is: what 'isLocked()' gives from then on.
    """
    #  void QPlatformTextureList::locked(bool)
    self.uglySide.call('ritual_cute_platform_texture_list_locked', on)
