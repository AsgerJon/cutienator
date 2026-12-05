"""
QSSGRenderableImage binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick3DRuntimeRender/6.12.0/QtQuick3DRuntimeRender/private/qssgrenderableimage_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means QSSGRenderableImage to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.keenum import Kee
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, CuteNum, MetaCute, WAIT
from ..occult import Rituals

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from . import QSSGRenderImage, QSSGRenderImageTexture
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QSSGRenderImage = WAIT['QSSGRenderImage']
  QSSGRenderImageTexture = WAIT['QSSGRenderImageTexture']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QSSGRenderableImage(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QSSGRenderableImage: a plain Python object standing
  in front of one C++ QSSGRenderableImage.

  C++ hands a QSSGRenderableImage around as a copy, so every C++
  QSSGRenderableImage behind a cute one is Python's own: it is removed, by
  the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's QSSGRenderableImage yet. It can be made from Python, in
  2 ways; see '__init__'. The data members of Qt's QSSGRenderableImage that
  Python can read are attributes, 4 in all: 'm_imageNode', 'm_texture',
  'm_nextImage', 'm_mapType'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QSSGRenderableImage::~QSSGRenderableImage()': the destructor:
    Python removes its C++ QSSGRenderableImage by it, and has no other use
    for it.

  What to expect
  --------------

  - The C++ QSSGRenderableImage is created at the first use, not by
    'QSSGRenderableImage(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QSSGRenderableImage back gives a copy the ritual made
    for Python, in a new cute QSSGRenderableImage.
  """

  #  The enums Qt writes inside QSSGRenderableImage, each a class in here as
  #  in C++, and the names Qt has for the combinations of its flags enums.

  class Type(CuteNum, scoped=True):
    """
    The enum 'QSSGRenderableImage::Type' of Qt, with the 19 names Qt gives in
    it. C++ keeps these names inside the enum, so the class that holds the
    enum does not have them.
    """

    Unknown = Kee[int](0)
    Diffuse = Kee[int](1)
    Opacity = Kee[int](2)
    Specular = Kee[int](3)
    Emissive = Kee[int](4)
    Bump = Kee[int](5)
    SpecularAmountMap = Kee[int](6)
    Normal = Kee[int](7)
    Translucency = Kee[int](8)
    Roughness = Kee[int](9)
    BaseColor = Kee[int](10)
    Metalness = Kee[int](11)
    Occlusion = Kee[int](12)
    Height = Kee[int](13)
    Clearcoat = Kee[int](14)
    ClearcoatRoughness = Kee[int](15)
    ClearcoatNormal = Kee[int](16)
    Transmission = Kee[int](17)
    Thickness = Kee[int](18)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QSSGRenderableImage'

  #  Qt's '~QSSGRenderableImage()'. Naming it makes this a value class:
  #  Python owns every C++ QSSGRenderableImage behind a cute one, and removes
  #  it by this ritual.
  __delete_ritual__ = 'ritual_ZN19QSSGRenderableImageD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QSSGRenderableImage, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  m_imageNode = Field()
  m_texture = Field()
  m_nextImage = Field()
  m_mapType = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_imageNode.GET
  def _getM_imageNode(self) -> Optional[QSSGRenderImage]:
    """
    Reads Qt's data member 'const QSSGRenderImage &
    QSSGRenderableImage::m_imageNode'.
    """
    #  reads the data member const QSSGRenderImage &
    #      QSSGRenderableImage::m_imageNode
    address = self.uglySide.call(
        'ritual_get_19QSSGRenderableImage11m_imageNode',
    )
    from . import QSSGRenderImage
    return QSSGRenderImage._cuteAt(address)

  @m_texture.GET
  def _getM_texture(self) -> QSSGRenderImageTexture:
    """
    Reads Qt's data member 'QSSGRenderImageTexture
    QSSGRenderableImage::m_texture' in place: what it gives stands for the
    member itself, and a change made through it changes this
    QSSGRenderableImage. It keeps this object alive while it is held.
    """
    #  reads the data member QSSGRenderImageTexture
    #      QSSGRenderableImage::m_texture
    address = self.uglySide.call(
        'ritual_get_19QSSGRenderableImage9m_texture',
    )
    from . import QSSGRenderImageTexture
    return QSSGRenderImageTexture._cuteInside(address, self)

  @m_nextImage.GET
  def _getM_nextImage(self) -> Optional[QSSGRenderableImage]:
    """
    Reads Qt's data member 'QSSGRenderableImage *
    QSSGRenderableImage::m_nextImage'.
    """
    #  reads the data member QSSGRenderableImage *
    #      QSSGRenderableImage::m_nextImage
    address = self.uglySide.call(
        'ritual_get_19QSSGRenderableImage11m_nextImage',
    )
    return QSSGRenderableImage._cuteAt(address)

  @m_mapType.GET
  def _getM_mapType(self) -> Type:
    """
    Reads Qt's data member 'QSSGRenderableImage::Type
    QSSGRenderableImage::m_mapType'.
    """
    #  reads the data member Type QSSGRenderableImage::m_mapType
    return QSSGRenderableImage.Type(self.uglySide.call(
        'ritual_get_19QSSGRenderableImage9m_mapType',
    ))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_texture.SET
  def _setM_texture(self, value: QSSGRenderImageTexture) -> None:
    """
    Writes Qt's data member 'QSSGRenderImageTexture
    QSSGRenderableImage::m_texture'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from . import QSSGRenderImageTexture
    if not isinstance(value, QSSGRenderImageTexture):
      raise TypeException('m_texture', value, QSSGRenderImageTexture)
    #  writes the data member QSSGRenderImageTexture
    #      QSSGRenderableImage::m_texture
    self.uglySide.call(
        'ritual_set_19QSSGRenderableImage9m_texture', self._valueOf(value),
    )

  @m_nextImage.SET
  def _setM_nextImage(self, value: QSSGRenderableImage) -> None:
    """
    Writes Qt's data member 'QSSGRenderableImage *
    QSSGRenderableImage::m_nextImage'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, (QSSGRenderableImage, NoneType)):
      raise TypeException(
          'm_nextImage', value, QSSGRenderableImage, NoneType)
    #  writes the data member QSSGRenderableImage *
    #      QSSGRenderableImage::m_nextImage
    self.uglySide.call(
        'ritual_set_19QSSGRenderableImage11m_nextImage',
        self._addressOf(value),
    )

  @m_mapType.SET
  def _setM_mapType(self, value: Type) -> None:
    """
    Writes Qt's data member 'QSSGRenderableImage::Type
    QSSGRenderableImage::m_mapType'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, QSSGRenderableImage.Type):
      raise TypeException('m_mapType', value, QSSGRenderableImage.Type)
    #  writes the data member Type QSSGRenderableImage::m_mapType
    self.uglySide.call(
        'ritual_set_19QSSGRenderableImage9m_mapType', value.value,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QSSGRenderableImage:
    """
    Gives a new QSSGRenderableImage made by Qt's copy constructor: a C++
    QSSGRenderableImage of its own, which Python owns, holding what this one
    holds.
    """
    return QSSGRenderableImage(self)

  def __deepcopy__(self, memo: dict) -> QSSGRenderableImage:
    """As '__copy__': C++ copies a QSSGRenderableImage whole."""
    return QSSGRenderableImage(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(Type, QSSGRenderImage, QSSGRenderImageTexture)
  def __init__(
      self,
      inMapType: Type,
      inImageNode: QSSGRenderImage,
      inTexture: QSSGRenderImageTexture,
  ) -> None:
    """
    Notes what was given, for Qt's
    'QSSGRenderableImage::QSSGRenderableImage(Type inMapType, const
    QSSGRenderImage &inImageNode, const QSSGRenderImageTexture &inTexture)',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgrenderableimage.html#QSSGRenderableImage

    Parameters
    ----------

    inMapType : Type
      Passed on as its number.

    inImageNode : QSSGRenderImage
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    inTexture : QSSGRenderImageTexture
      Passed on as a value: Qt reads the C++ QSSGRenderImageTexture, which
      stays Python's own.
    """
    #  QSSGRenderableImage::QSSGRenderableImage(Type inMapType, const
    #      QSSGRenderImage &inImageNode, const QSSGRenderImageTexture
    #      &inTexture)
    self._noteCreation(QSSGRenderableImage, lambda: Rituals.callFrom(
        'QtQuick3DRuntimeRender',
        'ritual_ZN19QSSGRenderableImageC1ENS_4TypeERK15QSSGRenderImageRK22Q'
        'SSGRenderImageTexture',
        inMapType.value, self._addressOf(inImageNode),
        self._valueOf(inTexture),
    ))

  @overload(THIS)
  def __init__(self, other: QSSGRenderableImage) -> None:
    """
    Notes what was given, for Qt's
    'QSSGRenderableImage::QSSGRenderableImage(const QSSGRenderableImage
    &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgrenderableimage.html#QSSGRenderableImage

    Parameters
    ----------

    other : QSSGRenderableImage
      Passed on as a value: Qt reads the C++ QSSGRenderableImage, which stays
      Python's own.
    """
    #  QSSGRenderableImage::QSSGRenderableImage(const QSSGRenderableImage
    #      &other)
    self._noteCreation(QSSGRenderableImage, lambda: Rituals.callFrom(
        'QtQuick3DRuntimeRender', 'ritual_ZN19QSSGRenderableImageC1ERKS_',
        self._valueOf(other),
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
