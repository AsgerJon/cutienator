"""
Qt3DExtras::QTextureAtlasGenerator binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  Qt3DExtras/6.12.0/Qt3DExtras/private/qtextureatlas_p_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means Qt3DExtras::QTextureAtlasGenerator to be private: it declares the
#  class in a header it calls private. cutienator does not care. Qt hands
#  objects of the class out all the same, and a class we are handed is a
#  class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import WAIT
from ..occult import Rituals
from ..QtOpenGL import QOpenGLTexture
from ..Qt3DRender import Qt3DRender
from . import Qt3DExtras

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QTextureAtlasGenerator(Qt3DRender.QTextureGenerator):
  """
  The cute side of Qt's Qt3DExtras::QTextureAtlasGenerator: a plain Python
  object standing in front of one C++ Qt3DExtras::QTextureAtlasGenerator.

  It is built on the cute 'Qt3DRender::QTextureGenerator', as Qt's
  Qt3DExtras::QTextureAtlasGenerator is built on Qt's
  Qt3DRender::QTextureGenerator, and has everything that class has.

  What exists
  -----------

  Every function of Qt's Qt3DExtras::QTextureAtlasGenerator that has a ritual
  and that Python can call so far, 3 names in all: '__call__', '__eq__',
  'id'. It can be made from Python, in 1 way; see '__init__'. The data
  members of Qt's Qt3DExtras::QTextureAtlasGenerator that Python can read are
  attributes, 5 in all: 'm_data', 'm_format', 'm_pixelFormat',
  'm_generation', 'm_atlasId'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'Qt3DExtras::QTextureAtlasGenerator::~QTextureAtlasGenerator()': the
    destructor: Python never removes a C++
    Qt3DExtras::QTextureAtlasGenerator.
  - Qt's 'writes the data member QTextureAtlasDataPtr
    Qt3DExtras::QTextureAtlasGenerator::m_data': a data member of a type
    Python has no way to hand over yet.

  What to expect
  --------------

  - The C++ Qt3DExtras::QTextureAtlasGenerator is created at the first use,
    not by 'Qt3DExtras::QTextureAtlasGenerator(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ Qt3DExtras::QTextureAtlasGenerator.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'Qt3DExtras::QTextureAtlasGenerator'

  #  What C++ makes a Qt3DExtras::QTextureAtlasGenerator of, unasked, where a
  #  Qt3DExtras::QTextureAtlasGenerator is taken: the one argument of each
  #  constructor Qt does not declare 'explicit'. A call given one of these
  #  where a Qt3DExtras::QTextureAtlasGenerator is taken makes one of it; see
  #  'CuteSpace'.
  __implicit_from__ = ('Qt3DExtras.QTextureAtlasPrivate',)

  #  A C++ Qt3DExtras::QTextureAtlasGenerator Python makes is of a Cute++
  #  class, in which Python can take functions over. This ritual hands one
  #  over; see 'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_Qt3DExtras_QTextureAtlasGenerator'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's Qt3DExtras::QTextureAtlasGenerator, each read
  #  and written by rituals of its own. A member that is a value of a class
  #  is read in place: what reading it gives stands for the member itself, so
  #  a change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  m_data = Field()
  m_format = Field()
  m_pixelFormat = Field()
  m_generation = Field()
  m_atlasId = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_data.GET
  def _getM_data(self) -> Optional[Qt3DExtras.QTextureAtlasData]:
    """
    Reads Qt's data member 'Qt3DExtras::QTextureAtlasDataPtr
    Qt3DExtras::QTextureAtlasGenerator::m_data'.
    """
    #  reads the data member QTextureAtlasDataPtr
    #      Qt3DExtras::QTextureAtlasGenerator::m_data
    address = self.uglySide.call(
        'ritual_get_10Qt3DExtras22QTextureAtlasGenerator6m_data',
    )
    return Qt3DExtras.QTextureAtlasData._cuteShared(
        address,
        'Qt3DExtras',
        (
            'Qt3DExtras_QTextureAtlasGenerator__qsp_Qt3DExtras_QTextureAtl'
            'asData'))

  @m_format.GET
  def _getM_format(self) -> Qt3DRender.QAbstractTexture.TextureFormat:
    """
    Reads Qt's data member 'Qt3DRender::QAbstractTexture::TextureFormat
    Qt3DExtras::QTextureAtlasGenerator::m_format'.
    """
    #  reads the data member Qt3DRender::QAbstractTexture::TextureFormat
    #      Qt3DExtras::QTextureAtlasGenerator::m_format
    return Qt3DRender.QAbstractTexture.TextureFormat(self.uglySide.call(
        'ritual_get_10Qt3DExtras22QTextureAtlasGenerator8m_format',
    ))

  @m_pixelFormat.GET
  def _getM_pixelFormat(self) -> QOpenGLTexture.PixelFormat:
    """
    Reads Qt's data member 'QOpenGLTexture::PixelFormat
    Qt3DExtras::QTextureAtlasGenerator::m_pixelFormat'.
    """
    #  reads the data member QOpenGLTexture::PixelFormat
    #      Qt3DExtras::QTextureAtlasGenerator::m_pixelFormat
    return QOpenGLTexture.PixelFormat(self.uglySide.call(
        'ritual_get_10Qt3DExtras22QTextureAtlasGenerator13m_pixelFormat',
    ))

  @m_generation.GET
  def _getM_generation(self) -> int:
    """
    Reads Qt's data member 'int
    Qt3DExtras::QTextureAtlasGenerator::m_generation'.
    """
    #  reads the data member int
    #      Qt3DExtras::QTextureAtlasGenerator::m_generation
    return self.uglySide.call(
        'ritual_get_10Qt3DExtras22QTextureAtlasGenerator12m_generation',
    )

  @m_atlasId.GET
  def _getM_atlasId(self) -> Qt3DCore.QNodeId:
    """
    Reads Qt's data member 'Qt3DCore::QNodeId
    Qt3DExtras::QTextureAtlasGenerator::m_atlasId' in place: what it gives
    stands for the member itself, and a change made through it changes this
    Qt3DExtras::QTextureAtlasGenerator. It keeps this object alive while it
    is held.
    """
    #  reads the data member Qt3DCore::QNodeId
    #      Qt3DExtras::QTextureAtlasGenerator::m_atlasId
    address = self.uglySide.call(
        'ritual_get_10Qt3DExtras22QTextureAtlasGenerator9m_atlasId',
    )
    return Qt3DCore.QNodeId._cuteInside(address, self)

  def id(self) -> int:
    """
    Calls Qt's 'qintptr Qt3DExtras::QTextureAtlasGenerator::id() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dextras-qtextureatlasgenerator.html#id
    """
    #  qintptr Qt3DExtras::QTextureAtlasGenerator::id() const
    ritual = 'ritual_ZNK10Qt3DExtras22QTextureAtlasGenerator2idEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK10Qt3DExtras22QTextureAtlasGenerator2idEv'
    return self.uglySide.call(ritual)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_format.SET
  def _setM_format(
      self,
      value: Qt3DRender.QAbstractTexture.TextureFormat,
  ) -> None:
    """
    Writes Qt's data member 'Qt3DRender::QAbstractTexture::TextureFormat
    Qt3DExtras::QTextureAtlasGenerator::m_format'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, Qt3DRender.QAbstractTexture.TextureFormat):
      raise TypeException(
          'm_format', value, Qt3DRender.QAbstractTexture.TextureFormat)
    #  writes the data member Qt3DRender::QAbstractTexture::TextureFormat
    #      Qt3DExtras::QTextureAtlasGenerator::m_format
    self.uglySide.call(
        'ritual_set_10Qt3DExtras22QTextureAtlasGenerator8m_format',
        value.value,
    )

  @m_pixelFormat.SET
  def _setM_pixelFormat(self, value: QOpenGLTexture.PixelFormat) -> None:
    """
    Writes Qt's data member 'QOpenGLTexture::PixelFormat
    Qt3DExtras::QTextureAtlasGenerator::m_pixelFormat'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, QOpenGLTexture.PixelFormat):
      raise TypeException('m_pixelFormat', value, QOpenGLTexture.PixelFormat)
    #  writes the data member QOpenGLTexture::PixelFormat
    #      Qt3DExtras::QTextureAtlasGenerator::m_pixelFormat
    self.uglySide.call(
        'ritual_set_10Qt3DExtras22QTextureAtlasGenerator13m_pixelFormat',
        value.value,
    )

  @m_generation.SET
  def _setM_generation(self, value: int) -> None:
    """
    Writes Qt's data member 'int
    Qt3DExtras::QTextureAtlasGenerator::m_generation'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_generation', value, int)
    #  writes the data member int
    #      Qt3DExtras::QTextureAtlasGenerator::m_generation
    self.uglySide.call(
        'ritual_set_10Qt3DExtras22QTextureAtlasGenerator12m_generation',
        value,
    )

  @m_atlasId.SET
  def _setM_atlasId(self, value: Qt3DCore.QNodeId) -> None:
    """
    Writes Qt's data member 'Qt3DCore::QNodeId
    Qt3DExtras::QTextureAtlasGenerator::m_atlasId'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, Qt3DCore.QNodeId):
      raise TypeException('m_atlasId', value, Qt3DCore.QNodeId)
    #  writes the data member Qt3DCore::QNodeId
    #      Qt3DExtras::QTextureAtlasGenerator::m_atlasId
    self.uglySide.call(
        'ritual_set_10Qt3DExtras22QTextureAtlasGenerator9m_atlasId',
        self._valueOf(value),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __call__(self) -> Optional[Qt3DRender.QTextureData]:
    """
    Calls Qt's 'Qt3DRender::QTextureDataPtr
    Qt3DExtras::QTextureAtlasGenerator::operator()()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dextras-qtextureatlasgenerator.html#operator()

    Returns
    -------

    Optional[Qt3DRender.QTextureData]
      The cute object the QSharedPointer<Qt3DRender::QTextureData> Qt gave
      back points at, which holds a copy of it, so the object lives as long
      as Python holds it; None when it points at none.
    """
    #  Qt3DRender::QTextureDataPtr
    #      Qt3DExtras::QTextureAtlasGenerator::operator()()
    address = self.uglySide.call(
        'ritual_ZN10Qt3DExtras22QTextureAtlasGeneratorclEv',
    )
    return Qt3DRender.QTextureData._cuteShared(
        address,
        'Qt3DExtras',
        'Qt3DExtras_QTextureAtlasGenerator__qsp_Qt3DRender_QTextureData')

  @overload(Qt3DRender.QTextureGenerator)
  def __eq__(self, other: Qt3DRender.QTextureGenerator) -> bool:
    """
    Calls Qt's 'bool Qt3DExtras::QTextureAtlasGenerator::operator==(const
    QTextureGenerator &other) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dextras-qtextureatlasgenerator.html#operator==

    Parameters
    ----------

    other : Qt3DRender.QTextureGenerator
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.
    """
    #  bool Qt3DExtras::QTextureAtlasGenerator::operator==(const
    #      QTextureGenerator &other) const
    return self.uglySide.call(
        'ritual_ZNK10Qt3DExtras22QTextureAtlasGeneratoreqERKN10Qt3DRender17'
        'QTextureGeneratorE',
        self._addressOf(other),
    )

  @overload.fallback
  def __eq__(self, *args: object) -> object:
    """
    Tells Python that no function of this name takes what it was
    handed, with Python's own word for it. Python then asks the
    other side of the operator.
    """
    return NotImplemented

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(WAIT['Qt3DExtras.QTextureAtlasPrivate'])
  @overload(NoneType)
  def __init__(
      self,
      texAtlas: Optional[Qt3DExtras.QTextureAtlasPrivate],
  ) -> None:
    """
    Notes what was given, for Qt's
    'Qt3DExtras::QTextureAtlasGenerator::QTextureAtlasGenerator(const
    QTextureAtlasPrivate *texAtlas)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dextras-qtextureatlasgenerator.html

    Parameters
    ----------

    texAtlas : Optional[Qt3DExtras.QTextureAtlasPrivate]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  Qt3DExtras::QTextureAtlasGenerator::QTextureAtlasGenerator(const
    #      QTextureAtlasPrivate *texAtlas)
    self._noteCreation(QTextureAtlasGenerator, lambda: Rituals.callFrom(
        'Qt3DExtras',
        'ritual_ZN10Qt3DExtras22QTextureAtlasGeneratorC1EPKNS_20QTextureAtl'
        'asPrivateE',
        self._addressOf(texAtlas),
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
