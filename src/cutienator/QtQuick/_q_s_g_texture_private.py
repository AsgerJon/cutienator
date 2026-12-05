"""
QSGTexturePrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick/6.12.0/QtQuick/private/qsgtexture_p.h, Qt 6.12.0. Changes made
#  here are lost.
#
#  Qt means QSGTexturePrivate to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, WAIT
from ..occult import Rituals
from ..QtCore import QObjectPrivate

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from . import QSGTexture
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QSGTexture = WAIT['QSGTexture']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QSGTexturePrivate(QObjectPrivate):
  """
  The cute side of Qt's QSGTexturePrivate: a plain Python object standing in
  front of one C++ QSGTexturePrivate.

  It is built on the cute 'QObjectPrivate', as Qt's QSGTexturePrivate is
  built on Qt's QObjectPrivate, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QSGTexturePrivate that has a ritual and that Python
  can call so far, 4 names in all: 'q_func', 'get',
  'resetDirtySamplerOptions', 'hasDirtySamplerOptions'. It can be made from
  Python, in 1 way; see '__init__'. The data members of Qt's
  QSGTexturePrivate that Python can read are attributes, 8 in all:
  'wrapChanged', 'filteringChanged', 'anisotropyChanged', 'horizontalWrap',
  'verticalWrap', 'mipmapMode', 'filterMode', 'anisotropyLevel'; see the
  section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'const QSGTexture *QSGTexturePrivate::q_func() const': takes in
    Python what 'QSGTexture *QSGTexturePrivate::q_func()' takes.

  What to expect
  --------------

  - The C++ QSGTexturePrivate is created at the first use, not by
    'QSGTexturePrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QSGTexturePrivate.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(QSGTexture)
  @overload(NoneType)
  def get(t: Optional[QSGTexture]) -> Optional[QSGTexturePrivate]:
    """
    Calls Qt's 'QSGTexturePrivate *QSGTexturePrivate::get(QSGTexture *t)'.

    Qt's own words: https://doc.qt.io/qt-6/qsgtextureprivate.html#get

    Parameters
    ----------

    t : Optional[QSGTexture]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    Optional[QSGTexturePrivate]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QSGTexturePrivate *QSGTexturePrivate::get(QSGTexture *t)
    address = Rituals.callFrom(
        'QtQuick', 'ritual_ZN17QSGTexturePrivate3getEP10QSGTexture',
        CuteMixin._addressOf(t),
    )
    return QSGTexturePrivate._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QSGTexturePrivate'

  #  What C++ makes a QSGTexturePrivate of, unasked, where a
  #  QSGTexturePrivate is taken: the one argument of each constructor Qt does
  #  not declare 'explicit'. A call given one of these where a
  #  QSGTexturePrivate is taken makes one of it; see 'CuteSpace'.
  __implicit_from__ = ('QSGTexture',)

  #  A C++ QSGTexturePrivate Python makes is of a Cute++ class, in which
  #  Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QSGTexturePrivate'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QSGTexturePrivate, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  wrapChanged = Field()
  filteringChanged = Field()
  anisotropyChanged = Field()
  horizontalWrap = Field()
  verticalWrap = Field()
  mipmapMode = Field()
  filterMode = Field()
  anisotropyLevel = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @wrapChanged.GET
  def _getWrapChanged(self) -> int:
    """
    Reads Qt's data member 'uint QSGTexturePrivate::wrapChanged'.
    """
    #  reads the data member uint QSGTexturePrivate::wrapChanged
    return self.uglySide.call('ritual_get_17QSGTexturePrivate11wrapChanged')

  @filteringChanged.GET
  def _getFilteringChanged(self) -> int:
    """
    Reads Qt's data member 'uint QSGTexturePrivate::filteringChanged'.
    """
    #  reads the data member uint QSGTexturePrivate::filteringChanged
    return self.uglySide.call(
        'ritual_get_17QSGTexturePrivate16filteringChanged',
    )

  @anisotropyChanged.GET
  def _getAnisotropyChanged(self) -> int:
    """
    Reads Qt's data member 'uint QSGTexturePrivate::anisotropyChanged'.
    """
    #  reads the data member uint QSGTexturePrivate::anisotropyChanged
    return self.uglySide.call(
        'ritual_get_17QSGTexturePrivate17anisotropyChanged',
    )

  @horizontalWrap.GET
  def _getHorizontalWrap(self) -> int:
    """
    Reads Qt's data member 'uint QSGTexturePrivate::horizontalWrap'.
    """
    #  reads the data member uint QSGTexturePrivate::horizontalWrap
    return self.uglySide.call(
        'ritual_get_17QSGTexturePrivate14horizontalWrap',
    )

  @verticalWrap.GET
  def _getVerticalWrap(self) -> int:
    """
    Reads Qt's data member 'uint QSGTexturePrivate::verticalWrap'.
    """
    #  reads the data member uint QSGTexturePrivate::verticalWrap
    return self.uglySide.call('ritual_get_17QSGTexturePrivate12verticalWrap')

  @mipmapMode.GET
  def _getMipmapMode(self) -> int:
    """
    Reads Qt's data member 'uint QSGTexturePrivate::mipmapMode'.
    """
    #  reads the data member uint QSGTexturePrivate::mipmapMode
    return self.uglySide.call('ritual_get_17QSGTexturePrivate10mipmapMode')

  @filterMode.GET
  def _getFilterMode(self) -> int:
    """
    Reads Qt's data member 'uint QSGTexturePrivate::filterMode'.
    """
    #  reads the data member uint QSGTexturePrivate::filterMode
    return self.uglySide.call('ritual_get_17QSGTexturePrivate10filterMode')

  @anisotropyLevel.GET
  def _getAnisotropyLevel(self) -> int:
    """
    Reads Qt's data member 'uint QSGTexturePrivate::anisotropyLevel'.
    """
    #  reads the data member uint QSGTexturePrivate::anisotropyLevel
    return self.uglySide.call(
        'ritual_get_17QSGTexturePrivate15anisotropyLevel',
    )

  def hasDirtySamplerOptions(self) -> bool:
    """
    Calls Qt's 'bool QSGTexturePrivate::hasDirtySamplerOptions() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgtextureprivate.html#hasDirtySamplerOptions
    """
    #  bool QSGTexturePrivate::hasDirtySamplerOptions() const
    return self.uglySide.call(
        'ritual_ZNK17QSGTexturePrivate22hasDirtySamplerOptionsEv',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @wrapChanged.SET
  def _setWrapChanged(self, value: int) -> None:
    """
    Writes Qt's data member 'uint QSGTexturePrivate::wrapChanged'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('wrapChanged', value, int)
    #  writes the data member uint QSGTexturePrivate::wrapChanged
    self.uglySide.call('ritual_set_17QSGTexturePrivate11wrapChanged', value)

  @filteringChanged.SET
  def _setFilteringChanged(self, value: int) -> None:
    """
    Writes Qt's data member 'uint QSGTexturePrivate::filteringChanged'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('filteringChanged', value, int)
    #  writes the data member uint QSGTexturePrivate::filteringChanged
    self.uglySide.call(
        'ritual_set_17QSGTexturePrivate16filteringChanged', value,
    )

  @anisotropyChanged.SET
  def _setAnisotropyChanged(self, value: int) -> None:
    """
    Writes Qt's data member 'uint QSGTexturePrivate::anisotropyChanged'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('anisotropyChanged', value, int)
    #  writes the data member uint QSGTexturePrivate::anisotropyChanged
    self.uglySide.call(
        'ritual_set_17QSGTexturePrivate17anisotropyChanged', value,
    )

  @horizontalWrap.SET
  def _setHorizontalWrap(self, value: int) -> None:
    """
    Writes Qt's data member 'uint QSGTexturePrivate::horizontalWrap'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('horizontalWrap', value, int)
    #  writes the data member uint QSGTexturePrivate::horizontalWrap
    self.uglySide.call(
        'ritual_set_17QSGTexturePrivate14horizontalWrap', value,
    )

  @verticalWrap.SET
  def _setVerticalWrap(self, value: int) -> None:
    """
    Writes Qt's data member 'uint QSGTexturePrivate::verticalWrap'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('verticalWrap', value, int)
    #  writes the data member uint QSGTexturePrivate::verticalWrap
    self.uglySide.call('ritual_set_17QSGTexturePrivate12verticalWrap', value)

  @mipmapMode.SET
  def _setMipmapMode(self, value: int) -> None:
    """
    Writes Qt's data member 'uint QSGTexturePrivate::mipmapMode'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('mipmapMode', value, int)
    #  writes the data member uint QSGTexturePrivate::mipmapMode
    self.uglySide.call('ritual_set_17QSGTexturePrivate10mipmapMode', value)

  @filterMode.SET
  def _setFilterMode(self, value: int) -> None:
    """
    Writes Qt's data member 'uint QSGTexturePrivate::filterMode'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('filterMode', value, int)
    #  writes the data member uint QSGTexturePrivate::filterMode
    self.uglySide.call('ritual_set_17QSGTexturePrivate10filterMode', value)

  @anisotropyLevel.SET
  def _setAnisotropyLevel(self, value: int) -> None:
    """
    Writes Qt's data member 'uint QSGTexturePrivate::anisotropyLevel'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('anisotropyLevel', value, int)
    #  writes the data member uint QSGTexturePrivate::anisotropyLevel
    self.uglySide.call(
        'ritual_set_17QSGTexturePrivate15anisotropyLevel', value,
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

  @overload(QSGTexture)
  @overload(NoneType)
  def __init__(self, t: Optional[QSGTexture]) -> None:
    """
    Notes what was given, for Qt's
    'QSGTexturePrivate::QSGTexturePrivate(QSGTexture *t)', which is called at
    the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgtextureprivate.html#QSGTexturePrivate

    Parameters
    ----------

    t : Optional[QSGTexture]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  QSGTexturePrivate::QSGTexturePrivate(QSGTexture *t)
    self._noteCreation(QSGTexturePrivate, lambda: Rituals.callFrom(
        'QtQuick', 'ritual_ZN17QSGTexturePrivateC1EP10QSGTexture',
        self._addressOf(t),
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

  def q_func(self) -> Optional[QSGTexture]:
    """
    Calls Qt's 'QSGTexture *QSGTexturePrivate::q_func()'.

    Qt's own words: https://doc.qt.io/qt-6/qsgtextureprivate.html#q_func

    Returns
    -------

    Optional[QSGTexture]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QSGTexture *QSGTexturePrivate::q_func()
    address = self.uglySide.call('ritual_ZN17QSGTexturePrivate6q_funcEv')
    from . import QSGTexture
    return QSGTexture._cuteAt(address)

  def resetDirtySamplerOptions(self) -> None:
    """
    Calls Qt's 'void QSGTexturePrivate::resetDirtySamplerOptions()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgtextureprivate.html#resetDirtySamplerOptions
    """
    #  void QSGTexturePrivate::resetDirtySamplerOptions()
    self.uglySide.call(
        'ritual_ZN17QSGTexturePrivate24resetDirtySamplerOptionsEv',
    )
