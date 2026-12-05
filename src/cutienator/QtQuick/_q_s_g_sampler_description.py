"""
QSGSamplerDescription binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick/6.12.0/QtQuick/private/qsgtexture_p.h, Qt 6.12.0. Changes made
#  here are lost.
#
#  Qt means QSGSamplerDescription to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals
from ..QtCore import QHash
from . import QSGTexture

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QSGSamplerDescription(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QSGSamplerDescription: a plain Python object standing
  in front of one C++ QSGSamplerDescription.

  C++ hands a QSGSamplerDescription around as a copy, so every C++
  QSGSamplerDescription behind a cute one is Python's own: it is removed, by
  the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QSGSamplerDescription that has a ritual and that
  Python can call so far, 1 name in all: 'fromTexture'. It can be made from
  Python, in 2 ways; see '__init__'. The data members of Qt's
  QSGSamplerDescription that Python can read are attributes, 5 in all:
  'filtering', 'mipmapFiltering', 'horizontalWrap', 'verticalWrap',
  'anisotropylevel'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QSGSamplerDescription::~QSGSamplerDescription()': the destructor:
    Python removes its C++ QSGSamplerDescription by it, and has no other use
    for it.

  What to expect
  --------------

  - The C++ QSGSamplerDescription is created at the first use, not by
    'QSGSamplerDescription(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QSGSamplerDescription back gives a copy the ritual
    made for Python, in a new cute QSGSamplerDescription.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(QSGTexture)
  @overload(NoneType)
  def fromTexture(t: Optional[QSGTexture]) -> QSGSamplerDescription:
    """
    Calls Qt's 'QSGSamplerDescription
    QSGSamplerDescription::fromTexture(QSGTexture *t)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgsamplerdescription.html#fromTexture

    Parameters
    ----------

    t : Optional[QSGTexture]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    QSGSamplerDescription
      A new cute QSGSamplerDescription around the copy Qt gave back. Python
      owns it.
    """
    #  QSGSamplerDescription QSGSamplerDescription::fromTexture(QSGTexture
    #      *t)
    address = Rituals.callFrom(
        'QtQuick',
        'ritual_ZN21QSGSamplerDescription11fromTextureEP10QSGTexture',
        CuteMixin._addressOf(t),
    )
    return QSGSamplerDescription._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QSGSamplerDescription'

  #  Qt's '~QSGSamplerDescription()'. Naming it makes this a value class:
  #  Python owns every C++ QSGSamplerDescription behind a cute one, and
  #  removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN21QSGSamplerDescriptionD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QSGSamplerDescription, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  filtering = Field()
  mipmapFiltering = Field()
  horizontalWrap = Field()
  verticalWrap = Field()
  anisotropylevel = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @filtering.GET
  def _getFiltering(self) -> QSGTexture.Filtering:
    """
    Reads Qt's data member 'QSGTexture::Filtering
    QSGSamplerDescription::filtering'.
    """
    #  reads the data member QSGTexture::Filtering
    #      QSGSamplerDescription::filtering
    return QSGTexture.Filtering(self.uglySide.call(
        'ritual_get_21QSGSamplerDescription9filtering',
    ))

  @mipmapFiltering.GET
  def _getMipmapFiltering(self) -> QSGTexture.Filtering:
    """
    Reads Qt's data member 'QSGTexture::Filtering
    QSGSamplerDescription::mipmapFiltering'.
    """
    #  reads the data member QSGTexture::Filtering
    #      QSGSamplerDescription::mipmapFiltering
    return QSGTexture.Filtering(self.uglySide.call(
        'ritual_get_21QSGSamplerDescription15mipmapFiltering',
    ))

  @horizontalWrap.GET
  def _getHorizontalWrap(self) -> QSGTexture.WrapMode:
    """
    Reads Qt's data member 'QSGTexture::WrapMode
    QSGSamplerDescription::horizontalWrap'.
    """
    #  reads the data member QSGTexture::WrapMode
    #      QSGSamplerDescription::horizontalWrap
    return QSGTexture.WrapMode(self.uglySide.call(
        'ritual_get_21QSGSamplerDescription14horizontalWrap',
    ))

  @verticalWrap.GET
  def _getVerticalWrap(self) -> QSGTexture.WrapMode:
    """
    Reads Qt's data member 'QSGTexture::WrapMode
    QSGSamplerDescription::verticalWrap'.
    """
    #  reads the data member QSGTexture::WrapMode
    #      QSGSamplerDescription::verticalWrap
    return QSGTexture.WrapMode(self.uglySide.call(
        'ritual_get_21QSGSamplerDescription12verticalWrap',
    ))

  @anisotropylevel.GET
  def _getAnisotropylevel(self) -> QSGTexture.AnisotropyLevel:
    """
    Reads Qt's data member 'QSGTexture::AnisotropyLevel
    QSGSamplerDescription::anisotropylevel'.
    """
    #  reads the data member QSGTexture::AnisotropyLevel
    #      QSGSamplerDescription::anisotropylevel
    return QSGTexture.AnisotropyLevel(self.uglySide.call(
        'ritual_get_21QSGSamplerDescription15anisotropylevel',
    ))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @filtering.SET
  def _setFiltering(self, value: QSGTexture.Filtering) -> None:
    """
    Writes Qt's data member 'QSGTexture::Filtering
    QSGSamplerDescription::filtering'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, QSGTexture.Filtering):
      raise TypeException('filtering', value, QSGTexture.Filtering)
    #  writes the data member QSGTexture::Filtering
    #      QSGSamplerDescription::filtering
    self.uglySide.call(
        'ritual_set_21QSGSamplerDescription9filtering', value.value,
    )

  @mipmapFiltering.SET
  def _setMipmapFiltering(self, value: QSGTexture.Filtering) -> None:
    """
    Writes Qt's data member 'QSGTexture::Filtering
    QSGSamplerDescription::mipmapFiltering'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, QSGTexture.Filtering):
      raise TypeException('mipmapFiltering', value, QSGTexture.Filtering)
    #  writes the data member QSGTexture::Filtering
    #      QSGSamplerDescription::mipmapFiltering
    self.uglySide.call(
        'ritual_set_21QSGSamplerDescription15mipmapFiltering', value.value,
    )

  @horizontalWrap.SET
  def _setHorizontalWrap(self, value: QSGTexture.WrapMode) -> None:
    """
    Writes Qt's data member 'QSGTexture::WrapMode
    QSGSamplerDescription::horizontalWrap'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, QSGTexture.WrapMode):
      raise TypeException('horizontalWrap', value, QSGTexture.WrapMode)
    #  writes the data member QSGTexture::WrapMode
    #      QSGSamplerDescription::horizontalWrap
    self.uglySide.call(
        'ritual_set_21QSGSamplerDescription14horizontalWrap', value.value,
    )

  @verticalWrap.SET
  def _setVerticalWrap(self, value: QSGTexture.WrapMode) -> None:
    """
    Writes Qt's data member 'QSGTexture::WrapMode
    QSGSamplerDescription::verticalWrap'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    if not isinstance(value, QSGTexture.WrapMode):
      raise TypeException('verticalWrap', value, QSGTexture.WrapMode)
    #  writes the data member QSGTexture::WrapMode
    #      QSGSamplerDescription::verticalWrap
    self.uglySide.call(
        'ritual_set_21QSGSamplerDescription12verticalWrap', value.value,
    )

  @anisotropylevel.SET
  def _setAnisotropylevel(self, value: QSGTexture.AnisotropyLevel) -> None:
    """
    Writes Qt's data member 'QSGTexture::AnisotropyLevel
    QSGSamplerDescription::anisotropylevel'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, QSGTexture.AnisotropyLevel):
      raise TypeException(
          'anisotropylevel', value, QSGTexture.AnisotropyLevel)
    #  writes the data member QSGTexture::AnisotropyLevel
    #      QSGSamplerDescription::anisotropylevel
    self.uglySide.call(
        'ritual_set_21QSGSamplerDescription15anisotropylevel', value.value,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QSGSamplerDescription:
    """
    Gives a new QSGSamplerDescription made by Qt's copy constructor: a C++
    QSGSamplerDescription of its own, which Python owns, holding what this
    one holds.
    """
    return QSGSamplerDescription(self)

  def __deepcopy__(self, memo: dict) -> QSGSamplerDescription:
    """As '__copy__': C++ copies a QSGSamplerDescription whole."""
    return QSGSamplerDescription(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QSGSamplerDescription::QSGSamplerDescription()', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgsamplerdescription.html#QSGSamplerDescription
    """
    #  QSGSamplerDescription::QSGSamplerDescription()
    self._noteCreation(QSGSamplerDescription, lambda: Rituals.callFrom(
        'QtQuick', 'ritual_ZN21QSGSamplerDescriptionC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QSGSamplerDescription) -> None:
    """
    Notes what was given, for Qt's
    'QSGSamplerDescription::QSGSamplerDescription(const QSGSamplerDescription
    &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgsamplerdescription.html#QSGSamplerDescription

    Parameters
    ----------

    other : QSGSamplerDescription
      Passed on as a value: Qt reads the C++ QSGSamplerDescription, which
      stays Python's own.
    """
    #  QSGSamplerDescription::QSGSamplerDescription(const
    #      QSGSamplerDescription &other)
    self._noteCreation(QSGSamplerDescription, lambda: Rituals.callFrom(
        'QtQuick', 'ritual_ZN21QSGSamplerDescriptionC1ERKS_',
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
