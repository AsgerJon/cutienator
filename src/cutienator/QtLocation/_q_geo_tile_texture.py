"""
QGeoTileTexture binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtLocation/6.12.0/QtLocation/private/qabstractgeotilecache_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means QGeoTileTexture to be private: it declares the class in a header
#  it calls private. cutienator does not care. Qt hands objects of the class
#  out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals


class QGeoTileTexture(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QGeoTileTexture: a plain Python object standing in
  front of one C++ QGeoTileTexture.

  C++ hands a QGeoTileTexture around as a copy, so every C++ QGeoTileTexture
  behind a cute one is Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's QGeoTileTexture yet. It can be made from Python, in 2
  ways; see '__init__'. The data members of Qt's QGeoTileTexture that Python
  can read are attributes, 3 in all: 'spec', 'image', 'textureBound'; see the
  section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QGeoTileTexture::~QGeoTileTexture()': the destructor: Python
    removes its C++ QGeoTileTexture by it, and has no other use for it.

  What to expect
  --------------

  - The C++ QGeoTileTexture is created at the first use, not by
    'QGeoTileTexture(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QGeoTileTexture back gives a copy the ritual made for
    Python, in a new cute QGeoTileTexture.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QGeoTileTexture'

  #  Qt's '~QGeoTileTexture()'. Naming it makes this a value class: Python
  #  owns every C++ QGeoTileTexture behind a cute one, and removes it by this
  #  ritual.
  __delete_ritual__ = 'ritual_ZN15QGeoTileTextureD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QGeoTileTexture, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  spec = Field()
  image = Field()
  textureBound = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @spec.GET
  def _getSpec(self) -> QGeoTileSpec:
    """
    Reads Qt's data member 'QGeoTileSpec QGeoTileTexture::spec' in place:
    what it gives stands for the member itself, and a change made through it
    changes this QGeoTileTexture. It keeps this object alive while it is
    held.
    """
    #  reads the data member QGeoTileSpec QGeoTileTexture::spec
    address = self.uglySide.call('ritual_get_15QGeoTileTexture4spec')
    from . import QGeoTileSpec
    return QGeoTileSpec._cuteInside(address, self)

  @image.GET
  def _getImage(self) -> QImage:
    """
    Reads Qt's data member 'QImage QGeoTileTexture::image' in place: what it
    gives stands for the member itself, and a change made through it changes
    this QGeoTileTexture. It keeps this object alive while it is held.
    """
    #  reads the data member QImage QGeoTileTexture::image
    address = self.uglySide.call('ritual_get_15QGeoTileTexture5image')
    from ..QtGui import QImage
    return QImage._cuteInside(address, self)

  @textureBound.GET
  def _getTextureBound(self) -> bool:
    """
    Reads Qt's data member 'bool QGeoTileTexture::textureBound'.
    """
    #  reads the data member bool QGeoTileTexture::textureBound
    return self.uglySide.call('ritual_get_15QGeoTileTexture12textureBound')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @spec.SET
  def _setSpec(self, value: QGeoTileSpec) -> None:
    """
    Writes Qt's data member 'QGeoTileSpec QGeoTileTexture::spec'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    from . import QGeoTileSpec
    if not isinstance(value, QGeoTileSpec):
      raise TypeException('spec', value, QGeoTileSpec)
    #  writes the data member QGeoTileSpec QGeoTileTexture::spec
    self.uglySide.call(
        'ritual_set_15QGeoTileTexture4spec', self._valueOf(value),
    )

  @image.SET
  def _setImage(self, value: QImage) -> None:
    """
    Writes Qt's data member 'QImage QGeoTileTexture::image'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QImage
    if not isinstance(value, QImage):
      raise TypeException('image', value, QImage)
    #  writes the data member QImage QGeoTileTexture::image
    self.uglySide.call(
        'ritual_set_15QGeoTileTexture5image', self._valueOf(value),
    )

  @textureBound.SET
  def _setTextureBound(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QGeoTileTexture::textureBound'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('textureBound', value, bool)
    #  writes the data member bool QGeoTileTexture::textureBound
    self.uglySide.call('ritual_set_15QGeoTileTexture12textureBound', value)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QGeoTileTexture:
    """
    Gives a new QGeoTileTexture made by Qt's copy constructor: a C++
    QGeoTileTexture of its own, which Python owns, holding what this one
    holds.
    """
    return QGeoTileTexture(self)

  def __deepcopy__(self, memo: dict) -> QGeoTileTexture:
    """As '__copy__': C++ copies a QGeoTileTexture whole."""
    return QGeoTileTexture(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'QGeoTileTexture::QGeoTileTexture()',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qgeotiletexture.html#QGeoTileTexture
    """
    #  QGeoTileTexture::QGeoTileTexture()
    self._noteCreation(QGeoTileTexture, lambda: Rituals.callFrom(
        'QtLocation', 'ritual_ZN15QGeoTileTextureC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QGeoTileTexture) -> None:
    """
    Notes what was given, for Qt's 'QGeoTileTexture::QGeoTileTexture(const
    QGeoTileTexture &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qgeotiletexture.html#QGeoTileTexture

    Parameters
    ----------

    other : QGeoTileTexture
      Passed on as a value: Qt reads the C++ QGeoTileTexture, which stays
      Python's own.
    """
    #  QGeoTileTexture::QGeoTileTexture(const QGeoTileTexture &other)
    self._noteCreation(QGeoTileTexture, lambda: Rituals.callFrom(
        'QtLocation', 'ritual_ZN15QGeoTileTextureC1ERKS_',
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
