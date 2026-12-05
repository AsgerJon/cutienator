"""
QSSGRenderShaderMetadata::Image binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick3DRuntimeRender/6.12.0/QtQuick3DRuntimeRender/private/qssgrendershadermetadata_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means QSSGRenderShaderMetadata::Image to be private: it declares the
#  class in a header it calls private. cutienator does not care. Qt hands
#  objects of the class out all the same, and a class we are handed is a
#  class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..occult import Rituals
from ..QtCore import QList
from . import QSSGRenderShaderMetadata


class Image(QSSGRenderShaderMetadata.Uniform):
  """
  The cute side of Qt's QSSGRenderShaderMetadata::Image: a plain Python
  object standing in front of one C++ QSSGRenderShaderMetadata::Image.

  It is built on the cute 'QSSGRenderShaderMetadata::Uniform', as Qt's
  QSSGRenderShaderMetadata::Image is built on Qt's
  QSSGRenderShaderMetadata::Uniform, and has everything that class has.

  C++ hands a QSSGRenderShaderMetadata::Image around as a copy, so every C++
  QSSGRenderShaderMetadata::Image behind a cute one is Python's own: it is
  removed, by the ritual named in '__delete_ritual__', when the cute object
  goes.

  What exists
  -----------

  No function of Qt's QSSGRenderShaderMetadata::Image yet. It can be made
  from Python, in 3 ways; see '__init__'. The data members of Qt's
  QSSGRenderShaderMetadata::Image that Python can read are attributes, 2 in
  all: 'imageType', 'qualifiers'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QSSGRenderShaderMetadata::Image::~Image()': the destructor: Python
    removes its C++ QSSGRenderShaderMetadata::Image by it, and has no other
    use for it.

  What to expect
  --------------

  - The C++ QSSGRenderShaderMetadata::Image is created at the first use, not
    by 'QSSGRenderShaderMetadata::Image(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QSSGRenderShaderMetadata::Image back gives a copy the
    ritual made for Python, in a new cute QSSGRenderShaderMetadata::Image.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QSSGRenderShaderMetadata::Image'

  #  What C++ makes a QSSGRenderShaderMetadata::Image of, unasked, where a
  #  QSSGRenderShaderMetadata::Image is taken: the one argument of each
  #  constructor Qt does not declare 'explicit'. A call given one of these
  #  where a QSSGRenderShaderMetadata::Image is taken makes one of it; see
  #  'CuteSpace'.
  __implicit_from__ = ('QSSGRenderShaderMetadata.Uniform',)

  #  Qt's '~QSSGRenderShaderMetadata::Image()'. Naming it makes this a value
  #  class: Python owns every C++ QSSGRenderShaderMetadata::Image behind a
  #  cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN24QSSGRenderShaderMetadata5ImageD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QSSGRenderShaderMetadata::Image, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  imageType = Field()
  qualifiers = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @imageType.GET
  def _getImageType(self) -> QByteArray:
    """
    Reads Qt's data member 'QByteArray
    QSSGRenderShaderMetadata::Image::imageType' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QSSGRenderShaderMetadata::Image. It keeps this object alive while it is
    held.
    """
    #  reads the data member QByteArray
    #      QSSGRenderShaderMetadata::Image::imageType
    address = self.uglySide.call(
        'ritual_get_24QSSGRenderShaderMetadata5Image9imageType',
    )
    from ..QtCore import QByteArray
    return QByteArray._cuteInside(address, self)

  @qualifiers.GET
  def _getQualifiers(self) -> QByteArray:
    """
    Reads Qt's data member 'QByteArray
    QSSGRenderShaderMetadata::Image::qualifiers' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QSSGRenderShaderMetadata::Image. It keeps this object alive while it is
    held.
    """
    #  reads the data member QByteArray
    #      QSSGRenderShaderMetadata::Image::qualifiers
    address = self.uglySide.call(
        'ritual_get_24QSSGRenderShaderMetadata5Image10qualifiers',
    )
    from ..QtCore import QByteArray
    return QByteArray._cuteInside(address, self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @imageType.SET
  def _setImageType(self, value: QByteArray) -> None:
    """
    Writes Qt's data member 'QByteArray
    QSSGRenderShaderMetadata::Image::imageType'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from ..QtCore import QByteArray
    if not isinstance(value, QByteArray):
      raise TypeException('imageType', value, QByteArray)
    #  writes the data member QByteArray
    #      QSSGRenderShaderMetadata::Image::imageType
    self.uglySide.call(
        'ritual_set_24QSSGRenderShaderMetadata5Image9imageType',
        self._valueOf(value),
    )

  @qualifiers.SET
  def _setQualifiers(self, value: QByteArray) -> None:
    """
    Writes Qt's data member 'QByteArray
    QSSGRenderShaderMetadata::Image::qualifiers'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from ..QtCore import QByteArray
    if not isinstance(value, QByteArray):
      raise TypeException('qualifiers', value, QByteArray)
    #  writes the data member QByteArray
    #      QSSGRenderShaderMetadata::Image::qualifiers
    self.uglySide.call(
        'ritual_set_24QSSGRenderShaderMetadata5Image10qualifiers',
        self._valueOf(value),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> Image:
    """
    Gives a new QSSGRenderShaderMetadata::Image made by Qt's copy
    constructor: a C++ QSSGRenderShaderMetadata::Image of its own, which
    Python owns, holding what this one holds.
    """
    return Image(self)

  def __deepcopy__(self, memo: dict) -> Image:
    """As '__copy__': C++ copies a QSSGRenderShaderMetadata::Image whole."""
    return Image(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QSSGRenderShaderMetadata::Image::Image()', which is called at the first
    use.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgrendershadermetadata-image.html#Image
    """
    #  QSSGRenderShaderMetadata::Image::Image()
    self._noteCreation(Image, lambda: Rituals.callFrom(
        'QtQuick3DRuntimeRender',
        'ritual_ZN24QSSGRenderShaderMetadata5ImageC1Ev',
    ))

  @overload(QSSGRenderShaderMetadata.Uniform)
  def __init__(self, u: QSSGRenderShaderMetadata.Uniform) -> None:
    """
    Notes what was given, for Qt's
    'QSSGRenderShaderMetadata::Image::Image(const Uniform &u)', which is
    called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgrendershadermetadata-image.html#Image

    Parameters
    ----------

    u : QSSGRenderShaderMetadata.Uniform
      Passed on as a value: Qt reads the C++
      QSSGRenderShaderMetadata::Uniform, which stays Python's own.
    """
    #  QSSGRenderShaderMetadata::Image::Image(const Uniform &u)
    self._noteCreation(Image, lambda: Rituals.callFrom(
        'QtQuick3DRuntimeRender',
        'ritual_ZN24QSSGRenderShaderMetadata5ImageC1ERKNS_7UniformE',
        self._valueOf(u),
    ))

  @overload(THIS)
  def __init__(self, other: Image) -> None:
    """
    Notes what was given, for Qt's
    'QSSGRenderShaderMetadata::Image::Image(const
    QSSGRenderShaderMetadata::Image &other)', which is called at the first
    use.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgrendershadermetadata-image.html#Image

    Parameters
    ----------

    other : Image
      Passed on as a value: Qt reads the C++ QSSGRenderShaderMetadata::Image,
      which stays Python's own.
    """
    #  QSSGRenderShaderMetadata::Image::Image(const
    #      QSSGRenderShaderMetadata::Image &other)
    self._noteCreation(Image, lambda: Rituals.callFrom(
        'QtQuick3DRuntimeRender',
        'ritual_ZN24QSSGRenderShaderMetadata5ImageC1ERKS0_',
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


#  Qt's 'QList<QSSGRenderShaderMetadata::Image>': the list of
#  QSSGRenderShaderMetadata::Image, which 'QList[Image]' gives. It is made
#  here, so that there is one as soon as there can be a
#  QSSGRenderShaderMetadata::Image.
QList.createSpecialization(
    Image, 'value',
    make='ritual_list_make_QSSGRenderShaderMetadata__Image',
    add='ritual_list_add_QSSGRenderShaderMetadata__Image',
    size='ritual_list_size_QSSGRenderShaderMetadata__Image',
    at='ritual_list_at_QSSGRenderShaderMetadata__Image',
    drop='ritual_list_drop_QSSGRenderShaderMetadata__Image',
)
