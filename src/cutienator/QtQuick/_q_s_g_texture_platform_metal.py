"""
QSGTexturePlatformMetal binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick/6.12.0/QtQuick/private/qsgtexture_p.h, Qt 6.12.0. Changes made
#  here are lost.
#
#  Qt means QSGTexturePlatformMetal to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import WAIT
from ..occult import Rituals
from . import QNativeInterface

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


class QSGTexturePlatformMetal(QNativeInterface.QSGMetalTexture):
  """
  The cute side of Qt's QSGTexturePlatformMetal: a plain Python object
  standing in front of one C++ QSGTexturePlatformMetal.

  It is built on the cute 'QNativeInterface::QSGMetalTexture', as Qt's
  QSGTexturePlatformMetal is built on Qt's QNativeInterface::QSGMetalTexture,
  and has everything that class has.

  What exists
  -----------

  Every function of Qt's QSGTexturePlatformMetal that has a ritual and that
  Python can call so far, 1 name in all: 'nativeTexture'. It can be made from
  Python, in 1 way; see '__init__'. The data members of Qt's
  QSGTexturePlatformMetal that Python can read are attributes, 1 in all:
  'm_texture'; see the section 'NAMESPACE'.

  What to expect
  --------------

  - The C++ QSGTexturePlatformMetal is created at the first use, not by
    'QSGTexturePlatformMetal(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QSGTexturePlatformMetal.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QSGTexturePlatformMetal'

  #  What C++ makes a QSGTexturePlatformMetal of, unasked, where a
  #  QSGTexturePlatformMetal is taken: the one argument of each constructor
  #  Qt does not declare 'explicit'. A call given one of these where a
  #  QSGTexturePlatformMetal is taken makes one of it; see 'CuteSpace'.
  __implicit_from__ = ('QSGTexture',)

  #  A C++ QSGTexturePlatformMetal Python makes is of a Cute++ class, in
  #  which Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QSGTexturePlatformMetal'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QSGTexturePlatformMetal, each read and written
  #  by rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  m_texture = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_texture.GET
  def _getM_texture(self) -> Optional[QSGTexture]:
    """
    Reads Qt's data member 'QSGTexture * QSGTexturePlatformMetal::m_texture'.
    """
    #  reads the data member QSGTexture * QSGTexturePlatformMetal::m_texture
    address = self.uglySide.call(
        'ritual_get_23QSGTexturePlatformMetal9m_texture',
    )
    from . import QSGTexture
    return QSGTexture._cuteAt(address)

  def nativeTexture(self) -> Optional[int]:
    """
    Calls Qt's 'id QSGTexturePlatformMetal::nativeTexture() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgtextureplatformmetal.html#nativeTexture

    Returns
    -------

    Optional[int]
      The address Qt gave back, a 'id', as a number; None when Qt gave back
      no address.
    """
    #  id QSGTexturePlatformMetal::nativeTexture() const
    ritual = 'ritual_ZNK23QSGTexturePlatformMetal13nativeTextureEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK23QSGTexturePlatformMetal13nativeTextureEv'
    return self.uglySide.call(ritual)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_texture.SET
  def _setM_texture(self, value: QSGTexture) -> None:
    """
    Writes Qt's data member 'QSGTexture *
    QSGTexturePlatformMetal::m_texture'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    from . import QSGTexture
    if not isinstance(value, (QSGTexture, NoneType)):
      raise TypeException('m_texture', value, QSGTexture, NoneType)
    #  writes the data member QSGTexture * QSGTexturePlatformMetal::m_texture
    self.uglySide.call(
        'ritual_set_23QSGTexturePlatformMetal9m_texture',
        self._addressOf(value),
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
    'QSGTexturePlatformMetal::QSGTexturePlatformMetal(QSGTexture *t)', which
    is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgtextureplatformmetal.html

    Parameters
    ----------

    t : Optional[QSGTexture]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  QSGTexturePlatformMetal::QSGTexturePlatformMetal(QSGTexture *t)
    self._noteCreation(QSGTexturePlatformMetal, lambda: Rituals.callFrom(
        'QtQuick', 'ritual_ZN23QSGTexturePlatformMetalC1EP10QSGTexture',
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
