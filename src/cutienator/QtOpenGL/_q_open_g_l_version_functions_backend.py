"""
QOpenGLVersionFunctionsBackend binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtOpenGL/qopenglversionfunctions.h, Qt 6.12.0. Changes made here are lost,
#  save '__init__', written by hand on 2026-12-19 and kept by hand; see
#  bin/dev_tooling/by_hand.txt.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.keenum import Kee
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, CuteNum, MetaCute, WAIT
from ..occult import Rituals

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


class QOpenGLVersionFunctionsBackend(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QOpenGLVersionFunctionsBackend: a plain Python object
  standing in front of one C++ QOpenGLVersionFunctionsBackend.

  C++ hands a QOpenGLVersionFunctionsBackend around as a copy, so every C++
  QOpenGLVersionFunctionsBackend behind a cute one is Python's own: it is
  removed, by the ritual named in '__delete_ritual__', when the cute object
  goes.

  What exists
  -----------

  No function of Qt's QOpenGLVersionFunctionsBackend yet. It can be made from
  Python, in 2 ways; see '__init__'. The data members of Qt's
  QOpenGLVersionFunctionsBackend that Python can read are attributes, 2 in
  all: 'context', 'refs'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QOpenGLVersionFunctionsBackend::~QOpenGLVersionFunctionsBackend()':
    the destructor: Python removes its C++ QOpenGLVersionFunctionsBackend by
    it, and has no other use for it.

  What to expect
  --------------

  - The C++ QOpenGLVersionFunctionsBackend is created by
    'QOpenGLVersionFunctionsBackend(...)' at once, as C++ creates it: Qt
    reads what it is handed as it is then.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QOpenGLVersionFunctionsBackend back gives a copy the
    ritual made for Python, in a new cute QOpenGLVersionFunctionsBackend.
  """

  #  The enums Qt writes inside QOpenGLVersionFunctionsBackend, each a class
  #  in here as in C++, and the names Qt has for the combinations of its
  #  flags enums.

  class Version(CuteNum):
    """
    The enum 'QOpenGLVersionFunctionsBackend::Version' of Qt, with the 28
    names Qt gives in it.
    """

    OpenGL_1_0_Core = Kee[int](0)
    OpenGL_1_1_Core = Kee[int](1)
    OpenGL_1_2_Core = Kee[int](2)
    OpenGL_1_3_Core = Kee[int](3)
    OpenGL_1_4_Core = Kee[int](4)
    OpenGL_1_5_Core = Kee[int](5)
    OpenGL_2_0_Core = Kee[int](6)
    OpenGL_2_1_Core = Kee[int](7)
    OpenGL_3_0_Core = Kee[int](8)
    OpenGL_3_1_Core = Kee[int](9)
    OpenGL_3_2_Core = Kee[int](10)
    OpenGL_3_3_Core = Kee[int](11)
    OpenGL_4_0_Core = Kee[int](12)
    OpenGL_4_1_Core = Kee[int](13)
    OpenGL_4_2_Core = Kee[int](14)
    OpenGL_4_3_Core = Kee[int](15)
    OpenGL_4_4_Core = Kee[int](16)
    OpenGL_4_5_Core = Kee[int](17)
    OpenGL_1_0_Deprecated = Kee[int](18)
    OpenGL_1_1_Deprecated = Kee[int](19)
    OpenGL_1_2_Deprecated = Kee[int](20)
    OpenGL_1_3_Deprecated = Kee[int](21)
    OpenGL_1_4_Deprecated = Kee[int](22)
    OpenGL_2_0_Deprecated = Kee[int](23)
    OpenGL_3_0_Deprecated = Kee[int](24)
    OpenGL_3_3_Deprecated = Kee[int](25)
    OpenGL_4_5_Deprecated = Kee[int](26)
    OpenGLVersionBackendCount = Kee[int](27)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QOpenGLVersionFunctionsBackend'

  #  What C++ makes a QOpenGLVersionFunctionsBackend of, unasked, where a
  #  QOpenGLVersionFunctionsBackend is taken: the one argument of each
  #  constructor Qt does not declare 'explicit'. A call given one of these
  #  where a QOpenGLVersionFunctionsBackend is taken makes one of it; see
  #  'CuteSpace'.
  __implicit_from__ = ('QOpenGLContext',)

  #  Qt's '~QOpenGLVersionFunctionsBackend()'. Naming it makes this a value
  #  class: Python owns every C++ QOpenGLVersionFunctionsBackend behind a
  #  cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN30QOpenGLVersionFunctionsBackendD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QOpenGLVersionFunctionsBackend, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  context = Field()
  refs = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @context.GET
  def _getContext(self) -> Optional[QOpenGLContext]:
    """
    Reads Qt's data member 'QOpenGLContext *
    QOpenGLVersionFunctionsBackend::context'.
    """
    #  reads the data member QOpenGLContext *
    #      QOpenGLVersionFunctionsBackend::context
    address = self.uglySide.call(
        'ritual_get_30QOpenGLVersionFunctionsBackend7context',
    )
    from ..QtGui import QOpenGLContext
    return QOpenGLContext._cuteAt(address)

  @refs.GET
  def _getRefs(self) -> QAtomicInt:
    """
    Reads Qt's data member 'QAtomicInt QOpenGLVersionFunctionsBackend::refs'
    in place: what it gives stands for the member itself, and a change made
    through it changes this QOpenGLVersionFunctionsBackend. It keeps this
    object alive while it is held.
    """
    #  reads the data member QAtomicInt QOpenGLVersionFunctionsBackend::refs
    address = self.uglySide.call(
        'ritual_get_30QOpenGLVersionFunctionsBackend4refs',
    )
    from ..QtCore import QAtomicInt
    return QAtomicInt._cuteInside(address, self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @context.SET
  def _setContext(self, value: QOpenGLContext) -> None:
    """
    Writes Qt's data member 'QOpenGLContext *
    QOpenGLVersionFunctionsBackend::context'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from ..QtGui import QOpenGLContext
    if not isinstance(value, (QOpenGLContext, NoneType)):
      raise TypeException('context', value, QOpenGLContext, NoneType)
    #  writes the data member QOpenGLContext *
    #      QOpenGLVersionFunctionsBackend::context
    self.uglySide.call(
        'ritual_set_30QOpenGLVersionFunctionsBackend7context',
        self._addressOf(value),
    )

  @refs.SET
  def _setRefs(self, value: QAtomicInt) -> None:
    """
    Writes Qt's data member 'QAtomicInt
    QOpenGLVersionFunctionsBackend::refs'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    from ..QtCore import QAtomicInt
    if not isinstance(value, QAtomicInt):
      raise TypeException('refs', value, QAtomicInt)
    #  writes the data member QAtomicInt QOpenGLVersionFunctionsBackend::refs
    self.uglySide.call(
        'ritual_set_30QOpenGLVersionFunctionsBackend4refs',
        self._valueOf(value),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QOpenGLVersionFunctionsBackend:
    """
    Gives a new QOpenGLVersionFunctionsBackend made by Qt's copy constructor:
    a C++ QOpenGLVersionFunctionsBackend of its own, which Python owns,
    holding what this one holds.
    """
    return QOpenGLVersionFunctionsBackend(self)

  def __deepcopy__(self, memo: dict) -> QOpenGLVersionFunctionsBackend:
    """As '__copy__': C++ copies a QOpenGLVersionFunctionsBackend whole."""
    return QOpenGLVersionFunctionsBackend(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(QOpenGLContext)
  @overload(NoneType)
  def __init__(self, ctx: Optional[QOpenGLContext]) -> None:
    """
    Calls Qt's
    'QOpenGLVersionFunctionsBackend::QOpenGLVersionFunctionsBackend(
    QOpenGLContext *ctx)' at once, as C++ does: Qt reads what it is handed as
    it is now.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglversionfunctionsbackend.html

    Parameters
    ----------

    ctx : Optional[QOpenGLContext]
      Passed on as the address of its C++ object. None is passed on as no
      object. Qt goes on reading it, so the object made holds it for as long
      as it lives itself; the program may let go of it.
    """
    #  QOpenGLVersionFunctionsBackend::QOpenGLVersionFunctionsBackend(
    #      QOpenGLContext *ctx)
    self._noteCreation(
        QOpenGLVersionFunctionsBackend, lambda: Rituals.callFrom(
            'QtOpenGL',
            'ritual_ZN30QOpenGLVersionFunctionsBackendC1EP14QOpenGLContext',
            self._madeOnAddress(ctx),
        ))
    self._getUglySide()

  @overload(THIS)
  def __init__(self, other: QOpenGLVersionFunctionsBackend) -> None:
    """
    Calls Qt's
    'QOpenGLVersionFunctionsBackend::QOpenGLVersionFunctionsBackend(const
    QOpenGLVersionFunctionsBackend &other)' at once, as C++ does: Qt reads
    what it is handed as it is now.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglversionfunctionsbackend.html

    Parameters
    ----------

    other : QOpenGLVersionFunctionsBackend
      Passed on as a value: Qt reads the C++ QOpenGLVersionFunctionsBackend,
      which stays Python's own.
    """
    #  QOpenGLVersionFunctionsBackend::QOpenGLVersionFunctionsBackend(const
    #      QOpenGLVersionFunctionsBackend &other)
    self._noteCreation(
        QOpenGLVersionFunctionsBackend, lambda: Rituals.callFrom(
            'QtOpenGL', 'ritual_ZN30QOpenGLVersionFunctionsBackendC1ERKS_',
            self._valueOf(other),
        ))
    self._getUglySide()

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
