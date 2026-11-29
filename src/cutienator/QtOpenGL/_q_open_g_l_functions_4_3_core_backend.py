"""
QOpenGLFunctions_4_3_CoreBackend binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtOpenGL/qopenglversionfunctions.h, Qt 6.12.0. Changes made here are lost.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals
from . import QOpenGLVersionFunctionsBackend

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never


class QOpenGLFunctions_4_3_CoreBackend(QOpenGLVersionFunctionsBackend):
  """
  The cute side of Qt's QOpenGLFunctions_4_3_CoreBackend: a plain Python
  object standing in front of one C++ QOpenGLFunctions_4_3_CoreBackend.

  It is built on the cute 'QOpenGLVersionFunctionsBackend', as Qt's
  QOpenGLFunctions_4_3_CoreBackend is built on Qt's
  QOpenGLVersionFunctionsBackend, and has everything that class has.

  C++ hands a QOpenGLFunctions_4_3_CoreBackend around as a copy, so every C++
  QOpenGLFunctions_4_3_CoreBackend behind a cute one is Python's own: it is
  removed, by the ritual named in '__delete_ritual__', when the cute object
  goes.

  What exists
  -----------

  Every function of Qt's QOpenGLFunctions_4_3_CoreBackend that has a ritual
  and that Python can call so far, 1 name in all: 'versionStatus'. It can be
  made from Python, in 1 way; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's
    'QOpenGLFunctions_4_3_CoreBackend::~QOpenGLFunctions_4_3_CoreBackend()':
    the destructor: Python removes its C++ QOpenGLFunctions_4_3_CoreBackend
    by it, and has no other use for it.

  What has no ritual
  ------------------

  2 of the 5 functions Qt declares: 1 Qt's library has no name for it, and
  its code in Qt's source does not compile apart from its file; 1 leans on
  'QOpenGLFunctions_4_3_CoreBackend.

  What to expect
  --------------

  - The C++ QOpenGLFunctions_4_3_CoreBackend is created at the first use, not
    by 'QOpenGLFunctions_4_3_CoreBackend(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QOpenGLFunctions_4_3_CoreBackend back gives a copy
    the ritual made for Python, in a new cute
    QOpenGLFunctions_4_3_CoreBackend.
  - Each name of Qt's QOpenGLFunctions_4_3_CoreBackend that has no cute
    function yet, 'init', holds a function that raises 'NotImplementedError',
    and its docstring says why.
  """

  #  The classes Qt writes inside QOpenGLFunctions_4_3_CoreBackend, each a
  #  class in here as in C++.

  class Functions(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QOpenGLFunctions_4_3_CoreBackend::Functions: a
    plain Python object standing in front of one C++
    QOpenGLFunctions_4_3_CoreBackend::Functions.

    C++ hands a QOpenGLFunctions_4_3_CoreBackend::Functions around as a copy,
    so every C++ QOpenGLFunctions_4_3_CoreBackend::Functions behind a cute
    one is Python's own: it is removed, by the ritual named in
    '__delete_ritual__', when the cute object goes.

    What exists
    -----------

    No function of Qt's QOpenGLFunctions_4_3_CoreBackend::Functions yet. It
    can be made from Python, in 2 ways; see '__init__'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QOpenGLFunctions_4_3_CoreBackend::Functions::~Functions()': the
      destructor: Python removes its C++
      QOpenGLFunctions_4_3_CoreBackend::Functions by it, and has no other use
      for it.
    - Qt's 'reads the data member void (*)(GLenum, GLsizei, GLenum, GLsizei,
      GLsizei, GLsizei, GLboolean)
      QOpenGLFunctions_4_3_CoreBackend::Functions::TexStorage3DMultisample':
      gives a type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLenum, GLsizei, GLenum, GLsizei,
      GLsizei, GLboolean)
      QOpenGLFunctions_4_3_CoreBackend::Functions::TexStorage2DMultisample':
      gives a type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLenum, GLenum, GLuint, GLintptr,
      GLsizeiptr)
      QOpenGLFunctions_4_3_CoreBackend::Functions::TexBufferRange': gives a
      type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLuint, GLuint, GLuint)
      QOpenGLFunctions_4_3_CoreBackend::Functions::
      ShaderStorageBlockBinding': gives a type Python has no way to take yet.
    - Qt's 'reads the data member GLint (*)(GLuint, GLenum, const GLchar *)
      QOpenGLFunctions_4_3_CoreBackend::Functions::
      GetProgramResourceLocationIndex': gives a type Python has no way to
      take yet.
    - Qt's 'reads the data member GLint (*)(GLuint, GLenum, const GLchar *)
      QOpenGLFunctions_4_3_CoreBackend::Functions::
      GetProgramResourceLocation': gives a type Python has no way to take
      yet.
    - Qt's 'reads the data member void (*)(GLuint, GLenum, GLuint, GLsizei,
      const GLenum *, GLsizei, GLsizei *, GLint *)
      QOpenGLFunctions_4_3_CoreBackend::Functions::GetProgramResourceiv':
      gives a type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLuint, GLenum, GLuint, GLsizei,
      GLsizei *, GLchar *)
      QOpenGLFunctions_4_3_CoreBackend::Functions::GetProgramResourceName':
      gives a type Python has no way to take yet.
    - Qt's 'reads the data member GLuint (*)(GLuint, GLenum, const GLchar *)
      QOpenGLFunctions_4_3_CoreBackend::Functions::GetProgramResourceIndex':
      gives a type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLuint, GLenum, GLenum, GLint *)
      QOpenGLFunctions_4_3_CoreBackend::Functions::GetProgramInterfaceiv':
      gives a type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLenum, GLenum, const void *,
      GLsizei, GLsizei) QOpenGLFunctions_4_3_CoreBackend::Functions::
      MultiDrawElementsIndirect': gives a type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLenum, const void *, GLsizei,
      GLsizei)
      QOpenGLFunctions_4_3_CoreBackend::Functions::MultiDrawArraysIndirect':
      gives a type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLenum, GLsizei, const GLenum *,
      GLint, GLint, GLsizei, GLsizei)
      QOpenGLFunctions_4_3_CoreBackend::Functions::InvalidateSubFramebuffer':
      gives a type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLenum, GLsizei, const GLenum *)
      QOpenGLFunctions_4_3_CoreBackend::Functions::InvalidateFramebuffer':
      gives a type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLuint)
      QOpenGLFunctions_4_3_CoreBackend::Functions::InvalidateBufferData':
      gives a type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLuint, GLintptr, GLsizeiptr)
      QOpenGLFunctions_4_3_CoreBackend::Functions::InvalidateBufferSubData':
      gives a type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLuint, GLint)
      QOpenGLFunctions_4_3_CoreBackend::Functions::InvalidateTexImage': gives
      a type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLuint, GLint, GLint, GLint,
      GLint, GLsizei, GLsizei, GLsizei)
      QOpenGLFunctions_4_3_CoreBackend::Functions::InvalidateTexSubImage':
      gives a type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLenum, GLenum, GLenum, GLsizei,
      GLint64 *)
      QOpenGLFunctions_4_3_CoreBackend::Functions::GetInternalformati64v':
      gives a type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLenum, GLenum, GLint *)
      QOpenGLFunctions_4_3_CoreBackend::Functions::
      GetFramebufferParameteriv': gives a type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLenum, GLenum, GLint)
      QOpenGLFunctions_4_3_CoreBackend::Functions::FramebufferParameteri':
      gives a type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLuint, GLuint)
      QOpenGLFunctions_4_3_CoreBackend::Functions::VertexBindingDivisor':
      gives a type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLuint, GLuint)
      QOpenGLFunctions_4_3_CoreBackend::Functions::VertexAttribBinding':
      gives a type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLuint, GLint, GLenum, GLuint)
      QOpenGLFunctions_4_3_CoreBackend::Functions::VertexAttribLFormat':
      gives a type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLuint, GLint, GLenum, GLuint)
      QOpenGLFunctions_4_3_CoreBackend::Functions::VertexAttribIFormat':
      gives a type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLuint, GLint, GLenum, GLboolean,
      GLuint)
      QOpenGLFunctions_4_3_CoreBackend::Functions::VertexAttribFormat': gives
      a type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLuint, GLuint, GLintptr, GLsizei)
      QOpenGLFunctions_4_3_CoreBackend::Functions::BindVertexBuffer': gives a
      type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLuint, GLenum, GLuint, GLenum,
      GLuint, GLuint, GLuint, GLuint)
      QOpenGLFunctions_4_3_CoreBackend::Functions::TextureView': gives a type
      Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLuint, GLenum, GLint, GLint,
      GLint, GLint, GLuint, GLenum, GLint, GLint, GLint, GLint, GLsizei,
      GLsizei, GLsizei)
      QOpenGLFunctions_4_3_CoreBackend::Functions::CopyImageSubData': gives a
      type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLintptr)
      QOpenGLFunctions_4_3_CoreBackend::Functions::DispatchComputeIndirect':
      gives a type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLuint, GLuint, GLuint)
      QOpenGLFunctions_4_3_CoreBackend::Functions::DispatchCompute': gives a
      type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLenum, GLenum, GLintptr,
      GLsizeiptr, GLenum, GLenum, const void *)
      QOpenGLFunctions_4_3_CoreBackend::Functions::ClearBufferSubData': gives
      a type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLenum, GLenum, GLenum, GLenum,
      const void *)
      QOpenGLFunctions_4_3_CoreBackend::Functions::ClearBufferData': gives a
      type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(const GLvoid *, GLsizei, GLsizei
      *, GLchar *)
      QOpenGLFunctions_4_3_CoreBackend::Functions::GetObjectPtrLabel': gives
      a type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(const GLvoid *, GLsizei, const
      GLchar *) QOpenGLFunctions_4_3_CoreBackend::Functions::ObjectPtrLabel':
      gives a type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLenum, GLuint, GLsizei, GLsizei
      *, GLchar *)
      QOpenGLFunctions_4_3_CoreBackend::Functions::GetObjectLabel': gives a
      type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLenum, GLuint, GLsizei, const
      GLchar *) QOpenGLFunctions_4_3_CoreBackend::Functions::ObjectLabel':
      gives a type Python has no way to take yet.
    - Qt's 'reads the data member void (*)()
      QOpenGLFunctions_4_3_CoreBackend::Functions::PopDebugGroup': gives a
      type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLenum, GLuint, GLsizei, const
      GLchar *) QOpenGLFunctions_4_3_CoreBackend::Functions::PushDebugGroup':
      gives a type Python has no way to take yet.
    - Qt's 'reads the data member GLuint (*)(GLuint, GLsizei, GLenum *,
      GLenum *, GLuint *, GLenum *, GLsizei *, GLchar *)
      QOpenGLFunctions_4_3_CoreBackend::Functions::GetDebugMessageLog': gives
      a type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLDEBUGPROC, const GLvoid *)
      QOpenGLFunctions_4_3_CoreBackend::Functions::DebugMessageCallback':
      gives a type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLenum, GLenum, GLuint, GLenum,
      GLsizei, const GLchar *)
      QOpenGLFunctions_4_3_CoreBackend::Functions::DebugMessageInsert': gives
      a type Python has no way to take yet.
    - Qt's 'reads the data member void (*)(GLenum, GLenum, GLenum, GLsizei,
      const GLuint *, GLboolean)
      QOpenGLFunctions_4_3_CoreBackend::Functions::DebugMessageControl':
      gives a type Python has no way to take yet.

    What to expect
    --------------

    - The C++ QOpenGLFunctions_4_3_CoreBackend::Functions is created at the
      first use, not by 'QOpenGLFunctions_4_3_CoreBackend::Functions(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QOpenGLFunctions_4_3_CoreBackend::Functions back
      gives a copy the ritual made for Python, in a new cute
      QOpenGLFunctions_4_3_CoreBackend::Functions.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QOpenGLFunctions_4_3_CoreBackend::Functions'

    #  Qt's '~QOpenGLFunctions_4_3_CoreBackend::Functions()'. Naming it makes
    #  this a value class: Python owns every C++
    #  QOpenGLFunctions_4_3_CoreBackend::Functions behind a cute one, and
    #  removes it by this ritual.
    __delete_ritual__ = (
        'ritual_ZN32QOpenGLFunctions_4_3_CoreBackend9FunctionsD1Ev')

    #  Fallback Variables

    #  Private Variables

    #  Public Variables

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> Functions:
      """
      Gives a new QOpenGLFunctions_4_3_CoreBackend::Functions made by Qt's
      copy constructor: a C++ QOpenGLFunctions_4_3_CoreBackend::Functions of
      its own, which Python owns, holding what this one holds.
      """
      return QOpenGLFunctions_4_3_CoreBackend.Functions(self)

    def __deepcopy__(self, memo: dict) -> Functions:
      """As '__copy__': C++ copies a QOpenGLFunctions_4_3_CoreBackend::Functions whole."""
      return QOpenGLFunctions_4_3_CoreBackend.Functions(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QOpenGLFunctions_4_3_CoreBackend::Functions::Functions()', which is
      called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qopenglfunctions_4_3_corebackend-functions.html
      """
      #  QOpenGLFunctions_4_3_CoreBackend::Functions::Functions()
      self._noteCreation(
          QOpenGLFunctions_4_3_CoreBackend.Functions, lambda: Rituals.call(
              'ritual_ZN32QOpenGLFunctions_4_3_CoreBackend9FunctionsC1Ev',
          ))

    @overload(THIS)
    def __init__(
        self,
        other: QOpenGLFunctions_4_3_CoreBackend.Functions,
    ) -> None:
      """
      Notes what was given, for Qt's
      'QOpenGLFunctions_4_3_CoreBackend::Functions::Functions(const
      QOpenGLFunctions_4_3_CoreBackend::Functions &other)', which is called
      at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qopenglfunctions_4_3_corebackend-functions.html

      Parameters
      ----------

      other : QOpenGLFunctions_4_3_CoreBackend.Functions
        Passed on as a value: Qt reads the C++
        QOpenGLFunctions_4_3_CoreBackend::Functions, which stays Python's
        own.
      """
      #  QOpenGLFunctions_4_3_CoreBackend::Functions::Functions(const
      #      QOpenGLFunctions_4_3_CoreBackend::Functions &other)
      self._noteCreation(
          QOpenGLFunctions_4_3_CoreBackend.Functions, lambda: Rituals.call(
              'ritual_ZN32QOpenGLFunctions_4_3_CoreBackend9FunctionsC1ERKS0'
              '_',
              self._valueOf(other),
          ))

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  DOMAIN SPECIFIC  # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  OPTIONAL METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  REQUIRED METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  PARENT METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  PUBLIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  def versionStatus() -> QOpenGLVersionFunctionsBackend.Version:
    """
    Calls Qt's 'Version QOpenGLFunctions_4_3_CoreBackend::versionStatus()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_3_corebackend.html

    Returns
    -------

    QOpenGLVersionFunctionsBackend.Version
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that
      'QOpenGLVersionFunctionsBackend.Version(number)' gives.
    """
    #  Version QOpenGLFunctions_4_3_CoreBackend::versionStatus()
    return QOpenGLVersionFunctionsBackend.Version(Rituals.call(
        'ritual_ZN32QOpenGLFunctions_4_3_CoreBackend13versionStatusEv',
    ))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QOpenGLFunctions_4_3_CoreBackend'

  #  Qt's '~QOpenGLFunctions_4_3_CoreBackend()'. Naming it makes this a value
  #  class: Python owns every C++ QOpenGLFunctions_4_3_CoreBackend behind a
  #  cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN32QOpenGLFunctions_4_3_CoreBackendD1Ev'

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

  def __copy__(self) -> QOpenGLFunctions_4_3_CoreBackend:
    """
    Gives a new QOpenGLFunctions_4_3_CoreBackend made by Qt's copy
    constructor: a C++ QOpenGLFunctions_4_3_CoreBackend of its own, which
    Python owns, holding what this one holds.
    """
    return QOpenGLFunctions_4_3_CoreBackend(self)

  def __deepcopy__(self, memo: dict) -> QOpenGLFunctions_4_3_CoreBackend:
    """As '__copy__': C++ copies a QOpenGLFunctions_4_3_CoreBackend whole."""
    return QOpenGLFunctions_4_3_CoreBackend(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(THIS)
  def __init__(self, other: QOpenGLFunctions_4_3_CoreBackend) -> None:
    """
    Notes what was given, for Qt's
    'QOpenGLFunctions_4_3_CoreBackend::QOpenGLFunctions_4_3_CoreBackend(const
    QOpenGLFunctions_4_3_CoreBackend &other)', which is called at the first
    use.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglfunctions_4_3_corebackend.html

    Parameters
    ----------

    other : QOpenGLFunctions_4_3_CoreBackend
      Passed on as a value: Qt reads the C++
      QOpenGLFunctions_4_3_CoreBackend, which stays Python's own.
    """
    #  QOpenGLFunctions_4_3_CoreBackend::
    #      QOpenGLFunctions_4_3_CoreBackend(const
    #      QOpenGLFunctions_4_3_CoreBackend &other)
    self._noteCreation(
        QOpenGLFunctions_4_3_CoreBackend, lambda: Rituals.call(
            'ritual_ZN32QOpenGLFunctions_4_3_CoreBackendC1ERKS_',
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

  @staticmethod
  def init(*__, **_) -> Never:
    """
    Qt's 'void QOpenGLFunctions_4_3_CoreBackend::init()': Qt's library has no
    name for it, and its code in Qt's source does not compile apart from its
    file: expected '(' for function-style cast or type construction.
    """
    raise NotImplementedError(
        "'QOpenGLFunctions_4_3_CoreBackend.init' has no cute function yet. "
        "Qt's 'void QOpenGLFunctions_4_3_CoreBackend::init()': Qt's library "
        "has no name for it, and its code in Qt's source does not compile "
        "apart from its file: expected '(' for function-style cast or type "
        "construction.")
