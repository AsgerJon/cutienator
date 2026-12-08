"""
Qt3DRender::Render::FrontFace binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  Qt3DRender/6.12.0/Qt3DRender/private/renderstates_p.h, Qt 6.12.0. Changes
#  made here are lost.
#
#  Qt means Qt3DRender::Render::FrontFace to be private: it declares the
#  class in a header it calls private. cutienator does not care. Qt hands
#  objects of the class out all the same, and a class we are handed is a
#  class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals
from . import Qt3DRender

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class FrontFace(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's Qt3DRender::Render::FrontFace: a plain Python object
  standing in front of one C++ Qt3DRender::Render::FrontFace.

  C++ hands a Qt3DRender::Render::FrontFace around as a copy, so every C++
  Qt3DRender::Render::FrontFace behind a cute one is Python's own: it is
  removed, by the ritual named in '__delete_ritual__', when the cute object
  goes.

  What exists
  -----------

  Every function of Qt's Qt3DRender::Render::FrontFace that has a ritual and
  that Python can call so far, 1 name in all: 'updateProperties'. It can be
  made from Python, in 2 ways; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'Qt3DRender::Render::FrontFace::~FrontFace()': the destructor:
    Python removes its C++ Qt3DRender::Render::FrontFace by it, and has no
    other use for it.

  What to expect
  --------------

  - The C++ Qt3DRender::Render::FrontFace is created at the first use, not by
    'Qt3DRender::Render::FrontFace(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a Qt3DRender::Render::FrontFace back gives a copy the
    ritual made for Python, in a new cute Qt3DRender::Render::FrontFace.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'Qt3DRender::Render::FrontFace'

  #  A C++ Qt3DRender::Render::FrontFace Python makes is of a Cute++ class,
  #  in which Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_Qt3DRender_Render_FrontFace'

  #  The functions Qt calls itself that Qt3DRender::Render::FrontFace is the
  #  first to declare. A class of a program built on it can write one anew,
  #  and Qt then calls that. For each name: the key C++ knows the function
  #  by, what it gives, and what it takes.
  __virtual_functions__ = {
      'updateProperties': (
          ('_ZN10Qt3DRender6Render9FrontFace16updatePropertiesEPKNS_12QRend'
           'erStateE',
           ('nothing', 'nothing', ''),
           (
               ('address', 'address', 'Qt3DRender:Qt3DRender.QRenderState'),
           )),
      ),
  }

  #  Qt's '~Qt3DRender::Render::FrontFace()'. Naming it makes this a value
  #  class: Python owns every C++ Qt3DRender::Render::FrontFace behind a cute
  #  one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN10Qt3DRender6Render9FrontFaceD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> FrontFace:
    """
    Gives a new Qt3DRender::Render::FrontFace made by Qt's copy constructor:
    a C++ Qt3DRender::Render::FrontFace of its own, which Python owns,
    holding what this one holds.
    """
    return FrontFace(self)

  def __deepcopy__(self, memo: dict) -> FrontFace:
    """As '__copy__': C++ copies a Qt3DRender::Render::FrontFace whole."""
    return FrontFace(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'Qt3DRender::Render::FrontFace::FrontFace()', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-frontface.html#FrontFace
    """
    #  Qt3DRender::Render::FrontFace::FrontFace()
    self._noteCreation(FrontFace, lambda: Rituals.callFrom(
        'Qt3DRender', 'ritual_ZN10Qt3DRender6Render9FrontFaceC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: FrontFace) -> None:
    """
    Notes what was given, for Qt's
    'Qt3DRender::Render::FrontFace::FrontFace(const
    Qt3DRender::Render::FrontFace &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-frontface.html#FrontFace

    Parameters
    ----------

    other : FrontFace
      Passed on as a value: Qt reads the C++ Qt3DRender::Render::FrontFace,
      which stays Python's own.
    """
    #  Qt3DRender::Render::FrontFace::FrontFace(const
    #      Qt3DRender::Render::FrontFace &other)
    self._noteCreation(FrontFace, lambda: Rituals.callFrom(
        'Qt3DRender', 'ritual_ZN10Qt3DRender6Render9FrontFaceC1ERKS1_',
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

  @overload(WAIT['Qt3DRender.QRenderState'])
  @overload(NoneType)
  def updateProperties(
      self,
      node: Optional[Qt3DRender.QRenderState],
  ) -> None:
    """
    Calls Qt's 'void Qt3DRender::Render::FrontFace::updateProperties(const
    QRenderState *node)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-frontface.html#updateProperties

    Parameters
    ----------

    node : Optional[Qt3DRender.QRenderState]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void Qt3DRender::Render::FrontFace::updateProperties(const
    #      QRenderState *node)
    ritual = (
        'ritual_ZN10Qt3DRender6Render9FrontFace16updatePropertiesEPKNS_12QR'
        'enderStateE')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN10Qt3DRender6Render9FrontFace16updatePropertiesEPKN'
          'S_12QRenderStateE')
    self.uglySide.call(ritual, self._addressOf(node))
