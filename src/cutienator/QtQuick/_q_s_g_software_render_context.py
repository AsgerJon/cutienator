"""
QSGSoftwareRenderContext binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick/6.12.0/QtQuick/private/qsgsoftwarecontext_p.h, Qt 6.12.0. Changes
#  made here are lost.
#
#  Qt means QSGSoftwareRenderContext to be private: it declares the class in
#  a header it calls private. cutienator does not care. Qt hands objects of
#  the class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import WAIT
from . import QSGRenderContext, QSGRendererInterface

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from ..QtCore import QMetaObject
  from ..QtGui import QImage
  from . import QSGRenderer, QSGTexture
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QImage = WAIT['QImage']
  QSGRenderer = WAIT['QSGRenderer']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QSGSoftwareRenderContext(QSGRenderContext):
  """
  The cute side of Qt's QSGSoftwareRenderContext: a plain Python object
  standing in front of one C++ QSGSoftwareRenderContext.

  It is built on the cute 'QSGRenderContext', as Qt's
  QSGSoftwareRenderContext is built on Qt's QSGRenderContext, and has
  everything that class has.

  What exists
  -----------

  Every function of Qt's QSGSoftwareRenderContext that has a ritual and that
  Python can call so far, 7 names in all: 'metaObject', 'initializeIfNeeded',
  'invalidate', 'renderNextFrame', 'createTexture', 'createRenderer',
  'maxTextureSize'. None can be made from Python: one comes out of a function
  of another class that gives one back. The data members of Qt's
  QSGSoftwareRenderContext that Python can read are attributes, 2 in all:
  'm_initialized', 'm_activePainter'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *QSGSoftwareRenderContext::qt_metacast(const char *a0)': one
    of Qt's own inner workings.
  - Qt's 'int QSGSoftwareRenderContext::qt_metacall(QMetaObject::Call a0, int
    a1, void **a2)': one of Qt's own inner workings.

  What has no ritual
  ------------------

  4 of the 13 functions Qt declares: 2 not a gap; 2 leans on
  'QSGSoftwareRenderContext.

  What to expect
  --------------

  - The C++ QSGSoftwareRenderContext is created at the first use, not by
    'QSGSoftwareRenderContext(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QSGSoftwareRenderContext.
  - Qt tells when it has removed the C++ QSGSoftwareRenderContext. Every call
    on the cute object, and every use of it as an argument, then raises
    'RuntimeError', and nothing reaches C++.
  - Each name of Qt's QSGSoftwareRenderContext that has no cute function yet,
    '__init__', holds a function that raises 'NotImplementedError', and its
    docstring says why.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QSGSoftwareRenderContext'

  #  A C++ QSGSoftwareRenderContext Python makes is of a C++ class of ours,
  #  in which Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QSGSoftwareRenderContext'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QSGSoftwareRenderContext, each read and written
  #  by rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  m_initialized = Field()
  m_activePainter = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_initialized.GET
  def _getM_initialized(self) -> bool:
    """
    Reads Qt's data member 'bool QSGSoftwareRenderContext::m_initialized'.
    """
    #  reads the data member bool QSGSoftwareRenderContext::m_initialized
    return self.uglySide.call(
        'ritual_get_24QSGSoftwareRenderContext13m_initialized',
    )

  @m_activePainter.GET
  def _getM_activePainter(self) -> Optional[QPainter]:
    """
    Reads Qt's data member 'QPainter *
    QSGSoftwareRenderContext::m_activePainter'.
    """
    #  reads the data member QPainter *
    #      QSGSoftwareRenderContext::m_activePainter
    address = self.uglySide.call(
        'ritual_get_24QSGSoftwareRenderContext15m_activePainter',
    )
    from ..QtGui import QPainter
    return QPainter._cuteAt(address)

  def metaObject(self) -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject *QSGSoftwareRenderContext::metaObject()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgsoftwarerendercontext.html#metaObject

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *QSGSoftwareRenderContext::metaObject() const
    address = self.uglySide.call(
        'ritual_ZNK24QSGSoftwareRenderContext10metaObjectEv',
    )
    from ..QtCore import QMetaObject
    return QMetaObject._cuteAt(address)

  @overload(QImage)
  @overload(QImage, int)
  def createTexture(
      self,
      image: QImage,
      flags: int = 1,
  ) -> Optional[QSGTexture]:
    """
    Calls Qt's 'QSGTexture *QSGSoftwareRenderContext::createTexture(const
    QImage &image, uint flags) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgsoftwarerendercontext.html#createTexture

    Parameters
    ----------

    image : QImage
      Passed on as a value: Qt reads the C++ QImage, which stays Python's
      own.

    flags : int
      Passed on as it is. May be left out, as in Qt: it is then 1.

    Returns
    -------

    Optional[QSGTexture]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QSGTexture *QSGSoftwareRenderContext::createTexture(const QImage
    #      &image, uint flags) const
    address = self.uglySide.call(
        'ritual_ZNK24QSGSoftwareRenderContext13createTextureERK6QImagej',
        self._valueOf(image), flags,
    )
    from . import QSGTexture
    return QSGTexture._cuteAt(address)

  def maxTextureSize(self) -> int:
    """
    Calls Qt's 'int QSGSoftwareRenderContext::maxTextureSize() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgsoftwarerendercontext.html#maxTextureSize
    """
    #  int QSGSoftwareRenderContext::maxTextureSize() const
    ritual = 'ritual_ZNK24QSGSoftwareRenderContext14maxTextureSizeEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK24QSGSoftwareRenderContext14maxTextureSizeEv'
    return self.uglySide.call(ritual)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_initialized.SET
  def _setM_initialized(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QSGSoftwareRenderContext::m_initialized'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_initialized', value, bool)
    #  writes the data member bool QSGSoftwareRenderContext::m_initialized
    self.uglySide.call(
        'ritual_set_24QSGSoftwareRenderContext13m_initialized', value,
    )

  @m_activePainter.SET
  def _setM_activePainter(self, value: QPainter) -> None:
    """
    Writes Qt's data member 'QPainter *
    QSGSoftwareRenderContext::m_activePainter'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from ..QtGui import QPainter
    if not isinstance(value, (QPainter, NoneType)):
      raise TypeException('m_activePainter', value, QPainter, NoneType)
    #  writes the data member QPainter *
    #      QSGSoftwareRenderContext::m_activePainter
    self.uglySide.call(
        'ritual_set_24QSGSoftwareRenderContext15m_activePainter',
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

  @staticmethod
  def __init__(*__, **_) -> Never:
    """
    Qt's 'QSGSoftwareRenderContext::QSGSoftwareRenderContext(QSGContext
    *ctx)': leans on
    'QSGSoftwareRenderContext::qt_metacall(QMetaObject::Call, int, void**)',
    which Qt's source does not mark for use from outside Qt and has no code
    for that could be taken.
    """
    raise NotImplementedError(
        "'QSGSoftwareRenderContext.__init__' has no cute function yet. Qt's "
        "'QSGSoftwareRenderContext::QSGSoftwareRenderContext(QSGContext "
        "*ctx)': leans on "
        "'QSGSoftwareRenderContext::qt_metacall(QMetaObject::Call, int, "
        "void**)', which Qt's source does not mark for use from outside Qt "
        "and has no code for that could be taken.")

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

  def initializeIfNeeded(self) -> None:
    """
    Calls Qt's 'void QSGSoftwareRenderContext::initializeIfNeeded()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgsoftwarerendercontext.html#initializeIfNeeded
    """
    #  void QSGSoftwareRenderContext::initializeIfNeeded()
    self.uglySide.call(
        'ritual_ZN24QSGSoftwareRenderContext18initializeIfNeededEv',
    )

  def invalidate(self) -> None:
    """
    Calls Qt's 'void QSGSoftwareRenderContext::invalidate()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgsoftwarerendercontext.html#invalidate
    """
    #  void QSGSoftwareRenderContext::invalidate()
    ritual = 'ritual_ZN24QSGSoftwareRenderContext10invalidateEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN24QSGSoftwareRenderContext10invalidateEv'
    self.uglySide.call(ritual)

  @overload(QSGRenderer)
  @overload(NoneType)
  def renderNextFrame(self, renderer: Optional[QSGRenderer]) -> None:
    """
    Calls Qt's 'void QSGSoftwareRenderContext::renderNextFrame(QSGRenderer
    *renderer)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgsoftwarerendercontext.html#renderNextFrame

    Parameters
    ----------

    renderer : Optional[QSGRenderer]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QSGSoftwareRenderContext::renderNextFrame(QSGRenderer *renderer)
    ritual = (
        'ritual_ZN24QSGSoftwareRenderContext15renderNextFrameEP11QSGRendere'
        'r')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN24QSGSoftwareRenderContext15renderNextFrameEP11QSGR'
          'enderer')
    self.uglySide.call(ritual, self._addressOf(renderer))

  @overload(QSGRendererInterface.RenderMode)
  def createRenderer(
      self,
      RenderMode: QSGRendererInterface.RenderMode,
  ) -> Optional[QSGRenderer]:
    """
    Calls Qt's 'QSGRenderer
    *QSGSoftwareRenderContext::createRenderer(QSGRendererInterface::
    RenderMode a0)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgsoftwarerendercontext.html#createRenderer

    Parameters
    ----------

    RenderMode : QSGRendererInterface.RenderMode
      Passed on as its number.

    Returns
    -------

    Optional[QSGRenderer]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QSGRenderer
    #      *QSGSoftwareRenderContext::createRenderer(QSGRendererInterface::
    #      RenderMode a0)
    ritual = (
        'ritual_ZN24QSGSoftwareRenderContext14createRendererEN20QSGRenderer'
        'Interface10RenderModeE')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN24QSGSoftwareRenderContext14createRendererEN20QSGRe'
          'ndererInterface10RenderModeE')
    address = self.uglySide.call(ritual, RenderMode.value)
    from . import QSGRenderer
    return QSGRenderer._cuteAt(address)
