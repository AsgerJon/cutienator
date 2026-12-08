"""
QQuickRenderTargetPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick/6.12.0/QtQuick/private/qquickrendertarget_p.h, Qt 6.12.0. Changes
#  made here are lost.
#
#  Qt means QQuickRenderTargetPrivate to be private: it declares the class in
#  a header it calls private. cutienator does not care. Qt hands objects of
#  the class out all the same, and a class we are handed is a class we have.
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

  from ..QtGui import QRhi
  from . import QQuickRenderTarget, QQuickWindowRenderTarget
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QQuickRenderTarget = WAIT['QQuickRenderTarget']
  QQuickWindowRenderTarget = WAIT['QQuickWindowRenderTarget']
  QRhi = WAIT['QRhi']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QQuickRenderTargetPrivate(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QQuickRenderTargetPrivate: a plain Python object
  standing in front of one C++ QQuickRenderTargetPrivate.

  C++ hands a QQuickRenderTargetPrivate around as a copy, so every C++
  QQuickRenderTargetPrivate behind a cute one is Python's own: it is removed,
  by the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QQuickRenderTargetPrivate that has a ritual and that
  Python can call so far, 2 names in all: 'get', 'resolve'. It can be made
  from Python, in 2 ways; see '__init__'. The data members of Qt's
  QQuickRenderTargetPrivate that Python can read are attributes, 8 in all:
  'ref', 'type', 'pixelSize', 'devicePixelRatio', 'sampleCount',
  'customDepthTexture', 'mirrorVertically', 'multisampleResolve'; see the
  section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'const QQuickRenderTargetPrivate
    *QQuickRenderTargetPrivate::get(const QQuickRenderTarget *rt)': takes in
    Python what 'QQuickRenderTargetPrivate
    *QQuickRenderTargetPrivate::get(QQuickRenderTarget *rt)' takes.
  - Qt's 'QQuickRenderTargetPrivate::~QQuickRenderTargetPrivate()': the
    destructor: Python removes its C++ QQuickRenderTargetPrivate by it, and
    has no other use for it.

  What to expect
  --------------

  - The C++ QQuickRenderTargetPrivate is created at the first use, not by
    'QQuickRenderTargetPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QQuickRenderTargetPrivate back gives a copy the
    ritual made for Python, in a new cute QQuickRenderTargetPrivate.
  """

  #  The enums Qt writes inside QQuickRenderTargetPrivate, each a class in
  #  here as in C++, and the names Qt has for the combinations of its flags
  #  enums.

  class Type(CuteNum, scoped=True):
    """
    The enum 'QQuickRenderTargetPrivate::Type' of Qt, with the 6 names Qt
    gives in it. C++ keeps these names inside the enum, so the class that
    holds the enum does not have them.
    """

    Null = Kee[int](0)
    NativeTexture = Kee[int](1)
    NativeTextureArray = Kee[int](2)
    NativeRenderbuffer = Kee[int](3)
    RhiRenderTarget = Kee[int](4)
    PaintDevice = Kee[int](5)

  #  The classes Qt writes inside QQuickRenderTargetPrivate, each a class in
  #  here as in C++.

  class NativeTexture(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QQuickRenderTargetPrivate::NativeTexture: a plain
    Python object standing in front of one C++
    QQuickRenderTargetPrivate::NativeTexture.

    C++ hands a QQuickRenderTargetPrivate::NativeTexture around as a copy, so
    every C++ QQuickRenderTargetPrivate::NativeTexture behind a cute one is
    Python's own: it is removed, by the ritual named in '__delete_ritual__',
    when the cute object goes.

    What exists
    -----------

    No function of Qt's QQuickRenderTargetPrivate::NativeTexture yet. It can
    be made from Python, in 2 ways; see '__init__'. The data members of Qt's
    QQuickRenderTargetPrivate::NativeTexture that Python can read are
    attributes, 6 in all: 'object', 'layoutOrState', 'rhiFormat',
    'rhiFormatFlags', 'rhiViewFormat', 'rhiViewFormatFlags'; see the section
    'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QQuickRenderTargetPrivate::NativeTexture::~NativeTexture()': the
      destructor: Python removes its C++
      QQuickRenderTargetPrivate::NativeTexture by it, and has no other use
      for it.

    What to expect
    --------------

    - The C++ QQuickRenderTargetPrivate::NativeTexture is created at the
      first use, not by 'QQuickRenderTargetPrivate::NativeTexture(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QQuickRenderTargetPrivate::NativeTexture back gives
      a copy the ritual made for Python, in a new cute
      QQuickRenderTargetPrivate::NativeTexture.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QQuickRenderTargetPrivate::NativeTexture'

    #  Qt's '~QQuickRenderTargetPrivate::NativeTexture()'. Naming it makes
    #  this a value class: Python owns every C++
    #  QQuickRenderTargetPrivate::NativeTexture behind a cute one, and
    #  removes it by this ritual.
    __delete_ritual__ = (
        'ritual_ZN25QQuickRenderTargetPrivate13NativeTextureD1Ev')

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QQuickRenderTargetPrivate::NativeTexture,
    #  each read and written by rituals of its own. A member that is a value
    #  of a class is read in place: what reading it gives stands for the
    #  member itself, so a change made through it changes this object, as in
    #  C++. One that cannot be changed has no function writing it, and
    #  writing it is refused.
    object = Field()
    layoutOrState = Field()
    rhiFormat = Field()
    rhiFormatFlags = Field()
    rhiViewFormat = Field()
    rhiViewFormatFlags = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @object.GET
    def _getObject(self) -> int:
      """
      Reads Qt's data member 'quint64
      QQuickRenderTargetPrivate::NativeTexture::object'.
      """
      #  reads the data member quint64
      #      QQuickRenderTargetPrivate::NativeTexture::object
      return self.uglySide.call(
          'ritual_get_25QQuickRenderTargetPrivate13NativeTexture6object',
      )

    @layoutOrState.GET
    def _getLayoutOrState(self) -> int:
      """
      Reads Qt's data member 'int
      QQuickRenderTargetPrivate::NativeTexture::layoutOrState'.
      """
      #  reads the data member int
      #      QQuickRenderTargetPrivate::NativeTexture::layoutOrState
      return self.uglySide.call(
          'ritual_get_25QQuickRenderTargetPrivate13NativeTexture13layoutOrS'
          'tate',
      )

    @rhiFormat.GET
    def _getRhiFormat(self) -> int:
      """
      Reads Qt's data member 'uint
      QQuickRenderTargetPrivate::NativeTexture::rhiFormat'.
      """
      #  reads the data member uint
      #      QQuickRenderTargetPrivate::NativeTexture::rhiFormat
      return self.uglySide.call(
          'ritual_get_25QQuickRenderTargetPrivate13NativeTexture9rhiFormat',
      )

    @rhiFormatFlags.GET
    def _getRhiFormatFlags(self) -> int:
      """
      Reads Qt's data member 'uint
      QQuickRenderTargetPrivate::NativeTexture::rhiFormatFlags'.
      """
      #  reads the data member uint
      #      QQuickRenderTargetPrivate::NativeTexture::rhiFormatFlags
      return self.uglySide.call(
          'ritual_get_25QQuickRenderTargetPrivate13NativeTexture14rhiFormat'
          'Flags',
      )

    @rhiViewFormat.GET
    def _getRhiViewFormat(self) -> int:
      """
      Reads Qt's data member 'uint
      QQuickRenderTargetPrivate::NativeTexture::rhiViewFormat'.
      """
      #  reads the data member uint
      #      QQuickRenderTargetPrivate::NativeTexture::rhiViewFormat
      return self.uglySide.call(
          'ritual_get_25QQuickRenderTargetPrivate13NativeTexture13rhiViewFo'
          'rmat',
      )

    @rhiViewFormatFlags.GET
    def _getRhiViewFormatFlags(self) -> int:
      """
      Reads Qt's data member 'uint
      QQuickRenderTargetPrivate::NativeTexture::rhiViewFormatFlags'.
      """
      #  reads the data member uint
      #      QQuickRenderTargetPrivate::NativeTexture::rhiViewFormatFlags
      return self.uglySide.call(
          'ritual_get_25QQuickRenderTargetPrivate13NativeTexture18rhiViewFo'
          'rmatFlags',
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @object.SET
    def _setObject(self, value: int) -> None:
      """
      Writes Qt's data member 'quint64
      QQuickRenderTargetPrivate::NativeTexture::object'. Anything but what
      the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('object', value, int)
      #  writes the data member quint64
      #      QQuickRenderTargetPrivate::NativeTexture::object
      self.uglySide.call(
          'ritual_set_25QQuickRenderTargetPrivate13NativeTexture6object',
          value,
      )

    @layoutOrState.SET
    def _setLayoutOrState(self, value: int) -> None:
      """
      Writes Qt's data member 'int
      QQuickRenderTargetPrivate::NativeTexture::layoutOrState'. Anything but
      what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('layoutOrState', value, int)
      #  writes the data member int
      #      QQuickRenderTargetPrivate::NativeTexture::layoutOrState
      self.uglySide.call(
          'ritual_set_25QQuickRenderTargetPrivate13NativeTexture13layoutOrS'
          'tate',
          value,
      )

    @rhiFormat.SET
    def _setRhiFormat(self, value: int) -> None:
      """
      Writes Qt's data member 'uint
      QQuickRenderTargetPrivate::NativeTexture::rhiFormat'. Anything but what
      the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('rhiFormat', value, int)
      #  writes the data member uint
      #      QQuickRenderTargetPrivate::NativeTexture::rhiFormat
      self.uglySide.call(
          'ritual_set_25QQuickRenderTargetPrivate13NativeTexture9rhiFormat',
          value,
      )

    @rhiFormatFlags.SET
    def _setRhiFormatFlags(self, value: int) -> None:
      """
      Writes Qt's data member 'uint
      QQuickRenderTargetPrivate::NativeTexture::rhiFormatFlags'. Anything but
      what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('rhiFormatFlags', value, int)
      #  writes the data member uint
      #      QQuickRenderTargetPrivate::NativeTexture::rhiFormatFlags
      self.uglySide.call(
          'ritual_set_25QQuickRenderTargetPrivate13NativeTexture14rhiFormat'
          'Flags',
          value,
      )

    @rhiViewFormat.SET
    def _setRhiViewFormat(self, value: int) -> None:
      """
      Writes Qt's data member 'uint
      QQuickRenderTargetPrivate::NativeTexture::rhiViewFormat'. Anything but
      what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('rhiViewFormat', value, int)
      #  writes the data member uint
      #      QQuickRenderTargetPrivate::NativeTexture::rhiViewFormat
      self.uglySide.call(
          'ritual_set_25QQuickRenderTargetPrivate13NativeTexture13rhiViewFo'
          'rmat',
          value,
      )

    @rhiViewFormatFlags.SET
    def _setRhiViewFormatFlags(self, value: int) -> None:
      """
      Writes Qt's data member 'uint
      QQuickRenderTargetPrivate::NativeTexture::rhiViewFormatFlags'. Anything
      but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('rhiViewFormatFlags', value, int)
      #  writes the data member uint
      #      QQuickRenderTargetPrivate::NativeTexture::rhiViewFormatFlags
      self.uglySide.call(
          'ritual_set_25QQuickRenderTargetPrivate13NativeTexture18rhiViewFo'
          'rmatFlags',
          value,
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> NativeTexture:
      """
      Gives a new QQuickRenderTargetPrivate::NativeTexture made by Qt's copy
      constructor: a C++ QQuickRenderTargetPrivate::NativeTexture of its own,
      which Python owns, holding what this one holds.
      """
      return QQuickRenderTargetPrivate.NativeTexture(self)

    def __deepcopy__(self, memo: dict) -> NativeTexture:
      """As '__copy__': C++ copies a QQuickRenderTargetPrivate::NativeTexture whole."""
      return QQuickRenderTargetPrivate.NativeTexture(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QQuickRenderTargetPrivate::NativeTexture::NativeTexture()', which is
      called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qquickrendertargetprivate-nativetexture.html
      """
      #  QQuickRenderTargetPrivate::NativeTexture::NativeTexture()
      self._noteCreation(
          QQuickRenderTargetPrivate.NativeTexture, lambda: Rituals.callFrom(
              'QtQuick',
              'ritual_ZN25QQuickRenderTargetPrivate13NativeTextureC1Ev',
          ))

    @overload(THIS)
    def __init__(
        self,
        other: QQuickRenderTargetPrivate.NativeTexture,
    ) -> None:
      """
      Notes what was given, for Qt's
      'QQuickRenderTargetPrivate::NativeTexture::NativeTexture(const
      QQuickRenderTargetPrivate::NativeTexture &other)', which is called at
      the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qquickrendertargetprivate-nativetexture.html

      Parameters
      ----------

      other : QQuickRenderTargetPrivate.NativeTexture
        Passed on as a value: Qt reads the C++
        QQuickRenderTargetPrivate::NativeTexture, which stays Python's own.
      """
      #  QQuickRenderTargetPrivate::NativeTexture::NativeTexture(const
      #      QQuickRenderTargetPrivate::NativeTexture &other)
      self._noteCreation(
          QQuickRenderTargetPrivate.NativeTexture, lambda: Rituals.callFrom(
              'QtQuick',
              'ritual_ZN25QQuickRenderTargetPrivate13NativeTextureC1ERKS0_',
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

  class NativeTextureArray(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QQuickRenderTargetPrivate::NativeTextureArray: a
    plain Python object standing in front of one C++
    QQuickRenderTargetPrivate::NativeTextureArray.

    C++ hands a QQuickRenderTargetPrivate::NativeTextureArray around as a
    copy, so every C++ QQuickRenderTargetPrivate::NativeTextureArray behind a
    cute one is Python's own: it is removed, by the ritual named in
    '__delete_ritual__', when the cute object goes.

    What exists
    -----------

    No function of Qt's QQuickRenderTargetPrivate::NativeTextureArray yet. It
    can be made from Python, in 2 ways; see '__init__'. The data members of
    Qt's QQuickRenderTargetPrivate::NativeTextureArray that Python can read
    are attributes, 7 in all: 'object', 'layoutOrState', 'arraySize',
    'rhiFormat', 'rhiFormatFlags', 'rhiViewFormat', 'rhiViewFormatFlags'; see
    the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's
      'QQuickRenderTargetPrivate::NativeTextureArray::~NativeTextureArray()':
      the destructor: Python removes its C++
      QQuickRenderTargetPrivate::NativeTextureArray by it, and has no other
      use for it.

    What to expect
    --------------

    - The C++ QQuickRenderTargetPrivate::NativeTextureArray is created at the
      first use, not by 'QQuickRenderTargetPrivate::NativeTextureArray(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QQuickRenderTargetPrivate::NativeTextureArray back
      gives a copy the ritual made for Python, in a new cute
      QQuickRenderTargetPrivate::NativeTextureArray.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QQuickRenderTargetPrivate::NativeTextureArray'

    #  Qt's '~QQuickRenderTargetPrivate::NativeTextureArray()'. Naming it
    #  makes this a value class: Python owns every C++
    #  QQuickRenderTargetPrivate::NativeTextureArray behind a cute one, and
    #  removes it by this ritual.
    __delete_ritual__ = (
        'ritual_ZN25QQuickRenderTargetPrivate18NativeTextureArrayD1Ev')

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's
    #  QQuickRenderTargetPrivate::NativeTextureArray, each read and written
    #  by rituals of its own. A member that is a value of a class is read in
    #  place: what reading it gives stands for the member itself, so a change
    #  made through it changes this object, as in C++. One that cannot be
    #  changed has no function writing it, and writing it is refused.
    object = Field()
    layoutOrState = Field()
    arraySize = Field()
    rhiFormat = Field()
    rhiFormatFlags = Field()
    rhiViewFormat = Field()
    rhiViewFormatFlags = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @object.GET
    def _getObject(self) -> int:
      """
      Reads Qt's data member 'quint64
      QQuickRenderTargetPrivate::NativeTextureArray::object'.
      """
      #  reads the data member quint64
      #      QQuickRenderTargetPrivate::NativeTextureArray::object
      return self.uglySide.call(
          'ritual_get_25QQuickRenderTargetPrivate18NativeTextureArray6objec'
          't',
      )

    @layoutOrState.GET
    def _getLayoutOrState(self) -> int:
      """
      Reads Qt's data member 'int
      QQuickRenderTargetPrivate::NativeTextureArray::layoutOrState'.
      """
      #  reads the data member int
      #      QQuickRenderTargetPrivate::NativeTextureArray::layoutOrState
      return self.uglySide.call(
          'ritual_get_25QQuickRenderTargetPrivate18NativeTextureArray13layo'
          'utOrState',
      )

    @arraySize.GET
    def _getArraySize(self) -> int:
      """
      Reads Qt's data member 'int
      QQuickRenderTargetPrivate::NativeTextureArray::arraySize'.
      """
      #  reads the data member int
      #      QQuickRenderTargetPrivate::NativeTextureArray::arraySize
      return self.uglySide.call(
          'ritual_get_25QQuickRenderTargetPrivate18NativeTextureArray9array'
          'Size',
      )

    @rhiFormat.GET
    def _getRhiFormat(self) -> int:
      """
      Reads Qt's data member 'uint
      QQuickRenderTargetPrivate::NativeTextureArray::rhiFormat'.
      """
      #  reads the data member uint
      #      QQuickRenderTargetPrivate::NativeTextureArray::rhiFormat
      return self.uglySide.call(
          'ritual_get_25QQuickRenderTargetPrivate18NativeTextureArray9rhiFo'
          'rmat',
      )

    @rhiFormatFlags.GET
    def _getRhiFormatFlags(self) -> int:
      """
      Reads Qt's data member 'uint
      QQuickRenderTargetPrivate::NativeTextureArray::rhiFormatFlags'.
      """
      #  reads the data member uint
      #      QQuickRenderTargetPrivate::NativeTextureArray::rhiFormatFlags
      return self.uglySide.call(
          'ritual_get_25QQuickRenderTargetPrivate18NativeTextureArray14rhiF'
          'ormatFlags',
      )

    @rhiViewFormat.GET
    def _getRhiViewFormat(self) -> int:
      """
      Reads Qt's data member 'uint
      QQuickRenderTargetPrivate::NativeTextureArray::rhiViewFormat'.
      """
      #  reads the data member uint
      #      QQuickRenderTargetPrivate::NativeTextureArray::rhiViewFormat
      return self.uglySide.call(
          'ritual_get_25QQuickRenderTargetPrivate18NativeTextureArray13rhiV'
          'iewFormat',
      )

    @rhiViewFormatFlags.GET
    def _getRhiViewFormatFlags(self) -> int:
      """
      Reads Qt's data member 'uint
      QQuickRenderTargetPrivate::NativeTextureArray::rhiViewFormatFlags'.
      """
      #  reads the data member uint
      #      QQuickRenderTargetPrivate::NativeTextureArray::
      #      rhiViewFormatFlags
      return self.uglySide.call(
          'ritual_get_25QQuickRenderTargetPrivate18NativeTextureArray18rhiV'
          'iewFormatFlags',
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @object.SET
    def _setObject(self, value: int) -> None:
      """
      Writes Qt's data member 'quint64
      QQuickRenderTargetPrivate::NativeTextureArray::object'. Anything but
      what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('object', value, int)
      #  writes the data member quint64
      #      QQuickRenderTargetPrivate::NativeTextureArray::object
      self.uglySide.call(
          'ritual_set_25QQuickRenderTargetPrivate18NativeTextureArray6objec'
          't',
          value,
      )

    @layoutOrState.SET
    def _setLayoutOrState(self, value: int) -> None:
      """
      Writes Qt's data member 'int
      QQuickRenderTargetPrivate::NativeTextureArray::layoutOrState'. Anything
      but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('layoutOrState', value, int)
      #  writes the data member int
      #      QQuickRenderTargetPrivate::NativeTextureArray::layoutOrState
      self.uglySide.call(
          'ritual_set_25QQuickRenderTargetPrivate18NativeTextureArray13layo'
          'utOrState',
          value,
      )

    @arraySize.SET
    def _setArraySize(self, value: int) -> None:
      """
      Writes Qt's data member 'int
      QQuickRenderTargetPrivate::NativeTextureArray::arraySize'. Anything but
      what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('arraySize', value, int)
      #  writes the data member int
      #      QQuickRenderTargetPrivate::NativeTextureArray::arraySize
      self.uglySide.call(
          'ritual_set_25QQuickRenderTargetPrivate18NativeTextureArray9array'
          'Size',
          value,
      )

    @rhiFormat.SET
    def _setRhiFormat(self, value: int) -> None:
      """
      Writes Qt's data member 'uint
      QQuickRenderTargetPrivate::NativeTextureArray::rhiFormat'. Anything but
      what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('rhiFormat', value, int)
      #  writes the data member uint
      #      QQuickRenderTargetPrivate::NativeTextureArray::rhiFormat
      self.uglySide.call(
          'ritual_set_25QQuickRenderTargetPrivate18NativeTextureArray9rhiFo'
          'rmat',
          value,
      )

    @rhiFormatFlags.SET
    def _setRhiFormatFlags(self, value: int) -> None:
      """
      Writes Qt's data member 'uint
      QQuickRenderTargetPrivate::NativeTextureArray::rhiFormatFlags'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('rhiFormatFlags', value, int)
      #  writes the data member uint
      #      QQuickRenderTargetPrivate::NativeTextureArray::rhiFormatFlags
      self.uglySide.call(
          'ritual_set_25QQuickRenderTargetPrivate18NativeTextureArray14rhiF'
          'ormatFlags',
          value,
      )

    @rhiViewFormat.SET
    def _setRhiViewFormat(self, value: int) -> None:
      """
      Writes Qt's data member 'uint
      QQuickRenderTargetPrivate::NativeTextureArray::rhiViewFormat'. Anything
      but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('rhiViewFormat', value, int)
      #  writes the data member uint
      #      QQuickRenderTargetPrivate::NativeTextureArray::rhiViewFormat
      self.uglySide.call(
          'ritual_set_25QQuickRenderTargetPrivate18NativeTextureArray13rhiV'
          'iewFormat',
          value,
      )

    @rhiViewFormatFlags.SET
    def _setRhiViewFormatFlags(self, value: int) -> None:
      """
      Writes Qt's data member 'uint
      QQuickRenderTargetPrivate::NativeTextureArray::rhiViewFormatFlags'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('rhiViewFormatFlags', value, int)
      #  writes the data member uint
      #      QQuickRenderTargetPrivate::NativeTextureArray::
      #      rhiViewFormatFlags
      self.uglySide.call(
          'ritual_set_25QQuickRenderTargetPrivate18NativeTextureArray18rhiV'
          'iewFormatFlags',
          value,
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> NativeTextureArray:
      """
      Gives a new QQuickRenderTargetPrivate::NativeTextureArray made by Qt's
      copy constructor: a C++ QQuickRenderTargetPrivate::NativeTextureArray
      of its own, which Python owns, holding what this one holds.
      """
      return QQuickRenderTargetPrivate.NativeTextureArray(self)

    def __deepcopy__(self, memo: dict) -> NativeTextureArray:
      """As '__copy__': C++ copies a QQuickRenderTargetPrivate::NativeTextureArray whole."""
      return QQuickRenderTargetPrivate.NativeTextureArray(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QQuickRenderTargetPrivate::NativeTextureArray::NativeTextureArray()',
      which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qquickrendertargetprivate-nativetexturearray.html
      """
      #  QQuickRenderTargetPrivate::NativeTextureArray::NativeTextureArray()
      self._noteCreation(
          QQuickRenderTargetPrivate.NativeTextureArray,
          lambda: Rituals.callFrom(
              'QtQuick',
              'ritual_ZN25QQuickRenderTargetPrivate18NativeTextureArrayC1Ev',
          ))

    @overload(THIS)
    def __init__(
        self,
        other: QQuickRenderTargetPrivate.NativeTextureArray,
    ) -> None:
      """
      Notes what was given, for Qt's
      'QQuickRenderTargetPrivate::NativeTextureArray::NativeTextureArray(
      const QQuickRenderTargetPrivate::NativeTextureArray &other)', which is
      called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qquickrendertargetprivate-nativetexturearray.html

      Parameters
      ----------

      other : QQuickRenderTargetPrivate.NativeTextureArray
        Passed on as a value: Qt reads the C++
        QQuickRenderTargetPrivate::NativeTextureArray, which stays Python's
        own.
      """
      #  QQuickRenderTargetPrivate::NativeTextureArray::
      #      NativeTextureArray(const
      #      QQuickRenderTargetPrivate::NativeTextureArray &other)
      self._noteCreation(
          QQuickRenderTargetPrivate.NativeTextureArray,
          lambda: Rituals.callFrom(
              'QtQuick',
              'ritual_ZN25QQuickRenderTargetPrivate18NativeTextureArrayC1ER'
              'KS0_',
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
  @overload(QQuickRenderTarget)
  @overload(NoneType)
  def get(
      rt: Optional[QQuickRenderTarget],
  ) -> Optional[QQuickRenderTargetPrivate]:
    """
    Calls Qt's 'QQuickRenderTargetPrivate
    *QQuickRenderTargetPrivate::get(QQuickRenderTarget *rt)'.

    Qt's own words: https://doc.qt.io/qt-6/qquickrendertargetprivate.html#get

    Parameters
    ----------

    rt : Optional[QQuickRenderTarget]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    Optional[QQuickRenderTargetPrivate]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QQuickRenderTargetPrivate
    #      *QQuickRenderTargetPrivate::get(QQuickRenderTarget *rt)
    address = Rituals.callFrom(
        'QtQuick',
        'ritual_ZN25QQuickRenderTargetPrivate3getEP18QQuickRenderTarget',
        CuteMixin._addressOf(rt),
    )
    return QQuickRenderTargetPrivate._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQuickRenderTargetPrivate'

  #  Qt's '~QQuickRenderTargetPrivate()'. Naming it makes this a value class:
  #  Python owns every C++ QQuickRenderTargetPrivate behind a cute one, and
  #  removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN25QQuickRenderTargetPrivateD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQuickRenderTargetPrivate, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  ref = Field()
  type = Field()
  pixelSize = Field()
  devicePixelRatio = Field()
  sampleCount = Field()
  customDepthTexture = Field()
  mirrorVertically = Field()
  multisampleResolve = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @ref.GET
  def _getRef(self) -> QAtomicInt:
    """
    Reads Qt's data member 'QAtomicInt QQuickRenderTargetPrivate::ref' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QQuickRenderTargetPrivate. It keeps this object
    alive while it is held.
    """
    #  reads the data member QAtomicInt QQuickRenderTargetPrivate::ref
    address = self.uglySide.call(
        'ritual_get_25QQuickRenderTargetPrivate3ref',
    )
    from ..QtCore import QAtomicInt
    return QAtomicInt._cuteInside(address, self)

  @type.GET
  def _getType(self) -> Type:
    """
    Reads Qt's data member 'QQuickRenderTargetPrivate::Type
    QQuickRenderTargetPrivate::type'.
    """
    #  reads the data member Type QQuickRenderTargetPrivate::type
    return QQuickRenderTargetPrivate.Type(self.uglySide.call(
        'ritual_get_25QQuickRenderTargetPrivate4type',
    ))

  @pixelSize.GET
  def _getPixelSize(self) -> QSize:
    """
    Reads Qt's data member 'QSize QQuickRenderTargetPrivate::pixelSize' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QQuickRenderTargetPrivate. It keeps this object
    alive while it is held.
    """
    #  reads the data member QSize QQuickRenderTargetPrivate::pixelSize
    address = self.uglySide.call(
        'ritual_get_25QQuickRenderTargetPrivate9pixelSize',
    )
    from ..QtCore import QSize
    return QSize._cuteInside(address, self)

  @devicePixelRatio.GET
  def _getDevicePixelRatio(self) -> float:
    """
    Reads Qt's data member 'qreal
    QQuickRenderTargetPrivate::devicePixelRatio'.
    """
    #  reads the data member qreal
    #      QQuickRenderTargetPrivate::devicePixelRatio
    return self.uglySide.call(
        'ritual_get_25QQuickRenderTargetPrivate16devicePixelRatio',
    )

  @sampleCount.GET
  def _getSampleCount(self) -> int:
    """
    Reads Qt's data member 'int QQuickRenderTargetPrivate::sampleCount'.
    """
    #  reads the data member int QQuickRenderTargetPrivate::sampleCount
    return self.uglySide.call(
        'ritual_get_25QQuickRenderTargetPrivate11sampleCount',
    )

  @customDepthTexture.GET
  def _getCustomDepthTexture(self) -> Optional[QRhiTexture]:
    """
    Reads Qt's data member 'QRhiTexture *
    QQuickRenderTargetPrivate::customDepthTexture'.
    """
    #  reads the data member QRhiTexture *
    #      QQuickRenderTargetPrivate::customDepthTexture
    address = self.uglySide.call(
        'ritual_get_25QQuickRenderTargetPrivate18customDepthTexture',
    )
    from ..QtGui import QRhiTexture
    return QRhiTexture._cuteAt(address)

  @mirrorVertically.GET
  def _getMirrorVertically(self) -> bool:
    """
    Reads Qt's data member 'bool
    QQuickRenderTargetPrivate::mirrorVertically'.
    """
    #  reads the data member bool QQuickRenderTargetPrivate::mirrorVertically
    return self.uglySide.call(
        'ritual_get_25QQuickRenderTargetPrivate16mirrorVertically',
    )

  @multisampleResolve.GET
  def _getMultisampleResolve(self) -> bool:
    """
    Reads Qt's data member 'bool
    QQuickRenderTargetPrivate::multisampleResolve'.
    """
    #  reads the data member bool
    #      QQuickRenderTargetPrivate::multisampleResolve
    return self.uglySide.call(
        'ritual_get_25QQuickRenderTargetPrivate18multisampleResolve',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @ref.SET
  def _setRef(self, value: QAtomicInt) -> None:
    """
    Writes Qt's data member 'QAtomicInt QQuickRenderTargetPrivate::ref'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QAtomicInt
    if not isinstance(value, QAtomicInt):
      raise TypeException('ref', value, QAtomicInt)
    #  writes the data member QAtomicInt QQuickRenderTargetPrivate::ref
    self.uglySide.call(
        'ritual_set_25QQuickRenderTargetPrivate3ref', self._valueOf(value),
    )

  @type.SET
  def _setType(self, value: Type) -> None:
    """
    Writes Qt's data member 'QQuickRenderTargetPrivate::Type
    QQuickRenderTargetPrivate::type'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, QQuickRenderTargetPrivate.Type):
      raise TypeException('type', value, QQuickRenderTargetPrivate.Type)
    #  writes the data member Type QQuickRenderTargetPrivate::type
    self.uglySide.call(
        'ritual_set_25QQuickRenderTargetPrivate4type', value.value,
    )

  @pixelSize.SET
  def _setPixelSize(self, value: QSize) -> None:
    """
    Writes Qt's data member 'QSize QQuickRenderTargetPrivate::pixelSize'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QSize
    if not isinstance(value, QSize):
      raise TypeException('pixelSize', value, QSize)
    #  writes the data member QSize QQuickRenderTargetPrivate::pixelSize
    self.uglySide.call(
        'ritual_set_25QQuickRenderTargetPrivate9pixelSize',
        self._valueOf(value),
    )

  @devicePixelRatio.SET
  def _setDevicePixelRatio(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal
    QQuickRenderTargetPrivate::devicePixelRatio'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('devicePixelRatio', value, int, float)
    #  writes the data member qreal
    #      QQuickRenderTargetPrivate::devicePixelRatio
    self.uglySide.call(
        'ritual_set_25QQuickRenderTargetPrivate16devicePixelRatio', value,
    )

  @sampleCount.SET
  def _setSampleCount(self, value: int) -> None:
    """
    Writes Qt's data member 'int QQuickRenderTargetPrivate::sampleCount'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('sampleCount', value, int)
    #  writes the data member int QQuickRenderTargetPrivate::sampleCount
    self.uglySide.call(
        'ritual_set_25QQuickRenderTargetPrivate11sampleCount', value,
    )

  @customDepthTexture.SET
  def _setCustomDepthTexture(self, value: QRhiTexture) -> None:
    """
    Writes Qt's data member 'QRhiTexture *
    QQuickRenderTargetPrivate::customDepthTexture'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from ..QtGui import QRhiTexture
    if not isinstance(value, (QRhiTexture, NoneType)):
      raise TypeException('customDepthTexture', value, QRhiTexture, NoneType)
    #  writes the data member QRhiTexture *
    #      QQuickRenderTargetPrivate::customDepthTexture
    self.uglySide.call(
        'ritual_set_25QQuickRenderTargetPrivate18customDepthTexture',
        self._addressOf(value),
    )

  @mirrorVertically.SET
  def _setMirrorVertically(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QQuickRenderTargetPrivate::mirrorVertically'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('mirrorVertically', value, bool)
    #  writes the data member bool
    #      QQuickRenderTargetPrivate::mirrorVertically
    self.uglySide.call(
        'ritual_set_25QQuickRenderTargetPrivate16mirrorVertically', value,
    )

  @multisampleResolve.SET
  def _setMultisampleResolve(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QQuickRenderTargetPrivate::multisampleResolve'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('multisampleResolve', value, bool)
    #  writes the data member bool
    #      QQuickRenderTargetPrivate::multisampleResolve
    self.uglySide.call(
        'ritual_set_25QQuickRenderTargetPrivate18multisampleResolve', value,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QQuickRenderTargetPrivate:
    """
    Gives a new QQuickRenderTargetPrivate made by Qt's copy constructor: a
    C++ QQuickRenderTargetPrivate of its own, which Python owns, holding what
    this one holds.
    """
    return QQuickRenderTargetPrivate(self)

  def __deepcopy__(self, memo: dict) -> QQuickRenderTargetPrivate:
    """As '__copy__': C++ copies a QQuickRenderTargetPrivate whole."""
    return QQuickRenderTargetPrivate(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QQuickRenderTargetPrivate::QQuickRenderTargetPrivate()', which is called
    at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickrendertargetprivate.html
    """
    #  QQuickRenderTargetPrivate::QQuickRenderTargetPrivate()
    self._noteCreation(QQuickRenderTargetPrivate, lambda: Rituals.callFrom(
        'QtQuick', 'ritual_ZN25QQuickRenderTargetPrivateC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QQuickRenderTargetPrivate) -> None:
    """
    Notes what was given, for Qt's
    'QQuickRenderTargetPrivate::QQuickRenderTargetPrivate(const
    QQuickRenderTargetPrivate &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickrendertargetprivate.html

    Parameters
    ----------

    other : QQuickRenderTargetPrivate
      Passed on as a value: Qt reads the C++ QQuickRenderTargetPrivate, which
      stays Python's own.
    """
    #  QQuickRenderTargetPrivate::QQuickRenderTargetPrivate(const
    #      QQuickRenderTargetPrivate &other)
    self._noteCreation(QQuickRenderTargetPrivate, lambda: Rituals.callFrom(
        'QtQuick', 'ritual_ZN25QQuickRenderTargetPrivateC1ERKS_',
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

  @overload(QRhi, QQuickWindowRenderTarget)
  @overload(QRhi, NoneType)
  @overload(NoneType, QQuickWindowRenderTarget)
  @overload(NoneType, NoneType)
  def resolve(
      self,
      rhi: Optional[QRhi],
      dst: Optional[QQuickWindowRenderTarget],
  ) -> bool:
    """
    Calls Qt's 'bool QQuickRenderTargetPrivate::resolve(QRhi *rhi,
    QQuickWindowRenderTarget *dst)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickrendertargetprivate.html#resolve

    Parameters
    ----------

    rhi : Optional[QRhi]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    dst : Optional[QQuickWindowRenderTarget]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  bool QQuickRenderTargetPrivate::resolve(QRhi *rhi,
    #      QQuickWindowRenderTarget *dst)
    return self.uglySide.call(
        'ritual_ZN25QQuickRenderTargetPrivate7resolveEP4QRhiP24QQuickWindow'
        'RenderTarget',
        self._addressOf(rhi), self._addressOf(dst),
    )
