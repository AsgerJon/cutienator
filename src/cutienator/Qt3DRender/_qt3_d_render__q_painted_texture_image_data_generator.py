"""
Qt3DRender::QPaintedTextureImageDataGenerator binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  Qt3DRender/6.12.0/Qt3DRender/private/qpaintedtextureimage_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means Qt3DRender::QPaintedTextureImageDataGenerator to be private: it
#  declares the class in a header it calls private. cutienator does not care.
#  Qt hands objects of the class out all the same, and a class we are handed
#  is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import WAIT
from ..occult import Rituals
from ..Qt3DCore import Qt3DCore
from . import Qt3DRender

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtGui import QImage
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QImage = WAIT['QImage']


class QPaintedTextureImageDataGenerator(Qt3DRender.QTextureImageDataGenerator):
  """
  The cute side of Qt's Qt3DRender::QPaintedTextureImageDataGenerator: a
  plain Python object standing in front of one C++
  Qt3DRender::QPaintedTextureImageDataGenerator.

  It is built on the cute 'Qt3DRender::QTextureImageDataGenerator', as Qt's
  Qt3DRender::QPaintedTextureImageDataGenerator is built on Qt's
  Qt3DRender::QTextureImageDataGenerator, and has everything that class has.

  What exists
  -----------

  Every function of Qt's Qt3DRender::QPaintedTextureImageDataGenerator that
  has a ritual and that Python can call so far, 3 names in all: '__call__',
  '__eq__', 'id'. It can be made from Python, in 1 way; see '__init__'. The
  data members of Qt's Qt3DRender::QPaintedTextureImageDataGenerator that
  Python can read are attributes, 3 in all: 'm_image', 'm_generation',
  'm_paintedTextureImageId'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'Qt3DRender::QPaintedTextureImageDataGenerator::
    ~QPaintedTextureImageDataGenerator()': the destructor: Python never
    removes a C++ Qt3DRender::QPaintedTextureImageDataGenerator.

  What to expect
  --------------

  - The C++ Qt3DRender::QPaintedTextureImageDataGenerator is created at the
    first use, not by 'Qt3DRender::QPaintedTextureImageDataGenerator(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++
    Qt3DRender::QPaintedTextureImageDataGenerator.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'Qt3DRender::QPaintedTextureImageDataGenerator'

  #  A C++ Qt3DRender::QPaintedTextureImageDataGenerator Python makes is of a
  #  Cute++ class, in which Python can take functions over. This ritual hands
  #  one over; see 'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_Qt3DRender_QPaintedTextureImageDataGenerator'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's Qt3DRender::QPaintedTextureImageDataGenerator,
  #  each read and written by rituals of its own. A member that is a value of
  #  a class is read in place: what reading it gives stands for the member
  #  itself, so a change made through it changes this object, as in C++. One
  #  that cannot be changed has no function writing it, and writing it is
  #  refused.
  m_image = Field()
  m_generation = Field()
  m_paintedTextureImageId = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_image.GET
  def _getM_image(self) -> QImage:
    """
    Reads Qt's data member 'QImage
    Qt3DRender::QPaintedTextureImageDataGenerator::m_image' in place: what it
    gives stands for the member itself, and a change made through it changes
    this Qt3DRender::QPaintedTextureImageDataGenerator. It keeps this object
    alive while it is held.
    """
    #  reads the data member QImage
    #      Qt3DRender::QPaintedTextureImageDataGenerator::m_image
    address = self.uglySide.call(
        'ritual_get_10Qt3DRender33QPaintedTextureImageDataGenerator7m_image',
    )
    from ..QtGui import QImage
    return QImage._cuteInside(address, self)

  @m_generation.GET
  def _getM_generation(self) -> int:
    """
    Reads Qt's data member 'quint64
    Qt3DRender::QPaintedTextureImageDataGenerator::m_generation'.
    """
    #  reads the data member quint64
    #      Qt3DRender::QPaintedTextureImageDataGenerator::m_generation
    return self.uglySide.call(
        'ritual_get_10Qt3DRender33QPaintedTextureImageDataGenerator12m_gene'
        'ration',
    )

  @m_paintedTextureImageId.GET
  def _getM_paintedTextureImageId(self) -> Qt3DCore.QNodeId:
    """
    Reads Qt's data member 'Qt3DCore::QNodeId
    Qt3DRender::QPaintedTextureImageDataGenerator::m_paintedTextureImageId'
    in place: what it gives stands for the member itself, and a change made
    through it changes this Qt3DRender::QPaintedTextureImageDataGenerator. It
    keeps this object alive while it is held.
    """
    #  reads the data member Qt3DCore::QNodeId
    #      Qt3DRender::QPaintedTextureImageDataGenerator::
    #      m_paintedTextureImageId
    address = self.uglySide.call(
        'ritual_get_10Qt3DRender33QPaintedTextureImageDataGenerator23m_pain'
        'tedTextureImageId',
    )
    return Qt3DCore.QNodeId._cuteInside(address, self)

  def id(self) -> int:
    """
    Calls Qt's 'qintptr Qt3DRender::QPaintedTextureImageDataGenerator::id()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-qpaintedtextureimagedatagenerator.html
    """
    #  qintptr Qt3DRender::QPaintedTextureImageDataGenerator::id() const
    ritual = 'ritual_ZNK10Qt3DRender33QPaintedTextureImageDataGenerator2idEv'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZNK10Qt3DRender33QPaintedTextureImageDataGenerator2id'
          'Ev')
    return self.uglySide.call(ritual)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_image.SET
  def _setM_image(self, value: QImage) -> None:
    """
    Writes Qt's data member 'QImage
    Qt3DRender::QPaintedTextureImageDataGenerator::m_image'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QImage
    if not isinstance(value, QImage):
      raise TypeException('m_image', value, QImage)
    #  writes the data member QImage
    #      Qt3DRender::QPaintedTextureImageDataGenerator::m_image
    self.uglySide.call(
        'ritual_set_10Qt3DRender33QPaintedTextureImageDataGenerator7m_image',
        self._valueOf(value),
    )

  @m_generation.SET
  def _setM_generation(self, value: int) -> None:
    """
    Writes Qt's data member 'quint64
    Qt3DRender::QPaintedTextureImageDataGenerator::m_generation'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_generation', value, int)
    #  writes the data member quint64
    #      Qt3DRender::QPaintedTextureImageDataGenerator::m_generation
    self.uglySide.call(
        'ritual_set_10Qt3DRender33QPaintedTextureImageDataGenerator12m_gene'
        'ration',
        value,
    )

  @m_paintedTextureImageId.SET
  def _setM_paintedTextureImageId(self, value: Qt3DCore.QNodeId) -> None:
    """
    Writes Qt's data member 'Qt3DCore::QNodeId
    Qt3DRender::QPaintedTextureImageDataGenerator::m_paintedTextureImageId'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, Qt3DCore.QNodeId):
      raise TypeException('m_paintedTextureImageId', value, Qt3DCore.QNodeId)
    #  writes the data member Qt3DCore::QNodeId
    #      Qt3DRender::QPaintedTextureImageDataGenerator::
    #      m_paintedTextureImageId
    self.uglySide.call(
        'ritual_set_10Qt3DRender33QPaintedTextureImageDataGenerator23m_pain'
        'tedTextureImageId',
        self._valueOf(value),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __call__(self) -> Optional[Qt3DRender.QTextureImageData]:
    """
    Calls Qt's 'QTextureImageDataPtr
    Qt3DRender::QPaintedTextureImageDataGenerator::operator()()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-qpaintedtextureimagedatagenerator.html

    Returns
    -------

    Optional[Qt3DRender.QTextureImageData]
      The cute object the QSharedPointer<Qt3DRender::QTextureImageData> Qt
      gave back points at, which holds a copy of it, so the object lives as
      long as Python holds it; None when it points at none.
    """
    #  QTextureImageDataPtr
    #      Qt3DRender::QPaintedTextureImageDataGenerator::operator()()
    address = self.uglySide.call(
        'ritual_ZN10Qt3DRender33QPaintedTextureImageDataGeneratorclEv',
    )
    return Qt3DRender.QTextureImageData._cuteShared(
        address,
        'Qt3DRender',
        (
            'Qt3DRender_QPaintedTextureImageDataGenerator__qsp_Qt3DRender_'
            'QTextureImageData'))

  @overload(Qt3DRender.QTextureImageDataGenerator)
  def __eq__(self, other: Qt3DRender.QTextureImageDataGenerator) -> bool:
    """
    Calls Qt's 'bool
    Qt3DRender::QPaintedTextureImageDataGenerator::operator==(const
    QTextureImageDataGenerator &other) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-qpaintedtextureimagedatagenerator.html

    Parameters
    ----------

    other : Qt3DRender.QTextureImageDataGenerator
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.
    """
    #  bool Qt3DRender::QPaintedTextureImageDataGenerator::operator==(const
    #      QTextureImageDataGenerator &other) const
    return self.uglySide.call(
        'ritual_ZNK10Qt3DRender33QPaintedTextureImageDataGeneratoreqERKNS_2'
        '6QTextureImageDataGeneratorE',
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

  @overload(QImage, int, WAIT['Qt3DCore.QNodeId'])
  def __init__(
      self,
      image: QImage,
      gen: int,
      texId: Qt3DCore.QNodeId,
  ) -> None:
    """
    Notes what was given, for Qt's
    'Qt3DRender::QPaintedTextureImageDataGenerator::
    QPaintedTextureImageDataGenerator(const QImage &image, int gen,
    Qt3DCore::QNodeId texId)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-qpaintedtextureimagedatagenerator.html

    Parameters
    ----------

    image : QImage
      Passed on as a value: Qt reads the C++ QImage, which stays Python's
      own.

    gen : int
      Passed on as it is.

    texId : Qt3DCore.QNodeId
      Passed on as a value: Qt reads the C++ Qt3DCore::QNodeId, which stays
      Python's own.
    """
    #  Qt3DRender::QPaintedTextureImageDataGenerator::
    #      QPaintedTextureImageDataGenerator(const QImage &image, int gen,
    #      Qt3DCore::QNodeId texId)
    self._noteCreation(
        QPaintedTextureImageDataGenerator, lambda: Rituals.callFrom(
            'Qt3DRender',
            'ritual_ZN10Qt3DRender33QPaintedTextureImageDataGeneratorC1ERK6'
            'QImageiN8Qt3DCore7QNodeIdE',
            self._valueOf(image), gen, self._valueOf(texId),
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
