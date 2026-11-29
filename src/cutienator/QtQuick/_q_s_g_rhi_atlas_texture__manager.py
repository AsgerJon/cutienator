"""
QSGRhiAtlasTexture::Manager binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick/6.12.0/QtQuick/private/qsgrhiatlastexture_p.h, Qt 6.12.0. Changes
#  made here are lost.
#
#  Qt means QSGRhiAtlasTexture::Manager to be private: it declares the class
#  in a header it calls private. cutienator does not care. Qt hands objects
#  of the class out all the same, and a class we are handed is a class we
#  have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import WAIT
from ..QtCore import QObject

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from ..QtCore import QMetaObject

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class Manager(QObject):
  """
  The cute side of Qt's QSGRhiAtlasTexture::Manager: a plain Python object
  standing in front of one C++ QSGRhiAtlasTexture::Manager.

  It is built on the cute 'QObject', as Qt's QSGRhiAtlasTexture::Manager is
  built on Qt's QObject, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QSGRhiAtlasTexture::Manager that has a ritual and
  that Python can call so far, 2 names in all: 'metaObject', 'invalidate'.
  None can be made from Python: one comes out of a function of another class
  that gives one back. The data members of Qt's QSGRhiAtlasTexture::Manager
  that Python can read are attributes, 5 in all: 'm_rc', 'm_rhi', 'm_atlas',
  'm_atlas_size', 'm_atlas_size_limit'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *QSGRhiAtlasTexture::Manager::qt_metacast(const char *a0)':
    one of Qt's own inner workings.
  - Qt's 'int QSGRhiAtlasTexture::Manager::qt_metacall(QMetaObject::Call a0,
    int a1, void **a2)': one of Qt's own inner workings.
  - Qt's 'QSGRhiAtlasTexture::Manager::~Manager()': the destructor: Python
    never removes a C++ QSGRhiAtlasTexture::Manager.

  What has no ritual
  ------------------

  6 of the 11 functions Qt declares: 2 not a gap; 2 Qt's library has no name
  for it, and its code in Qt's source does not compile apart from its file; 2
  leans on 'QSGRhiAtlasTexture.

  What to expect
  --------------

  - The C++ QSGRhiAtlasTexture::Manager is created at the first use, not by
    'QSGRhiAtlasTexture::Manager(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QSGRhiAtlasTexture::Manager.
  - Qt tells when it has removed the C++ QSGRhiAtlasTexture::Manager. Every
    call on the cute object, and every use of it as an argument, then raises
    'RuntimeError', and nothing reaches C++.
  - Each name of Qt's QSGRhiAtlasTexture::Manager that has no cute function
    yet, '__init__', 'create', holds a function that raises
    'NotImplementedError', and its docstring says why.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QSGRhiAtlasTexture::Manager'

  #  A C++ QSGRhiAtlasTexture::Manager Python makes is of a C++ class of
  #  ours, in which Python can take functions over. This ritual hands one
  #  over; see 'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QSGRhiAtlasTexture_Manager'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QSGRhiAtlasTexture::Manager, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  m_rc = Field()
  m_rhi = Field()
  m_atlas = Field()
  m_atlas_size = Field()
  m_atlas_size_limit = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_rc.GET
  def _getM_rc(self) -> Optional[QSGDefaultRenderContext]:
    """
    Reads Qt's data member 'QSGDefaultRenderContext *
    QSGRhiAtlasTexture::Manager::m_rc'.
    """
    #  reads the data member QSGDefaultRenderContext *
    #      QSGRhiAtlasTexture::Manager::m_rc
    address = self.uglySide.call(
        'ritual_get_18QSGRhiAtlasTexture7Manager4m_rc',
    )
    from . import QSGDefaultRenderContext
    return QSGDefaultRenderContext._cuteAt(address)

  @m_rhi.GET
  def _getM_rhi(self) -> Optional[QRhi]:
    """
    Reads Qt's data member 'QRhi * QSGRhiAtlasTexture::Manager::m_rhi'.
    """
    #  reads the data member QRhi * QSGRhiAtlasTexture::Manager::m_rhi
    address = self.uglySide.call(
        'ritual_get_18QSGRhiAtlasTexture7Manager5m_rhi',
    )
    from ..QtGui import QRhi
    return QRhi._cuteAt(address)

  @m_atlas.GET
  def _getM_atlas(self) -> Optional[QSGRhiAtlasTexture.Atlas]:
    """
    Reads Qt's data member 'QSGRhiAtlasTexture::Atlas *
    QSGRhiAtlasTexture::Manager::m_atlas'.
    """
    #  reads the data member Atlas * QSGRhiAtlasTexture::Manager::m_atlas
    address = self.uglySide.call(
        'ritual_get_18QSGRhiAtlasTexture7Manager7m_atlas',
    )
    return QSGRhiAtlasTexture.Atlas._cuteAt(address)

  @m_atlas_size.GET
  def _getM_atlas_size(self) -> QSize:
    """
    Reads Qt's data member 'QSize QSGRhiAtlasTexture::Manager::m_atlas_size'
    in place: what it gives stands for the member itself, and a change made
    through it changes this QSGRhiAtlasTexture::Manager. It keeps this object
    alive while it is held.
    """
    #  reads the data member QSize QSGRhiAtlasTexture::Manager::m_atlas_size
    address = self.uglySide.call(
        'ritual_get_18QSGRhiAtlasTexture7Manager12m_atlas_size',
    )
    from ..QtCore import QSize
    return QSize._cuteInside(address, self)

  @m_atlas_size_limit.GET
  def _getM_atlas_size_limit(self) -> int:
    """
    Reads Qt's data member 'int
    QSGRhiAtlasTexture::Manager::m_atlas_size_limit'.
    """
    #  reads the data member int
    #      QSGRhiAtlasTexture::Manager::m_atlas_size_limit
    return self.uglySide.call(
        'ritual_get_18QSGRhiAtlasTexture7Manager18m_atlas_size_limit',
    )

  def metaObject(self) -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject *QSGRhiAtlasTexture::Manager::metaObject()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgrhiatlastexture-manager.html#metaObject

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *QSGRhiAtlasTexture::Manager::metaObject() const
    address = self.uglySide.call(
        'ritual_ZNK18QSGRhiAtlasTexture7Manager10metaObjectEv',
    )
    from ..QtCore import QMetaObject
    return QMetaObject._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_rc.SET
  def _setM_rc(self, value: QSGDefaultRenderContext) -> None:
    """
    Writes Qt's data member 'QSGDefaultRenderContext *
    QSGRhiAtlasTexture::Manager::m_rc'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from . import QSGDefaultRenderContext
    if not isinstance(value, (QSGDefaultRenderContext, NoneType)):
      raise TypeException('m_rc', value, QSGDefaultRenderContext, NoneType)
    #  writes the data member QSGDefaultRenderContext *
    #      QSGRhiAtlasTexture::Manager::m_rc
    self.uglySide.call(
        'ritual_set_18QSGRhiAtlasTexture7Manager4m_rc',
        self._addressOf(value),
    )

  @m_rhi.SET
  def _setM_rhi(self, value: QRhi) -> None:
    """
    Writes Qt's data member 'QRhi * QSGRhiAtlasTexture::Manager::m_rhi'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QRhi
    if not isinstance(value, (QRhi, NoneType)):
      raise TypeException('m_rhi', value, QRhi, NoneType)
    #  writes the data member QRhi * QSGRhiAtlasTexture::Manager::m_rhi
    self.uglySide.call(
        'ritual_set_18QSGRhiAtlasTexture7Manager5m_rhi',
        self._addressOf(value),
    )

  @m_atlas.SET
  def _setM_atlas(self, value: QSGRhiAtlasTexture.Atlas) -> None:
    """
    Writes Qt's data member 'QSGRhiAtlasTexture::Atlas *
    QSGRhiAtlasTexture::Manager::m_atlas'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    if not isinstance(value, (QSGRhiAtlasTexture.Atlas, NoneType)):
      raise TypeException(
          'm_atlas', value, QSGRhiAtlasTexture.Atlas, NoneType)
    #  writes the data member Atlas * QSGRhiAtlasTexture::Manager::m_atlas
    self.uglySide.call(
        'ritual_set_18QSGRhiAtlasTexture7Manager7m_atlas',
        self._addressOf(value),
    )

  @m_atlas_size.SET
  def _setM_atlas_size(self, value: QSize) -> None:
    """
    Writes Qt's data member 'QSize
    QSGRhiAtlasTexture::Manager::m_atlas_size'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from ..QtCore import QSize
    if not isinstance(value, QSize):
      raise TypeException('m_atlas_size', value, QSize)
    #  writes the data member QSize QSGRhiAtlasTexture::Manager::m_atlas_size
    self.uglySide.call(
        'ritual_set_18QSGRhiAtlasTexture7Manager12m_atlas_size',
        self._valueOf(value),
    )

  @m_atlas_size_limit.SET
  def _setM_atlas_size_limit(self, value: int) -> None:
    """
    Writes Qt's data member 'int
    QSGRhiAtlasTexture::Manager::m_atlas_size_limit'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_atlas_size_limit', value, int)
    #  writes the data member int
    #      QSGRhiAtlasTexture::Manager::m_atlas_size_limit
    self.uglySide.call(
        'ritual_set_18QSGRhiAtlasTexture7Manager18m_atlas_size_limit', value,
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
    Qt's 'QSGRhiAtlasTexture::Manager::Manager(QSGDefaultRenderContext *rc,
    const QSize &surfacePixelSize, QSurface *maybeSurface)': Qt's library has
    no name for it, and its code in Qt's source does not compile apart from
    its file: use of undeclared identifier 'qt_sg_envInt'.
    """
    raise NotImplementedError(
        "'QSGRhiAtlasTexture.Manager.__init__' has no cute function yet. "
        "Qt's 'QSGRhiAtlasTexture::Manager::Manager(QSGDefaultRenderContext "
        "*rc, const QSize &surfacePixelSize, QSurface *maybeSurface)': Qt's "
        "library has no name for it, and its code in Qt's source does not "
        "compile apart from its file: use of undeclared identifier "
        "'qt_sg_envInt'.")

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
    Calls Qt's 'void QSGRhiAtlasTexture::Manager::invalidate()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgrhiatlastexture-manager.html#invalidate
    """
    #  void QSGRhiAtlasTexture::Manager::invalidate()
    self.uglySide.call('ritual_ZN18QSGRhiAtlasTexture7Manager10invalidateEv')

  @staticmethod
  def create(*__, **_) -> Never:
    """
    - Qt's 'QSGTexture *QSGRhiAtlasTexture::Manager::create(const
      QSGCompressedTextureFactory *factory)': Qt's library has no name for
      it, and its code in Qt's source does not compile apart from its file:
      use of undeclared identifier 'qsgEnableCompressedAtlas'.
    - Qt's 'QSGTexture *QSGRhiAtlasTexture::Manager::create(const QImage
      &image, bool hasAlphaChannel)': leans on
      'QSGRhiAtlasTexture::Atlas::Atlas(QSGDefaultRenderContext*, QSize
      const&)', which Qt's source does not mark for use from outside Qt and
      has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QSGRhiAtlasTexture.Manager.create' has no cute function yet. Qt's "
        "'QSGTexture *QSGRhiAtlasTexture::Manager::create(const "
        "QSGCompressedTextureFactory *factory)': Qt's library has no name "
        "for it, and its code in Qt's source does not compile apart from "
        "its file: use of undeclared identifier 'qsgEnableCompressedAtlas'. "
        "Qt's 'QSGTexture *QSGRhiAtlasTexture::Manager::create(const QImage "
        "&image, bool hasAlphaChannel)': leans on "
        "'QSGRhiAtlasTexture::Atlas::Atlas(QSGDefaultRenderContext*, QSize "
        "const&)', which Qt's source does not mark for use from outside Qt "
        "and has no code for that could be taken.")
