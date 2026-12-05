"""
QSGPlainTexturePrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick/6.12.0/QtQuick/private/qsgplaintexture_p.h, Qt 6.12.0. Changes
#  made here are lost.
#
#  Qt means QSGPlainTexturePrivate to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..occult import Rituals
from . import QSGTexture, QSGTexturePrivate

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from . import QSGPlainTexture

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QSGPlainTexturePrivate(QSGTexturePrivate):
  """
  The cute side of Qt's QSGPlainTexturePrivate: a plain Python object
  standing in front of one C++ QSGPlainTexturePrivate.

  It is built on the cute 'QSGTexturePrivate', as Qt's QSGPlainTexturePrivate
  is built on Qt's QSGTexturePrivate, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QSGPlainTexturePrivate that has a ritual and that
  Python can call so far, 1 name in all: 'q_func'. It can be made from
  Python, in 1 way; see '__init__'. The data members of Qt's
  QSGPlainTexturePrivate that Python can read are attributes, 1 in all:
  'm_last_mipmap_filter'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'const QSGPlainTexture *QSGPlainTexturePrivate::q_func() const':
    takes in Python what 'QSGPlainTexture *QSGPlainTexturePrivate::q_func()'
    takes.

  What to expect
  --------------

  - The C++ QSGPlainTexturePrivate is created at the first use, not by
    'QSGPlainTexturePrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QSGPlainTexturePrivate.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QSGPlainTexturePrivate'

  #  What C++ makes a QSGPlainTexturePrivate of, unasked, where a
  #  QSGPlainTexturePrivate is taken: the one argument of each constructor Qt
  #  does not declare 'explicit'. A call given one of these where a
  #  QSGPlainTexturePrivate is taken makes one of it; see 'CuteSpace'.
  __implicit_from__ = ('QSGTexture',)

  #  A C++ QSGPlainTexturePrivate Python makes is of a Cute++ class, in which
  #  Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QSGPlainTexturePrivate'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QSGPlainTexturePrivate, each read and written
  #  by rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  m_last_mipmap_filter = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_last_mipmap_filter.GET
  def _getM_last_mipmap_filter(self) -> QSGTexture.Filtering:
    """
    Reads Qt's data member 'QSGTexture::Filtering
    QSGPlainTexturePrivate::m_last_mipmap_filter'.
    """
    #  reads the data member QSGTexture::Filtering
    #      QSGPlainTexturePrivate::m_last_mipmap_filter
    return QSGTexture.Filtering(self.uglySide.call(
        'ritual_get_22QSGPlainTexturePrivate20m_last_mipmap_filter',
    ))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_last_mipmap_filter.SET
  def _setM_last_mipmap_filter(self, value: QSGTexture.Filtering) -> None:
    """
    Writes Qt's data member 'QSGTexture::Filtering
    QSGPlainTexturePrivate::m_last_mipmap_filter'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, QSGTexture.Filtering):
      raise TypeException(
          'm_last_mipmap_filter', value, QSGTexture.Filtering)
    #  writes the data member QSGTexture::Filtering
    #      QSGPlainTexturePrivate::m_last_mipmap_filter
    self.uglySide.call(
        'ritual_set_22QSGPlainTexturePrivate20m_last_mipmap_filter',
        value.value,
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
    'QSGPlainTexturePrivate::QSGPlainTexturePrivate(QSGTexture *t)', which is
    called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgplaintextureprivate.html#QSGPlainTexturePrivate

    Parameters
    ----------

    t : Optional[QSGTexture]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  QSGPlainTexturePrivate::QSGPlainTexturePrivate(QSGTexture *t)
    self._noteCreation(QSGPlainTexturePrivate, lambda: Rituals.callFrom(
        'QtQuick', 'ritual_ZN22QSGPlainTexturePrivateC1EP10QSGTexture',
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

  def q_func(self) -> Optional[QSGPlainTexture]:
    """
    Calls Qt's 'QSGPlainTexture *QSGPlainTexturePrivate::q_func()'.

    Qt's own words: https://doc.qt.io/qt-6/qsgplaintextureprivate.html#q_func

    Returns
    -------

    Optional[QSGPlainTexture]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QSGPlainTexture *QSGPlainTexturePrivate::q_func()
    address = self.uglySide.call(
        'ritual_ZN22QSGPlainTexturePrivate6q_funcEv',
    )
    from . import QSGPlainTexture
    return QSGPlainTexture._cuteAt(address)
