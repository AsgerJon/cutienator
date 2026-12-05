"""
QSGPlainTexture binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick/6.12.0/QtQuick/private/qsgplaintexture_p.h, Qt 6.12.0. Changes
#  made here are lost.
#
#  Qt means QSGPlainTexture to be private: it declares the class in a header
#  it calls private. cutienator does not care. Qt hands objects of the class
#  out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, WAIT
from ..occult import Rituals
from ..QtCore import QList
from . import QQuickWindow, QQuickWindowPrivate, QSGTexture

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QMetaObject, QSize
  from ..QtGui import QImage, QRhi, QRhiResourceUpdateBatch, QRhiTexture
  from . import QSGPlainTexturePrivate
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QImage = WAIT['QImage']
  QRhi = WAIT['QRhi']
  QRhiResourceUpdateBatch = WAIT['QRhiResourceUpdateBatch']
  QRhiTexture = WAIT['QRhiTexture']
  QSGPlainTexturePrivate = WAIT['QSGPlainTexturePrivate']
  QSize = WAIT['QSize']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QSGPlainTexture(QSGTexture):
  """
  The cute side of Qt's QSGPlainTexture: a plain Python object standing in
  front of one C++ QSGPlainTexture.

  It is built on the cute 'QSGTexture', as Qt's QSGPlainTexture is built on
  Qt's QSGTexture, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QSGPlainTexture that has a ritual and that Python
  can call so far, 18 names in all: 'metaObject', 'tr', 'd_func',
  'setOwnsTexture', 'ownsTexture', 'setTextureSize', 'textureSize',
  'setHasAlphaChannel', 'hasAlphaChannel', 'hasMipmaps', 'setImage', 'image',
  'comparisonKey', 'rhiTexture', 'commitTextureOperations', 'setTexture',
  'setTextureFromNativeTexture', 'fromImage'. It can be made from Python, in
  2 ways; see '__init__'. The data members of Qt's QSGPlainTexture that
  Python can read are attributes, 11 in all: 'm_image', 'm_texture_size',
  'm_texture_rect', 'm_texture', 'm_has_alpha', 'm_dirty_texture',
  'm_dirty_bind_options', 'm_owns_texture', 'm_mipmaps_generated',
  'm_retain_image', 'm_mipmap_warned'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *QSGPlainTexture::qt_metacast(const char *a0)': one of Qt's
    own inner workings.
  - Qt's 'int QSGPlainTexture::qt_metacall(QMetaObject::Call a0, int a1, void
    **a2)': one of Qt's own inner workings.
  - Qt's 'const QSGPlainTexturePrivate *QSGPlainTexture::d_func() const':
    takes in Python what 'QSGPlainTexturePrivate *QSGPlainTexture::d_func()'
    takes.
  - Qt's 'QSGPlainTexture::~QSGPlainTexture()': the destructor: Python never
    removes a C++ QSGPlainTexture.

  What has no ritual
  ------------------

  2 of the 26 functions Qt declares: 2 not a gap.

  What to expect
  --------------

  - The C++ QSGPlainTexture is created at the first use, not by
    'QSGPlainTexture(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QSGPlainTexture.
  - Qt tells when it has removed the C++ QSGPlainTexture. Every call on the
    cute object, and every use of it as an argument, then raises
    'RuntimeError', and nothing reaches C++.
  """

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
    Calls Qt's 'QString QSGPlainTexture::tr(const char *s, const char *c, int
    n)'.

    Qt's own words: https://doc.qt.io/qt-6/qsgplaintexture.html#tr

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
    #  QString QSGPlainTexture::tr(const char *s, const char *c, int n)
    return Rituals.callFrom(
        'QtQuick', 'ritual_ZN15QSGPlainTexture2trEPKcS1_i',
        CuteMixin._bytesOf(s), CuteMixin._bytesOf(c), n,
    )

  @staticmethod
  @overload(QImage)
  def fromImage(image: QImage) -> Optional[QSGPlainTexture]:
    """
    Calls Qt's 'QSGPlainTexture *QSGPlainTexture::fromImage(const QImage
    &image)'.

    Qt's own words: https://doc.qt.io/qt-6/qsgplaintexture.html#fromImage

    Parameters
    ----------

    image : QImage
      Passed on as a value: Qt reads the C++ QImage, which stays Python's
      own.

    Returns
    -------

    Optional[QSGPlainTexture]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QSGPlainTexture *QSGPlainTexture::fromImage(const QImage &image)
    address = Rituals.callFrom(
        'QtQuick', 'ritual_ZN15QSGPlainTexture9fromImageERK6QImage',
        CuteMixin._valueOf(image),
    )
    return QSGPlainTexture._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QSGPlainTexture'

  #  What C++ makes a QSGPlainTexture of, unasked, where a QSGPlainTexture is
  #  taken: the one argument of each constructor Qt does not declare
  #  'explicit'. A call given one of these where a QSGPlainTexture is taken
  #  makes one of it; see 'CuteSpace'.
  __implicit_from__ = ('QSGPlainTexturePrivate',)

  #  A C++ QSGPlainTexture Python makes is of a Cute++ class, in which Python
  #  can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QSGPlainTexture'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QSGPlainTexture, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  m_image = Field()
  m_texture_size = Field()
  m_texture_rect = Field()
  m_texture = Field()
  m_has_alpha = Field()
  m_dirty_texture = Field()
  m_dirty_bind_options = Field()
  m_owns_texture = Field()
  m_mipmaps_generated = Field()
  m_retain_image = Field()
  m_mipmap_warned = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_image.GET
  def _getM_image(self) -> QImage:
    """
    Reads Qt's data member 'QImage QSGPlainTexture::m_image' in place: what
    it gives stands for the member itself, and a change made through it
    changes this QSGPlainTexture. It keeps this object alive while it is
    held.
    """
    #  reads the data member QImage QSGPlainTexture::m_image
    address = self.uglySide.call('ritual_get_15QSGPlainTexture7m_image')
    from ..QtGui import QImage
    return QImage._cuteInside(address, self)

  @m_texture_size.GET
  def _getM_texture_size(self) -> QSize:
    """
    Reads Qt's data member 'QSize QSGPlainTexture::m_texture_size' in place:
    what it gives stands for the member itself, and a change made through it
    changes this QSGPlainTexture. It keeps this object alive while it is
    held.
    """
    #  reads the data member QSize QSGPlainTexture::m_texture_size
    address = self.uglySide.call(
        'ritual_get_15QSGPlainTexture14m_texture_size',
    )
    from ..QtCore import QSize
    return QSize._cuteInside(address, self)

  @m_texture_rect.GET
  def _getM_texture_rect(self) -> QRectF:
    """
    Reads Qt's data member 'QRectF QSGPlainTexture::m_texture_rect' in place:
    what it gives stands for the member itself, and a change made through it
    changes this QSGPlainTexture. It keeps this object alive while it is
    held.
    """
    #  reads the data member QRectF QSGPlainTexture::m_texture_rect
    address = self.uglySide.call(
        'ritual_get_15QSGPlainTexture14m_texture_rect',
    )
    from ..QtCore import QRectF
    return QRectF._cuteInside(address, self)

  @m_texture.GET
  def _getM_texture(self) -> Optional[QRhiTexture]:
    """
    Reads Qt's data member 'QRhiTexture * QSGPlainTexture::m_texture'.
    """
    #  reads the data member QRhiTexture * QSGPlainTexture::m_texture
    address = self.uglySide.call('ritual_get_15QSGPlainTexture9m_texture')
    from ..QtGui import QRhiTexture
    return QRhiTexture._cuteAt(address)

  @m_has_alpha.GET
  def _getM_has_alpha(self) -> int:
    """
    Reads Qt's data member 'uint QSGPlainTexture::m_has_alpha'.
    """
    #  reads the data member uint QSGPlainTexture::m_has_alpha
    return self.uglySide.call('ritual_get_15QSGPlainTexture11m_has_alpha')

  @m_dirty_texture.GET
  def _getM_dirty_texture(self) -> int:
    """
    Reads Qt's data member 'uint QSGPlainTexture::m_dirty_texture'.
    """
    #  reads the data member uint QSGPlainTexture::m_dirty_texture
    return self.uglySide.call(
        'ritual_get_15QSGPlainTexture15m_dirty_texture',
    )

  @m_dirty_bind_options.GET
  def _getM_dirty_bind_options(self) -> int:
    """
    Reads Qt's data member 'uint QSGPlainTexture::m_dirty_bind_options'.
    """
    #  reads the data member uint QSGPlainTexture::m_dirty_bind_options
    return self.uglySide.call(
        'ritual_get_15QSGPlainTexture20m_dirty_bind_options',
    )

  @m_owns_texture.GET
  def _getM_owns_texture(self) -> int:
    """
    Reads Qt's data member 'uint QSGPlainTexture::m_owns_texture'.
    """
    #  reads the data member uint QSGPlainTexture::m_owns_texture
    return self.uglySide.call('ritual_get_15QSGPlainTexture14m_owns_texture')

  @m_mipmaps_generated.GET
  def _getM_mipmaps_generated(self) -> int:
    """
    Reads Qt's data member 'uint QSGPlainTexture::m_mipmaps_generated'.
    """
    #  reads the data member uint QSGPlainTexture::m_mipmaps_generated
    return self.uglySide.call(
        'ritual_get_15QSGPlainTexture19m_mipmaps_generated',
    )

  @m_retain_image.GET
  def _getM_retain_image(self) -> int:
    """
    Reads Qt's data member 'uint QSGPlainTexture::m_retain_image'.
    """
    #  reads the data member uint QSGPlainTexture::m_retain_image
    return self.uglySide.call('ritual_get_15QSGPlainTexture14m_retain_image')

  @m_mipmap_warned.GET
  def _getM_mipmap_warned(self) -> int:
    """
    Reads Qt's data member 'uint QSGPlainTexture::m_mipmap_warned'.
    """
    #  reads the data member uint QSGPlainTexture::m_mipmap_warned
    return self.uglySide.call(
        'ritual_get_15QSGPlainTexture15m_mipmap_warned',
    )

  def metaObject(self) -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject *QSGPlainTexture::metaObject() const'.

    Qt's own words: https://doc.qt.io/qt-6/qsgplaintexture.html#metaObject

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *QSGPlainTexture::metaObject() const
    address = self.uglySide.call('ritual_ZNK15QSGPlainTexture10metaObjectEv')
    from ..QtCore import QMetaObject
    return QMetaObject._cuteAt(address)

  def ownsTexture(self) -> bool:
    """
    Calls Qt's 'bool QSGPlainTexture::ownsTexture() const'.

    Qt's own words: https://doc.qt.io/qt-6/qsgplaintexture.html#ownsTexture
    """
    #  bool QSGPlainTexture::ownsTexture() const
    return self.uglySide.call('ritual_ZNK15QSGPlainTexture11ownsTextureEv')

  def textureSize(self) -> QSize:
    """
    Calls Qt's 'QSize QSGPlainTexture::textureSize() const'.

    Qt's own words: https://doc.qt.io/qt-6/qsgplaintexture.html#textureSize

    Returns
    -------

    QSize
      A new cute QSize around the copy Qt gave back. Python owns it.
    """
    #  QSize QSGPlainTexture::textureSize() const
    ritual = 'ritual_ZNK15QSGPlainTexture11textureSizeEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK15QSGPlainTexture11textureSizeEv'
    address = self.uglySide.call(ritual)
    from ..QtCore import QSize
    return QSize._cuteOwning(address)

  def hasAlphaChannel(self) -> bool:
    """
    Calls Qt's 'bool QSGPlainTexture::hasAlphaChannel() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgplaintexture.html#hasAlphaChannel
    """
    #  bool QSGPlainTexture::hasAlphaChannel() const
    ritual = 'ritual_ZNK15QSGPlainTexture15hasAlphaChannelEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK15QSGPlainTexture15hasAlphaChannelEv'
    return self.uglySide.call(ritual)

  def hasMipmaps(self) -> bool:
    """
    Calls Qt's 'bool QSGPlainTexture::hasMipmaps() const'.

    Qt's own words: https://doc.qt.io/qt-6/qsgplaintexture.html#hasMipmaps
    """
    #  bool QSGPlainTexture::hasMipmaps() const
    ritual = 'ritual_ZNK15QSGPlainTexture10hasMipmapsEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK15QSGPlainTexture10hasMipmapsEv'
    return self.uglySide.call(ritual)

  def comparisonKey(self) -> int:
    """
    Calls Qt's 'qint64 QSGPlainTexture::comparisonKey() const'.

    Qt's own words: https://doc.qt.io/qt-6/qsgplaintexture.html#comparisonKey
    """
    #  qint64 QSGPlainTexture::comparisonKey() const
    ritual = 'ritual_ZNK15QSGPlainTexture13comparisonKeyEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK15QSGPlainTexture13comparisonKeyEv'
    return self.uglySide.call(ritual)

  def rhiTexture(self) -> Optional[QRhiTexture]:
    """
    Calls Qt's 'QRhiTexture *QSGPlainTexture::rhiTexture() const'.

    Qt's own words: https://doc.qt.io/qt-6/qsgplaintexture.html#rhiTexture

    Returns
    -------

    Optional[QRhiTexture]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QRhiTexture *QSGPlainTexture::rhiTexture() const
    ritual = 'ritual_ZNK15QSGPlainTexture10rhiTextureEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK15QSGPlainTexture10rhiTextureEv'
    address = self.uglySide.call(ritual)
    from ..QtGui import QRhiTexture
    return QRhiTexture._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_image.SET
  def _setM_image(self, value: QImage) -> None:
    """
    Writes Qt's data member 'QImage QSGPlainTexture::m_image'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QImage
    if not isinstance(value, QImage):
      raise TypeException('m_image', value, QImage)
    #  writes the data member QImage QSGPlainTexture::m_image
    self.uglySide.call(
        'ritual_set_15QSGPlainTexture7m_image', self._valueOf(value),
    )

  @m_texture_size.SET
  def _setM_texture_size(self, value: QSize) -> None:
    """
    Writes Qt's data member 'QSize QSGPlainTexture::m_texture_size'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QSize
    if not isinstance(value, QSize):
      raise TypeException('m_texture_size', value, QSize)
    #  writes the data member QSize QSGPlainTexture::m_texture_size
    self.uglySide.call(
        'ritual_set_15QSGPlainTexture14m_texture_size', self._valueOf(value),
    )

  @m_texture_rect.SET
  def _setM_texture_rect(self, value: QRectF) -> None:
    """
    Writes Qt's data member 'QRectF QSGPlainTexture::m_texture_rect'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QRectF
    if not isinstance(value, QRectF):
      raise TypeException('m_texture_rect', value, QRectF)
    #  writes the data member QRectF QSGPlainTexture::m_texture_rect
    self.uglySide.call(
        'ritual_set_15QSGPlainTexture14m_texture_rect', self._valueOf(value),
    )

  @m_texture.SET
  def _setM_texture(self, value: QRhiTexture) -> None:
    """
    Writes Qt's data member 'QRhiTexture * QSGPlainTexture::m_texture'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QRhiTexture
    if not isinstance(value, (QRhiTexture, NoneType)):
      raise TypeException('m_texture', value, QRhiTexture, NoneType)
    #  writes the data member QRhiTexture * QSGPlainTexture::m_texture
    self.uglySide.call(
        'ritual_set_15QSGPlainTexture9m_texture', self._addressOf(value),
    )

  @m_has_alpha.SET
  def _setM_has_alpha(self, value: int) -> None:
    """
    Writes Qt's data member 'uint QSGPlainTexture::m_has_alpha'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_has_alpha', value, int)
    #  writes the data member uint QSGPlainTexture::m_has_alpha
    self.uglySide.call('ritual_set_15QSGPlainTexture11m_has_alpha', value)

  @m_dirty_texture.SET
  def _setM_dirty_texture(self, value: int) -> None:
    """
    Writes Qt's data member 'uint QSGPlainTexture::m_dirty_texture'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_dirty_texture', value, int)
    #  writes the data member uint QSGPlainTexture::m_dirty_texture
    self.uglySide.call(
        'ritual_set_15QSGPlainTexture15m_dirty_texture', value,
    )

  @m_dirty_bind_options.SET
  def _setM_dirty_bind_options(self, value: int) -> None:
    """
    Writes Qt's data member 'uint QSGPlainTexture::m_dirty_bind_options'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_dirty_bind_options', value, int)
    #  writes the data member uint QSGPlainTexture::m_dirty_bind_options
    self.uglySide.call(
        'ritual_set_15QSGPlainTexture20m_dirty_bind_options', value,
    )

  @m_owns_texture.SET
  def _setM_owns_texture(self, value: int) -> None:
    """
    Writes Qt's data member 'uint QSGPlainTexture::m_owns_texture'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_owns_texture', value, int)
    #  writes the data member uint QSGPlainTexture::m_owns_texture
    self.uglySide.call('ritual_set_15QSGPlainTexture14m_owns_texture', value)

  @m_mipmaps_generated.SET
  def _setM_mipmaps_generated(self, value: int) -> None:
    """
    Writes Qt's data member 'uint QSGPlainTexture::m_mipmaps_generated'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_mipmaps_generated', value, int)
    #  writes the data member uint QSGPlainTexture::m_mipmaps_generated
    self.uglySide.call(
        'ritual_set_15QSGPlainTexture19m_mipmaps_generated', value,
    )

  @m_retain_image.SET
  def _setM_retain_image(self, value: int) -> None:
    """
    Writes Qt's data member 'uint QSGPlainTexture::m_retain_image'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_retain_image', value, int)
    #  writes the data member uint QSGPlainTexture::m_retain_image
    self.uglySide.call('ritual_set_15QSGPlainTexture14m_retain_image', value)

  @m_mipmap_warned.SET
  def _setM_mipmap_warned(self, value: int) -> None:
    """
    Writes Qt's data member 'uint QSGPlainTexture::m_mipmap_warned'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_mipmap_warned', value, int)
    #  writes the data member uint QSGPlainTexture::m_mipmap_warned
    self.uglySide.call(
        'ritual_set_15QSGPlainTexture15m_mipmap_warned', value,
    )

  @overload(bool)
  def setOwnsTexture(self, owns: bool) -> None:
    """
    Calls Qt's 'void QSGPlainTexture::setOwnsTexture(bool owns)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgplaintexture.html#setOwnsTexture

    Parameters
    ----------

    owns : bool
      Passed on as it is.
    """
    #  void QSGPlainTexture::setOwnsTexture(bool owns)
    self.uglySide.call('ritual_ZN15QSGPlainTexture14setOwnsTextureEb', owns)

  @overload(QSize)
  def setTextureSize(self, size: QSize) -> None:
    """
    Calls Qt's 'void QSGPlainTexture::setTextureSize(const QSize &size)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgplaintexture.html#setTextureSize

    Parameters
    ----------

    size : QSize
      Passed on as a value: Qt reads the C++ QSize, which stays Python's own.
    """
    #  void QSGPlainTexture::setTextureSize(const QSize &size)
    self.uglySide.call(
        'ritual_ZN15QSGPlainTexture14setTextureSizeERK5QSize',
        self._valueOf(size),
    )

  @overload(bool)
  def setHasAlphaChannel(self, alpha: bool) -> None:
    """
    Calls Qt's 'void QSGPlainTexture::setHasAlphaChannel(bool alpha)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgplaintexture.html#setHasAlphaChannel

    Parameters
    ----------

    alpha : bool
      Passed on as it is.
    """
    #  void QSGPlainTexture::setHasAlphaChannel(bool alpha)
    self.uglySide.call(
        'ritual_ZN15QSGPlainTexture18setHasAlphaChannelEb', alpha,
    )

  @overload(QImage)
  def setImage(self, image: QImage) -> None:
    """
    Calls Qt's 'void QSGPlainTexture::setImage(const QImage &image)'.

    Qt's own words: https://doc.qt.io/qt-6/qsgplaintexture.html#setImage

    Parameters
    ----------

    image : QImage
      Passed on as a value: Qt reads the C++ QImage, which stays Python's
      own.
    """
    #  void QSGPlainTexture::setImage(const QImage &image)
    self.uglySide.call(
        'ritual_ZN15QSGPlainTexture8setImageERK6QImage',
        self._valueOf(image),
    )

  @overload(QRhiTexture)
  @overload(NoneType)
  def setTexture(self, texture: Optional[QRhiTexture]) -> None:
    """
    Calls Qt's 'void QSGPlainTexture::setTexture(QRhiTexture *texture)'.

    Qt's own words: https://doc.qt.io/qt-6/qsgplaintexture.html#setTexture

    Parameters
    ----------

    texture : Optional[QRhiTexture]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QSGPlainTexture::setTexture(QRhiTexture *texture)
    self.uglySide.call(
        'ritual_ZN15QSGPlainTexture10setTextureEP11QRhiTexture',
        self._addressOf(texture),
    )

  @overload(
      QRhi, int, int, int, QSize, QQuickWindow.CreateTextureOptions,
      QQuickWindowPrivate.TextureFromNativeTextureFlags,
  )
  @overload(
      NoneType, int, int, int, QSize, QQuickWindow.CreateTextureOptions,
      QQuickWindowPrivate.TextureFromNativeTextureFlags,
  )
  def setTextureFromNativeTexture(
      self,
      rhi: Optional[QRhi],
      nativeObjectHandle: int,
      nativeLayoutOrState: int,
      nativeFormat: int,
      size: QSize,
      options: QQuickWindow.CreateTextureOptions,
      flags: QQuickWindowPrivate.TextureFromNativeTextureFlags,
  ) -> None:
    """
    Calls Qt's 'void QSGPlainTexture::setTextureFromNativeTexture(QRhi *rhi,
    quint64 nativeObjectHandle, int nativeLayoutOrState, uint nativeFormat,
    const QSize &size, QQuickWindow::CreateTextureOptions options,
    QQuickWindowPrivate::TextureFromNativeTextureFlags flags)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgplaintexture.html#setTextureFromNativeTexture

    Parameters
    ----------

    rhi : Optional[QRhi]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    nativeObjectHandle : int
      Passed on as it is.

    nativeLayoutOrState : int
      Passed on as it is.

    nativeFormat : int
      Passed on as it is.

    size : QSize
      Passed on as a value: Qt reads the C++ QSize, which stays Python's own.

    options : QQuickWindow.CreateTextureOptions
      Passed on as its number.

    flags : QQuickWindowPrivate.TextureFromNativeTextureFlags
      Passed on as its number.
    """
    #  void QSGPlainTexture::setTextureFromNativeTexture(QRhi *rhi, quint64
    #      nativeObjectHandle, int nativeLayoutOrState, uint nativeFormat,
    #      const QSize &size, QQuickWindow::CreateTextureOptions options,
    #      QQuickWindowPrivate::TextureFromNativeTextureFlags flags)
    self.uglySide.call(
        'ritual_ZN15QSGPlainTexture27setTextureFromNativeTextureEP4QRhiyijR'
        'K5QSize6QFlagsIN12QQuickWindow19CreateTextureOptionEES5_IN19QQuick'
        'WindowPrivate28TextureFromNativeTextureFlagEE',
        self._addressOf(rhi), nativeObjectHandle, nativeLayoutOrState,
        nativeFormat, self._valueOf(size), options.value, flags.value,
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

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'QSGPlainTexture::QSGPlainTexture()',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgplaintexture.html#QSGPlainTexture
    """
    #  QSGPlainTexture::QSGPlainTexture()
    self._noteCreation(QSGPlainTexture, lambda: Rituals.callFrom(
        'QtQuick', 'ritual_ZN15QSGPlainTextureC1Ev',
    ))

  @overload(QSGPlainTexturePrivate)
  def __init__(self, dd: QSGPlainTexturePrivate) -> None:
    """
    Notes what was given, for Qt's
    'QSGPlainTexture::QSGPlainTexture(QSGPlainTexturePrivate &dd)', which is
    called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgplaintexture.html#QSGPlainTexture

    Parameters
    ----------

    dd : QSGPlainTexturePrivate
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.
    """
    #  QSGPlainTexture::QSGPlainTexture(QSGPlainTexturePrivate &dd)
    self._noteCreation(QSGPlainTexture, lambda: Rituals.callFrom(
        'QtQuick', 'ritual_ZN15QSGPlainTextureC1ER22QSGPlainTexturePrivate',
        self._addressOf(dd),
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

  def d_func(self) -> Optional[QSGPlainTexturePrivate]:
    """
    Calls Qt's 'QSGPlainTexturePrivate *QSGPlainTexture::d_func()'.

    Qt's own words: https://doc.qt.io/qt-6/qsgplaintexture.html#d_func

    Returns
    -------

    Optional[QSGPlainTexturePrivate]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QSGPlainTexturePrivate *QSGPlainTexture::d_func()
    address = self.uglySide.call('ritual_ZN15QSGPlainTexture6d_funcEv')
    from . import QSGPlainTexturePrivate
    return QSGPlainTexturePrivate._cuteAt(address)

  def image(self) -> QImage:
    """
    Calls Qt's 'const QImage &QSGPlainTexture::image()'.

    Qt's own words: https://doc.qt.io/qt-6/qsgplaintexture.html#image

    Returns
    -------

    QImage
      A new cute QImage around the copy Qt gave back. Python owns it.
    """
    #  const QImage &QSGPlainTexture::image()
    address = self.uglySide.call('ritual_ZN15QSGPlainTexture5imageEv')
    from ..QtGui import QImage
    return QImage._cuteOwning(address)

  @overload(QRhi, QRhiResourceUpdateBatch)
  @overload(QRhi, NoneType)
  @overload(NoneType, QRhiResourceUpdateBatch)
  @overload(NoneType, NoneType)
  def commitTextureOperations(
      self,
      rhi: Optional[QRhi],
      resourceUpdates: Optional[QRhiResourceUpdateBatch],
  ) -> None:
    """
    Calls Qt's 'void QSGPlainTexture::commitTextureOperations(QRhi *rhi,
    QRhiResourceUpdateBatch *resourceUpdates)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgplaintexture.html#commitTextureOperations

    Parameters
    ----------

    rhi : Optional[QRhi]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    resourceUpdates : Optional[QRhiResourceUpdateBatch]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QSGPlainTexture::commitTextureOperations(QRhi *rhi,
    #      QRhiResourceUpdateBatch *resourceUpdates)
    ritual = (
        'ritual_ZN15QSGPlainTexture23commitTextureOperationsEP4QRhiP23QRhiR'
        'esourceUpdateBatch')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN15QSGPlainTexture23commitTextureOperationsEP4QRhiP2'
          '3QRhiResourceUpdateBatch')
    self.uglySide.call(
        ritual, self._addressOf(rhi), self._addressOf(resourceUpdates),
    )


#  Qt's 'QList<QSGPlainTexture *>': the list of QSGPlainTexture, which
#  'QList[QSGPlainTexture]' gives. It is made here, so that there is one as
#  soon as there can be a QSGPlainTexture.
QList.createSpecialization(
    QSGPlainTexture, 'address',
    make='ritual_list_make_QSGPlainTexture_ptr',
    add='ritual_list_add_QSGPlainTexture_ptr',
    size='ritual_list_size_QSGPlainTexture_ptr',
    at='ritual_list_at_QSGPlainTexture_ptr',
    drop='ritual_list_drop_QSGPlainTexture_ptr',
)
