"""
QOpenGLExtensionsPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtGui/6.12.0/QtGui/private/qopenglextensions_p.h, Qt 6.12.0. Changes made
#  here are lost.
#
#  Qt means QOpenGLExtensionsPrivate to be private: it declares the class in
#  a header it calls private. cutienator does not care. Qt hands objects of
#  the class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..occult import Rituals
from . import QOpenGLExtraFunctionsPrivate

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional


class QOpenGLExtensionsPrivate(QOpenGLExtraFunctionsPrivate):
  """
  The cute side of Qt's QOpenGLExtensionsPrivate: a plain Python object
  standing in front of one C++ QOpenGLExtensionsPrivate.

  It is built on the cute 'QOpenGLExtraFunctionsPrivate', as Qt's
  QOpenGLExtensionsPrivate is built on Qt's QOpenGLExtraFunctionsPrivate, and
  has everything that class has.

  C++ hands a QOpenGLExtensionsPrivate around as a copy, so every C++
  QOpenGLExtensionsPrivate behind a cute one is Python's own: it is removed,
  by the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's QOpenGLExtensionsPrivate yet. It can be made from
  Python, in 1 way; see '__init__'. The data members of Qt's
  QOpenGLExtensionsPrivate that Python can read are attributes, 5 in all:
  'MapBuffer', 'GetBufferSubData', 'DiscardFramebuffer',
  'flushVendorChecked', 'flushIsSufficientToSyncContexts'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QOpenGLExtensionsPrivate::~QOpenGLExtensionsPrivate()': the
    destructor: Python removes its C++ QOpenGLExtensionsPrivate by it, and
    has no other use for it.
  - Qt's 'writes the data member GLvoid *(*)(GLenum, GLenum)
    QOpenGLExtensionsPrivate::MapBuffer': a data member of a type Python has
    no way to hand over yet.
  - Qt's 'writes the data member void (*)(GLenum, qopengl_GLintptr,
    qopengl_GLsizeiptr, GLvoid *)
    QOpenGLExtensionsPrivate::GetBufferSubData': a data member of a type
    Python has no way to hand over yet.
  - Qt's 'writes the data member void (*)(GLenum, GLsizei, const GLenum *)
    QOpenGLExtensionsPrivate::DiscardFramebuffer': a data member of a type
    Python has no way to hand over yet.

  What has no ritual
  ------------------

  1 of the 3 functions Qt declares: 1 Qt's library has no name for it, and
  its code in Qt's source does not compile apart from its file.

  What to expect
  --------------

  - The C++ QOpenGLExtensionsPrivate is created at the first use, not by
    'QOpenGLExtensionsPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QOpenGLExtensionsPrivate back gives a copy the ritual
    made for Python, in a new cute QOpenGLExtensionsPrivate.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QOpenGLExtensionsPrivate'

  #  Qt's '~QOpenGLExtensionsPrivate()'. Naming it makes this a value class:
  #  Python owns every C++ QOpenGLExtensionsPrivate behind a cute one, and
  #  removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN24QOpenGLExtensionsPrivateD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QOpenGLExtensionsPrivate, each read and written
  #  by rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  MapBuffer = Field()
  GetBufferSubData = Field()
  DiscardFramebuffer = Field()
  flushVendorChecked = Field()
  flushIsSufficientToSyncContexts = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @MapBuffer.GET
  def _getMapBuffer(self) -> Optional[int]:
    """
    Reads Qt's data member 'GLvoid *(*)(GLenum, GLenum)
    QOpenGLExtensionsPrivate::MapBuffer'.
    """
    #  reads the data member GLvoid *(*)(GLenum, GLenum)
    #      QOpenGLExtensionsPrivate::MapBuffer
    return self.uglySide.call(
        'ritual_get_24QOpenGLExtensionsPrivate9MapBuffer',
    )

  @GetBufferSubData.GET
  def _getGetBufferSubData(self) -> Optional[int]:
    """
    Reads Qt's data member 'void (*)(GLenum, qopengl_GLintptr,
    qopengl_GLsizeiptr, GLvoid *)
    QOpenGLExtensionsPrivate::GetBufferSubData'.
    """
    #  reads the data member void (*)(GLenum, qopengl_GLintptr,
    #      qopengl_GLsizeiptr, GLvoid *)
    #      QOpenGLExtensionsPrivate::GetBufferSubData
    return self.uglySide.call(
        'ritual_get_24QOpenGLExtensionsPrivate16GetBufferSubData',
    )

  @DiscardFramebuffer.GET
  def _getDiscardFramebuffer(self) -> Optional[int]:
    """
    Reads Qt's data member 'void (*)(GLenum, GLsizei, const GLenum *)
    QOpenGLExtensionsPrivate::DiscardFramebuffer'.
    """
    #  reads the data member void (*)(GLenum, GLsizei, const GLenum *)
    #      QOpenGLExtensionsPrivate::DiscardFramebuffer
    return self.uglySide.call(
        'ritual_get_24QOpenGLExtensionsPrivate18DiscardFramebuffer',
    )

  @flushVendorChecked.GET
  def _getFlushVendorChecked(self) -> bool:
    """
    Reads Qt's data member 'bool
    QOpenGLExtensionsPrivate::flushVendorChecked'.
    """
    #  reads the data member bool
    #      QOpenGLExtensionsPrivate::flushVendorChecked
    return self.uglySide.call(
        'ritual_get_24QOpenGLExtensionsPrivate18flushVendorChecked',
    )

  @flushIsSufficientToSyncContexts.GET
  def _getFlushIsSufficientToSyncContexts(self) -> bool:
    """
    Reads Qt's data member 'bool
    QOpenGLExtensionsPrivate::flushIsSufficientToSyncContexts'.
    """
    #  reads the data member bool
    #      QOpenGLExtensionsPrivate::flushIsSufficientToSyncContexts
    return self.uglySide.call(
        'ritual_get_24QOpenGLExtensionsPrivate31flushIsSufficientToSyncCont'
        'exts',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @flushVendorChecked.SET
  def _setFlushVendorChecked(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QOpenGLExtensionsPrivate::flushVendorChecked'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('flushVendorChecked', value, bool)
    #  writes the data member bool
    #      QOpenGLExtensionsPrivate::flushVendorChecked
    self.uglySide.call(
        'ritual_set_24QOpenGLExtensionsPrivate18flushVendorChecked', value,
    )

  @flushIsSufficientToSyncContexts.SET
  def _setFlushIsSufficientToSyncContexts(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QOpenGLExtensionsPrivate::flushIsSufficientToSyncContexts'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('flushIsSufficientToSyncContexts', value, bool)
    #  writes the data member bool
    #      QOpenGLExtensionsPrivate::flushIsSufficientToSyncContexts
    self.uglySide.call(
        'ritual_set_24QOpenGLExtensionsPrivate31flushIsSufficientToSyncCont'
        'exts',
        value,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QOpenGLExtensionsPrivate:
    """
    Gives a new QOpenGLExtensionsPrivate made by Qt's copy constructor: a C++
    QOpenGLExtensionsPrivate of its own, which Python owns, holding what this
    one holds.
    """
    return QOpenGLExtensionsPrivate(self)

  def __deepcopy__(self, memo: dict) -> QOpenGLExtensionsPrivate:
    """As '__copy__': C++ copies a QOpenGLExtensionsPrivate whole."""
    return QOpenGLExtensionsPrivate(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(THIS)
  def __init__(self, other: QOpenGLExtensionsPrivate) -> None:
    """
    Notes what was given, for Qt's
    'QOpenGLExtensionsPrivate::QOpenGLExtensionsPrivate(const
    QOpenGLExtensionsPrivate &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglextensionsprivate.html

    Parameters
    ----------

    other : QOpenGLExtensionsPrivate
      Passed on as a value: Qt reads the C++ QOpenGLExtensionsPrivate, which
      stays Python's own.
    """
    #  QOpenGLExtensionsPrivate::QOpenGLExtensionsPrivate(const
    #      QOpenGLExtensionsPrivate &other)
    self._noteCreation(QOpenGLExtensionsPrivate, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN24QOpenGLExtensionsPrivateC1ERKS_',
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
