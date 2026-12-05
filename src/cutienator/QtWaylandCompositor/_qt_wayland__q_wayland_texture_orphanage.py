"""
QtWayland::QWaylandTextureOrphanage binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtWaylandCompositor/6.12.0/QtWaylandCompositor/private/qwltextureorphanage_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means QtWayland::QWaylandTextureOrphanage to be private: it declares
#  the class in a header it calls private. cutienator does not care. Qt hands
#  objects of the class out all the same, and a class we are handed is a
#  class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, WAIT
from ..occult import Rituals
from ..QtCore import QMultiHash, QObject

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QMetaObject
  from ..QtGui import QOpenGLContext
  from ..QtOpenGL import QOpenGLTexture
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QOpenGLContext = WAIT['QOpenGLContext']
  QOpenGLTexture = WAIT['QOpenGLTexture']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QWaylandTextureOrphanage(QObject):
  """
  The cute side of Qt's QtWayland::QWaylandTextureOrphanage: a plain Python
  object standing in front of one C++ QtWayland::QWaylandTextureOrphanage.

  It is built on the cute 'QObject', as Qt's
  QtWayland::QWaylandTextureOrphanage is built on Qt's QObject, and has
  everything that class has.

  What exists
  -----------

  Every function of Qt's QtWayland::QWaylandTextureOrphanage that has a
  ritual and that Python can call so far, 7 names in all: 'metaObject', 'tr',
  'instance', 'admitTexture', 'deleteTextures',
  'onContextAboutToBeDestroyed', 'deleteTexturesByContext'. It can be made
  from Python, in 1 way; see '__init__'. The data members of Qt's
  QtWayland::QWaylandTextureOrphanage that Python can read are attributes, 1
  in all: 'm_orphanedTextures'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *QtWayland::QWaylandTextureOrphanage::qt_metacast(const char
    *a0)': one of Qt's own inner workings.
  - Qt's 'int
    QtWayland::QWaylandTextureOrphanage::qt_metacall(QMetaObject::Call a0,
    int a1, void **a2)': one of Qt's own inner workings.
  - Qt's 'QtWayland::QWaylandTextureOrphanage::~QWaylandTextureOrphanage()':
    the destructor: Python never removes a C++
    QtWayland::QWaylandTextureOrphanage.

  What has no ritual
  ------------------

  2 of the 13 functions Qt declares: 2 not a gap.

  What to expect
  --------------

  - The C++ QtWayland::QWaylandTextureOrphanage is created at the first use,
    not by 'QtWayland::QWaylandTextureOrphanage(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QtWayland::QWaylandTextureOrphanage.
  - Qt tells when it has removed the C++ QtWayland::QWaylandTextureOrphanage.
    Every call on the cute object, and every use of it as an argument, then
    raises 'RuntimeError', and nothing reaches C++.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(str)
  @overload(NoneType)
  @overload(str, str)
  @overload(str, NoneType)
  @overload(NoneType, str)
  @overload(NoneType, NoneType)
  @overload(str, str, int)
  @overload(str, NoneType, int)
  @overload(NoneType, str, int)
  @overload(NoneType, NoneType, int)
  def tr(s: Optional[str], c: Optional[str] = None, n: int = -1) -> str:
    """
    Calls Qt's 'QString QtWayland::QWaylandTextureOrphanage::tr(const char
    *s, const char *c, int n)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtwayland-qwaylandtextureorphanage.html#tr

    Parameters
    ----------

    s : Optional[str]
      Passed on as the bytes of the text. None is passed on as no text.

    c : Optional[str]
      Passed on as the bytes of the text. None is passed on as no text. May
      be left out, as in Qt: it is then None.

    n : int
      Passed on as it is. May be left out, as in Qt: it is then -1.

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QtWayland::QWaylandTextureOrphanage::tr(const char *s, const
    #      char *c, int n)
    return Rituals.callFrom(
        'QtWaylandCompositor',
        'ritual_ZN9QtWayland24QWaylandTextureOrphanage2trEPKcS2_i',
        CuteMixin._bytesOf(s), CuteMixin._bytesOf(c), n,
    )

  @staticmethod
  def instance() -> Optional[QWaylandTextureOrphanage]:
    """
    Calls Qt's 'QWaylandTextureOrphanage
    *QtWayland::QWaylandTextureOrphanage::instance()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtwayland-qwaylandtextureorphanage.html#instance

    Returns
    -------

    Optional[QWaylandTextureOrphanage]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QWaylandTextureOrphanage
    #      *QtWayland::QWaylandTextureOrphanage::instance()
    address = Rituals.callFrom(
        'QtWaylandCompositor',
        'ritual_ZN9QtWayland24QWaylandTextureOrphanage8instanceEv',
    )
    return QWaylandTextureOrphanage._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QtWayland::QWaylandTextureOrphanage'

  #  A C++ QtWayland::QWaylandTextureOrphanage Python makes is of a Cute++
  #  class, in which Python can take functions over. This ritual hands one
  #  over; see 'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QtWayland_QWaylandTextureOrphanage'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QtWayland::QWaylandTextureOrphanage, each read
  #  and written by rituals of its own. A member that is a value of a class
  #  is read in place: what reading it gives stands for the member itself, so
  #  a change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  m_orphanedTextures = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_orphanedTextures.GET
  def _getM_orphanedTextures(
      self,
  ) -> QMultiHash[QOpenGLContext, QOpenGLTexture]:
    """
    Reads Qt's data member 'QMultiHash<QOpenGLContext *, QOpenGLTexture *>
    QtWayland::QWaylandTextureOrphanage::m_orphanedTextures' in place: what
    it gives stands for the member itself, and a change made through it
    changes this QtWayland::QWaylandTextureOrphanage. It keeps this object
    alive while it is held.
    """
    #  reads the data member QMultiHash<QOpenGLContext *, QOpenGLTexture *>
    #      QtWayland::QWaylandTextureOrphanage::m_orphanedTextures
    address = self.uglySide.call(
        'ritual_get_9QtWayland24QWaylandTextureOrphanage18m_orphanedTexture'
        's',
    )
    from ..QtOpenGL import QOpenGLTexture
    return QMultiHash[QOpenGLContext, QOpenGLTexture]._cuteInside(address, self)

  def metaObject(self) -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject
    *QtWayland::QWaylandTextureOrphanage::metaObject() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtwayland-qwaylandtextureorphanage.html#metaObject

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *QtWayland::QWaylandTextureOrphanage::metaObject()
    #      const
    address = self.uglySide.call(
        'ritual_ZNK9QtWayland24QWaylandTextureOrphanage10metaObjectEv',
    )
    from ..QtCore import QMetaObject
    return QMetaObject._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_orphanedTextures.SET
  def _setM_orphanedTextures(
      self,
      value: QMultiHash[QOpenGLContext, QOpenGLTexture],
  ) -> None:
    """
    Writes Qt's data member 'QMultiHash<QOpenGLContext *, QOpenGLTexture *>
    QtWayland::QWaylandTextureOrphanage::m_orphanedTextures'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    from ..QtOpenGL import QOpenGLTexture
    if isinstance(value, (list, tuple)):
      value = QMultiHash[QOpenGLContext, QOpenGLTexture](value)
    if not isinstance(value, QMultiHash[QOpenGLContext, QOpenGLTexture]):
      raise TypeException(
          'm_orphanedTextures', value, QMultiHash[QOpenGLContext, QOpenGLTexture])
    #  writes the data member QMultiHash<QOpenGLContext *, QOpenGLTexture *>
    #      QtWayland::QWaylandTextureOrphanage::m_orphanedTextures
    self.uglySide.call(
        'ritual_set_9QtWayland24QWaylandTextureOrphanage18m_orphanedTexture'
        's',
        self._valueOf(value),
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

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QtWayland::QWaylandTextureOrphanage::QWaylandTextureOrphanage()', which
    is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qtwayland-qwaylandtextureorphanage.html
    """
    #  QtWayland::QWaylandTextureOrphanage::QWaylandTextureOrphanage()
    self._noteCreation(QWaylandTextureOrphanage, lambda: Rituals.callFrom(
        'QtWaylandCompositor',
        'ritual_ZN9QtWayland24QWaylandTextureOrphanageC1Ev',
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

  @overload(QOpenGLTexture, QOpenGLContext)
  @overload(QOpenGLTexture, NoneType)
  @overload(NoneType, QOpenGLContext)
  @overload(NoneType, NoneType)
  def admitTexture(
      self,
      tex: Optional[QOpenGLTexture],
      ctx: Optional[QOpenGLContext],
  ) -> None:
    """
    Calls Qt's 'void
    QtWayland::QWaylandTextureOrphanage::admitTexture(QOpenGLTexture *tex,
    QOpenGLContext *ctx)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtwayland-qwaylandtextureorphanage.html

    Parameters
    ----------

    tex : Optional[QOpenGLTexture]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    ctx : Optional[QOpenGLContext]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QtWayland::QWaylandTextureOrphanage::admitTexture(QOpenGLTexture
    #      *tex, QOpenGLContext *ctx)
    self.uglySide.call(
        'ritual_ZN9QtWayland24QWaylandTextureOrphanage12admitTextureEP14QOp'
        'enGLTextureP14QOpenGLContext',
        self._addressOf(tex), self._addressOf(ctx),
    )

  def deleteTextures(self) -> None:
    """
    Calls Qt's 'void QtWayland::QWaylandTextureOrphanage::deleteTextures()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtwayland-qwaylandtextureorphanage.html
    """
    #  void QtWayland::QWaylandTextureOrphanage::deleteTextures()
    self.uglySide.call(
        'ritual_ZN9QtWayland24QWaylandTextureOrphanage14deleteTexturesEv',
    )

  @overload(QOpenGLContext)
  @overload(NoneType)
  def onContextAboutToBeDestroyed(
      self,
      ctx: Optional[QOpenGLContext],
  ) -> None:
    """
    Calls Qt's 'void
    QtWayland::QWaylandTextureOrphanage::onContextAboutToBeDestroyed(
    QOpenGLContext *ctx)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtwayland-qwaylandtextureorphanage.html

    Parameters
    ----------

    ctx : Optional[QOpenGLContext]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QtWayland::QWaylandTextureOrphanage::onContextAboutToBeDestroyed(
    #      QOpenGLContext *ctx)
    self.uglySide.call(
        'ritual_ZN9QtWayland24QWaylandTextureOrphanage27onContextAboutToBeD'
        'estroyedEP14QOpenGLContext',
        self._addressOf(ctx),
    )

  @overload(QOpenGLContext)
  @overload(NoneType)
  def deleteTexturesByContext(self, ctx: Optional[QOpenGLContext]) -> None:
    """
    Calls Qt's 'void
    QtWayland::QWaylandTextureOrphanage::deleteTexturesByContext(
    QOpenGLContext *ctx)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtwayland-qwaylandtextureorphanage.html

    Parameters
    ----------

    ctx : Optional[QOpenGLContext]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QtWayland::QWaylandTextureOrphanage::deleteTexturesByContext(
    #      QOpenGLContext *ctx)
    self.uglySide.call(
        'ritual_ZN9QtWayland24QWaylandTextureOrphanage23deleteTexturesByCon'
        'textEP14QOpenGLContext',
        self._addressOf(ctx),
    )
