"""
QNativeInterface::QSGOpenGLTexture binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick/qsgtexture_platform.h, Qt 6.12.0. Changes made here are lost,
#  save '__doc__', '__take_ritual__', '__virtual_functions__', '__init__',
#  'nativeTexture', written by hand on 2026-12-12 and kept by hand; see
#  bin/dev_tooling/by_hand.txt. Taken out by hand on 2026-12-12:
#  '__virtual_left_out__', which held 'nativeTexture' alone, now among the
#  virtual functions.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload

from ...cute import CuteMixin, MetaCute, WAIT
from ...occult import Rituals
from .. import QQuickWindow

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ...QtCore import QSize
  from .. import QSGTexture
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QSize = WAIT['QSize']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QSGOpenGLTexture(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QNativeInterface::QSGOpenGLTexture: a plain Python
  object standing in front of one C++ QNativeInterface::QSGOpenGLTexture.

  What exists
  -----------

  Every function of Qt's QNativeInterface::QSGOpenGLTexture that has a ritual
  and that Python can call so far, 3 names in all: 'nativeTexture',
  'fromNative', 'fromNativeExternalOES'. One comes out of
  'QSGTexture.nativeInterface(QNativeInterface.QSGOpenGLTexture)', and it
  can be made from Python, in 1 way, as an object of a class of a program
  that writes 'nativeTexture'; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QNativeInterface::QSGOpenGLTexture::~QSGOpenGLTexture()': the
    destructor: Python never removes a C++
    QNativeInterface::QSGOpenGLTexture.

  What has no ritual
  ------------------

  4 of the 9 functions Qt declares: 4 forbidden.

  What to expect
  --------------

  - The C++ QNativeInterface::QSGOpenGLTexture is created at the first use,
    not by 'QNativeInterface::QSGOpenGLTexture(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QNativeInterface::QSGOpenGLTexture.
  - A class of a program built on QNativeInterface::QSGOpenGLTexture writes
    'nativeTexture(self)', giving the name of an OpenGL texture, a whole
    number of 32 bits without a sign (by hand, 2026-12-12). Qt makes the
    native interface of each texture itself and takes none from outside,
    so such an object answers what is asked of it in Python and in C++,
    and nothing in Qt asks it on its own.
  """

  #  The classes Qt writes inside QNativeInterface::QSGOpenGLTexture, each a
  #  class in here as in C++.

  class TypeInfo(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QNativeInterface::QSGOpenGLTexture::TypeInfo: a
    plain Python object standing in front of one C++
    QNativeInterface::QSGOpenGLTexture::TypeInfo.

    C++ hands a QNativeInterface::QSGOpenGLTexture::TypeInfo around as a
    copy, so every C++ QNativeInterface::QSGOpenGLTexture::TypeInfo behind a
    cute one is Python's own: it is removed, by the ritual named in
    '__delete_ritual__', when the cute object goes.

    What exists
    -----------

    No function of Qt's QNativeInterface::QSGOpenGLTexture::TypeInfo yet. It
    can be made from Python, in 2 ways; see '__init__'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QNativeInterface::QSGOpenGLTexture::TypeInfo::~TypeInfo()': the
      destructor: Python removes its C++
      QNativeInterface::QSGOpenGLTexture::TypeInfo by it, and has no other
      use for it.

    What to expect
    --------------

    - The C++ QNativeInterface::QSGOpenGLTexture::TypeInfo is created by
      'QNativeInterface::QSGOpenGLTexture::TypeInfo(...)' at once where it is
      handed a cute object, a list, a map or memory, which Qt reads as it is
      then, as C++ does; else at the first use.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QNativeInterface::QSGOpenGLTexture::TypeInfo back
      gives a copy the ritual made for Python, in a new cute
      QNativeInterface::QSGOpenGLTexture::TypeInfo.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QNativeInterface::QSGOpenGLTexture::TypeInfo'

    #  Qt's '~QNativeInterface::QSGOpenGLTexture::TypeInfo()'. Naming it
    #  makes this a value class: Python owns every C++
    #  QNativeInterface::QSGOpenGLTexture::TypeInfo behind a cute one, and
    #  removes it by this ritual.
    __delete_ritual__ = (
        'ritual_ZN16QNativeInterface16QSGOpenGLTexture8TypeInfoD1Ev')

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

    def __copy__(self) -> TypeInfo:
      """
      Gives a new QNativeInterface::QSGOpenGLTexture::TypeInfo made by Qt's
      copy constructor: a C++ QNativeInterface::QSGOpenGLTexture::TypeInfo of
      its own, which Python owns, holding what this one holds.
      """
      return QSGOpenGLTexture.TypeInfo(self)

    def __deepcopy__(self, memo: dict) -> TypeInfo:
      """As '__copy__': C++ copies a QNativeInterface::QSGOpenGLTexture::TypeInfo whole."""
      return QSGOpenGLTexture.TypeInfo(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QNativeInterface::QSGOpenGLTexture::TypeInfo::TypeInfo()', which is
      called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qnativeinterface-qsgopengltexture-typeinfo.html
      """
      #  QNativeInterface::QSGOpenGLTexture::TypeInfo::TypeInfo()
      self._noteCreation(QSGOpenGLTexture.TypeInfo, lambda: Rituals.callFrom(
          'QtQuick',
          'ritual_ZN16QNativeInterface16QSGOpenGLTexture8TypeInfoC1Ev',
      ))

    @overload(THIS)
    def __init__(self, other: QSGOpenGLTexture.TypeInfo) -> None:
      """
      Calls Qt's
      'QNativeInterface::QSGOpenGLTexture::TypeInfo::TypeInfo(const
      QNativeInterface::QSGOpenGLTexture::TypeInfo &other)' at once, as C++
      does: Qt reads what it is handed as it is now.

      Qt's own words:
      https://doc.qt.io/qt-6/qnativeinterface-qsgopengltexture-typeinfo.html

      Parameters
      ----------

      other : QSGOpenGLTexture.TypeInfo
        Passed on as a value: Qt reads the C++
        QNativeInterface::QSGOpenGLTexture::TypeInfo, which stays Python's
        own.
      """
      #  QNativeInterface::QSGOpenGLTexture::TypeInfo::TypeInfo(const
      #      QNativeInterface::QSGOpenGLTexture::TypeInfo &other)
      self._noteCreation(QSGOpenGLTexture.TypeInfo, lambda: Rituals.callFrom(
          'QtQuick',
          'ritual_ZN16QNativeInterface16QSGOpenGLTexture8TypeInfoC1ERKS1_',
          self._valueOf(other),
      ))
      self._getUglySide()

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
  @overload(int, QQuickWindow, QSize)
  @overload(int, NoneType, QSize)
  @overload(int, QQuickWindow, QSize, QQuickWindow.CreateTextureOptions)
  @overload(int, NoneType, QSize, QQuickWindow.CreateTextureOptions)
  def fromNative(
      textureId: int,
      window: Optional[QQuickWindow],
      size: QSize,
      options: QQuickWindow.CreateTextureOptions = (
          QQuickWindow.CreateTextureOptions()),
  ) -> Optional[QSGTexture]:
    """
    Calls Qt's 'QSGTexture
    *QNativeInterface::QSGOpenGLTexture::fromNative(GLuint textureId,
    QQuickWindow *window, const QSize &size,
    QQuickWindow::CreateTextureOptions options)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qnativeinterface-qsgopengltexture.html#fromNative

    Parameters
    ----------

    textureId : int
      Passed on as it is.

    window : Optional[QQuickWindow]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    size : QSize
      Passed on as a value: Qt reads the C++ QSize, which stays Python's own.

    options : QQuickWindow.CreateTextureOptions
      Passed on as its number. May be left out, as in Qt: it is then
      QQuickWindow.CreateTextureOptions().

    Returns
    -------

    Optional[QSGTexture]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QSGTexture *QNativeInterface::QSGOpenGLTexture::fromNative(GLuint
    #      textureId, QQuickWindow *window, const QSize &size,
    #      QQuickWindow::CreateTextureOptions options)
    address = Rituals.callFrom(
        'QtQuick',
        'ritual_ZN16QNativeInterface16QSGOpenGLTexture10fromNativeEjP12QQui'
        'ckWindowRK5QSize6QFlagsINS1_19CreateTextureOptionEE',
        textureId, CuteMixin._addressOf(window), CuteMixin._valueOf(size),
        options.value,
    )
    from .. import QSGTexture
    return QSGTexture._cuteAt(address)

  @staticmethod
  @overload(int, QQuickWindow, QSize)
  @overload(int, NoneType, QSize)
  @overload(int, QQuickWindow, QSize, QQuickWindow.CreateTextureOptions)
  @overload(int, NoneType, QSize, QQuickWindow.CreateTextureOptions)
  def fromNativeExternalOES(
      textureId: int,
      window: Optional[QQuickWindow],
      size: QSize,
      options: QQuickWindow.CreateTextureOptions = (
          QQuickWindow.CreateTextureOptions()),
  ) -> Optional[QSGTexture]:
    """
    Calls Qt's 'QSGTexture
    *QNativeInterface::QSGOpenGLTexture::fromNativeExternalOES(GLuint
    textureId, QQuickWindow *window, const QSize &size,
    QQuickWindow::CreateTextureOptions options)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qnativeinterface-qsgopengltexture.html

    Parameters
    ----------

    textureId : int
      Passed on as it is.

    window : Optional[QQuickWindow]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    size : QSize
      Passed on as a value: Qt reads the C++ QSize, which stays Python's own.

    options : QQuickWindow.CreateTextureOptions
      Passed on as its number. May be left out, as in Qt: it is then
      QQuickWindow.CreateTextureOptions().

    Returns
    -------

    Optional[QSGTexture]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QSGTexture
    #      *QNativeInterface::QSGOpenGLTexture::fromNativeExternalOES(GLuint
    #      textureId, QQuickWindow *window, const QSize &size,
    #      QQuickWindow::CreateTextureOptions options)
    address = Rituals.callFrom(
        'QtQuick',
        'ritual_ZN16QNativeInterface16QSGOpenGLTexture21fromNativeExternalO'
        'ESEjP12QQuickWindowRK5QSize6QFlagsINS1_19CreateTextureOptionEE',
        textureId, CuteMixin._addressOf(window), CuteMixin._valueOf(size),
        options.value,
    )
    from .. import QSGTexture
    return QSGTexture._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QNativeInterface::QSGOpenGLTexture'

  #  A C++ QNativeInterface::QSGOpenGLTexture Python makes is of a Cute++
  #  class, in which Python can take functions over. This ritual hands one
  #  over; see 'CuteMixin._takeOver'. Written by hand on 2026-12-12, on the
  #  Cute++ class RitualGenerator writes.
  __take_ritual__ = 'ritual_take_QNativeInterface_QSGOpenGLTexture'

  #  The functions Qt calls itself that QNativeInterface::QSGOpenGLTexture is
  #  the first to declare. A class of a program built on it can write one
  #  anew, and Qt then calls that. For each name: the key C++ knows the
  #  function by, what it gives, and what it takes. Written by hand on
  #  2026-12-12: a GLuint is a whole number of 32 bits without a sign.
  __virtual_functions__ = {
      'nativeTexture': (
          ('_ZNK16QNativeInterface16QSGOpenGLTexture13nativeTextureEv',
           ('unsigned int', 'number', ''),
           ()),
      ),
  }

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def nativeTexture(self) -> int:
    """
    Calls Qt's 'GLuint QNativeInterface::QSGOpenGLTexture::nativeTexture()
    const': the name of the OpenGL texture, 0 for none.

    In Qt it is an abstract method: a class of a program built on
    QNativeInterface::QSGOpenGLTexture writes it, and Qt calls what it
    wrote, in this shape (by hand, 2026-12-12). It is no worktoy
    '@abstract', which would run nothing for the native interface Qt
    makes for each texture, so a class that leaves it unwritten is made,
    and its C++ object answers C++ 0.

    Qt's own words:
    https://doc.qt.io/qt-6/qnativeinterface-qsgopengltexture.html

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program built on
      QNativeInterface::QSGOpenGLTexture, as 'super().nativeTexture()': Qt
      has no 'nativeTexture' of its own to run.
    """
    #  GLuint QNativeInterface::QSGOpenGLTexture::nativeTexture() const
    if self.uglySide.isOurs():
      infoSpec = """Qt's QNativeInterface::QSGOpenGLTexture has no
      'nativeTexture' of its own: it is an abstract method, which '%s'
      writes itself."""
      info = infoSpec % type(self).__name__
      raise NotImplementedError(' '.join(info.split()))
    return self.uglySide.call(
        'ritual_ZNK16QNativeInterface16QSGOpenGLTexture13nativeTextureEv',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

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
    'QNativeInterface::QSGOpenGLTexture::QSGOpenGLTexture()', which is
    called at the first use. Written by hand on 2026-12-12: the C++ object
    is of the Cute++ class, which fills in 'nativeTexture', the one
    function Qt leaves open.

    Qt's own words:
    https://doc.qt.io/qt-6/qnativeinterface-qsgopengltexture.html
    """
    #  QNativeInterface::QSGOpenGLTexture::QSGOpenGLTexture()
    self._noteCreation(QSGOpenGLTexture, lambda: Rituals.callFrom(
        'QtQuick', 'ritual_ZN16QNativeInterface16QSGOpenGLTextureC1Ev',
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
