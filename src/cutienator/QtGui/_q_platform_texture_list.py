"""
QPlatformTextureList binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtGui/6.12.0/QtGui/qpa/qplatformbackingstore.h, Qt 6.12.0. Changes made
#  here are lost.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload

from ..cute import CuteMixin, CuteFlags, WAIT
from ..occult import Rituals
from ..QtCore import QObject

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QMetaObject, QRect
  from . import QRhiTexture
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QRect = WAIT['QRect']
  QRhiTexture = WAIT['QRhiTexture']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QPlatformTextureList(QObject):
  """
  The cute side of Qt's QPlatformTextureList: a plain Python object standing
  in front of one C++ QPlatformTextureList.

  It is built on the cute 'QObject', as Qt's QPlatformTextureList is built on
  Qt's QObject, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QPlatformTextureList that has a ritual and that
  Python can call so far, 16 names in all: 'metaObject', 'tr', 'd_func',
  'count', 'isEmpty', 'texture', 'textureExtra', 'geometry', 'clipRect',
  'source', 'flags', 'lock', 'isLocked', 'appendTexture', 'clear', 'locked'.
  It can be made from Python, in 1 way; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *QPlatformTextureList::qt_metacast(const char *a0)': one of
    Qt's own inner workings.
  - Qt's 'int QPlatformTextureList::qt_metacall(QMetaObject::Call a0, int a1,
    void **a2)': one of Qt's own inner workings.
  - Qt's 'const QPlatformTextureListPrivate *QPlatformTextureList::d_func()
    const': takes in Python what 'QPlatformTextureListPrivate
    *QPlatformTextureList::d_func()' takes.
  - Qt's 'QPlatformTextureList::~QPlatformTextureList()': the destructor:
    Python never removes a C++ QPlatformTextureList.

  What has no ritual
  ------------------

  2 of the 24 functions Qt declares: 2 not a gap.

  What to expect
  --------------

  - The C++ QPlatformTextureList is created at the first use, not by
    'QPlatformTextureList(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QPlatformTextureList.
  - Qt tells when it has removed the C++ QPlatformTextureList. Every call on
    the cute object, and every use of it as an argument, then raises
    'RuntimeError', and nothing reaches C++.
  """

  #  The enums Qt writes inside QPlatformTextureList, each a class in here as
  #  in C++, and the names Qt has for the combinations of its flags enums.

  class Flag(CuteFlags):
    """
    The flags enum 'QPlatformTextureList::Flag' of Qt, with the 4 names Qt
    gives in it. Qt names the type of its combinations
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
    Calls Qt's 'QString QPlatformTextureList::tr(const char *s, const char
    *c, int n)'.

    Qt's own words: https://doc.qt.io/qt-6/qplatformtexturelist.html#tr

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
    #  QString QPlatformTextureList::tr(const char *s, const char *c, int n)
    return Rituals.callFrom(
        'QtGui', 'ritual_ZN20QPlatformTextureList2trEPKcS1_i',
        CuteMixin._bytesOf(s), CuteMixin._bytesOf(c), n,
    )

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

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def metaObject(self) -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject *QPlatformTextureList::metaObject() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qplatformtexturelist.html#metaObject

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *QPlatformTextureList::metaObject() const
    address = self.uglySide.call(
        'ritual_ZNK20QPlatformTextureList10metaObjectEv',
    )
    from ..QtCore import QMetaObject
    return QMetaObject._cuteAt(address)

  def count(self) -> int:
    """
    Calls Qt's 'int QPlatformTextureList::count() const'.

    Qt's own words: https://doc.qt.io/qt-6/qplatformtexturelist.html#count
    """
    #  int QPlatformTextureList::count() const
    return self.uglySide.call('ritual_ZNK20QPlatformTextureList5countEv')

  def isEmpty(self) -> bool:
    """
    Calls Qt's 'bool QPlatformTextureList::isEmpty() const'.

    Qt's own words: https://doc.qt.io/qt-6/qplatformtexturelist.html#isEmpty
    """
    #  bool QPlatformTextureList::isEmpty() const
    return self.uglySide.call('ritual_ZNK20QPlatformTextureList7isEmptyEv')

  @overload(int)
  def texture(self, index: int) -> Optional[QRhiTexture]:
    """
    Calls Qt's 'QRhiTexture *QPlatformTextureList::texture(int index) const'.

    Qt's own words: https://doc.qt.io/qt-6/qplatformtexturelist.html#texture

    Parameters
    ----------

    index : int
      Passed on as it is.

    Returns
    -------

    Optional[QRhiTexture]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QRhiTexture *QPlatformTextureList::texture(int index) const
    address = self.uglySide.call(
        'ritual_ZNK20QPlatformTextureList7textureEi', index,
    )
    from . import QRhiTexture
    return QRhiTexture._cuteAt(address)

  @overload(int)
  def textureExtra(self, index: int) -> Optional[QRhiTexture]:
    """
    Calls Qt's 'QRhiTexture *QPlatformTextureList::textureExtra(int index)
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qplatformtexturelist.html#textureExtra

    Parameters
    ----------

    index : int
      Passed on as it is.

    Returns
    -------

    Optional[QRhiTexture]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QRhiTexture *QPlatformTextureList::textureExtra(int index) const
    address = self.uglySide.call(
        'ritual_ZNK20QPlatformTextureList12textureExtraEi', index,
    )
    from . import QRhiTexture
    return QRhiTexture._cuteAt(address)

  @overload(int)
  def geometry(self, index: int) -> QRect:
    """
    Calls Qt's 'QRect QPlatformTextureList::geometry(int index) const'.

    Qt's own words: https://doc.qt.io/qt-6/qplatformtexturelist.html#geometry

    Parameters
    ----------

    index : int
      Passed on as it is.

    Returns
    -------

    QRect
      A new cute QRect around the copy Qt gave back. Python owns it.
    """
    #  QRect QPlatformTextureList::geometry(int index) const
    address = self.uglySide.call(
        'ritual_ZNK20QPlatformTextureList8geometryEi', index,
    )
    from ..QtCore import QRect
    return QRect._cuteOwning(address)

  @overload(int)
  def clipRect(self, index: int) -> QRect:
    """
    Calls Qt's 'QRect QPlatformTextureList::clipRect(int index) const'.

    Qt's own words: https://doc.qt.io/qt-6/qplatformtexturelist.html#clipRect

    Parameters
    ----------

    index : int
      Passed on as it is.

    Returns
    -------

    QRect
      A new cute QRect around the copy Qt gave back. Python owns it.
    """
    #  QRect QPlatformTextureList::clipRect(int index) const
    address = self.uglySide.call(
        'ritual_ZNK20QPlatformTextureList8clipRectEi', index,
    )
    from ..QtCore import QRect
    return QRect._cuteOwning(address)

  @overload(int)
  def flags(self, index: int) -> Flags:
    """
    Calls Qt's 'Flags QPlatformTextureList::flags(int index) const'.

    Qt's own words: https://doc.qt.io/qt-6/qplatformtexturelist.html#flags

    Parameters
    ----------

    index : int
      Passed on as it is.

    Returns
    -------

    Flags
      The value standing for the combination Qt gave back.
    """
    #  Flags QPlatformTextureList::flags(int index) const
    return QPlatformTextureList.Flags(self.uglySide.call(
        'ritual_ZNK20QPlatformTextureList5flagsEi', index,
    ))

  def isLocked(self) -> bool:
    """
    Calls Qt's 'bool QPlatformTextureList::isLocked() const'.

    Qt's own words: https://doc.qt.io/qt-6/qplatformtexturelist.html#isLocked
    """
    #  bool QPlatformTextureList::isLocked() const
    return self.uglySide.call('ritual_ZNK20QPlatformTextureList8isLockedEv')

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
    Notes what was given, for Qt's
    'QPlatformTextureList::QPlatformTextureList(QObject *parent)', which is
    called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qplatformtexturelist.html#QPlatformTextureList

    Parameters
    ----------

    parent : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.
    """
    #  QPlatformTextureList::QPlatformTextureList(QObject *parent)
    self._noteCreation(QPlatformTextureList, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN20QPlatformTextureListC1EP7QObject',
        self._addressOf(parent, 'QObject'),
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

  def d_func(self) -> Optional[int]:
    """
    Calls Qt's 'QPlatformTextureListPrivate *QPlatformTextureList::d_func()'.

    Qt's own words: https://doc.qt.io/qt-6/qplatformtexturelist.html#d_func

    Returns
    -------

    Optional[int]
      The address Qt gave back, a 'QPlatformTextureListPrivate *', as a
      number; None when Qt gave back no address.
    """
    #  QPlatformTextureListPrivate *QPlatformTextureList::d_func()
    return self.uglySide.call('ritual_ZN20QPlatformTextureList6d_funcEv')

  @overload(int)
  def source(self, index: int) -> Optional[int]:
    """
    Calls Qt's 'void *QPlatformTextureList::source(int index)'.

    Qt's own words: https://doc.qt.io/qt-6/qplatformtexturelist.html#source

    Parameters
    ----------

    index : int
      Passed on as it is.

    Returns
    -------

    Optional[int]
      The address Qt gave back, a 'void *', as a number; None when Qt gave
      back no address.
    """
    #  void *QPlatformTextureList::source(int index)
    return self.uglySide.call(
        'ritual_ZN20QPlatformTextureList6sourceEi', index,
    )

  @overload(bool)
  def lock(self, on: bool) -> None:
    """
    Calls Qt's 'void QPlatformTextureList::lock(bool on)'.

    Qt's own words: https://doc.qt.io/qt-6/qplatformtexturelist.html#lock

    Parameters
    ----------

    on : bool
      Passed on as it is.
    """
    #  void QPlatformTextureList::lock(bool on)
    self.uglySide.call('ritual_ZN20QPlatformTextureList4lockEb', on)

  @overload(object, QRhiTexture, QRect)
  @overload(object, NoneType, QRect)
  @overload(object, QRhiTexture, QRect, QRect)
  @overload(object, NoneType, QRect, QRect)
  @overload(object, QRhiTexture, QRect, QRect, Flags)
  @overload(object, NoneType, QRect, QRect, Flags)
  def appendTexture(
      self,
      source: object,
      texture: Optional[QRhiTexture],
      geometry: QRect,
      clipRect: Optional[QRect] = None,
      flags: Flags = Flags(),
  ) -> None:
    """
    Calls Qt's 'void QPlatformTextureList::appendTexture(void *source,
    QRhiTexture *texture, const QRect &geometry, const QRect &clipRect, Flags
    flags)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qplatformtexturelist.html#appendTexture

    Parameters
    ----------

    source : object
      Memory Qt writes: a writable object with the buffer protocol, as a
      bytearray, a writable memoryview or an array.array, as large as Qt
      needs: Python cannot know how much Qt writes there. Qt is handed where
      it begins. An int is taken as an address and passed on as it is, and
      None as no address.

    texture : Optional[QRhiTexture]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    geometry : QRect
      Passed on as a value: Qt reads the C++ QRect, which stays Python's own.

    clipRect : Optional[QRect]
      Passed on as a value: Qt reads the C++ QRect, which stays Python's own.
      May be left out, as in Qt: a new 'QRect()' is then passed on.

    flags : Flags
      Passed on as its number. May be left out, as in Qt: it is then Flags().
    """
    #  void QPlatformTextureList::appendTexture(void *source, QRhiTexture
    #      *texture, const QRect &geometry, const QRect &clipRect, Flags
    #      flags)
    if clipRect is None:
      from ..QtCore import QRect
      clipRect = QRect()
    source = self._memoryOf(source, None, True)
    self.uglySide.call(
        'ritual_ZN20QPlatformTextureList13appendTextureEPvP11QRhiTextureRK5'
        'QRectS5_6QFlagsINS_4FlagEE',
        source[0], self._addressOf(texture), self._valueOf(geometry),
        self._valueOf(clipRect), flags.value,
    )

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
      source: object,
      textureLeft: Optional[QRhiTexture],
      textureRight: Optional[QRhiTexture],
      geometry: QRect,
      clipRect: Optional[QRect] = None,
      flags: Flags = Flags(),
  ) -> None:
    """
    Calls Qt's 'void QPlatformTextureList::appendTexture(void *source,
    QRhiTexture *textureLeft, QRhiTexture *textureRight, const QRect
    &geometry, const QRect &clipRect, Flags flags)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qplatformtexturelist.html#appendTexture

    Parameters
    ----------

    source : object
      Memory Qt writes: a writable object with the buffer protocol, as a
      bytearray, a writable memoryview or an array.array, as large as Qt
      needs: Python cannot know how much Qt writes there. Qt is handed where
      it begins. An int is taken as an address and passed on as it is, and
      None as no address.

    textureLeft : Optional[QRhiTexture]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    textureRight : Optional[QRhiTexture]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    geometry : QRect
      Passed on as a value: Qt reads the C++ QRect, which stays Python's own.

    clipRect : Optional[QRect]
      Passed on as a value: Qt reads the C++ QRect, which stays Python's own.
      May be left out, as in Qt: a new 'QRect()' is then passed on.

    flags : Flags
      Passed on as its number. May be left out, as in Qt: it is then Flags().
    """
    #  void QPlatformTextureList::appendTexture(void *source, QRhiTexture
    #      *textureLeft, QRhiTexture *textureRight, const QRect &geometry,
    #      const QRect &clipRect, Flags flags)
    if clipRect is None:
      from ..QtCore import QRect
      clipRect = QRect()
    source = self._memoryOf(source, None, True)
    self.uglySide.call(
        'ritual_ZN20QPlatformTextureList13appendTextureEPvP11QRhiTextureS2_'
        'RK5QRectS5_6QFlagsINS_4FlagEE',
        source[0], self._addressOf(textureLeft),
        self._addressOf(textureRight), self._valueOf(geometry),
        self._valueOf(clipRect), flags.value,
    )

  def clear(self) -> None:
    """
    Calls Qt's 'void QPlatformTextureList::clear()'.

    Qt's own words: https://doc.qt.io/qt-6/qplatformtexturelist.html#clear
    """
    #  void QPlatformTextureList::clear()
    self.uglySide.call('ritual_ZN20QPlatformTextureList5clearEv')

  @overload(bool)
  def locked(self, a0: bool) -> None:
    """
    Calls Qt's 'void QPlatformTextureList::locked(bool a0)'.

    Qt's own words: https://doc.qt.io/qt-6/qplatformtexturelist.html#locked

    Parameters
    ----------

    a0 : bool
      Passed on as it is.
    """
    #  void QPlatformTextureList::locked(bool a0)
    self.uglySide.call('ritual_ZN20QPlatformTextureList6lockedEb', a0)
