"""
QOpenGLFramebufferObjectFormatPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtOpenGL/6.12.0/QtOpenGL/private/qopenglframebufferobject_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means QOpenGLFramebufferObjectFormatPrivate to be private: it declares
#  the class in a header it calls private. cutienator does not care. Qt hands
#  objects of the class out all the same, and a class we are handed is a
#  class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals
from . import QOpenGLFramebufferObject

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QOpenGLFramebufferObjectFormatPrivate(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QOpenGLFramebufferObjectFormatPrivate: a plain Python
  object standing in front of one C++ QOpenGLFramebufferObjectFormatPrivate.

  C++ hands a QOpenGLFramebufferObjectFormatPrivate around as a copy, so
  every C++ QOpenGLFramebufferObjectFormatPrivate behind a cute one is
  Python's own: it is removed, by the ritual named in '__delete_ritual__',
  when the cute object goes.

  What exists
  -----------

  Every function of Qt's QOpenGLFramebufferObjectFormatPrivate that has a
  ritual and that Python can call so far, 1 name in all: 'equals'. It can be
  made from Python, in 2 ways; see '__init__'. The data members of Qt's
  QOpenGLFramebufferObjectFormatPrivate that Python can read are attributes,
  6 in all: 'ref', 'samples', 'attachment', 'target', 'internal_format',
  'mipmap'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QOpenGLFramebufferObjectFormatPrivate::
    QOpenGLFramebufferObjectFormatPrivate(const
    QOpenGLFramebufferObjectFormatPrivate &other)': takes in Python what
    'QOpenGLFramebufferObjectFormatPrivate::
    QOpenGLFramebufferObjectFormatPrivate(const
    QOpenGLFramebufferObjectFormatPrivate *other)' takes.
  - Qt's 'QOpenGLFramebufferObjectFormatPrivate::
    ~QOpenGLFramebufferObjectFormatPrivate()': the destructor: Python removes
    its C++ QOpenGLFramebufferObjectFormatPrivate by it, and has no other use
    for it.

  What to expect
  --------------

  - The C++ QOpenGLFramebufferObjectFormatPrivate is created at the first
    use, not by 'QOpenGLFramebufferObjectFormatPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QOpenGLFramebufferObjectFormatPrivate back gives a
    copy the ritual made for Python, in a new cute
    QOpenGLFramebufferObjectFormatPrivate.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QOpenGLFramebufferObjectFormatPrivate'

  #  Qt's '~QOpenGLFramebufferObjectFormatPrivate()'. Naming it makes this a
  #  value class: Python owns every C++ QOpenGLFramebufferObjectFormatPrivate
  #  behind a cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN37QOpenGLFramebufferObjectFormatPrivateD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QOpenGLFramebufferObjectFormatPrivate, each
  #  read and written by rituals of its own. A member that is a value of a
  #  class is read in place: what reading it gives stands for the member
  #  itself, so a change made through it changes this object, as in C++. One
  #  that cannot be changed has no function writing it, and writing it is
  #  refused.
  ref = Field()
  samples = Field()
  attachment = Field()
  target = Field()
  internal_format = Field()
  mipmap = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @ref.GET
  def _getRef(self) -> QAtomicInt:
    """
    Reads Qt's data member 'QAtomicInt
    QOpenGLFramebufferObjectFormatPrivate::ref' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QOpenGLFramebufferObjectFormatPrivate. It keeps this object alive while
    it is held.
    """
    #  reads the data member QAtomicInt
    #      QOpenGLFramebufferObjectFormatPrivate::ref
    address = self.uglySide.call(
        'ritual_get_37QOpenGLFramebufferObjectFormatPrivate3ref',
    )
    from ..QtCore import QAtomicInt
    return QAtomicInt._cuteInside(address, self)

  @samples.GET
  def _getSamples(self) -> int:
    """
    Reads Qt's data member 'int
    QOpenGLFramebufferObjectFormatPrivate::samples'.
    """
    #  reads the data member int
    #      QOpenGLFramebufferObjectFormatPrivate::samples
    return self.uglySide.call(
        'ritual_get_37QOpenGLFramebufferObjectFormatPrivate7samples',
    )

  @attachment.GET
  def _getAttachment(self) -> QOpenGLFramebufferObject.Attachment:
    """
    Reads Qt's data member 'QOpenGLFramebufferObject::Attachment
    QOpenGLFramebufferObjectFormatPrivate::attachment'.
    """
    #  reads the data member QOpenGLFramebufferObject::Attachment
    #      QOpenGLFramebufferObjectFormatPrivate::attachment
    return QOpenGLFramebufferObject.Attachment(self.uglySide.call(
        'ritual_get_37QOpenGLFramebufferObjectFormatPrivate10attachment',
    ))

  @target.GET
  def _getTarget(self) -> int:
    """
    Reads Qt's data member 'GLenum
    QOpenGLFramebufferObjectFormatPrivate::target'.
    """
    #  reads the data member GLenum
    #      QOpenGLFramebufferObjectFormatPrivate::target
    return self.uglySide.call(
        'ritual_get_37QOpenGLFramebufferObjectFormatPrivate6target',
    )

  @internal_format.GET
  def _getInternal_format(self) -> int:
    """
    Reads Qt's data member 'GLenum
    QOpenGLFramebufferObjectFormatPrivate::internal_format'.
    """
    #  reads the data member GLenum
    #      QOpenGLFramebufferObjectFormatPrivate::internal_format
    return self.uglySide.call(
        'ritual_get_37QOpenGLFramebufferObjectFormatPrivate15internal_forma'
        't',
    )

  @mipmap.GET
  def _getMipmap(self) -> int:
    """
    Reads Qt's data member 'uint
    QOpenGLFramebufferObjectFormatPrivate::mipmap'.
    """
    #  reads the data member uint
    #      QOpenGLFramebufferObjectFormatPrivate::mipmap
    return self.uglySide.call(
        'ritual_get_37QOpenGLFramebufferObjectFormatPrivate6mipmap',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @ref.SET
  def _setRef(self, value: QAtomicInt) -> None:
    """
    Writes Qt's data member 'QAtomicInt
    QOpenGLFramebufferObjectFormatPrivate::ref'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from ..QtCore import QAtomicInt
    if not isinstance(value, QAtomicInt):
      raise TypeException('ref', value, QAtomicInt)
    #  writes the data member QAtomicInt
    #      QOpenGLFramebufferObjectFormatPrivate::ref
    self.uglySide.call(
        'ritual_set_37QOpenGLFramebufferObjectFormatPrivate3ref',
        self._valueOf(value),
    )

  @samples.SET
  def _setSamples(self, value: int) -> None:
    """
    Writes Qt's data member 'int
    QOpenGLFramebufferObjectFormatPrivate::samples'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('samples', value, int)
    #  writes the data member int
    #      QOpenGLFramebufferObjectFormatPrivate::samples
    self.uglySide.call(
        'ritual_set_37QOpenGLFramebufferObjectFormatPrivate7samples', value,
    )

  @attachment.SET
  def _setAttachment(
      self,
      value: QOpenGLFramebufferObject.Attachment,
  ) -> None:
    """
    Writes Qt's data member 'QOpenGLFramebufferObject::Attachment
    QOpenGLFramebufferObjectFormatPrivate::attachment'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, QOpenGLFramebufferObject.Attachment):
      raise TypeException(
          'attachment', value, QOpenGLFramebufferObject.Attachment)
    #  writes the data member QOpenGLFramebufferObject::Attachment
    #      QOpenGLFramebufferObjectFormatPrivate::attachment
    self.uglySide.call(
        'ritual_set_37QOpenGLFramebufferObjectFormatPrivate10attachment',
        value.value,
    )

  @target.SET
  def _setTarget(self, value: int) -> None:
    """
    Writes Qt's data member 'GLenum
    QOpenGLFramebufferObjectFormatPrivate::target'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('target', value, int)
    #  writes the data member GLenum
    #      QOpenGLFramebufferObjectFormatPrivate::target
    self.uglySide.call(
        'ritual_set_37QOpenGLFramebufferObjectFormatPrivate6target', value,
    )

  @internal_format.SET
  def _setInternal_format(self, value: int) -> None:
    """
    Writes Qt's data member 'GLenum
    QOpenGLFramebufferObjectFormatPrivate::internal_format'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('internal_format', value, int)
    #  writes the data member GLenum
    #      QOpenGLFramebufferObjectFormatPrivate::internal_format
    self.uglySide.call(
        'ritual_set_37QOpenGLFramebufferObjectFormatPrivate15internal_forma'
        't',
        value,
    )

  @mipmap.SET
  def _setMipmap(self, value: int) -> None:
    """
    Writes Qt's data member 'uint
    QOpenGLFramebufferObjectFormatPrivate::mipmap'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('mipmap', value, int)
    #  writes the data member uint
    #      QOpenGLFramebufferObjectFormatPrivate::mipmap
    self.uglySide.call(
        'ritual_set_37QOpenGLFramebufferObjectFormatPrivate6mipmap', value,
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
    Notes what was given, for Qt's 'QOpenGLFramebufferObjectFormatPrivate::
    QOpenGLFramebufferObjectFormatPrivate()', which is called at the first
    use.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglframebufferobjectformatprivate.html
    """
    #  QOpenGLFramebufferObjectFormatPrivate::
    #      QOpenGLFramebufferObjectFormatPrivate()
    self._noteCreation(
        QOpenGLFramebufferObjectFormatPrivate, lambda: Rituals.callFrom(
            'QtOpenGL',
            'ritual_ZN37QOpenGLFramebufferObjectFormatPrivateC1Ev',
        ))

  @overload(THIS)
  @overload(NoneType)
  def __init__(
      self,
      other: Optional[QOpenGLFramebufferObjectFormatPrivate],
  ) -> None:
    """
    Notes what was given, for Qt's 'QOpenGLFramebufferObjectFormatPrivate::
    QOpenGLFramebufferObjectFormatPrivate(const
    QOpenGLFramebufferObjectFormatPrivate *other)', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglframebufferobjectformatprivate.html

    Parameters
    ----------

    other : Optional[QOpenGLFramebufferObjectFormatPrivate]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  QOpenGLFramebufferObjectFormatPrivate::
    #      QOpenGLFramebufferObjectFormatPrivate(const
    #      QOpenGLFramebufferObjectFormatPrivate *other)
    self._noteCreation(
        QOpenGLFramebufferObjectFormatPrivate, lambda: Rituals.callFrom(
            'QtOpenGL',
            'ritual_ZN37QOpenGLFramebufferObjectFormatPrivateC1EPKS_',
            self._addressOf(other),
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

  @overload(THIS)
  @overload(NoneType)
  def equals(
      self,
      other: Optional[QOpenGLFramebufferObjectFormatPrivate],
  ) -> bool:
    """
    Calls Qt's 'bool QOpenGLFramebufferObjectFormatPrivate::equals(const
    QOpenGLFramebufferObjectFormatPrivate *other)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglframebufferobjectformatprivate.html#equals

    Parameters
    ----------

    other : Optional[QOpenGLFramebufferObjectFormatPrivate]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  bool QOpenGLFramebufferObjectFormatPrivate::equals(const
    #      QOpenGLFramebufferObjectFormatPrivate *other)
    return self.uglySide.call(
        'ritual_ZN37QOpenGLFramebufferObjectFormatPrivate6equalsEPKS_',
        self._addressOf(other),
    )
