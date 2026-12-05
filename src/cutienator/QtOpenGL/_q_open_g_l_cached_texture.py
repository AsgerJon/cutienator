"""
QOpenGLCachedTexture binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtOpenGL/6.12.0/QtOpenGL/private/qopengltexturecache_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means QOpenGLCachedTexture to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals
from . import QOpenGLTextureUploader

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


class QOpenGLCachedTexture(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QOpenGLCachedTexture: a plain Python object standing
  in front of one C++ QOpenGLCachedTexture.

  C++ hands a QOpenGLCachedTexture around as a copy, so every C++
  QOpenGLCachedTexture behind a cute one is Python's own: it is removed, by
  the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QOpenGLCachedTexture that has a ritual and that
  Python can call so far, 2 names in all: 'id', 'options'. It can be made
  from Python, in 2 ways; see '__init__'. The data members of Qt's
  QOpenGLCachedTexture that Python can read are attributes, 2 in all:
  'm_resource', 'm_options'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QOpenGLCachedTexture::~QOpenGLCachedTexture()': the destructor:
    Python removes its C++ QOpenGLCachedTexture by it, and has no other use
    for it.

  What to expect
  --------------

  - The C++ QOpenGLCachedTexture is created at the first use, not by
    'QOpenGLCachedTexture(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QOpenGLCachedTexture back gives a copy the ritual
    made for Python, in a new cute QOpenGLCachedTexture.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QOpenGLCachedTexture'

  #  Qt's '~QOpenGLCachedTexture()'. Naming it makes this a value class:
  #  Python owns every C++ QOpenGLCachedTexture behind a cute one, and
  #  removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN20QOpenGLCachedTextureD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QOpenGLCachedTexture, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  m_resource = Field()
  m_options = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_resource.GET
  def _getM_resource(self) -> Optional[QOpenGLSharedResourceGuard]:
    """
    Reads Qt's data member 'QOpenGLSharedResourceGuard *
    QOpenGLCachedTexture::m_resource'.
    """
    #  reads the data member QOpenGLSharedResourceGuard *
    #      QOpenGLCachedTexture::m_resource
    address = self.uglySide.call(
        'ritual_get_20QOpenGLCachedTexture10m_resource',
    )
    from ..QtGui import QOpenGLSharedResourceGuard
    return QOpenGLSharedResourceGuard._cuteAt(address)

  @m_options.GET
  def _getM_options(self) -> QOpenGLTextureUploader.BindOptions:
    """
    Reads Qt's data member 'QOpenGLTextureUploader::BindOptions
    QOpenGLCachedTexture::m_options'.
    """
    #  reads the data member QOpenGLTextureUploader::BindOptions
    #      QOpenGLCachedTexture::m_options
    return QOpenGLTextureUploader.BindOptions(self.uglySide.call(
        'ritual_get_20QOpenGLCachedTexture9m_options',
    ))

  def id(self) -> int:
    """
    Calls Qt's 'GLuint QOpenGLCachedTexture::id() const'.

    Qt's own words: https://doc.qt.io/qt-6/qopenglcachedtexture.html#id
    """
    #  GLuint QOpenGLCachedTexture::id() const
    return self.uglySide.call('ritual_ZNK20QOpenGLCachedTexture2idEv')

  def options(self) -> QOpenGLTextureUploader.BindOptions:
    """
    Calls Qt's 'QOpenGLTextureUploader::BindOptions
    QOpenGLCachedTexture::options() const'.

    Qt's own words: https://doc.qt.io/qt-6/qopenglcachedtexture.html#options

    Returns
    -------

    QOpenGLTextureUploader.BindOptions
      The value standing for the combination Qt gave back.
    """
    #  QOpenGLTextureUploader::BindOptions QOpenGLCachedTexture::options()
    #      const
    return QOpenGLTextureUploader.BindOptions(self.uglySide.call(
        'ritual_ZNK20QOpenGLCachedTexture7optionsEv',
    ))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_resource.SET
  def _setM_resource(self, value: QOpenGLSharedResourceGuard) -> None:
    """
    Writes Qt's data member 'QOpenGLSharedResourceGuard *
    QOpenGLCachedTexture::m_resource'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from ..QtGui import QOpenGLSharedResourceGuard
    if not isinstance(value, (QOpenGLSharedResourceGuard, NoneType)):
      raise TypeException(
          'm_resource', value, QOpenGLSharedResourceGuard, NoneType)
    #  writes the data member QOpenGLSharedResourceGuard *
    #      QOpenGLCachedTexture::m_resource
    self.uglySide.call(
        'ritual_set_20QOpenGLCachedTexture10m_resource',
        self._addressOf(value),
    )

  @m_options.SET
  def _setM_options(self, value: QOpenGLTextureUploader.BindOptions) -> None:
    """
    Writes Qt's data member 'QOpenGLTextureUploader::BindOptions
    QOpenGLCachedTexture::m_options'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, QOpenGLTextureUploader.BindOptions):
      raise TypeException(
          'm_options', value, QOpenGLTextureUploader.BindOptions)
    #  writes the data member QOpenGLTextureUploader::BindOptions
    #      QOpenGLCachedTexture::m_options
    self.uglySide.call(
        'ritual_set_20QOpenGLCachedTexture9m_options', value.value,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QOpenGLCachedTexture:
    """
    Gives a new QOpenGLCachedTexture made by Qt's copy constructor: a C++
    QOpenGLCachedTexture of its own, which Python owns, holding what this one
    holds.
    """
    return QOpenGLCachedTexture(self)

  def __deepcopy__(self, memo: dict) -> QOpenGLCachedTexture:
    """As '__copy__': C++ copies a QOpenGLCachedTexture whole."""
    return QOpenGLCachedTexture(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(int, QOpenGLTextureUploader.BindOptions, QOpenGLContext)
  @overload(int, QOpenGLTextureUploader.BindOptions, NoneType)
  def __init__(
      self,
      id: int,
      options: QOpenGLTextureUploader.BindOptions,
      context: Optional[QOpenGLContext],
  ) -> None:
    """
    Notes what was given, for Qt's
    'QOpenGLCachedTexture::QOpenGLCachedTexture(GLuint id,
    QOpenGLTextureUploader::BindOptions options, QOpenGLContext *context)',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglcachedtexture.html#QOpenGLCachedTexture

    Parameters
    ----------

    id : int
      Passed on as it is.

    options : QOpenGLTextureUploader.BindOptions
      Passed on as its number.

    context : Optional[QOpenGLContext]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  QOpenGLCachedTexture::QOpenGLCachedTexture(GLuint id,
    #      QOpenGLTextureUploader::BindOptions options, QOpenGLContext
    #      *context)
    self._noteCreation(QOpenGLCachedTexture, lambda: Rituals.callFrom(
        'QtOpenGL',
        'ritual_ZN20QOpenGLCachedTextureC1Ej6QFlagsIN22QOpenGLTextureUpload'
        'er10BindOptionEEP14QOpenGLContext',
        id, options.value, self._addressOf(context),
    ))

  @overload(THIS)
  def __init__(self, other: QOpenGLCachedTexture) -> None:
    """
    Notes what was given, for Qt's
    'QOpenGLCachedTexture::QOpenGLCachedTexture(const QOpenGLCachedTexture
    &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglcachedtexture.html#QOpenGLCachedTexture

    Parameters
    ----------

    other : QOpenGLCachedTexture
      Passed on as a value: Qt reads the C++ QOpenGLCachedTexture, which
      stays Python's own.
    """
    #  QOpenGLCachedTexture::QOpenGLCachedTexture(const QOpenGLCachedTexture
    #      &other)
    self._noteCreation(QOpenGLCachedTexture, lambda: Rituals.callFrom(
        'QtOpenGL', 'ritual_ZN20QOpenGLCachedTextureC1ERKS_',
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
