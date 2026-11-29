"""
QSGRhiAtlasTexture::AtlasBase binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick/6.12.0/QtQuick/private/qsgrhiatlastexture_p.h, Qt 6.12.0. Changes
#  made here are lost.
#
#  Qt means QSGRhiAtlasTexture::AtlasBase to be private: it declares the
#  class in a header it calls private. cutienator does not care. Qt hands
#  objects of the class out all the same, and a class we are handed is a
#  class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import WAIT
from ..QtCore import QList, QObject
from . import QSGRhiAtlasTexture

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from ..QtCore import QMetaObject, QSize
  from ..QtGui import QRhi, QRhiResourceUpdateBatch, QRhiTexture
  from . import QSGDefaultRenderContext
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QRhiResourceUpdateBatch = WAIT['QRhiResourceUpdateBatch']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class AtlasBase(QObject):
  """
  The cute side of Qt's QSGRhiAtlasTexture::AtlasBase: a plain Python object
  standing in front of one C++ QSGRhiAtlasTexture::AtlasBase.

  It is built on the cute 'QObject', as Qt's QSGRhiAtlasTexture::AtlasBase is
  built on Qt's QObject, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QSGRhiAtlasTexture::AtlasBase that has a ritual and
  that Python can call so far, 10 names in all: 'metaObject', 'invalidate',
  'commitTextureOperations', 'remove', 'renderContext', 'rhi', 'texture',
  'size', 'generateTexture', 'enqueueTextureUpload'. None can be made from
  Python: one comes out of a function of another class that gives one back.
  The data members of Qt's QSGRhiAtlasTexture::AtlasBase that Python can read
  are attributes, 7 in all: 'm_rc', 'm_rhi', 'm_allocator', 'm_texture',
  'm_size', 'm_pending_uploads', 'm_allocated'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *QSGRhiAtlasTexture::AtlasBase::qt_metacast(const char *a0)':
    one of Qt's own inner workings.
  - Qt's 'int QSGRhiAtlasTexture::AtlasBase::qt_metacall(QMetaObject::Call
    a0, int a1, void **a2)': one of Qt's own inner workings.
  - Qt's 'QSGRhiAtlasTexture::AtlasBase::~AtlasBase()': the destructor:
    Python never removes a C++ QSGRhiAtlasTexture::AtlasBase.

  What has no ritual
  ------------------

  4 of the 17 functions Qt declares: 2 not a gap; 2 leans on
  'QSGRhiAtlasTexture.

  What to expect
  --------------

  - The C++ QSGRhiAtlasTexture::AtlasBase is created at the first use, not by
    'QSGRhiAtlasTexture::AtlasBase(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QSGRhiAtlasTexture::AtlasBase.
  - Qt tells when it has removed the C++ QSGRhiAtlasTexture::AtlasBase. Every
    call on the cute object, and every use of it as an argument, then raises
    'RuntimeError', and nothing reaches C++.
  - Each name of Qt's QSGRhiAtlasTexture::AtlasBase that has no cute function
    yet, '__init__', holds a function that raises 'NotImplementedError', and
    its docstring says why.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QSGRhiAtlasTexture::AtlasBase'

  #  A C++ QSGRhiAtlasTexture::AtlasBase Python makes is of a C++ class of
  #  ours, in which Python can take functions over. This ritual hands one
  #  over; see 'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QSGRhiAtlasTexture_AtlasBase'

  #  The functions Qt calls itself that QSGRhiAtlasTexture::AtlasBase is the
  #  first to declare. A class of a program built on it can write one anew,
  #  and Qt then calls that. For each name: the key C++ knows the function
  #  by, what it gives, and what it takes.
  __virtual_functions__ = {
      'generateTexture': (
          ('_ZN18QSGRhiAtlasTexture9AtlasBase15generateTextureEv',
           ('bool', 'number', ''),
           ()),
      ),
      'enqueueTextureUpload': (
          ('_ZN18QSGRhiAtlasTexture9AtlasBase20enqueueTextureUploadEPNS_11T'
           'extureBaseEP23QRhiResourceUpdateBatch',
           ('nothing', 'nothing', ''),
           (
               ('address', 'address',
                'QtQuick:QSGRhiAtlasTexture.TextureBase'),
               ('address', 'address', 'QtGui:QRhiResourceUpdateBatch'),
           )),
      ),
  }

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QSGRhiAtlasTexture::AtlasBase, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  m_rc = Field()
  m_rhi = Field()
  m_allocator = Field()
  m_texture = Field()
  m_size = Field()
  m_pending_uploads = Field()
  m_allocated = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_rc.GET
  def _getM_rc(self) -> Optional[QSGDefaultRenderContext]:
    """
    Reads Qt's data member 'QSGDefaultRenderContext *
    QSGRhiAtlasTexture::AtlasBase::m_rc'.
    """
    #  reads the data member QSGDefaultRenderContext *
    #      QSGRhiAtlasTexture::AtlasBase::m_rc
    address = self.uglySide.call(
        'ritual_get_18QSGRhiAtlasTexture9AtlasBase4m_rc',
    )
    from . import QSGDefaultRenderContext
    return QSGDefaultRenderContext._cuteAt(address)

  @m_rhi.GET
  def _getM_rhi(self) -> Optional[QRhi]:
    """
    Reads Qt's data member 'QRhi * QSGRhiAtlasTexture::AtlasBase::m_rhi'.
    """
    #  reads the data member QRhi * QSGRhiAtlasTexture::AtlasBase::m_rhi
    address = self.uglySide.call(
        'ritual_get_18QSGRhiAtlasTexture9AtlasBase5m_rhi',
    )
    from ..QtGui import QRhi
    return QRhi._cuteAt(address)

  @m_allocator.GET
  def _getM_allocator(self) -> QSGAreaAllocator:
    """
    Reads Qt's data member 'QSGAreaAllocator
    QSGRhiAtlasTexture::AtlasBase::m_allocator' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QSGRhiAtlasTexture::AtlasBase. It keeps this object alive while it is
    held.
    """
    #  reads the data member QSGAreaAllocator
    #      QSGRhiAtlasTexture::AtlasBase::m_allocator
    address = self.uglySide.call(
        'ritual_get_18QSGRhiAtlasTexture9AtlasBase11m_allocator',
    )
    from . import QSGAreaAllocator
    return QSGAreaAllocator._cuteInside(address, self)

  @m_texture.GET
  def _getM_texture(self) -> Optional[QRhiTexture]:
    """
    Reads Qt's data member 'QRhiTexture *
    QSGRhiAtlasTexture::AtlasBase::m_texture'.
    """
    #  reads the data member QRhiTexture *
    #      QSGRhiAtlasTexture::AtlasBase::m_texture
    address = self.uglySide.call(
        'ritual_get_18QSGRhiAtlasTexture9AtlasBase9m_texture',
    )
    from ..QtGui import QRhiTexture
    return QRhiTexture._cuteAt(address)

  @m_size.GET
  def _getM_size(self) -> QSize:
    """
    Reads Qt's data member 'QSize QSGRhiAtlasTexture::AtlasBase::m_size' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QSGRhiAtlasTexture::AtlasBase. It keeps this
    object alive while it is held.
    """
    #  reads the data member QSize QSGRhiAtlasTexture::AtlasBase::m_size
    address = self.uglySide.call(
        'ritual_get_18QSGRhiAtlasTexture9AtlasBase6m_size',
    )
    from ..QtCore import QSize
    return QSize._cuteInside(address, self)

  @m_pending_uploads.GET
  def _getM_pending_uploads(self) -> QList[QSGRhiAtlasTexture.TextureBase]:
    """
    Reads Qt's data member 'QList<QSGRhiAtlasTexture::TextureBase *>
    QSGRhiAtlasTexture::AtlasBase::m_pending_uploads' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QSGRhiAtlasTexture::AtlasBase. It keeps this object alive while it is
    held.
    """
    #  reads the data member QList<TextureBase *>
    #      QSGRhiAtlasTexture::AtlasBase::m_pending_uploads
    address = self.uglySide.call(
        'ritual_get_18QSGRhiAtlasTexture9AtlasBase17m_pending_uploads',
    )
    return QList[QSGRhiAtlasTexture.TextureBase]._cuteInside(address, self)

  @m_allocated.GET
  def _getM_allocated(self) -> bool:
    """
    Reads Qt's data member 'bool QSGRhiAtlasTexture::AtlasBase::m_allocated'.
    """
    #  reads the data member bool QSGRhiAtlasTexture::AtlasBase::m_allocated
    return self.uglySide.call(
        'ritual_get_18QSGRhiAtlasTexture9AtlasBase11m_allocated',
    )

  def metaObject(self) -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject
    *QSGRhiAtlasTexture::AtlasBase::metaObject() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgrhiatlastexture-atlasbase.html#metaObject

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *QSGRhiAtlasTexture::AtlasBase::metaObject() const
    address = self.uglySide.call(
        'ritual_ZNK18QSGRhiAtlasTexture9AtlasBase10metaObjectEv',
    )
    from ..QtCore import QMetaObject
    return QMetaObject._cuteAt(address)

  def renderContext(self) -> Optional[QSGDefaultRenderContext]:
    """
    Calls Qt's 'QSGDefaultRenderContext
    *QSGRhiAtlasTexture::AtlasBase::renderContext() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgrhiatlastexture-atlasbase.html#renderContext

    Returns
    -------

    Optional[QSGDefaultRenderContext]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QSGDefaultRenderContext
    #      *QSGRhiAtlasTexture::AtlasBase::renderContext() const
    address = self.uglySide.call(
        'ritual_ZNK18QSGRhiAtlasTexture9AtlasBase13renderContextEv',
    )
    from . import QSGDefaultRenderContext
    return QSGDefaultRenderContext._cuteAt(address)

  def rhi(self) -> Optional[QRhi]:
    """
    Calls Qt's 'QRhi *QSGRhiAtlasTexture::AtlasBase::rhi() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgrhiatlastexture-atlasbase.html#rhi

    Returns
    -------

    Optional[QRhi]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QRhi *QSGRhiAtlasTexture::AtlasBase::rhi() const
    address = self.uglySide.call(
        'ritual_ZNK18QSGRhiAtlasTexture9AtlasBase3rhiEv',
    )
    from ..QtGui import QRhi
    return QRhi._cuteAt(address)

  def texture(self) -> Optional[QRhiTexture]:
    """
    Calls Qt's 'QRhiTexture *QSGRhiAtlasTexture::AtlasBase::texture() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgrhiatlastexture-atlasbase.html#texture

    Returns
    -------

    Optional[QRhiTexture]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QRhiTexture *QSGRhiAtlasTexture::AtlasBase::texture() const
    address = self.uglySide.call(
        'ritual_ZNK18QSGRhiAtlasTexture9AtlasBase7textureEv',
    )
    from ..QtGui import QRhiTexture
    return QRhiTexture._cuteAt(address)

  def size(self) -> QSize:
    """
    Calls Qt's 'QSize QSGRhiAtlasTexture::AtlasBase::size() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgrhiatlastexture-atlasbase.html#size

    Returns
    -------

    QSize
      A new cute QSize around the copy Qt gave back. Python owns it.
    """
    #  QSize QSGRhiAtlasTexture::AtlasBase::size() const
    address = self.uglySide.call(
        'ritual_ZNK18QSGRhiAtlasTexture9AtlasBase4sizeEv',
    )
    from ..QtCore import QSize
    return QSize._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_rc.SET
  def _setM_rc(self, value: QSGDefaultRenderContext) -> None:
    """
    Writes Qt's data member 'QSGDefaultRenderContext *
    QSGRhiAtlasTexture::AtlasBase::m_rc'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    from . import QSGDefaultRenderContext
    if not isinstance(value, (QSGDefaultRenderContext, NoneType)):
      raise TypeException('m_rc', value, QSGDefaultRenderContext, NoneType)
    #  writes the data member QSGDefaultRenderContext *
    #      QSGRhiAtlasTexture::AtlasBase::m_rc
    self.uglySide.call(
        'ritual_set_18QSGRhiAtlasTexture9AtlasBase4m_rc',
        self._addressOf(value),
    )

  @m_rhi.SET
  def _setM_rhi(self, value: QRhi) -> None:
    """
    Writes Qt's data member 'QRhi * QSGRhiAtlasTexture::AtlasBase::m_rhi'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QRhi
    if not isinstance(value, (QRhi, NoneType)):
      raise TypeException('m_rhi', value, QRhi, NoneType)
    #  writes the data member QRhi * QSGRhiAtlasTexture::AtlasBase::m_rhi
    self.uglySide.call(
        'ritual_set_18QSGRhiAtlasTexture9AtlasBase5m_rhi',
        self._addressOf(value),
    )

  @m_allocator.SET
  def _setM_allocator(self, value: QSGAreaAllocator) -> None:
    """
    Writes Qt's data member 'QSGAreaAllocator
    QSGRhiAtlasTexture::AtlasBase::m_allocator'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from . import QSGAreaAllocator
    if not isinstance(value, QSGAreaAllocator):
      raise TypeException('m_allocator', value, QSGAreaAllocator)
    #  writes the data member QSGAreaAllocator
    #      QSGRhiAtlasTexture::AtlasBase::m_allocator
    self.uglySide.call(
        'ritual_set_18QSGRhiAtlasTexture9AtlasBase11m_allocator',
        self._valueOf(value),
    )

  @m_texture.SET
  def _setM_texture(self, value: QRhiTexture) -> None:
    """
    Writes Qt's data member 'QRhiTexture *
    QSGRhiAtlasTexture::AtlasBase::m_texture'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from ..QtGui import QRhiTexture
    if not isinstance(value, (QRhiTexture, NoneType)):
      raise TypeException('m_texture', value, QRhiTexture, NoneType)
    #  writes the data member QRhiTexture *
    #      QSGRhiAtlasTexture::AtlasBase::m_texture
    self.uglySide.call(
        'ritual_set_18QSGRhiAtlasTexture9AtlasBase9m_texture',
        self._addressOf(value),
    )

  @m_size.SET
  def _setM_size(self, value: QSize) -> None:
    """
    Writes Qt's data member 'QSize QSGRhiAtlasTexture::AtlasBase::m_size'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QSize
    if not isinstance(value, QSize):
      raise TypeException('m_size', value, QSize)
    #  writes the data member QSize QSGRhiAtlasTexture::AtlasBase::m_size
    self.uglySide.call(
        'ritual_set_18QSGRhiAtlasTexture9AtlasBase6m_size',
        self._valueOf(value),
    )

  @m_pending_uploads.SET
  def _setM_pending_uploads(
      self,
      value: QList[QSGRhiAtlasTexture.TextureBase],
  ) -> None:
    """
    Writes Qt's data member 'QList<QSGRhiAtlasTexture::TextureBase *>
    QSGRhiAtlasTexture::AtlasBase::m_pending_uploads'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList[QSGRhiAtlasTexture.TextureBase](value)
    if not isinstance(value, QList[QSGRhiAtlasTexture.TextureBase]):
      raise TypeException(
          'm_pending_uploads', value, QList[QSGRhiAtlasTexture.TextureBase])
    #  writes the data member QList<TextureBase *>
    #      QSGRhiAtlasTexture::AtlasBase::m_pending_uploads
    self.uglySide.call(
        'ritual_set_18QSGRhiAtlasTexture9AtlasBase17m_pending_uploads',
        self._valueOf(value),
    )

  @m_allocated.SET
  def _setM_allocated(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QSGRhiAtlasTexture::AtlasBase::m_allocated'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_allocated', value, bool)
    #  writes the data member bool QSGRhiAtlasTexture::AtlasBase::m_allocated
    self.uglySide.call(
        'ritual_set_18QSGRhiAtlasTexture9AtlasBase11m_allocated', value,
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
    Qt's 'QSGRhiAtlasTexture::AtlasBase::AtlasBase(QSGDefaultRenderContext
    *rc, const QSize &size)': leans on
    'QSGRhiAtlasTexture::AtlasBase::qt_metacall(QMetaObject::Call, int,
    void**)', which Qt's source does not mark for use from outside Qt and has
    no code for that could be taken.
    """
    raise NotImplementedError(
        "'QSGRhiAtlasTexture.AtlasBase.__init__' has no cute function yet. "
        "Qt's "
        "'QSGRhiAtlasTexture::AtlasBase::AtlasBase(QSGDefaultRenderContext "
        "*rc, const QSize &size)': leans on "
        "'QSGRhiAtlasTexture::AtlasBase::qt_metacall(QMetaObject::Call, "
        "int, void**)', which Qt's source does not mark for use from "
        "outside Qt and has no code for that could be taken.")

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

  def invalidate(self) -> None:
    """
    Calls Qt's 'void QSGRhiAtlasTexture::AtlasBase::invalidate()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgrhiatlastexture-atlasbase.html#invalidate
    """
    #  void QSGRhiAtlasTexture::AtlasBase::invalidate()
    self.uglySide.call(
        'ritual_ZN18QSGRhiAtlasTexture9AtlasBase10invalidateEv',
    )

  @overload(QRhiResourceUpdateBatch)
  @overload(NoneType)
  def commitTextureOperations(
      self,
      resourceUpdates: Optional[QRhiResourceUpdateBatch],
  ) -> None:
    """
    Calls Qt's 'void QSGRhiAtlasTexture::AtlasBase::commitTextureOperations(
    QRhiResourceUpdateBatch *resourceUpdates)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgrhiatlastexture-atlasbase.html

    Parameters
    ----------

    resourceUpdates : Optional[QRhiResourceUpdateBatch]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QSGRhiAtlasTexture::AtlasBase::commitTextureOperations(
    #      QRhiResourceUpdateBatch *resourceUpdates)
    self.uglySide.call(
        'ritual_ZN18QSGRhiAtlasTexture9AtlasBase23commitTextureOperationsEP'
        '23QRhiResourceUpdateBatch',
        self._addressOf(resourceUpdates),
    )

  @overload(WAIT['QSGRhiAtlasTexture.TextureBase'])
  @overload(NoneType)
  def remove(self, t: Optional[QSGRhiAtlasTexture.TextureBase]) -> None:
    """
    Calls Qt's 'void QSGRhiAtlasTexture::AtlasBase::remove(TextureBase *t)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgrhiatlastexture-atlasbase.html#remove

    Parameters
    ----------

    t : Optional[QSGRhiAtlasTexture.TextureBase]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QSGRhiAtlasTexture::AtlasBase::remove(TextureBase *t)
    self.uglySide.call(
        'ritual_ZN18QSGRhiAtlasTexture9AtlasBase6removeEPNS_11TextureBaseE',
        self._addressOf(t),
    )

  def generateTexture(self) -> bool:
    """
    Calls Qt's 'bool QSGRhiAtlasTexture::AtlasBase::generateTexture()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgrhiatlastexture-atlasbase.html#generateTexture
    """
    #  bool QSGRhiAtlasTexture::AtlasBase::generateTexture()
    return self.uglySide.call(
        'ritual_ZN18QSGRhiAtlasTexture9AtlasBase15generateTextureEv',
    )

  @overload(WAIT['QSGRhiAtlasTexture.TextureBase'], QRhiResourceUpdateBatch)
  @overload(WAIT['QSGRhiAtlasTexture.TextureBase'], NoneType)
  @overload(NoneType, QRhiResourceUpdateBatch)
  @overload(NoneType, NoneType)
  def enqueueTextureUpload(
      self,
      t: Optional[QSGRhiAtlasTexture.TextureBase],
      resourceUpdates: Optional[QRhiResourceUpdateBatch],
  ) -> None:
    """
    Calls Qt's 'void
    QSGRhiAtlasTexture::AtlasBase::enqueueTextureUpload(TextureBase *t,
    QRhiResourceUpdateBatch *resourceUpdates)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgrhiatlastexture-atlasbase.html

    Parameters
    ----------

    t : Optional[QSGRhiAtlasTexture.TextureBase]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    resourceUpdates : Optional[QRhiResourceUpdateBatch]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QSGRhiAtlasTexture::AtlasBase::enqueueTextureUpload(TextureBase
    #      *t, QRhiResourceUpdateBatch *resourceUpdates)
    self.uglySide.call(
        'ritual_ZN18QSGRhiAtlasTexture9AtlasBase20enqueueTextureUploadEPNS_'
        '11TextureBaseEP23QRhiResourceUpdateBatch',
        self._addressOf(t), self._addressOf(resourceUpdates),
    )
