"""
QRhiGles2NativeHandles binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by hand on 2026-12-15, whole, and kept by hand; see
#  bin/dev_tooling/by_hand.txt. Qt declares QRhiGles2NativeHandles in
#  'rhi/qrhi_platform.h', a folder of headers ClassGenerator writes no class
#  file for.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.desc import Field
from worktoy.dispatch import overload
from worktoy.waitaminute import TypeException
from worktoy.waitaminute.desc import ReadOnlyError

from ..occult import Rituals
from . import QOpenGLContext, QRhiNativeHandles

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, Optional, Tuple


class QRhiGles2NativeHandles(QRhiNativeHandles):
  """
  The cute side of Qt's QRhiGles2NativeHandles: the OpenGL context a QRhi
  draws with. A QRhi that draws by OpenGL gives one:

    context = rhi.nativeHandles().context

  And a program makes one to have a QRhi draw with an OpenGL context of its
  own, 'context', in the place of one the QRhi makes:

    handles = QRhiGles2NativeHandles()
    handles.context = context
    rhi = QRhi.create(
        QRhi.Implementation.OpenGLES2, params, QRhi.Flag.NULL, handles)

  It is built on the cute 'QRhiNativeHandles', as Qt's is on Qt's.

  A struct of C++ with one data member. C++ hands one around as a copy, so
  the C++ object behind one a program makes is Python's own: it is removed,
  by the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  The data member of Qt's struct, the attribute 'context', None in one just
  made. It can be made from Python, in 2 ways; see '__init__'.

  What to expect
  --------------

  - One a QRhi gives is inside that QRhi: it keeps the QRhi alive while it
    is held, and its 'context' cannot be set, as in C++. A context the QRhi
    made goes with the QRhi; its cute object keeps the QRhi alive too.
  - The context set on one a program made is held by this object, and by a
    QRhi made on it until that QRhi is gone. That QRhi does not remove it.
  - Anything but a QOpenGLContext or None is refused with 'TypeException',
    and never reaches C++.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QRhiGles2NativeHandles'

  #  The destructor the compiler writes for the struct. Naming it makes
  #  this a value class: Python owns every C++ object behind a cute one a
  #  program made, and removes it by this ritual.
  __delete_ritual__ = 'ritual_cute_rhi_gles2_native_handles_drop'

  #  Fallback Variables

  #  Private Variables
  #  The cute object whose address the C++ object of a program holds.
  __kept_context__: Optional[QOpenGLContext] = None

  #  Public Variables
  #  The data member of the struct, read and written where the C++ object
  #  is.
  context = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @context.GET
  def _getContext(self) -> Optional[QOpenGLContext]:
    """
    Reads Qt's data member 'QOpenGLContext
    *QRhiGles2NativeHandles::context': the OpenGL context.

    Returns
    -------

    Optional[QOpenGLContext]
      The cute object that was set, or, in what a QRhi gave, the cute object
      standing for the context of that QRhi. None for no context.
    """
    #  reads the data member QOpenGLContext *QRhiGles2NativeHandles::context
    address = self.uglySide.call(
        'ritual_cute_rhi_gles2_native_handles_context')
    rhi = self.__held_inside__
    if address is None or rhi is None:
      return self.__kept_context__
    context = QOpenGLContext._cuteAt(address)
    if rhi.__own_context__:
      context.__kept_rhi__ = rhi
    return context

  def _keptForRhi(self) -> Tuple[Any, ...]:
    """
    Gives the cute objects a QRhi made on these handles goes on using, which
    'QRhi.create' holds until the QRhi is gone: the context.

    Raises
    ------

    RuntimeError
      Qt has removed the context.
    """
    context = self.context
    if context is None:
      return ()
    #  Raises where Qt has removed the C++ object.
    context.uglySide.getAddress()
    return (context,)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @context.SET
  def _setContext(self, value: Optional[QOpenGLContext]) -> None:
    """
    Writes Qt's data member 'QOpenGLContext
    *QRhiGles2NativeHandles::context', and holds the cute object. Anything
    but a QOpenGLContext or None is refused with 'TypeException'.

    Raises
    ------

    ReadOnlyError
      This is what a QRhi gave, which Qt gives for reading alone.
    """
    if self.__held_inside__ is not None:
      raise ReadOnlyError(self, QRhiGles2NativeHandles.context, value)
    if value is not None and not isinstance(value, QOpenGLContext):
      raise TypeException('context', value, QOpenGLContext, type(None))
    #  writes the data member QOpenGLContext
    #      *QRhiGles2NativeHandles::context
    self.uglySide.call(
        'ritual_cute_rhi_gles2_native_handles_set_context',
        self._lentAddressOf(value),
    )
    self.__kept_context__ = value

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QRhiGles2NativeHandles:
    """
    Gives a new QRhiGles2NativeHandles made by C++'s copy constructor: a C++
    object of its own, which Python owns, holding what this one holds.
    """
    return QRhiGles2NativeHandles(self)

  def __deepcopy__(self, memo: dict) -> QRhiGles2NativeHandles:
    """As '__copy__': C++ copies a QRhiGles2NativeHandles whole."""
    return QRhiGles2NativeHandles(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QRhiGles2NativeHandles::QRhiGles2NativeHandles()', which is called at
    the first use: no context.
    """
    #  QRhiGles2NativeHandles::QRhiGles2NativeHandles()
    self._noteCreation(
        QRhiGles2NativeHandles, lambda: Rituals.callFrom(
            'QtGui', 'ritual_cute_rhi_gles2_native_handles_new',
        ))

  @overload(THIS)
  def __init__(self, other: QRhiGles2NativeHandles) -> None:
    """
    Calls C++'s copy constructor of QRhiGles2NativeHandles at once, as C++
    does: it reads what it is handed as it is now. The copy names the same
    context, holds it too, and is the program's own, also where 'other' is
    what a QRhi gave.

    Parameters
    ----------

    other : QRhiGles2NativeHandles
      Passed on as a value: C++ reads the object, which stays Python's own.
    """
    #  QRhiGles2NativeHandles::QRhiGles2NativeHandles(const
    #      QRhiGles2NativeHandles &other)
    self._noteCreation(
        QRhiGles2NativeHandles, lambda: Rituals.callFrom(
            'QtGui', 'ritual_cute_rhi_gles2_native_handles_copy',
            self._valueOf(other),
        ))
    self._getUglySide()
    self.__kept_context__ = other.context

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
