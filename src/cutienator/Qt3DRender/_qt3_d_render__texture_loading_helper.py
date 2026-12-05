"""
Qt3DRender::TextureLoadingHelper binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  Qt3DRender/6.12.0/Qt3DRender/private/qtexture_p.h, Qt 6.12.0. Changes made
#  here are lost.
#
#  Qt means Qt3DRender::TextureLoadingHelper to be private: it declares the
#  class in a header it calls private. cutienator does not care. Qt hands
#  objects of the class out all the same, and a class we are handed is a
#  class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never


class TextureLoadingHelper(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's Qt3DRender::TextureLoadingHelper: a plain Python
  object standing in front of one C++ Qt3DRender::TextureLoadingHelper.

  C++ hands a Qt3DRender::TextureLoadingHelper around as a copy, so every C++
  Qt3DRender::TextureLoadingHelper behind a cute one is Python's own: it is
  removed, by the ritual named in '__delete_ritual__', when the cute object
  goes.

  What exists
  -----------

  No function of Qt's Qt3DRender::TextureLoadingHelper yet. It can be made
  from Python, in 2 ways; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'Qt3DRender::TextureLoadingHelper::~TextureLoadingHelper()': the
    destructor: Python removes its C++ Qt3DRender::TextureLoadingHelper by
    it, and has no other use for it.

  What has no ritual
  ------------------

  2 of the 5 functions Qt declares: 1 Qt's library has no name for it, and
  its code in Qt's source does not compile apart from its file; 1 leans on
  'Qt3DRender.

  What to expect
  --------------

  - The C++ Qt3DRender::TextureLoadingHelper is created at the first use, not
    by 'Qt3DRender::TextureLoadingHelper(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a Qt3DRender::TextureLoadingHelper back gives a copy
    the ritual made for Python, in a new cute
    Qt3DRender::TextureLoadingHelper.
  - Each name of Qt's Qt3DRender::TextureLoadingHelper that has no cute
    function yet, 'loadTextureData', holds a function that raises
    'NotImplementedError', and its docstring says why.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'Qt3DRender::TextureLoadingHelper'

  #  Qt's '~Qt3DRender::TextureLoadingHelper()'. Naming it makes this a value
  #  class: Python owns every C++ Qt3DRender::TextureLoadingHelper behind a
  #  cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN10Qt3DRender20TextureLoadingHelperD1Ev'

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

  def __copy__(self) -> TextureLoadingHelper:
    """
    Gives a new Qt3DRender::TextureLoadingHelper made by Qt's copy
    constructor: a C++ Qt3DRender::TextureLoadingHelper of its own, which
    Python owns, holding what this one holds.
    """
    return TextureLoadingHelper(self)

  def __deepcopy__(self, memo: dict) -> TextureLoadingHelper:
    """As '__copy__': C++ copies a Qt3DRender::TextureLoadingHelper whole."""
    return TextureLoadingHelper(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'Qt3DRender::TextureLoadingHelper::TextureLoadingHelper()', which is
    called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-textureloadinghelper.html
    """
    #  Qt3DRender::TextureLoadingHelper::TextureLoadingHelper()
    self._noteCreation(TextureLoadingHelper, lambda: Rituals.callFrom(
        'Qt3DRender', 'ritual_ZN10Qt3DRender20TextureLoadingHelperC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: TextureLoadingHelper) -> None:
    """
    Notes what was given, for Qt's
    'Qt3DRender::TextureLoadingHelper::TextureLoadingHelper(const
    Qt3DRender::TextureLoadingHelper &other)', which is called at the first
    use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-textureloadinghelper.html

    Parameters
    ----------

    other : TextureLoadingHelper
      Passed on as a value: Qt reads the C++
      Qt3DRender::TextureLoadingHelper, which stays Python's own.
    """
    #  Qt3DRender::TextureLoadingHelper::TextureLoadingHelper(const
    #      Qt3DRender::TextureLoadingHelper &other)
    self._noteCreation(TextureLoadingHelper, lambda: Rituals.callFrom(
        'Qt3DRender', 'ritual_ZN10Qt3DRender20TextureLoadingHelperC1ERKS0_',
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
  def loadTextureData(*__, **_) -> Never:
    """
    - Qt's 'QTextureImageDataPtr
      Qt3DRender::TextureLoadingHelper::loadTextureData(QIODevice *data,
      const QString &suffix, bool allow3D, bool mirrored)': Qt's library has
      no name for it, and its code in Qt's source does not compile apart from
      its file: use of undeclared identifier 'setDdsFile'; did you mean
      'setHdrFile'?.
    - Qt's 'QTextureImageDataPtr
      Qt3DRender::TextureLoadingHelper::loadTextureData(const QUrl &source,
      bool allow3D, bool mirrored)': leans on
      'Qt3DRender::TextureLoadingHelper::loadTextureData(QIODevice*, QString
      const&, bool, bool)', which Qt's source does not mark for use from
      outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'Qt3DRender.TextureLoadingHelper.loadTextureData' has no cute "
        "function yet. Qt's 'QTextureImageDataPtr "
        "Qt3DRender::TextureLoadingHelper::loadTextureData(QIODevice *data, "
        "const QString &suffix, bool allow3D, bool mirrored)': Qt's library "
        "has no name for it, and its code in Qt's source does not compile "
        "apart from its file: use of undeclared identifier 'setDdsFile'; "
        "did you mean 'setHdrFile'?. Qt's 'QTextureImageDataPtr "
        "Qt3DRender::TextureLoadingHelper::loadTextureData(const QUrl "
        "&source, bool allow3D, bool mirrored)': leans on "
        "'Qt3DRender::TextureLoadingHelper::loadTextureData(QIODevice*, "
        "QString const&, bool, bool)', which Qt's source does not mark for "
        "use from outside Qt and has no code for that could be taken.")
