"""
QNativeInterface::QSGMetalTexture binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick/qsgtexture_platform.h, Qt 6.12.0. Changes made here are lost.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload

from ...cute import AbstractCute, CuteMixin, MetaCute, WAIT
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


class QSGMetalTexture(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QNativeInterface::QSGMetalTexture: a plain Python
  object standing in front of one C++ QNativeInterface::QSGMetalTexture.

  What exists
  -----------

  Every function of Qt's QNativeInterface::QSGMetalTexture that has a ritual
  and that Python can call so far, 2 names in all: 'nativeTexture',
  'fromNative'. It can be made from Python, in 1 way; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QNativeInterface::QSGMetalTexture::~QSGMetalTexture()': the
    destructor: Python never removes a C++ QNativeInterface::QSGMetalTexture.

  What has no ritual
  ------------------

  4 of the 8 functions Qt declares: 4 forbidden.

  What to expect
  --------------

  - The C++ QNativeInterface::QSGMetalTexture is created at the first use,
    not by 'QNativeInterface::QSGMetalTexture(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QNativeInterface::QSGMetalTexture.
  - A class of a program built on QNativeInterface::QSGMetalTexture writes a
    function of '__virtual_functions__' in the shape of the cute function of
    its name. Where Qt hands text as C has it, it is handed a 'str'; where Qt
    hands memory, an address as a whole number, bytes as 'bytes', or memory
    to fill as a memoryview for the call alone; a number Qt takes back
    through its address it gives back after its result. See
    'CuteMixin._turnHanded'.
  """

  #  The classes Qt writes inside QNativeInterface::QSGMetalTexture, each a
  #  class in here as in C++.

  class TypeInfo(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QNativeInterface::QSGMetalTexture::TypeInfo: a
    plain Python object standing in front of one C++
    QNativeInterface::QSGMetalTexture::TypeInfo.

    C++ hands a QNativeInterface::QSGMetalTexture::TypeInfo around as a copy,
    so every C++ QNativeInterface::QSGMetalTexture::TypeInfo behind a cute
    one is Python's own: it is removed, by the ritual named in
    '__delete_ritual__', when the cute object goes.

    What exists
    -----------

    No function of Qt's QNativeInterface::QSGMetalTexture::TypeInfo yet. It
    can be made from Python, in 2 ways; see '__init__'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QNativeInterface::QSGMetalTexture::TypeInfo::~TypeInfo()': the
      destructor: Python removes its C++
      QNativeInterface::QSGMetalTexture::TypeInfo by it, and has no other use
      for it.

    What to expect
    --------------

    - The C++ QNativeInterface::QSGMetalTexture::TypeInfo is created by
      'QNativeInterface::QSGMetalTexture::TypeInfo(...)' at once where it is
      handed a cute object, a list, a map or memory, which Qt reads as it is
      then, as C++ does; else at the first use.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QNativeInterface::QSGMetalTexture::TypeInfo back
      gives a copy the ritual made for Python, in a new cute
      QNativeInterface::QSGMetalTexture::TypeInfo.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QNativeInterface::QSGMetalTexture::TypeInfo'

    #  Qt's '~QNativeInterface::QSGMetalTexture::TypeInfo()'. Naming it makes
    #  this a value class: Python owns every C++
    #  QNativeInterface::QSGMetalTexture::TypeInfo behind a cute one, and
    #  removes it by this ritual.
    __delete_ritual__ = (
        'ritual_ZN16QNativeInterface15QSGMetalTexture8TypeInfoD1Ev')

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
      Gives a new QNativeInterface::QSGMetalTexture::TypeInfo made by Qt's
      copy constructor: a C++ QNativeInterface::QSGMetalTexture::TypeInfo of
      its own, which Python owns, holding what this one holds.
      """
      return QSGMetalTexture.TypeInfo(self)

    def __deepcopy__(self, memo: dict) -> TypeInfo:
      """As '__copy__': C++ copies a QNativeInterface::QSGMetalTexture::TypeInfo whole."""
      return QSGMetalTexture.TypeInfo(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QNativeInterface::QSGMetalTexture::TypeInfo::TypeInfo()', which is
      called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qnativeinterface-qsgmetaltexture-typeinfo.html
      """
      #  QNativeInterface::QSGMetalTexture::TypeInfo::TypeInfo()
      self._noteCreation(QSGMetalTexture.TypeInfo, lambda: Rituals.callFrom(
          'QtQuick',
          'ritual_ZN16QNativeInterface15QSGMetalTexture8TypeInfoC1Ev',
      ))

    @overload(THIS)
    def __init__(self, other: QSGMetalTexture.TypeInfo) -> None:
      """
      Calls Qt's 'QNativeInterface::QSGMetalTexture::TypeInfo::TypeInfo(const
      QNativeInterface::QSGMetalTexture::TypeInfo &other)' at once, as C++
      does: Qt reads what it is handed as it is now.

      Qt's own words:
      https://doc.qt.io/qt-6/qnativeinterface-qsgmetaltexture-typeinfo.html

      Parameters
      ----------

      other : QSGMetalTexture.TypeInfo
        Passed on as a value: Qt reads the C++
        QNativeInterface::QSGMetalTexture::TypeInfo, which stays Python's
        own.
      """
      #  QNativeInterface::QSGMetalTexture::TypeInfo::TypeInfo(const
      #      QNativeInterface::QSGMetalTexture::TypeInfo &other)
      self._noteCreation(QSGMetalTexture.TypeInfo, lambda: Rituals.callFrom(
          'QtQuick',
          'ritual_ZN16QNativeInterface15QSGMetalTexture8TypeInfoC1ERKS1_',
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
  @overload(NoneType, QQuickWindow, QSize)
  @overload(NoneType, NoneType, QSize)
  @overload(int, QQuickWindow, QSize, QQuickWindow.CreateTextureOptions)
  @overload(int, NoneType, QSize, QQuickWindow.CreateTextureOptions)
  @overload(NoneType, QQuickWindow, QSize, QQuickWindow.CreateTextureOptions)
  @overload(NoneType, NoneType, QSize, QQuickWindow.CreateTextureOptions)
  def fromNative(
      texture: Optional[int],
      window: Optional[QQuickWindow],
      size: QSize,
      options: QQuickWindow.CreateTextureOptions = (
          QQuickWindow.CreateTextureOptions()),
  ) -> Optional[QSGTexture]:
    """
    Calls Qt's 'QSGTexture *QNativeInterface::QSGMetalTexture::fromNative(id
    texture, QQuickWindow *window, const QSize &size,
    QQuickWindow::CreateTextureOptions options)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qnativeinterface-qsgmetaltexture.html#fromNative

    Parameters
    ----------

    texture : Optional[int]
      The address of a 'struct objc_object', which no cute class stands for,
      as a number: an int, passed on as it is. None is passed on as no
      address.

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
    #  QSGTexture *QNativeInterface::QSGMetalTexture::fromNative(id texture,
    #      QQuickWindow *window, const QSize &size,
    #      QQuickWindow::CreateTextureOptions options)
    address = Rituals.callFrom(
        'QtQuick',
        'ritual_ZN16QNativeInterface15QSGMetalTexture10fromNativeEP11objc_o'
        'bjectP12QQuickWindowRK5QSize6QFlagsINS3_19CreateTextureOptionEE',
        texture, CuteMixin._addressOf(window), CuteMixin._valueOf(size),
        options.value,
    )
    from .. import QSGTexture
    return QSGTexture._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QNativeInterface::QSGMetalTexture'

  #  A C++ QNativeInterface::QSGMetalTexture Python makes is of a Cute++
  #  class, in which Python can take functions over. This ritual hands one
  #  over; see 'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QNativeInterface_QSGMetalTexture'

  #  The functions Qt calls itself that QNativeInterface::QSGMetalTexture is
  #  the first to declare. A class of a program built on it can write one
  #  anew, and Qt then calls that. For each name: the key C++ knows the
  #  function by, what it gives, and what it takes.
  __virtual_functions__ = {
      'nativeTexture': (
          ('_ZNK16QNativeInterface15QSGMetalTexture13nativeTextureEv',
           ('address', 'memory', ''),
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

  @AbstractCute
  def nativeTexture(self) -> Optional[int]:
    """
    Qt's 'id QNativeInterface::QSGMetalTexture::nativeTexture() const', an
    abstract method: a class built on QSGMetalTexture writes it, and Qt calls
    what it wrote. No object is made of a class that leaves it unwritten; see
    'AbstractCute'. Called on an eldritch object, one Qt made of a class of
    its own that writes the method in C++, it calls Qt.

    Qt's own words:
    https://doc.qt.io/qt-6/qnativeinterface-qsgmetaltexture.html

    Returns
    -------

    Optional[int]
      The address to give Qt, a whole number, or None for no address.

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program built on QSGMetalTexture,
      as 'super().nativeTexture()': Qt has no 'nativeTexture' of its own to
      run.
    """
    #  id QNativeInterface::QSGMetalTexture::nativeTexture() const
    if self.uglySide.isOurs():
      infoSpec = """Qt's QNativeInterface::QSGMetalTexture has no
      'nativeTexture' of its own: it is an abstract method, which '%s'
      writes itself."""
      info = infoSpec % type(self).__name__
      raise NotImplementedError(' '.join(info.split()))
    return self.uglySide.call(
        'ritual_ZNK16QNativeInterface15QSGMetalTexture13nativeTextureEv',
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
    'QNativeInterface::QSGMetalTexture::QSGMetalTexture()', which is called
    at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qnativeinterface-qsgmetaltexture.html
    """
    #  QNativeInterface::QSGMetalTexture::QSGMetalTexture()
    self._noteCreation(QSGMetalTexture, lambda: Rituals.callFrom(
        'QtQuick', 'ritual_ZN16QNativeInterface15QSGMetalTextureC1Ev',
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
