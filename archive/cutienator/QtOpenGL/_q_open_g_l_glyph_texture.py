"""
QOpenGLGlyphTexture binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtOpenGL/6.12.0/QtOpenGL/private/qopengltextureglyphcache_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means QOpenGLGlyphTexture to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import WAIT
from ..occult import Rituals
from ..QtGui import QOpenGLSharedResource

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtGui import QOpenGLContext
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QOpenGLContext = WAIT['QOpenGLContext']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QOpenGLGlyphTexture(QOpenGLSharedResource):
  """
  The cute side of Qt's QOpenGLGlyphTexture: a plain Python object standing
  in front of one C++ QOpenGLGlyphTexture.

  It is built on the cute 'QOpenGLSharedResource', as Qt's
  QOpenGLGlyphTexture is built on Qt's QOpenGLSharedResource, and has
  everything that class has.

  What exists
  -----------

  Every function of Qt's QOpenGLGlyphTexture that has a ritual and that
  Python can call so far, 2 names in all: 'freeResource',
  'invalidateResource'. It can be made from Python, in 1 way; see '__init__'.
  The data members of Qt's QOpenGLGlyphTexture that Python can read are
  attributes, 4 in all: 'm_texture', 'm_fbo', 'm_width', 'm_height'; see the
  section 'NAMESPACE'.

  What to expect
  --------------

  - The C++ QOpenGLGlyphTexture is created at the first use, not by
    'QOpenGLGlyphTexture(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QOpenGLGlyphTexture.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QOpenGLGlyphTexture'

  #  A C++ QOpenGLGlyphTexture Python makes is of a Cute++ class, in which
  #  Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QOpenGLGlyphTexture'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QOpenGLGlyphTexture, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  m_texture = Field()
  m_fbo = Field()
  m_width = Field()
  m_height = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_texture.GET
  def _getM_texture(self) -> int:
    """
    Reads Qt's data member 'GLuint QOpenGLGlyphTexture::m_texture'.
    """
    #  reads the data member GLuint QOpenGLGlyphTexture::m_texture
    return self.uglySide.call('ritual_get_19QOpenGLGlyphTexture9m_texture')

  @m_fbo.GET
  def _getM_fbo(self) -> int:
    """
    Reads Qt's data member 'GLuint QOpenGLGlyphTexture::m_fbo'.
    """
    #  reads the data member GLuint QOpenGLGlyphTexture::m_fbo
    return self.uglySide.call('ritual_get_19QOpenGLGlyphTexture5m_fbo')

  @m_width.GET
  def _getM_width(self) -> int:
    """
    Reads Qt's data member 'int QOpenGLGlyphTexture::m_width'.
    """
    #  reads the data member int QOpenGLGlyphTexture::m_width
    return self.uglySide.call('ritual_get_19QOpenGLGlyphTexture7m_width')

  @m_height.GET
  def _getM_height(self) -> int:
    """
    Reads Qt's data member 'int QOpenGLGlyphTexture::m_height'.
    """
    #  reads the data member int QOpenGLGlyphTexture::m_height
    return self.uglySide.call('ritual_get_19QOpenGLGlyphTexture8m_height')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_texture.SET
  def _setM_texture(self, value: int) -> None:
    """
    Writes Qt's data member 'GLuint QOpenGLGlyphTexture::m_texture'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_texture', value, int)
    #  writes the data member GLuint QOpenGLGlyphTexture::m_texture
    self.uglySide.call('ritual_set_19QOpenGLGlyphTexture9m_texture', value)

  @m_fbo.SET
  def _setM_fbo(self, value: int) -> None:
    """
    Writes Qt's data member 'GLuint QOpenGLGlyphTexture::m_fbo'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_fbo', value, int)
    #  writes the data member GLuint QOpenGLGlyphTexture::m_fbo
    self.uglySide.call('ritual_set_19QOpenGLGlyphTexture5m_fbo', value)

  @m_width.SET
  def _setM_width(self, value: int) -> None:
    """
    Writes Qt's data member 'int QOpenGLGlyphTexture::m_width'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_width', value, int)
    #  writes the data member int QOpenGLGlyphTexture::m_width
    self.uglySide.call('ritual_set_19QOpenGLGlyphTexture7m_width', value)

  @m_height.SET
  def _setM_height(self, value: int) -> None:
    """
    Writes Qt's data member 'int QOpenGLGlyphTexture::m_height'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_height', value, int)
    #  writes the data member int QOpenGLGlyphTexture::m_height
    self.uglySide.call('ritual_set_19QOpenGLGlyphTexture8m_height', value)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(QOpenGLContext)
  @overload(NoneType)
  def __init__(self, ctx: Optional[QOpenGLContext]) -> None:
    """
    Notes what was given, for Qt's
    'QOpenGLGlyphTexture::QOpenGLGlyphTexture(QOpenGLContext *ctx)', which is
    called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglglyphtexture.html#QOpenGLGlyphTexture

    Parameters
    ----------

    ctx : Optional[QOpenGLContext]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  QOpenGLGlyphTexture::QOpenGLGlyphTexture(QOpenGLContext *ctx)
    self._noteCreation(QOpenGLGlyphTexture, lambda: Rituals.callFrom(
        'QtOpenGL', 'ritual_ZN19QOpenGLGlyphTextureC1EP14QOpenGLContext',
        self._addressOf(ctx),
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

  @overload(QOpenGLContext)
  @overload(NoneType)
  def freeResource(self, context: Optional[QOpenGLContext]) -> None:
    """
    Calls Qt's 'void QOpenGLGlyphTexture::freeResource(QOpenGLContext
    *context)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglglyphtexture.html#freeResource

    Parameters
    ----------

    context : Optional[QOpenGLContext]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QOpenGLGlyphTexture::freeResource(QOpenGLContext *context)
    ritual = 'ritual_ZN19QOpenGLGlyphTexture12freeResourceEP14QOpenGLContext'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN19QOpenGLGlyphTexture12freeResourceEP14QOpenGLConte'
          'xt')
    self.uglySide.call(ritual, self._addressOf(context))

  def invalidateResource(self) -> None:
    """
    Calls Qt's 'void QOpenGLGlyphTexture::invalidateResource()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglglyphtexture.html#invalidateResource
    """
    #  void QOpenGLGlyphTexture::invalidateResource()
    ritual = 'ritual_ZN19QOpenGLGlyphTexture18invalidateResourceEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN19QOpenGLGlyphTexture18invalidateResourceEv'
    self.uglySide.call(ritual)
