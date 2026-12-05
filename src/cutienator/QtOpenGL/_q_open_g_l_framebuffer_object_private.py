"""
QOpenGLFramebufferObjectPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtOpenGL/6.12.0/QtOpenGL/private/qopenglframebufferobject_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means QOpenGLFramebufferObjectPrivate to be private: it declares the
#  class in a header it calls private. cutienator does not care. Qt hands
#  objects of the class out all the same, and a class we are handed is a
#  class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals
from . import QOpenGLFramebufferObject

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from ..QtCore import QSize
  from ..QtGui import QOpenGLContext
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QOpenGLContext = WAIT['QOpenGLContext']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QOpenGLFramebufferObjectPrivate(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QOpenGLFramebufferObjectPrivate: a plain Python
  object standing in front of one C++ QOpenGLFramebufferObjectPrivate.

  C++ hands a QOpenGLFramebufferObjectPrivate around as a copy, so every C++
  QOpenGLFramebufferObjectPrivate behind a cute one is Python's own: it is
  removed, by the ritual named in '__delete_ritual__', when the cute object
  goes.

  What exists
  -----------

  Every function of Qt's QOpenGLFramebufferObjectPrivate that has a ritual
  and that Python can call so far, 2 names in all: 'checkFramebufferStatus',
  'fbo'. It can be made from Python, in 2 ways; see '__init__'. The data
  members of Qt's QOpenGLFramebufferObjectPrivate that Python can read are
  attributes, 10 in all: 'fbo_guard', 'depth_buffer_guard',
  'stencil_buffer_guard', 'target', 'dsSize', 'format', 'requestedSamples',
  'valid', 'fbo_attachment', 'funcs'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's
    'QOpenGLFramebufferObjectPrivate::~QOpenGLFramebufferObjectPrivate()':
    the destructor: Python removes its C++ QOpenGLFramebufferObjectPrivate by
    it, and has no other use for it.

  What has no ritual
  ------------------

  4 of the 9 functions Qt declares: 3 Qt's library has no name for it, and
  its code in Qt's source does not compile apart from its file; 1 cannot be
  called and cannot be called through the meta-object and cannot be copied.

  What to expect
  --------------

  - The C++ QOpenGLFramebufferObjectPrivate is created at the first use, not
    by 'QOpenGLFramebufferObjectPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QOpenGLFramebufferObjectPrivate back gives a copy the
    ritual made for Python, in a new cute QOpenGLFramebufferObjectPrivate.
  - Each name of Qt's QOpenGLFramebufferObjectPrivate that has no cute
    function yet, 'init', 'initColorBuffer', 'initDepthStencilAttachments',
    'initTexture', holds a function that raises 'NotImplementedError', and
    its docstring says why.
  """

  #  The classes Qt writes inside QOpenGLFramebufferObjectPrivate, each a
  #  class in here as in C++.

  class ColorAttachment(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QOpenGLFramebufferObjectPrivate::ColorAttachment: a
    plain Python object standing in front of one C++
    QOpenGLFramebufferObjectPrivate::ColorAttachment.

    C++ hands a QOpenGLFramebufferObjectPrivate::ColorAttachment around as a
    copy, so every C++ QOpenGLFramebufferObjectPrivate::ColorAttachment
    behind a cute one is Python's own: it is removed, by the ritual named in
    '__delete_ritual__', when the cute object goes.

    What exists
    -----------

    No function of Qt's QOpenGLFramebufferObjectPrivate::ColorAttachment yet.
    It can be made from Python, in 3 ways; see '__init__'. The data members
    of Qt's QOpenGLFramebufferObjectPrivate::ColorAttachment that Python can
    read are attributes, 3 in all: 'size', 'internalFormat', 'guard'; see the
    section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's
      'QOpenGLFramebufferObjectPrivate::ColorAttachment::~ColorAttachment()':
      the destructor: Python removes its C++
      QOpenGLFramebufferObjectPrivate::ColorAttachment by it, and has no
      other use for it.

    What to expect
    --------------

    - The C++ QOpenGLFramebufferObjectPrivate::ColorAttachment is created at
      the first use, not by
      'QOpenGLFramebufferObjectPrivate::ColorAttachment(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QOpenGLFramebufferObjectPrivate::ColorAttachment
      back gives a copy the ritual made for Python, in a new cute
      QOpenGLFramebufferObjectPrivate::ColorAttachment.
    """

    #  The cute classes this class names and is not built on. Each waits
    #  until it is made; see 'WAIT'. A type checker reads the imports at the
    #  top of the file instead.
    if not TYPE_CHECKING:
      QSize = WAIT['QSize']

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QOpenGLFramebufferObjectPrivate::ColorAttachment'

    #  Qt's '~QOpenGLFramebufferObjectPrivate::ColorAttachment()'. Naming it
    #  makes this a value class: Python owns every C++
    #  QOpenGLFramebufferObjectPrivate::ColorAttachment behind a cute one,
    #  and removes it by this ritual.
    __delete_ritual__ = (
        'ritual_ZN31QOpenGLFramebufferObjectPrivate15ColorAttachmentD1Ev')

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's
    #  QOpenGLFramebufferObjectPrivate::ColorAttachment, each read and
    #  written by rituals of its own. A member that is a value of a class is
    #  read in place: what reading it gives stands for the member itself, so
    #  a change made through it changes this object, as in C++. One that
    #  cannot be changed has no function writing it, and writing it is
    #  refused.
    size = Field()
    internalFormat = Field()
    guard = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @size.GET
    def _getSize(self) -> QSize:
      """
      Reads Qt's data member 'QSize
      QOpenGLFramebufferObjectPrivate::ColorAttachment::size' in place: what
      it gives stands for the member itself, and a change made through it
      changes this QOpenGLFramebufferObjectPrivate::ColorAttachment. It keeps
      this object alive while it is held.
      """
      #  reads the data member QSize
      #      QOpenGLFramebufferObjectPrivate::ColorAttachment::size
      address = self.uglySide.call(
          'ritual_get_31QOpenGLFramebufferObjectPrivate15ColorAttachment4si'
          'ze',
      )
      from ..QtCore import QSize
      return QSize._cuteInside(address, self)

    @internalFormat.GET
    def _getInternalFormat(self) -> int:
      """
      Reads Qt's data member 'GLenum
      QOpenGLFramebufferObjectPrivate::ColorAttachment::internalFormat'.
      """
      #  reads the data member GLenum
      #      QOpenGLFramebufferObjectPrivate::ColorAttachment::internalFormat
      return self.uglySide.call(
          'ritual_get_31QOpenGLFramebufferObjectPrivate15ColorAttachment14i'
          'nternalFormat',
      )

    @guard.GET
    def _getGuard(self) -> Optional[QOpenGLSharedResourceGuard]:
      """
      Reads Qt's data member 'QOpenGLSharedResourceGuard *
      QOpenGLFramebufferObjectPrivate::ColorAttachment::guard'.
      """
      #  reads the data member QOpenGLSharedResourceGuard *
      #      QOpenGLFramebufferObjectPrivate::ColorAttachment::guard
      address = self.uglySide.call(
          'ritual_get_31QOpenGLFramebufferObjectPrivate15ColorAttachment5gu'
          'ard',
      )
      from ..QtGui import QOpenGLSharedResourceGuard
      return QOpenGLSharedResourceGuard._cuteAt(address)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @size.SET
    def _setSize(self, value: QSize) -> None:
      """
      Writes Qt's data member 'QSize
      QOpenGLFramebufferObjectPrivate::ColorAttachment::size'. Anything but
      what the member holds is refused with 'TypeException'.
      """
      from ..QtCore import QSize
      if not isinstance(value, QSize):
        raise TypeException('size', value, QSize)
      #  writes the data member QSize
      #      QOpenGLFramebufferObjectPrivate::ColorAttachment::size
      self.uglySide.call(
          'ritual_set_31QOpenGLFramebufferObjectPrivate15ColorAttachment4si'
          'ze',
          self._valueOf(value),
      )

    @internalFormat.SET
    def _setInternalFormat(self, value: int) -> None:
      """
      Writes Qt's data member 'GLenum
      QOpenGLFramebufferObjectPrivate::ColorAttachment::internalFormat'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('internalFormat', value, int)
      #  writes the data member GLenum
      #      QOpenGLFramebufferObjectPrivate::ColorAttachment::internalFormat
      self.uglySide.call(
          'ritual_set_31QOpenGLFramebufferObjectPrivate15ColorAttachment14i'
          'nternalFormat',
          value,
      )

    @guard.SET
    def _setGuard(self, value: QOpenGLSharedResourceGuard) -> None:
      """
      Writes Qt's data member 'QOpenGLSharedResourceGuard *
      QOpenGLFramebufferObjectPrivate::ColorAttachment::guard'. Anything but
      what the member holds is refused with 'TypeException'.
      """
      from ..QtGui import QOpenGLSharedResourceGuard
      if not isinstance(value, (QOpenGLSharedResourceGuard, NoneType)):
        raise TypeException(
            'guard', value, QOpenGLSharedResourceGuard, NoneType)
      #  writes the data member QOpenGLSharedResourceGuard *
      #      QOpenGLFramebufferObjectPrivate::ColorAttachment::guard
      self.uglySide.call(
          'ritual_set_31QOpenGLFramebufferObjectPrivate15ColorAttachment5gu'
          'ard',
          self._addressOf(value),
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> ColorAttachment:
      """
      Gives a new QOpenGLFramebufferObjectPrivate::ColorAttachment made by
      Qt's copy constructor: a C++
      QOpenGLFramebufferObjectPrivate::ColorAttachment of its own, which
      Python owns, holding what this one holds.
      """
      return QOpenGLFramebufferObjectPrivate.ColorAttachment(self)

    def __deepcopy__(self, memo: dict) -> ColorAttachment:
      """As '__copy__': C++ copies a QOpenGLFramebufferObjectPrivate::ColorAttachment whole."""
      return QOpenGLFramebufferObjectPrivate.ColorAttachment(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QOpenGLFramebufferObjectPrivate::ColorAttachment::ColorAttachment()',
      which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qopenglframebufferobjectprivate-colorattachment.html
      """
      #  QOpenGLFramebufferObjectPrivate::ColorAttachment::ColorAttachment()
      self._noteCreation(
          QOpenGLFramebufferObjectPrivate.ColorAttachment,
          lambda: Rituals.callFrom(
              'QtOpenGL',
              'ritual_ZN31QOpenGLFramebufferObjectPrivate15ColorAttachmentC'
              '1Ev',
          ))

    @overload(QSize, int)
    def __init__(self, size: QSize, internalFormat: int) -> None:
      """
      Notes what was given, for Qt's
      'QOpenGLFramebufferObjectPrivate::ColorAttachment::ColorAttachment(
      const QSize &size, GLenum internalFormat)', which is called at the
      first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qopenglframebufferobjectprivate-colorattachment.html

      Parameters
      ----------

      size : QSize
        Passed on as a value: Qt reads the C++ QSize, which stays Python's
        own.

      internalFormat : int
        Passed on as it is.
      """
      #  QOpenGLFramebufferObjectPrivate::ColorAttachment::
      #      ColorAttachment(const QSize &size, GLenum internalFormat)
      self._noteCreation(
          QOpenGLFramebufferObjectPrivate.ColorAttachment,
          lambda: Rituals.callFrom(
              'QtOpenGL',
              'ritual_ZN31QOpenGLFramebufferObjectPrivate15ColorAttachmentC'
              '1ERK5QSizej',
              self._valueOf(size), internalFormat,
          ))

    @overload(THIS)
    def __init__(
        self,
        other: QOpenGLFramebufferObjectPrivate.ColorAttachment,
    ) -> None:
      """
      Notes what was given, for Qt's
      'QOpenGLFramebufferObjectPrivate::ColorAttachment::ColorAttachment(
      const QOpenGLFramebufferObjectPrivate::ColorAttachment &other)', which
      is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qopenglframebufferobjectprivate-colorattachment.html

      Parameters
      ----------

      other : QOpenGLFramebufferObjectPrivate.ColorAttachment
        Passed on as a value: Qt reads the C++
        QOpenGLFramebufferObjectPrivate::ColorAttachment, which stays
        Python's own.
      """
      #  QOpenGLFramebufferObjectPrivate::ColorAttachment::
      #      ColorAttachment(const
      #      QOpenGLFramebufferObjectPrivate::ColorAttachment &other)
      self._noteCreation(
          QOpenGLFramebufferObjectPrivate.ColorAttachment,
          lambda: Rituals.callFrom(
              'QtOpenGL',
              'ritual_ZN31QOpenGLFramebufferObjectPrivate15ColorAttachmentC'
              '1ERKS0_',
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

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QOpenGLFramebufferObjectPrivate'

  #  Qt's '~QOpenGLFramebufferObjectPrivate()'. Naming it makes this a value
  #  class: Python owns every C++ QOpenGLFramebufferObjectPrivate behind a
  #  cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN31QOpenGLFramebufferObjectPrivateD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QOpenGLFramebufferObjectPrivate, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  fbo_guard = Field()
  depth_buffer_guard = Field()
  stencil_buffer_guard = Field()
  target = Field()
  dsSize = Field()
  format = Field()
  requestedSamples = Field()
  valid = Field()
  fbo_attachment = Field()
  funcs = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @fbo_guard.GET
  def _getFbo_guard(self) -> Optional[QOpenGLSharedResourceGuard]:
    """
    Reads Qt's data member 'QOpenGLSharedResourceGuard *
    QOpenGLFramebufferObjectPrivate::fbo_guard'.
    """
    #  reads the data member QOpenGLSharedResourceGuard *
    #      QOpenGLFramebufferObjectPrivate::fbo_guard
    address = self.uglySide.call(
        'ritual_get_31QOpenGLFramebufferObjectPrivate9fbo_guard',
    )
    from ..QtGui import QOpenGLSharedResourceGuard
    return QOpenGLSharedResourceGuard._cuteAt(address)

  @depth_buffer_guard.GET
  def _getDepth_buffer_guard(self) -> Optional[QOpenGLSharedResourceGuard]:
    """
    Reads Qt's data member 'QOpenGLSharedResourceGuard *
    QOpenGLFramebufferObjectPrivate::depth_buffer_guard'.
    """
    #  reads the data member QOpenGLSharedResourceGuard *
    #      QOpenGLFramebufferObjectPrivate::depth_buffer_guard
    address = self.uglySide.call(
        'ritual_get_31QOpenGLFramebufferObjectPrivate18depth_buffer_guard',
    )
    from ..QtGui import QOpenGLSharedResourceGuard
    return QOpenGLSharedResourceGuard._cuteAt(address)

  @stencil_buffer_guard.GET
  def _getStencil_buffer_guard(self) -> Optional[QOpenGLSharedResourceGuard]:
    """
    Reads Qt's data member 'QOpenGLSharedResourceGuard *
    QOpenGLFramebufferObjectPrivate::stencil_buffer_guard'.
    """
    #  reads the data member QOpenGLSharedResourceGuard *
    #      QOpenGLFramebufferObjectPrivate::stencil_buffer_guard
    address = self.uglySide.call(
        'ritual_get_31QOpenGLFramebufferObjectPrivate20stencil_buffer_guard',
    )
    from ..QtGui import QOpenGLSharedResourceGuard
    return QOpenGLSharedResourceGuard._cuteAt(address)

  @target.GET
  def _getTarget(self) -> int:
    """
    Reads Qt's data member 'GLenum QOpenGLFramebufferObjectPrivate::target'.
    """
    #  reads the data member GLenum QOpenGLFramebufferObjectPrivate::target
    return self.uglySide.call(
        'ritual_get_31QOpenGLFramebufferObjectPrivate6target',
    )

  @dsSize.GET
  def _getDsSize(self) -> QSize:
    """
    Reads Qt's data member 'QSize QOpenGLFramebufferObjectPrivate::dsSize' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QOpenGLFramebufferObjectPrivate. It keeps this
    object alive while it is held.
    """
    #  reads the data member QSize QOpenGLFramebufferObjectPrivate::dsSize
    address = self.uglySide.call(
        'ritual_get_31QOpenGLFramebufferObjectPrivate6dsSize',
    )
    from ..QtCore import QSize
    return QSize._cuteInside(address, self)

  @format.GET
  def _getFormat(self) -> QOpenGLFramebufferObjectFormat:
    """
    Reads Qt's data member 'QOpenGLFramebufferObjectFormat
    QOpenGLFramebufferObjectPrivate::format' in place: what it gives stands
    for the member itself, and a change made through it changes this
    QOpenGLFramebufferObjectPrivate. It keeps this object alive while it is
    held.
    """
    #  reads the data member QOpenGLFramebufferObjectFormat
    #      QOpenGLFramebufferObjectPrivate::format
    address = self.uglySide.call(
        'ritual_get_31QOpenGLFramebufferObjectPrivate6format',
    )
    from . import QOpenGLFramebufferObjectFormat
    return QOpenGLFramebufferObjectFormat._cuteInside(address, self)

  @requestedSamples.GET
  def _getRequestedSamples(self) -> int:
    """
    Reads Qt's data member 'int
    QOpenGLFramebufferObjectPrivate::requestedSamples'.
    """
    #  reads the data member int
    #      QOpenGLFramebufferObjectPrivate::requestedSamples
    return self.uglySide.call(
        'ritual_get_31QOpenGLFramebufferObjectPrivate16requestedSamples',
    )

  @valid.GET
  def _getValid(self) -> int:
    """
    Reads Qt's data member 'uint QOpenGLFramebufferObjectPrivate::valid'.
    """
    #  reads the data member uint QOpenGLFramebufferObjectPrivate::valid
    return self.uglySide.call(
        'ritual_get_31QOpenGLFramebufferObjectPrivate5valid',
    )

  @fbo_attachment.GET
  def _getFbo_attachment(self) -> QOpenGLFramebufferObject.Attachment:
    """
    Reads Qt's data member 'QOpenGLFramebufferObject::Attachment
    QOpenGLFramebufferObjectPrivate::fbo_attachment'.
    """
    #  reads the data member QOpenGLFramebufferObject::Attachment
    #      QOpenGLFramebufferObjectPrivate::fbo_attachment
    return QOpenGLFramebufferObject.Attachment(self.uglySide.call(
        'ritual_get_31QOpenGLFramebufferObjectPrivate14fbo_attachment',
    ))

  @funcs.GET
  def _getFuncs(self) -> QOpenGLExtensions:
    """
    Reads Qt's data member 'QOpenGLExtensions
    QOpenGLFramebufferObjectPrivate::funcs' in place: what it gives stands
    for the member itself, and a change made through it changes this
    QOpenGLFramebufferObjectPrivate. It keeps this object alive while it is
    held.
    """
    #  reads the data member QOpenGLExtensions
    #      QOpenGLFramebufferObjectPrivate::funcs
    address = self.uglySide.call(
        'ritual_get_31QOpenGLFramebufferObjectPrivate5funcs',
    )
    from ..QtGui import QOpenGLExtensions
    return QOpenGLExtensions._cuteInside(address, self)

  @overload(QOpenGLContext)
  @overload(NoneType)
  def checkFramebufferStatus(self, ctx: Optional[QOpenGLContext]) -> bool:
    """
    Calls Qt's 'bool
    QOpenGLFramebufferObjectPrivate::checkFramebufferStatus(QOpenGLContext
    *ctx) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglframebufferobjectprivate.html

    Parameters
    ----------

    ctx : Optional[QOpenGLContext]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  bool QOpenGLFramebufferObjectPrivate::checkFramebufferStatus(
    #      QOpenGLContext *ctx) const
    return self.uglySide.call(
        'ritual_ZNK31QOpenGLFramebufferObjectPrivate22checkFramebufferStatu'
        'sEP14QOpenGLContext',
        self._addressOf(ctx),
    )

  def fbo(self) -> int:
    """
    Calls Qt's 'GLuint QOpenGLFramebufferObjectPrivate::fbo() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglframebufferobjectprivate.html#fbo
    """
    #  GLuint QOpenGLFramebufferObjectPrivate::fbo() const
    return self.uglySide.call(
        'ritual_ZNK31QOpenGLFramebufferObjectPrivate3fboEv',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @fbo_guard.SET
  def _setFbo_guard(self, value: QOpenGLSharedResourceGuard) -> None:
    """
    Writes Qt's data member 'QOpenGLSharedResourceGuard *
    QOpenGLFramebufferObjectPrivate::fbo_guard'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from ..QtGui import QOpenGLSharedResourceGuard
    if not isinstance(value, (QOpenGLSharedResourceGuard, NoneType)):
      raise TypeException(
          'fbo_guard', value, QOpenGLSharedResourceGuard, NoneType)
    #  writes the data member QOpenGLSharedResourceGuard *
    #      QOpenGLFramebufferObjectPrivate::fbo_guard
    self.uglySide.call(
        'ritual_set_31QOpenGLFramebufferObjectPrivate9fbo_guard',
        self._addressOf(value),
    )

  @depth_buffer_guard.SET
  def _setDepth_buffer_guard(
      self,
      value: QOpenGLSharedResourceGuard,
  ) -> None:
    """
    Writes Qt's data member 'QOpenGLSharedResourceGuard *
    QOpenGLFramebufferObjectPrivate::depth_buffer_guard'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QOpenGLSharedResourceGuard
    if not isinstance(value, (QOpenGLSharedResourceGuard, NoneType)):
      raise TypeException(
          'depth_buffer_guard', value, QOpenGLSharedResourceGuard, NoneType)
    #  writes the data member QOpenGLSharedResourceGuard *
    #      QOpenGLFramebufferObjectPrivate::depth_buffer_guard
    self.uglySide.call(
        'ritual_set_31QOpenGLFramebufferObjectPrivate18depth_buffer_guard',
        self._addressOf(value),
    )

  @stencil_buffer_guard.SET
  def _setStencil_buffer_guard(
      self,
      value: QOpenGLSharedResourceGuard,
  ) -> None:
    """
    Writes Qt's data member 'QOpenGLSharedResourceGuard *
    QOpenGLFramebufferObjectPrivate::stencil_buffer_guard'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QOpenGLSharedResourceGuard
    if not isinstance(value, (QOpenGLSharedResourceGuard, NoneType)):
      raise TypeException(
          'stencil_buffer_guard', value, QOpenGLSharedResourceGuard, NoneType)
    #  writes the data member QOpenGLSharedResourceGuard *
    #      QOpenGLFramebufferObjectPrivate::stencil_buffer_guard
    self.uglySide.call(
        'ritual_set_31QOpenGLFramebufferObjectPrivate20stencil_buffer_guard',
        self._addressOf(value),
    )

  @target.SET
  def _setTarget(self, value: int) -> None:
    """
    Writes Qt's data member 'GLenum QOpenGLFramebufferObjectPrivate::target'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('target', value, int)
    #  writes the data member GLenum QOpenGLFramebufferObjectPrivate::target
    self.uglySide.call(
        'ritual_set_31QOpenGLFramebufferObjectPrivate6target', value,
    )

  @dsSize.SET
  def _setDsSize(self, value: QSize) -> None:
    """
    Writes Qt's data member 'QSize QOpenGLFramebufferObjectPrivate::dsSize'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QSize
    if not isinstance(value, QSize):
      raise TypeException('dsSize', value, QSize)
    #  writes the data member QSize QOpenGLFramebufferObjectPrivate::dsSize
    self.uglySide.call(
        'ritual_set_31QOpenGLFramebufferObjectPrivate6dsSize',
        self._valueOf(value),
    )

  @format.SET
  def _setFormat(self, value: QOpenGLFramebufferObjectFormat) -> None:
    """
    Writes Qt's data member 'QOpenGLFramebufferObjectFormat
    QOpenGLFramebufferObjectPrivate::format'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from . import QOpenGLFramebufferObjectFormat
    if not isinstance(value, QOpenGLFramebufferObjectFormat):
      raise TypeException('format', value, QOpenGLFramebufferObjectFormat)
    #  writes the data member QOpenGLFramebufferObjectFormat
    #      QOpenGLFramebufferObjectPrivate::format
    self.uglySide.call(
        'ritual_set_31QOpenGLFramebufferObjectPrivate6format',
        self._valueOf(value),
    )

  @requestedSamples.SET
  def _setRequestedSamples(self, value: int) -> None:
    """
    Writes Qt's data member 'int
    QOpenGLFramebufferObjectPrivate::requestedSamples'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('requestedSamples', value, int)
    #  writes the data member int
    #      QOpenGLFramebufferObjectPrivate::requestedSamples
    self.uglySide.call(
        'ritual_set_31QOpenGLFramebufferObjectPrivate16requestedSamples',
        value,
    )

  @valid.SET
  def _setValid(self, value: int) -> None:
    """
    Writes Qt's data member 'uint QOpenGLFramebufferObjectPrivate::valid'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('valid', value, int)
    #  writes the data member uint QOpenGLFramebufferObjectPrivate::valid
    self.uglySide.call(
        'ritual_set_31QOpenGLFramebufferObjectPrivate5valid', value,
    )

  @fbo_attachment.SET
  def _setFbo_attachment(
      self,
      value: QOpenGLFramebufferObject.Attachment,
  ) -> None:
    """
    Writes Qt's data member 'QOpenGLFramebufferObject::Attachment
    QOpenGLFramebufferObjectPrivate::fbo_attachment'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, QOpenGLFramebufferObject.Attachment):
      raise TypeException(
          'fbo_attachment', value, QOpenGLFramebufferObject.Attachment)
    #  writes the data member QOpenGLFramebufferObject::Attachment
    #      QOpenGLFramebufferObjectPrivate::fbo_attachment
    self.uglySide.call(
        'ritual_set_31QOpenGLFramebufferObjectPrivate14fbo_attachment',
        value.value,
    )

  @funcs.SET
  def _setFuncs(self, value: QOpenGLExtensions) -> None:
    """
    Writes Qt's data member 'QOpenGLExtensions
    QOpenGLFramebufferObjectPrivate::funcs'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from ..QtGui import QOpenGLExtensions
    if not isinstance(value, QOpenGLExtensions):
      raise TypeException('funcs', value, QOpenGLExtensions)
    #  writes the data member QOpenGLExtensions
    #      QOpenGLFramebufferObjectPrivate::funcs
    self.uglySide.call(
        'ritual_set_31QOpenGLFramebufferObjectPrivate5funcs',
        self._valueOf(value),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QOpenGLFramebufferObjectPrivate:
    """
    Gives a new QOpenGLFramebufferObjectPrivate made by Qt's copy
    constructor: a C++ QOpenGLFramebufferObjectPrivate of its own, which
    Python owns, holding what this one holds.
    """
    return QOpenGLFramebufferObjectPrivate(self)

  def __deepcopy__(self, memo: dict) -> QOpenGLFramebufferObjectPrivate:
    """As '__copy__': C++ copies a QOpenGLFramebufferObjectPrivate whole."""
    return QOpenGLFramebufferObjectPrivate(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QOpenGLFramebufferObjectPrivate::QOpenGLFramebufferObjectPrivate()',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglframebufferobjectprivate.html
    """
    #  QOpenGLFramebufferObjectPrivate::QOpenGLFramebufferObjectPrivate()
    self._noteCreation(
        QOpenGLFramebufferObjectPrivate, lambda: Rituals.callFrom(
            'QtOpenGL', 'ritual_ZN31QOpenGLFramebufferObjectPrivateC1Ev',
        ))

  @overload(THIS)
  def __init__(self, other: QOpenGLFramebufferObjectPrivate) -> None:
    """
    Notes what was given, for Qt's
    'QOpenGLFramebufferObjectPrivate::QOpenGLFramebufferObjectPrivate(const
    QOpenGLFramebufferObjectPrivate &other)', which is called at the first
    use.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglframebufferobjectprivate.html

    Parameters
    ----------

    other : QOpenGLFramebufferObjectPrivate
      Passed on as a value: Qt reads the C++ QOpenGLFramebufferObjectPrivate,
      which stays Python's own.
    """
    #  QOpenGLFramebufferObjectPrivate::QOpenGLFramebufferObjectPrivate(const
    #      QOpenGLFramebufferObjectPrivate &other)
    self._noteCreation(
        QOpenGLFramebufferObjectPrivate, lambda: Rituals.callFrom(
            'QtOpenGL', 'ritual_ZN31QOpenGLFramebufferObjectPrivateC1ERKS_',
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
    Qt's 'void QOpenGLFramebufferObjectPrivate::init(QOpenGLFramebufferObject
    *q, const QSize &size, QOpenGLFramebufferObject::Attachment attachment,
    GLenum texture_target, GLenum internal_format, GLint samples, bool
    mipmap)': cannot be called and cannot be called through the meta-object
    and cannot be copied: no header file has its code, Qt's source does not
    mark it or its class for use from outside Qt or writes it 'inline' or
    nowhere, and it is no signal, slot or invokable function giving back
    nothing, of a class built on QObject, and Qt's source has no code for it
    that could be told from the rest.
    """
    raise NotImplementedError(
        "'QOpenGLFramebufferObjectPrivate.init' has no cute function yet. "
        "Qt's 'void "
        "QOpenGLFramebufferObjectPrivate::init(QOpenGLFramebufferObject *q, "
        "const QSize &size, QOpenGLFramebufferObject::Attachment "
        "attachment, GLenum texture_target, GLenum internal_format, GLint "
        "samples, bool mipmap)': cannot be called and cannot be called "
        "through the meta-object and cannot be copied: no header file has "
        "its code, Qt's source does not mark it or its class for use from "
        "outside Qt or writes it 'inline' or nowhere, and it is no signal, "
        "slot or invokable function giving back nothing, of a class built "
        "on QObject, and Qt's source has no code for it that could be told "
        "from the rest.")

  @staticmethod
  def initColorBuffer(*__, **_) -> Never:
    """
    Qt's 'void QOpenGLFramebufferObjectPrivate::initColorBuffer(int idx,
    GLint *samples)': Qt's library has no name for it, and its code in Qt's
    source does not compile apart from its file: use of undeclared identifier
    'QT_CHECK_GLERROR'.
    """
    raise NotImplementedError(
        "'QOpenGLFramebufferObjectPrivate.initColorBuffer' has no cute "
        "function yet. Qt's 'void "
        "QOpenGLFramebufferObjectPrivate::initColorBuffer(int idx, GLint "
        "*samples)': Qt's library has no name for it, and its code in Qt's "
        "source does not compile apart from its file: use of undeclared "
        "identifier 'QT_CHECK_GLERROR'.")

  @staticmethod
  def initDepthStencilAttachments(*__, **_) -> Never:
    """
    Qt's 'void QOpenGLFramebufferObjectPrivate::initDepthStencilAttachments(
    QOpenGLContext *ctx, QOpenGLFramebufferObject::Attachment attachment)':
    Qt's library has no name for it, and its code in Qt's source does not
    compile apart from its file: use of undeclared identifier
    'QT_CHECK_GLERROR'.
    """
    raise NotImplementedError(
        "'QOpenGLFramebufferObjectPrivate.initDepthStencilAttachments' has "
        "no cute function yet. Qt's 'void "
        "QOpenGLFramebufferObjectPrivate::initDepthStencilAttachments(QOpenG"
        "LContext *ctx, QOpenGLFramebufferObject::Attachment attachment)': "
        "Qt's library has no name for it, and its code in Qt's source does "
        "not compile apart from its file: use of undeclared identifier "
        "'QT_CHECK_GLERROR'.")

  @staticmethod
  def initTexture(*__, **_) -> Never:
    """
    Qt's 'void QOpenGLFramebufferObjectPrivate::initTexture(int idx)': Qt's
    library has no name for it, and its code in Qt's source does not compile
    apart from its file: use of undeclared identifier 'QT_CHECK_GLERROR'.
    """
    raise NotImplementedError(
        "'QOpenGLFramebufferObjectPrivate.initTexture' has no cute function "
        "yet. Qt's 'void QOpenGLFramebufferObjectPrivate::initTexture(int "
        "idx)': Qt's library has no name for it, and its code in Qt's "
        "source does not compile apart from its file: use of undeclared "
        "identifier 'QT_CHECK_GLERROR'.")
